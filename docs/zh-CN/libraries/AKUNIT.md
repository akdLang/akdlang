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

## 计算示例

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

在 SI 量纲相同的单位之间换算有限数值。a 为换算因子，b 为偏移量（线性单位为零）。示例换算速度和绝对温度。未知单位、量纲不兼容或结果超出表示范围时会报错。绝对零度检查适用于不同符号之间带偏移量的换算，并非通用的温度有效性检查。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

按 m、kg、s、A、K、mol、cd 的顺序比较七个 SI 指数。量纲相同不代表物理意义相同（例如力矩与能量）。量纲相同返回 1，否则返回 0；未知单位会导致错误。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

检查单位是否可识别及其语法是否有效，而不会终止程序。符号区分大小写；整数指数必须非零，且介于 −20 和 20 之间。带偏移量的单位 degC 和 degF 应单独使用。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

以 Double 返回转换为相应 SI 单位的乘数，不包含温度偏移量。km/h 的结果在显示时舍入至小数点后六位。无效单位会导致错误。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

返回指数非零的 SI 基本单位的规范乘积；无量纲量返回 `1`。示例为力的量纲。无效单位会导致错误。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

UNITVALID 拒绝某个单位后，UNITERR 以字符串形式返回原因。示例检查字符串非空，不依赖消息的语言。应在失败后立即读取；随后解析成功并不保证清除已存储的错误。

预期输出：

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
