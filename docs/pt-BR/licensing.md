# Licenciamento

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. A akdLang está sob a [licença Apache 2.0 com a exceção LLVM](../../LICENSE), incluindo a documentação e os exemplos. Você pode usar, modificar e distribuir a akdLang, inclusive em produtos comerciais. Esta página é um resumo, não uma orientação jurídica.

## Seus programas

O código que você escreve é seu, sob a licença que escolher. O executável também inclui outras partes, que têm condições **quando você distribui o programa a alguém**:

| Parte dentro do executável | Licença | O que fazer |
|---|---|---|
| Runtime da akdLang | Apache 2.0 com a exceção LLVM | Nada. A exceção cobre as partes que o compilador insere no programa |
| GNU C Library | LGPL 2.1 ou posterior | Incluir os avisos e a licença; disponibilizar o código-fonte correspondente e um meio de religar com uma biblioteca modificada, conforme a LGPL |
| GNU MP library | LGPL 3 ou posterior, ou GPL 2 ou posterior | As mesmas exigências se aplicam sob os termos da LGPL escolhida |
| Runtime do GCC | GPL 3 com a exceção do runtime | Nada |

Um programa que somente você utiliza não tem essas obrigações. Os textos estão em [licenses](../../licenses).

As bibliotecas para bancos de dados, HTTP, imagens, criptografia e expressões regulares não estão dentro do executável. Ele as carrega do sistema.

Para vinculação estática, consulte o [guia de código-fonte e religação das dependências](../../licenses/GMP-BUILD.txt). A exceção LLVM vale para o código incorporado da akdLang, não para bibliotecas de terceiros. Quem distribui aplicações compiladas deve avaliar as condições de licença aplicáveis à sua própria distribuição.
