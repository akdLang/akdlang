# Publicação do pacote

| Canal | Situação |
|---|---|
| GitHub Releases | [v1.0.0-beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1), publicada pelo responsável em 2026-12-31 como pré-lançamento. Se o repositório estiver privado, somente quem tem acesso poderá baixar os arquivos. |
| beta.1 | Publicada, em homologação; notas em [RELEASE-1.0.0-beta.1.md](RELEASE-1.0.0-beta.1.md). |
| Candidata alpha.2 | Histórico de homologação: [RELEASE-1.0.0-alpha.2.md](RELEASE-1.0.0-alpha.2.md); não publicada. |
| PPA | **Não publicado.** Os passos estão prontos |

Quem publica é o responsável, com a própria conta e a própria chave.

## O que falta para o PPA

- [x] Licença Apache 2.0 com a exceção do LLVM e titular do copyright: [LICENCIAMENTO.md](LICENCIAMENTO.md).
- [ ] Nome e e-mail do mantenedor. Hoje `debian/control` e `debian/changelog` usam `noreply@akdlang.invalid`, que o Launchpad recusa.
- [ ] Conta no Launchpad, com a chave GPG registrada.
- [ ] Nome da equipe. `ppa:akdlang/testing` e `ppa:akdlang/stable` exigem que `akdlang` esteja livre no Launchpad.
- [ ] Autorização para publicar no PPA.

## Preparar

A versão fica em `versao.h` e `debian/changelog`; `./empacotar.sh` recusa se forem diferentes. No Debian, `1.0.0~alpha.2` vem antes de `1.0.0~beta.1`, `1.0.0~rc.1` e `1.0.0`.

```bash
sudo apt update
sudo apt install git build-essential binutils libgmp-dev python3 debhelper po-debconf fakeroot
./empacotar.sh
```

Grava em `dist/` o `.deb` e `SHA256SUMS`. Dois builds do mesmo commit, em pastas diferentes, geram arquivos idênticos. Teste em contêineres limpos do Ubuntu 24.04:

```bash
sh qa/test-pacote.sh dist/akdlang_1.0.0~beta.1_amd64.deb
```

## PPA

O Launchpad recebe só o pacote-fonte, assinado, e compila lá.

```bash
./empacotar.sh --source
```

```bash
debsign -k SUA_CHAVE dist/akdlang_1.0.0~beta.1_source.changes
```

```bash
dput ppa:akdlang/testing dist/akdlang_1.0.0~beta.1_source.changes
```

Depois da publicação, a instalação será:

```bash
sudo add-apt-repository ppa:akdlang/testing
```

```bash
sudo apt install akdlang
```

Uma versão enviada não pode ser substituída. Para corrigir, aumente a versão, por exemplo `1.0.0~beta.1+ppa2`.

## Artefato de homologação (GitHub Actions)

O job de pacote constrói o `.deb`, testa em contêineres Ubuntu 24.04 limpos e empacota a extensão correspondente. Na execução aprovada, baixe o artefato `release-candidate-<sha>-<tentativa>` em [Actions](https://github.com/akdLang/akdlang/actions). Ele contém o `.deb`, o `.vsix`, `SHA256SUMS` e `SOURCE_COMMIT` (revisão de integração testada). Confira o manifesto antes de instalar em uma máquina limpa. O artefato não é uma publicação oficial nem uma assinatura digital.

## GitHub Releases

A beta.1 já foi publicada. Não altere a tag nem substitua os binários validados para corrigir documentação. A disponibilização pública exige também as verificações descritas no [guia de fontes e religação](../licenses/GMP-BUILD.txt).

Depois do Quality Gate, da revisão e da homologação em máquina limpa pelo responsável, gere os artefatos a partir da revisão final da `main` e valide novamente seu pacote. Crie a tag no commit da `main`, marque como *pre-release* até a `1.0.0` e anexe o `.deb`, o `.vsix` e `SHA256SUMS`. Não publique os artefatos de uma revisão diferente da tag. Troque o `~` por `-` no nome do `.deb`, porque o GitHub não aceita `~`, e gere o `SHA256SUMS` depois disso. Quando houver uma chave, assine o `SHA256SUMS` com `gpg --clearsign`.

Arquivos da `v1.0.0-alpha.1`, gerados do commit `1321de2` e conferidos depois da publicação. Não têm assinatura digital:

| Arquivo | SHA-256 |
|---|---|
| `akdlang_1.0.0-alpha.1_amd64.deb` | `b8ca5d9f5c7500ccac615d6840742f9786b4ec55ee6726e7ec3f0ca1b927cc79` |
| `akdlang-0.9.101.vsix` | `db479651b247e51de64f41072de7a7e1d4fa5b613a633a24d3da75e08df853cd` |

## Lintian

| Aviso | Situação |
|---|---|
| `source-is-missing` em `qa/*.js` | Falso. São fontes com linhas longas |
| `package-depends-on-hardcoded-libc` | Necessário. O runtime embutido carrega bibliotecas com a mesma glibc do build |
