# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Double 精度の複素数。[標準ライブラリ API](../libraries.md#akcomplex) も参照してください。AKFFT とは `FFTBIN` と `FFTSETBIN` を介して値を受け渡します。

[実行可能なサンプル](../../../examples/complexos.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | 複素数を作る |
| `Fcc_REAL(Complex)` | Double | 実部 |
| `Fcc_IMAG(Complex)` | Double | 虚部 |
| `Fcc_CABS(Complex)` | Double | 複素数の絶対値 |
| `Fcc_CARG(Complex)` | Double | 偏角(ラジアン) |
| `Fcc_CONJ(Complex)` | Complex | 共役 |
| `Fcc_CADD(Complex, Complex)` | Complex | 複素数の和 |
| `Fcc_CSUB(Complex, Complex)` | Complex | 複素数の差 |
| `Fcc_CMUL(Complex, Complex)` | Complex | 複素数の積 |
| `Fcc_CDIV(Complex, Complex)` | Complex | 複素数の商 |
| `Fcc_CSQRT(Complex)` | Complex | 複素平方根の主値 |
| `Fcc_CEXP(Complex)` | Complex | 複素指数関数 |
| `Fcc_CLOG(Complex)` | Complex | 複素対数の主値 |
| `Fcc_CSIN(Complex)` | Complex | 複素正弦 |
| `Fcc_CCOS(Complex)` | Complex | 複素余弦 |
| `Fcc_CPOW(Complex, Complex)` | Complex | 複素べき乗 |
<!-- fim -->
