# AKCONVERT

[🇺🇸 English](../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](AKCONVERT.md) · [🇪🇸 Español](../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKCONVERT.md)

Conversões explícitas entre texto, número e Bool.

- Cada conversão que pode falhar tem uma função que responde antes: `CANINT`, `CANDOUBLE`, `CANBOOL`, `FITSINT`, `FITSBYTE`, `FITSCHAR` e `ISEXACT`.
- `PARSEINT` aceita bases de 2 a 36, sinal e o prefixo `0x`, `0b` ou `0o` da própria base.
- `ROUNDINT` arredonda metades para longe do zero.
- `DOUBLESTR` com 0 dígitos escreve o menor texto que relê o mesmo valor.
- `DOUBLEBITS` e `BITSDOUBLE` expõem os 64 bits do IEEE 754.

**Erros.** Texto inválido ou valor fora do intervalo terminam o programa.

[Exemplo executável](../../examples/libraries/akconvert.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Informa se o texto é um Int válido na base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texto para Int em base de 2 a 36, com prefixo 0x, 0b ou 0o opcional |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Informa se Double(Texto) é aceito |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int com sinal em base de 2 a 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadecimal dos 64 bits, com zeros até Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binário dos 64 bits, com zeros até Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal dos 64 bits, com zeros até Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Informa se o texto é TRUE, FALSE, true, false, 1 ou 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texto para Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE ou FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Informa se o Double é inteiro e cabe em Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Informa se o Int cabe em Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Informa se o Int é um caractere Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Informa se o Int cabe em Double sem perda |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int mais próximo. Metades se afastam de zero |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limita o valor ao intervalo |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texto com Digitos significativos. Com 0, o menor que recupera o valor |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Os 64 bits IEEE 754 do Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double com os 64 bits indicados |
<!-- fim -->
