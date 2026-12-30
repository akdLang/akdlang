# AKCONVERT

[🇺🇸 English](AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](../../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCONVERT.md)

Explicit conversions between text, numbers and Bool.

- Each conversion that can fail has a function for checking its validity before execution: `CANINT`, `CANDOUBLE`, `CANBOOL`, `FITSINT`, `FITSBYTE`, `FITSCHAR` and `ISEXACT`.
- `PARSEINT` accepts bases from 2 to 36, a sign and the prefix `0x`, `0b` or `0o` of the corresponding base.
- `ROUNDINT` rounds halfway cases away from zero.
- `DOUBLESTR` with 0 digits writes the shortest text that reads back to the same value.
- `DOUBLEBITS` and `BITSDOUBLE` expose the 64 bits of IEEE 754.

**Errors.** Invalid text or a value outside the range stops the program.

[Executable example](../../../examples/libraries/akconvert.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Tells whether the text is a valid Int in the base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Text to Int in base 2 to 36, with an optional 0x, 0b or 0o prefix |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Tells whether Double(Text) is accepted |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Signed Int in base 2 to 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal of the 64 bits, zero-padded to Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binary of the 64 bits, zero-padded to Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal of the 64 bits, zero-padded to Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Tells whether the text is TRUE, FALSE, true, false, 1 or 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Text to Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE or FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Tells whether the Double is whole and fits in Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Tells whether the Int fits in Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Tells whether the Int is a Unicode character |
| `Fcc_ISEXACT(Int Valor)` | Bool | Tells whether the Int fits in Double without loss |
| `Fcc_ROUNDINT(Double Valor)` | Int | Nearest Int. Halves go away from zero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limits the value to the range |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Text with Digitos significant digits. With 0, the shortest that recovers the value |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | The 64 IEEE 754 bits of the Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double with the given 64 bits |
