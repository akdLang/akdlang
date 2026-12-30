# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](AKUNIT.md)

检查量纲的单位转换。

- 单位为带有整数次幂的符号乘积：`kg*m/s^2`、`km/h`、`m^-1`。
- `m/s/s` 等价于 `m/s^2`：每个斜杠除的只是它之后的符号。
- 国际单位制（SI）的前缀适用于 SI 单位，范围为 `y` 至 `Y`。匹配的完整符号优先于前缀：`min` 表示分钟，`cd` 表示坎德拉。
- `degC` 和 `degF` 有各自的零点，只能单独使用。温差请使用 `K` 或 `degR`。
- 弧度和圈数无量纲，因此 `rad/s` 和 `Hz` 在量纲上兼容。请确认实际含义。
- `kn` 表示节。转换因子为 SI、CODATA 2022 和 IAU 规定的精确值。

**错误。** 未知单位、量纲不同，以及温度低于绝对零度。`UNITVALID` 和 `UNITCOMPATIBLE` 可提前检查。

[可执行示例](../../../examples/libraries/akunit.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | 在同类量的单位间换算 |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | 判断单位是否度量同类量 |
| `Fcc_UNITVALID(Str Unidade)` | Bool | 判断单位是否可识别 |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | 单位的 SI 值 |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI 基本单位,如 m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | 最近一个无效单位的原因 |
<!-- fim -->
