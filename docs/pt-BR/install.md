# Instalação

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang Standard Edition é um compilador nativo para Linux x86-64. O pacote Debian é testado no Ubuntu 24.04 LTS (amd64). Não é necessário um compilador C/C++ nem uma cópia do repositório de desenvolvimento para usar o pacote.

## Escolha sua versão

- **Candidata SE 1.0.0-alpha.2:** use o artefato de pré-lançamento de uma execução bem-sucedida do [GitHub Actions](https://github.com/akdLang/akdlang/actions) para o PR correspondente ou gere o pacote a partir do código-fonte, conforme indicado abaixo. Trata-se de uma versão candidata de pré-lançamento, não de uma versão oficial publicada.
- **Versão anterior publicada:** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (SV). Seu pacote e extensão têm números de versão diferentes. Não misture as duas versões.

O repositório é privado: você precisa de acesso para baixar os arquivos. Nenhum PPA foi publicado.

## Instale a candidata alpha.2

Extraia o arquivo compactado da versão candidata ou coloque os arquivos equivalentes de distribuição em uma única pasta:

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix` (extensão opcional do VS Code)
- `SHA256SUMS` (somas de verificação dos dois arquivos)

Mantenha ambos os arquivos na pasta durante a verificação do manifesto. Abra um terminal nela:

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

A arquitetura deve ser `x86_64` e ambas as somas de verificação devem retornar OK antes de instalar. Se você gerou o pacote localmente, use o nome do arquivo em `dist/` (com `~alpha.2` em vez de `-alpha.2`) e verifique o manifesto gerado.

O instalador solicita em inglês o idioma dos diagnósticos; o inglês é selecionado por padrão. Uma instalação não interativa também usa inglês:

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

As sete opções mantêm seus nomes nativos. O idioma selecionado controla os diagnósticos da akdLang, não o sistema operacional. A interface do gerenciador de pacotes segue a configuração regional do sistema.

## Verifique a instalação

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

Ambos os comandos devem apontar para `/usr/bin/`. A versão alpha.2 é:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Salve como `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

As duas execuções devem imprimir `42`. Apenas arquivos-fonte `.akdl` são aceitos. Teste se a extensão antiga é recusada:

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

Diagnóstico esperado: `o arquivo fonte deve usar a extensão .akdl` e código de saída `2`. Para verificar o SQLite sem executar um servidor de banco de dados:

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

Resultado esperado: duas linhas de produtos (`café` e `d'água`). Para alterar o idioma das mensagens posteriormente:

```bash
akdlang config set language pt-BR
akdlang config get language
```

No VS Code (se instalado), use a extensão correspondente:

```bash
code --install-extension akdlang-0.9.102.vsix
```

Consulte [depuração e configuração do editor](debugging.md).

## Dependências

O SQLite acompanha o pacote. As bibliotecas para HTTP, imagens, criptografia e expressões regulares são pacotes recomendados, que `apt` instala por padrão. Os clientes dos demais bancos de dados são apenas sugeridos: instale aquele que utiliza. **Nenhum servidor de banco de dados é instalado.**

| Biblioteca | Dependências |
|---|---|
| AKDB com SQLite | `libsqlite3-0`, sempre instalado |
| AKDB com outros bancos de dados | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` ou `libhiredis1.1.0` |
| AKNET, para HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, para PNG e JPEG | `libpng16-16t64`, `libturbojpeg` |

## Compile a partir do código-fonte

No Ubuntu 24.04, autentique-se no GitHub para acessar o repositório privado, se necessário.

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

O processo gera `akdlangc` na mesma pasta. Execute programas com `./akdlang exec program.akdl`. Recompile após trazer alterações do repositório; um compilador já presente no PATH ou na cópia local pode ser mais antigo que o código-fonte.

Para gerar e instalar o próprio pacote Debian:

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

Para testes automatizados em Ubuntu limpo com Docker disponível, execute `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb`. Consulte o [procedimento de publicação](../PUBLICACAO.md).

## Atualização e remoção

Instale o pacote local mais recente com `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` para atualizar uma versão alpha anterior. A atualização preserva o idioma escolhido.

```bash
sudo apt remove akdlang
```

Isso remove o compilador e os arquivos instalados pelo pacote, mas mantém a configuração do sistema. Para também remover a configuração do sistema:

```bash
sudo apt purge akdlang
```

O purge remove `/etc/akdlang`, mas mantém intactos os projetos, os programas compilados, a extensão do VS Code e a configuração do usuário em `~/.config/akdlang`. Para redefinir completamente a preferência de idioma ao reinstalar, use uma nova conta de usuário (ou faça uma cópia de segurança da configuração anterior separadamente).
