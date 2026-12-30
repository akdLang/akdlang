# AKCONVERT

[🇺🇸 English](../../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](AKCONVERT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCONVERT.md)

Conversiones explícitas entre texto, número y Bool.

- Cada conversión que puede fallar tiene una función que responde previamente: `CANINT`, `CANDOUBLE`, `CANBOOL`, `FITSINT`, `FITSBYTE`, `FITSCHAR` e `ISEXACT`.
- `PARSEINT` admite bases de 2 a 36, signo y el prefijo `0x`, `0b` o `0o` de la propia base.
- `ROUNDINT` redondea los empates alejándolos de cero.
- `DOUBLESTR` con 0 dígitos escribe el texto más corto que permite volver a leer el mismo valor.
- `DOUBLEBITS` y `BITSDOUBLE` exponen los 64 bits de IEEE 754.

**Errores.** Un texto no válido o un valor fuera del intervalo termina el programa.

[Ejemplo ejecutable](../../../examples/libraries/akconvert.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Indica si el texto es un Int válido en la base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texto a Int en base de 2 a 36, con prefijo 0x, 0b o 0o opcional |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Indica si Double(Texto) se acepta |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int con signo en base de 2 a 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal de los 64 bits, con ceros hasta Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binario de los 64 bits, con ceros hasta Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal de los 64 bits, con ceros hasta Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Indica si el texto es TRUE, FALSE, true, false, 1 o 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texto a Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE o FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Indica si el Double es entero y cabe en Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Indica si el Int cabe en Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Indica si el Int es un carácter Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Indica si el Int cabe en Double sin pérdida |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int más próximo. Las mitades se alejan de cero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limita el valor al intervalo |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texto con Digitos significativos. Con 0, el más corto que recupera el valor |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Los 64 bits IEEE 754 del Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double con los 64 bits indicados |
<!-- fim -->
