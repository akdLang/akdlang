# Documentação da akdLang Standard Edition

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

O inglês é a referência. O manual do usuário, as referências da API e dos diagnósticos e os contratos detalhados das bibliotecas estão disponíveis nos sete idiomas. As traduções passaram por revisão com auxílio de IA, sem homologação por revisores humanos nativos. Ainda não há exemplos resolvidos individuais para todas as funções; os registros históricos de desenvolvimento são separados.

**Academic Knowledge Development Language (SE)** para Linux x86-64. A versão atual do código-fonte é `1.0.0-beta.1`; as funcionalidades estão congeladas para a homologação da beta; estão previstas apenas correções, testes, documentação e empacotamento. Use o comando `akdlang` e os arquivos-fonte `.akdl` nesta revisão. O inglês é o idioma de referência do manual do usuário. Os [registros técnicos](../README.md) estão principalmente em português.

## Comece a programar

[Classes e callbacks de instância](objects.md)

- [Instalação](install.md): pacote candidato testado, compilação a partir do código-fonte e verificação em máquina limpa
- [Notas de lançamento da candidata beta.1](../RELEASE-1.0.0-beta.1.pt-BR.md)
- [Notas de lançamento da candidata alpha.2](../RELEASE-1.0.0-alpha.2.pt-BR.md)
- [Primeiros passos](first-steps.md): seu primeiro programa, funções, vetores e matrizes
- [Referência da linguagem](language.md): tipos, operadores, fluxo de controle, módulos, estruturas e memória
- [Exemplos](../../examples/README.pt-BR.md) e [nove aplicações](../../applications/README.pt-BR.md)

## Referência e ferramentas

- [Linha de comando](cli.md)
- [API da biblioteca padrão](libraries.md): 31 bibliotecas, 700 funções
- [Contratos detalhados](../libraries/README.md)
- [AKMATH: logaritmos (exemplos resolvidos)](akmath-logarithms.md)
- [Padrão de documentação (inglês)](../DOCUMENTATION-STANDARD.md) e [roteiro do ecossistema](../ECOSYSTEM.pt-BR.md)
- [Depuração e VS Code](debugging.md) · [Guia da extensão do VS Code](../../extension/README.pt-BR.md)
- [Erros e mensagens](errors.md) e [idiomas das mensagens](languages.md)
- [Qualidade e testes](../../QA.md), incluindo [AKQUALY](../libraries/AKQUALY.md)

## Distribuição e limitações

- [Limitações conhecidas](limitations.md)
- [Licenciamento](licensing.md)
- [Como contribuir](../../CONTRIBUTING.md)

Os exemplos de código deste manual são compilados e executados por `qa/test-docs.py`; os links relativos e as páginas de referência geradas também são verificados.
