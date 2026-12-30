# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](AKCOMPLEX.md)

Double 精度的复数。另请参阅[标准库 API 中的 AKCOMPLEX](../libraries.md#akcomplex)。AKFFT 通过 `FFTBIN` 和 `FFTSETBIN` 与本库交换数值。

[可执行示例](../../../examples/complexos.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | 创建复数 |
| `Fcc_REAL(Complex)` | Double | 实部 |
| `Fcc_IMAG(Complex)` | Double | 虚部 |
| `Fcc_CABS(Complex)` | Double | 复数的模 |
| `Fcc_CARG(Complex)` | Double | 辐角(弧度) |
| `Fcc_CONJ(Complex)` | Complex | 共轭 |
| `Fcc_CADD(Complex, Complex)` | Complex | 复数加法 |
| `Fcc_CSUB(Complex, Complex)` | Complex | 复数减法 |
| `Fcc_CMUL(Complex, Complex)` | Complex | 复数乘法 |
| `Fcc_CDIV(Complex, Complex)` | Complex | 复数除法 |
| `Fcc_CSQRT(Complex)` | Complex | 复数主平方根 |
| `Fcc_CEXP(Complex)` | Complex | 复指数函数 |
| `Fcc_CLOG(Complex)` | Complex | 复对数主值 |
| `Fcc_CSIN(Complex)` | Complex | 复正弦 |
| `Fcc_CCOS(Complex)` | Complex | 复余弦 |
| `Fcc_CPOW(Complex, Complex)` | Complex | 复数幂 |
<!-- fim -->
