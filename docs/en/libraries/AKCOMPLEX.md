# AKCOMPLEX

[🇺🇸 English](AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Double-precision complex numbers. See also the [standard library API](../libraries.md#akcomplex). AKFFT exchanges values with this library through `FFTBIN` and `FFTSETBIN`.

[Executable example](../../../examples/complexos.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Creates a complex number |
| `Fcc_REAL(Complex)` | Double | Real part |
| `Fcc_IMAG(Complex)` | Double | Imaginary part |
| `Fcc_CABS(Complex)` | Double | Modulus of a complex number |
| `Fcc_CARG(Complex)` | Double | Argument in radians |
| `Fcc_CONJ(Complex)` | Complex | Conjugate |
| `Fcc_CADD(Complex, Complex)` | Complex | Complex sum |
| `Fcc_CSUB(Complex, Complex)` | Complex | Complex difference |
| `Fcc_CMUL(Complex, Complex)` | Complex | Complex product |
| `Fcc_CDIV(Complex, Complex)` | Complex | Complex division |
| `Fcc_CSQRT(Complex)` | Complex | Principal complex root |
| `Fcc_CEXP(Complex)` | Complex | Complex exponential |
| `Fcc_CLOG(Complex)` | Complex | Principal complex logarithm |
| `Fcc_CSIN(Complex)` | Complex | Complex sine |
| `Fcc_CCOS(Complex)` | Complex | Complex cosine |
| `Fcc_CPOW(Complex, Complex)` | Complex | Complex power |
