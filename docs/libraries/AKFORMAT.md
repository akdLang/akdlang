# AKFORMAT

Display formatting independent of system locale. Separators are explicit. FMTMONEY accepts integer cents for exact money. Rounding follows the exact binary value (2.675 formats as 2.67 with two decimal places). PADLEFT/PADRIGHT/CENTER count characters without truncation; ZEROFILL counts digits excluding sign. More than 100 decimal places, negative width or multi-character padding are fatal.

[Runnable example](../../examples/libraries/akformat.akdl) · [All libraries](README.md)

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
<!-- fim -->
