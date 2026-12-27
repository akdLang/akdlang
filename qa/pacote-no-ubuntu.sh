#!/bin/sh
# Runs inside a clean Ubuntu, started by test-pacote.sh.
#   padrao      apt without anyone to answer: English, use by a user, update, removal
#   interativa  the question on a terminal, answered
#   idioma      an answer prepared by the administrator
set -u
part=$1
failures=0
check() { # name, obtained, expected
    if [ "$2" = "$3" ]; then echo "PASS PACOTE $part: $1"; else failures=$((failures + 1)); printf 'FAIL PACOTE %s: %s\n obtido   %s\n esperado %s\n' "$part" "$1" "$2" "$3"; fi
}
has() { case "$2" in *"$3"*) check "$1" yes yes;; *) check "$1" "$2" "(com) $3";; esac; }
user() { su - maria -c "$1" 2>&1; }
installed() { dpkg-query -W -f '${db:Status-Status}' "$1" 2>/dev/null || true; }

# The image leaves the documentation out. A normal Ubuntu does not.
rm -f /etc/dpkg/dpkg.cfg.d/excludes
apt-get update -q > /dev/null
useradd -m maria
before=$(cat /etc/default/locale 2>/dev/null; echo "${LANG:-}")
case $part in
padrao)
    cp /pacote/akdlang.deb /tmp && cd /tmp || exit 1
    DEBIAN_FRONTEND=noninteractive apt-get install -y ./akdlang.deb < /dev/null; check 'sudo apt install' $? 0
    check 'ingles sem resposta' "$(grep ^language= /etc/akdlang/config)" language=en-US
    check permissoes "$(stat -c '%a %U' /usr/bin/akdlangc /etc/akdlang/config | tr '\n' ' ')" '755 root 644 root '
    check PATH "$(user 'command -v akdlangc')" /usr/bin/akdlangc
    check 'comando oficial no PATH' "$(user 'command -v akdlang')" /usr/bin/akdlang
    check 'comando oficial e legado' "$(user 'akdlang --version')" "$(user 'akdlangc --version')"
    expected_version=$(dpkg-deb -f /pacote/akdlang.deb Version | sed 's/~/-/; s/+.*//')
    check versao "$(user 'akdlangc --version')" "$(printf '%s\n' "akdLang SE $expected_version" "Standard Edition" "Academic Knowledge Development Language" "Target: x86_64-linux")"
    check 'Homepage oficial' "$(dpkg-query -W -f '${Homepage}' akdlang)" https://github.com/thiagoalanjs/akdlang
    cat > /home/maria/hello.akdl <<'END'
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
END
    check 'declaracoes multiplas instaladas' "$(user 'akdlang exec hello.akdl')" 42
    check 'declaracoes compiladas' "$(user 'akdlang hello.akdl -o hello >/dev/null && ./hello')" 42
    cp /home/maria/hello.akdl /home/maria/legado.akd
    legacy=$(user 'akdlang --lang pt-BR exec legado.akd; echo EXIT:$?')
    has 'diagnostico extensao legada' "$legacy" 'o arquivo fonte deve usar a extensão .akdl'
    has 'codigo extensao legada' "$legacy" 'EXIT:2'
    check 'SQLite instalado junto' "$(installed libsqlite3-0)" installed
    for server in postgresql mariadb-server mysql-server mongodb-server redis-server; do check "sem $server" "$(installed $server)" ''; done
    check 'nada na pasta do usuario' "$(ls -A /home/maria | grep -c akdlang)$(ls -A /root | grep -c akdlang)" 00
    check 'idioma do sistema igual' "$(cat /etc/default/locale 2>/dev/null; echo "${LANG:-}")" "$before"
    cat > /home/maria/banco.akdl <<'END'
CALL_LIB AKDB;
Int Fcc_MAIN() ::
 Database $VR_D=Fcc_DBOPEN("sqlite","dados.db",1000);
 DbResult $VR_R;
 ASSERT $VR_D != NULL, "banco";
 Fcc_DBEXEC($VR_D,"CREATE TABLE T(N INTEGER)",NULL);
 Fcc_DBEXEC($VR_D,"INSERT INTO T VALUES(40),(2)",NULL);
 $VR_R=Fcc_DBQUERY($VR_D,"SELECT SUM(N) FROM T",NULL);
 Psh >> Fcc_DBTEXT($VR_R,0,0) \L;
 Fcc_DBCLOSE($VR_D);
 ret 0;
::EFcc
END
    check 'programa com SQLite' "$(user 'akdlang exec banco.akdl')" 42
    check 'exemplo' "$(user 'akdlangc exec /usr/share/doc/akdlang/examples/primos.akdl | head -c 1 | wc -c')" 1
    check 'compilar e executar' "$(user 'cp /usr/share/doc/akdlang/examples/fatorial.akdl . && akdlangc fatorial.akdl > /dev/null && ./fatorial > /dev/null; echo $?')" 0
    for program in /usr/share/doc/akdlang/examples/bibliotecas/*.akdl; do
        user "akdlangc $program -o exemplo" > /dev/null || check "$program" falhou compila
    done
    has 'manual' "$(dpkg -L akdlang)" /usr/share/man/man1/akdlangc.1.gz
    printf 'Int Fcc_MAIN() ::\n Int $VR_Z=0;\n Psh >> 1/$VR_Z;\n ret 0;\n::EFcc\n' > /home/maria/zero.akdl
    has 'erro em ingles' "$(user 'akdlangc exec zero.akdl')" 'Int division by zero'
    user 'akdlangc config set language ja-JP'
    has 'usuario escolhe depois' "$(user 'akdlangc exec zero.akdl')" 'Int のゼロ除算'
    sed -i 's/en-US/de-DE/; $a # nota' /etc/akdlang/config
    cp /pacote/akdlang-novo.deb /tmp && DEBIAN_FRONTEND=noninteractive apt-get install -y ./akdlang-novo.deb < /dev/null; check atualizacao "$?$(dpkg-query -W -f '${Version}' akdlang)" "0$(dpkg-deb -f /pacote/akdlang-novo.deb Version)"
    check 'atualizar conserva a instalacao' "$(grep '^language=\|nota' /etc/akdlang/config | sort | tr '\n' ' ')" '# nota language=de-DE '
    check 'atualizar conserva o usuario' "$(user 'akdlangc config get language')" ja-JP
    user 'akdlangc config reset language'
    check 'voltar ao idioma da instalacao' "$(user 'akdlangc config get language')" de-DE
    user 'akdlangc config set language pt-BR'
    apt-get remove -y akdlang; check remover "$?$(command -v akdlangc)" 0
    check 'remover conserva a configuracao' "$(ls /etc/akdlang)" config
    apt-get purge -y akdlang; check purgar "$?$(ls -d /etc/akdlang 2>/dev/null)" 0
    check 'purgar conserva o usuario' "$(grep ^language= /home/maria/.config/akdlang/config)" language=pt-BR
    check 'nada fica no sistema' "$(find /usr /etc /var/lib/dpkg/info -name '*akdlang*' | wc -l)" 0
    ;;
interativa)
    DEBIAN_FRONTEND=noninteractive apt-get install -y expect locales > /dev/null
    cat > /tmp/instalar.exp <<'END'
set timeout 90
spawn apt-get install -y /pacote/akdlang.deb
expect {
    -exact {========      =====} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {=============    ====} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {=====     ======  ====} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {====        ===== ====} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {====         =========} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {=====         ========} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {=====        ========} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {======     ===== =====} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {=============   ==========} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact {========      ========} {}
    timeout { exit 14 }
    eof { exit 15 }
}
expect {
    -exact "akdLang SE $env(AKDLANG_INSTALLER_VERSION)" {}
    timeout { exit 16 }
    eof { exit 17 }
}
expect {
    -exact {Academic Knowledge Development Language} {}
    timeout { exit 10 }
    eof { exit 11 }
}
expect {
    -exact {akdlang config set language <your_lang>} {}
    timeout { exit 18 }
    eof { exit 19 }
}
expect {
    -re {([0-9]+)\. ja-JP.*Language of the akdLang messages: } {
        set choice $expect_out(1,string)
    }
    timeout { exit 12 }
    eof { exit 13 }
}
send "$choice\r"
expect timeout { exit 9 } eof
exit [lindex [wait] 3]
END
    locale-gen pt_BR.UTF-8 > /dev/null
    expected_version=$(dpkg-deb -f /pacote/akdlang.deb Version | sed 's/~/-/; s/+.*//')
    AKDLANG_INSTALLER_VERSION="$expected_version" LANG=pt_BR.UTF-8 LC_ALL=pt_BR.UTF-8 DEBIAN_FRONTEND=readline expect /tmp/instalar.exp; check 'pergunta respondida' $? 0
    check 'versao do instalador igual a do compilador' "$(akdlang --version | head -n 1)" "akdLang SE $expected_version"
    check 'escolha gravada' "$(grep ^language= /etc/akdlang/config)" language=ja-JP
    has 'usuario ve o idioma escolhido' "$(user 'akdlangc --help')" 'コマンド:'
    ;;
dialog80|dialog120)
    DEBIAN_FRONTEND=noninteractive apt-get install -y whiptail python3 python3-pyte locales > /dev/null || exit 1
    locale-gen pt_BR.UTF-8 > /dev/null || exit 1
    if [ "$part" = dialog80 ]; then cols=80; rows=24; else cols=120; rows=40; fi
    python3 /pacote/test-installer-80x24.py "$cols" "$rows"; check "tela ${cols}x${rows}, logo completo e selecao" $? 0
    check 'escolha gravada' "$(grep ^language= /etc/akdlang/config)" language=ja-JP
    ;;
idioma)
    n=0
    for choice in 'pt-BR Português (Brasil)' 'es-ES Español' 'fr-FR Français' 'de-DE Deutsch' 'ja-JP 日本語' 'zh-CN 简体中文' 'en-US English'; do
        code=${choice%% *}
        echo "akdlang akdlang/language select $choice" | debconf-set-selections
        DEBIAN_FRONTEND=noninteractive LC_ALL=C.UTF-8 apt-get install -y --no-install-recommends /pacote/akdlang.deb < /dev/null > /tmp/log 2>&1 || cat /tmp/log
        check "resposta preparada $code" "$(user 'akdlangc config get language')" "$code"
        apt-get purge -y akdlang > /dev/null 2>&1
    done
    ;;
esac
exit $((failures > 0))
