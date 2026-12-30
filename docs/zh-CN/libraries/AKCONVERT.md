# AKCONVERT

[🇺🇸 English](../../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](../../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCONVERT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](AKCONVERT.md)

文本、数值和 Bool 之间的显式转换。

- 每种可能失败的转换都有用于预先判断的函数：`CANINT`、`CANDOUBLE`、`CANBOOL`、`FITSINT`、`FITSBYTE`、`FITSCHAR` 和 `ISEXACT`。
- `PARSEINT` 接受 2 至 36 的底数、符号，以及该进制对应的前缀 `0x`、`0b` 或 `0o`。
- `ROUNDINT` 对中间值向远离零的方向舍入。
- `DOUBLESTR` 指定 0 位时，输出能读回相同数值的最短文本。
- `DOUBLEBITS` 和 `BITSDOUBLE` 提供对 IEEE 754 的 64 位表示的访问。

**错误。** 无效文本或超出范围的值使程序停止。

[可执行示例](../../../examples/libraries/akconvert.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | 判断文本在该进制下是否为有效 Int |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | 将 2 到 36 进制文本转为 Int,可带 0x、0b 或 0o 前缀 |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | 判断 Double(文本) 是否可行 |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | 以 2 到 36 进制表示带符号 Int |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | 64 位的十六进制,用零补齐到 Digitos 位 |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | 64 位的二进制,用零补齐到 Digitos 位 |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | 64 位的八进制,用零补齐到 Digitos 位 |
| `Fcc_CANBOOL(Str Texto)` | Bool | 判断文本是否为 TRUE、FALSE、true、false、1 或 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | 文本转 Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE 或 FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | 判断 Double 是否为整数且可放入 Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | 判断 Int 是否可放入 Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | 判断 Int 是否为 Unicode 字符 |
| `Fcc_ISEXACT(Int Valor)` | Bool | 判断 Int 是否可无损放入 Double |
| `Fcc_ROUNDINT(Double Valor)` | Int | 最接近的 Int;半数远离零舍入 |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | 将值限制在区间内 |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | 具有 Digitos 位有效数字的文本;为 0 时取能还原该值的最短形式 |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Double 的 64 位 IEEE 754 表示 |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | 由给定 64 位得到的 Double |
<!-- fim -->
