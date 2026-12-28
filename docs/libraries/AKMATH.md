# AKMATH

Elementary Int and Double mathematics, with radians and the PI constant.

| Purpose | Function |
|---|---|
| Round a number for further calculation | Fcc_ROUND(value, n) |
| Format n decimal places | Fcc_FMTFIXED(value, n) (AKFORMAT) |
| Nearest integer | Fcc_ROUNDINT(value) (AKCONVERT) |
| Truncate fractional part | Int(value) |
| Exact money | Integer cents with Fcc_FMTMONEY or BigRat |

ROUND uses the exact binary representation; 2.675 rounds to 2.67. ROUND, ASIN, ACOS, ATAN and ATAN2 do not reserve their names against existing user functions.

[Runnable example](../../examples/calculo.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Square root |
| `Fcc_SIN(Number)` | Double | Sine of an angle in radians |
| `Fcc_COS(Number)` | Double | Cosine of an angle in radians |
| `Fcc_TAN(Number)` | Double | Tangent of an angle in radians |
| `Fcc_LN(Number)` | Double | Natural logarithm |
| `Fcc_LOG(Number)` | Double | Base-10 logarithm |
| `Fcc_LOG10(Number)` | Double | Base-10 logarithm |
| `Fcc_EXP(Number)` | Double | Natural exponential |
| `Fcc_ABS(Number)` | Int/Double | Absolute value (Int is preserved; other types return Double) |
| `Fcc_POW(Number, Number)` | Double | Double power |
| `Fcc_FLOOR(Number)` | Double | Rounds down (Double) |
| `Fcc_CEIL(Number)` | Double | Rounds up (Double) |
| `Fcc_ISFINITE(Number)` | Int | Tells whether the value is finite |
| `Fcc_ISNAN(Number)` | Int | Tells whether the value is NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double nearest to the value with the given decimal places, as in Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arc sine in radians, from -PI/2 to PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arc cosine in radians, from 0 to PI |
| `Fcc_ATAN(Double Valor)` | Double | Arc tangent in radians, from -PI/2 to PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Angle of the point (X, Y) in radians, from -PI to PI |
<!-- fim -->
