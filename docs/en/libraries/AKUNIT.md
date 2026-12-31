# AKUNIT

[🇺🇸 English](AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Unit conversion with dimensional checks.

- A unit is expressed as a product of symbols raised to integer powers: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` is the same as `m/s^2`: each slash divides only by the next symbol.
- SI prefixes apply to SI units, from `y` to `Y`. An exact symbol takes precedence over a prefix: `min` is minute, and `cd` is candela.
- `degC` and `degF` have their own zero and are valid only by themselves. For differences in temperature, use `K` or `degR`.
- Radians and turns are dimensionless, so `rad/s` and `Hz` are compatible. Check their meaning.
- `kn` is knot. The factors are the exact ones from SI, CODATA 2022 and IAU.

**Errors.** Unknown unit, incompatible dimensions and temperature below absolute zero. `UNITVALID` and `UNITCOMPATIBLE` check beforehand.

[Executable example](../../../examples/libraries/akunit.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converts between units of the same quantity |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Tells whether the units measure the same quantity |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Tells whether the unit is recognized |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Value of the unit in the SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI base units, such as m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Reason of the last invalid unit |

## Worked examples

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

Convert finite values between matching SI dimension vectors. The factor is a and the offset is b (zero for linear units). The example converts speed and absolute temperature. Unknown units, incompatible dimensions and out-of-range results cause errors. The absolute-zero check applies to offset conversions between different symbols; it is not a general temperature validator.

Expected output:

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

Compare the seven SI exponents in the order m, kg, s, A, K, mol, cd. Equal dimensions do not imply equal physical meaning (e.g. torque and energy). Returns 1 for equal dimensions, 0 otherwise; unrecognized units cause an error.

Expected output:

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

Checks recognition and syntax without terminating the program. Symbols are case-sensitive; integer exponents must be nonzero and in the range −20 to 20. Offset units degC and degF are intended only for standalone use.

Expected output:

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

Returns the multiplier toward the corresponding SI unit as Double, not the temperature offset. The result for km/h is rounded to six decimals for display. Invalid units cause an error.

Expected output:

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

Returns the canonical product of SI base units with nonzero exponents; a dimensionless quantity returns `1`. The example is the dimension of force. Invalid units cause an error.

Expected output:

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

After UNITVALID rejects a unit, UNITERR supplies the reason as text. The example checks nonempty text, not its language-dependent wording. Read it immediately after failure; a later successful parse does not guarantee clearing the stored error.

Expected output:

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
