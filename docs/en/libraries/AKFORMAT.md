# AKFORMAT

[🇺🇸 English](AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFORMAT.md)

Formatting numbers and text for display.

- Separators must always be specified. The system locale has no effect.
- `FMTMONEY` takes the value in cents as Int and is therefore exact.
- Halfway cases are decided using the exact binary value, as in `printf`: 2.675 with two decimal places gives 2.67, because the Double is below 2.675.
- `PADLEFT`, `PADRIGHT` and `CENTER` count characters and never truncate the text.
- `ZEROFILL` counts digits only, excluding the sign.

**Errors.** More than 100 decimal places, negative width or padding with more than one character.

[Executable example](../../../examples/libraries/akformat.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Number with fixed decimal places |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Scientific notation |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int with a thousands separator |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Number with the given separators |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Percentage: 0.125 with 1 place is 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Exact amount of money, in cents |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Aligns to the right, filling the start |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Aligns to the left, filling the end |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centers the text |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int with leading zeros |
