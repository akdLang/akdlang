# AKFORMAT

[🇺🇸 English](../../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFORMAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](AKFORMAT.md)

面向显示的数值及文本格式化。

- 必须指定分隔符，系统语言不影响结果。
- `FMTMONEY` 接收以分为单位的 Int 金额，因此结果精确。
- 如同 `printf`，根据精确的二进制值对中间值进行舍入：2.675 保留两位小数为 2.67，因为 Double 值略低于 2.675。
- `PADLEFT`、`PADRIGHT` 和 `CENTER` 按字符计数，绝不会截断文本。
- `ZEROFILL` 只对数字计数，不含符号。

**错误。** 小数位数超过 100、宽度为负数或填充字符多于一个。

[可执行示例](../../../examples/libraries/akformat.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | 固定小数位的数字 |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | 科学计数法 |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | 带千位分隔符的 Int |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | 使用指定分隔符的数字 |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | 百分比:0.125 保留 1 位为 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | 精确金额,以分为单位 |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | 右对齐,在开头填充 |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | 左对齐,在末尾填充 |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | 文本居中 |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | 带前导零的 Int |
<!-- fim -->
