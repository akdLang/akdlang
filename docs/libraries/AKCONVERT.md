# AKCONVERT

Explicit conversion between text, numbers and Bool.

- Preflight checks: CANINT, CANDOUBLE, CANBOOL, FITSINT, FITSBYTE, FITSCHAR and ISEXACT.
- PARSEINT accepts bases 2–36, sign and matching 0x, 0b or 0o prefixes. ROUNDINT rounds ties away from zero.
- DOUBLESTR with zero digits produces the shortest round-tripping representation. DOUBLEBITS and BITSDOUBLE expose IEEE 754 binary64 bits.

Invalid text and out-of-range values are fatal runtime errors.

[Runnable example](../../examples/libraries/akconvert.akdl) · [All libraries](README.md)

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
<!-- fim -->
