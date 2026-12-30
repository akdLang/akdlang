# AKFORMAT

[🇺🇸 English](../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](AKFORMAT.md) · [🇪🇸 Español](../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKFORMAT.md)

Números e textos para exibição.

- Os separadores são sempre informados. O idioma do sistema não interfere.
- `FMTMONEY` recebe o valor em centavos, como Int, e por isso é exato.
- As metades são decididas pelo valor binário exato, como em `printf`: 2,675 com duas casas dá 2.67, porque o Double está abaixo de 2,675.
- `PADLEFT`, `PADRIGHT` e `CENTER` contam caracteres e nunca cortam o texto.
- `ZEROFILL` conta só os dígitos, sem o sinal.

**Erros.** Mais de 100 casas decimais, largura negativa ou preenchimento com mais de um caractere.

[Exemplo executável](../../examples/libraries/akformat.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Número com casas decimais fixas |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notação científica |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int com separador de milhar |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Número com os separadores indicados |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Percentual: 0.125 com 1 casa é 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Valor monetário exato, em centavos |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Alinha à direita, preenchendo o início |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Alinha à esquerda, preenchendo o fim |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centraliza o texto |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int com zeros à esquerda |
<!-- fim -->
