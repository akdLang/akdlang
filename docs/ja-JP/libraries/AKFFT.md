# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

離散フーリエ変換。

- **最大 4,096 サンプル** で、2 の累乗に限らず任意の個数を受け付けます。この制限は Matrix の最大 8,192 要素から生じます。
- スペクトルは周波数ごとに 1 行、実部と虚部の 2 列を持つ Matrix です。`FFTBIN` と `FFTSETBIN` は 1 行と AKCOMPLEX の Complex を相互に変換します。
- 順変換は N で除算せず、逆変換で除算します。`IFFTREAL(FFT(x))` は x を返します。
- `FFTFREQ` は各行の周波数を返します。後半の周波数は負です。
- `IFFTREAL` は実信号に対応しないスペクトルを拒否します。
- `DFT` は定義に従って直接計算し、検算に利用できます。

**精度。** 相対誤差は、サイズが 2 の累乗の場合は約 1e-15、それ以外は約 1e-14 です。

[実行可能なサンプル](../../../examples/libraries/akfft.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | 最大4096サンプルの実信号のスペクトル |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | 2列で表した複素信号のスペクトル |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | 逆変換(2列) |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | スペクトルから得た実信号 |
| `Fcc_DFT(Vector Sinal)` | Matrix | 定義どおりに計算したスペクトル |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | 各周波数の大きさ |
| `Fcc_PHASE(Matrix Espectro)` | Vector | 各周波数の位相(ラジアン) |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | 大きさの2乗を N で割った値 |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | スペクトル各行の周波数 |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | 周波数0を中央に移す |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | その周波数の Complex 値 |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | その周波数の値を変更する |
<!-- fim -->
