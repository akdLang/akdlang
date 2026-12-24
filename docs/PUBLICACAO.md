# Publicação do pacote

**Nada foi publicado.** Os passos abaixo estão prontos e dependem do responsável. Quem publica é ele, com a própria conta e a própria chave.

## O que falta decidir

- [ ] Titular do copyright: [LICENCIAMENTO.md](LICENCIAMENTO.md). A licença já está definida, Apache 2.0. Sem o titular, nem PPA nem GitHub Releases.
- [ ] Nome e e-mail do mantenedor. Hoje `debian/control` e `debian/changelog` usam `noreply@akdlang.invalid`, que o Launchpad recusa.
- [ ] Conta no Launchpad, com a chave GPG registrada.
- [ ] Nome da equipe. `ppa:akdlang/alpha` e `ppa:akdlang/stable` exigem que `akdlang` esteja livre no Launchpad.
- [ ] Autorização para publicar.

## Preparar

A versão fica em `versao.h` e `debian/changelog`; `./empacotar.sh` recusa se forem diferentes. No Debian, `1.0.0~alpha.1` vem antes de `1.0.0~beta.1`, `1.0.0~rc.1` e `1.0.0`.

```bash
./empacotar.sh
```

Grava em `dist/` o `.deb` e `SHA256SUMS`. Dois builds do mesmo commit, em pastas diferentes, geram arquivos idênticos. Teste em contêineres limpos do Ubuntu 24.04:

```bash
sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.1_amd64.deb
```

## PPA

O Launchpad recebe só o pacote-fonte, assinado, e compila lá.

```bash
./empacotar.sh --source
```

```bash
debsign -k SUA_CHAVE dist/akdlang_1.0.0~alpha.1_source.changes
```

```bash
dput ppa:akdlang/alpha dist/akdlang_1.0.0~alpha.1_source.changes
```

Depois da publicação, a instalação será:

```bash
sudo add-apt-repository ppa:akdlang/alpha
```

```bash
sudo apt install akdlang
```

Uma versão enviada não pode ser substituída. Para corrigir, aumente a versão, por exemplo `1.0.0~alpha.1+ppa2`.

## GitHub Releases

Crie a tag `v1.0.0-alpha.1`, marque como *pre-release* e anexe o `.deb`, o `.vsix` e `SHA256SUMS`, assinado com `gpg --clearsign`.

## Lintian

| Aviso | Situação |
|---|---|
| `copyright-without-copyright-notice` | Correto, enquanto faltar o nome do titular. Não foi silenciado |
| `source-is-missing` em `qa/*.js` | Falso. São fontes com linhas longas |
| `package-depends-on-hardcoded-libc` | Necessário. O runtime embutido carrega bibliotecas com a mesma glibc do build |
