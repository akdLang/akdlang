<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · Compilador nativo · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[Documentação](docs/pt-BR/README.md) · [Início rápido](#início-rápido) · [Bibliotecas](docs/pt-BR/libraries.md) · [Aplicações (original)](applications/README.md) · [Qualidade (original)](QA.md)

[Roteiro do ecossistema (original)](docs/ECOSYSTEM.md)

## Sobre

akdLang é uma linguagem de tipagem estática que oferece programação procedural e orientada a objetos, desenvolvida para computação científica, engenharia e educação. Seu compilador gera executáveis nativos x86-64 diretamente, sem passar o programa do usuário por C, um montador ou um vinculador. O compilador é escrito em C++, e o ambiente de execução e as implementações das bibliotecas nativas são escritos em C.

- **31 bibliotecas padrão, 700 funções:** métodos numéricos, aritmética exata, matrizes, estatística, física, sinais, imagens, arquivos, bancos de dados, redes e testes de software.
- **Recursos da linguagem:** funções, módulos, callbacks, `REF`, `STRUCT`, `LIVE STRUCT` e gerenciamento automático de memória.
- **Ferramentas de desenvolvimento:** [Extensão e depurador do VS Code](docs/pt-BR/debugging.md), diagnósticos da linha de comando e [AKQUALY](docs/libraries/AKQUALY.md) para testes nativos e relatórios JSON/JUnit.
- **Diagnósticos em sete idiomas:** English, Português, Español, Français, Deutsch, 日本語 e 简体中文. A sintaxe da linguagem é a mesma nos sete idiomas.

## Estado da versão

| Item | Estado |
|---|---|
| Edição | Standard Edition (SE) |
| Versão atual do código-fonte | `1.0.0-alpha.2` |
| Fase de desenvolvimento | Testes beta após o congelamento de funcionalidades em 2026-12-24 |
| Último pacote publicado | [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (pré-lançamento) |
| Versão candidata | `1.0.0-alpha.2` (ainda não publicada; consulte a [instalação](docs/pt-BR/install.md)) |
| Plataforma-alvo | Linux x86-64; pacote para Ubuntu 24.04 |

A fase de testes beta não corresponde a um pacote beta publicado. A sequência de versões permanece `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`. **Ainda não está pronta para produção.** Consulte as [limitações conhecidas](docs/pt-BR/limitations.md).

## Início rápido

O comando oficial é `akdlang`. O binário do compilador `akdlangc` continua disponível para integrações de compilação existentes. Apenas arquivos-fonte `.akdl` são aceitos.

Em uma máquina limpa, use o [guia de instalação](docs/pt-BR/install.md) para instalar o pacote Debian testado, verificar sua soma de verificação e selecionar o idioma das mensagens. Após uma execução bem-sucedida do CI da candidata, baixe o pacote a partir do artefato correspondente; a alpha.2 ainda não é uma versão publicada.

Para compilar o compilador a partir do código-fonte (é necessário acesso ao repositório):

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Salve como `root.akdl`:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

Saída esperada: `1.414214`. Para instalar com um pacote Debian, consulte o [guia de instalação](docs/pt-BR/install.md).

## Explore o projeto

| Área | Por onde começar |
|---|---|
| Primeiros passos | [Primeiros passos](docs/pt-BR/first-steps.md) · [Referência da linguagem](docs/pt-BR/language.md) |
| Bibliotecas padrão | [Referência da API](docs/pt-BR/libraries.md) · [Contratos detalhados das bibliotecas](docs/libraries/README.md) |
| Projetos práticos | [Exemplos (original)](examples/README.md) · [Nove aplicações completas (original)](applications/README.md) |
| Ferramentas de desenvolvimento | [Linha de comando](docs/pt-BR/cli.md) · [Depuração](docs/pt-BR/debugging.md) · [Diagnósticos](docs/pt-BR/errors.md) |
| Qualidade | [Guia de testes e relatórios históricos (original)](QA.md) · [Como contribuir (original)](CONTRIBUTING.md) |
| Estrutura interna do projeto | [Mapa do repositório e registros técnicos (original)](docs/README.md) |

## Licença

Copyright 2026 Thiago Alan. [Apache 2.0 com a exceção LLVM](LICENSE). Os programas compilados também contêm componentes com licenças próprias; consulte o [licenciamento](docs/pt-BR/licensing.md) antes de distribuí-los.
