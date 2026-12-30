# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

最大 8,192 サンプルの Vector でデジタル信号を表します。レートは 1 秒あたりのサンプル数です。

- `CONVOLVE` と `CORRELATE` は N + M - 1 サンプルの完全な結果を返します。
- `FIRLOW`、`FIRHIGH`、`FIRBAND` は Hamming 窓を使って係数を計算し、`FILTERFIR` が適用します。係数数は奇数です。フィルタリング後の信号は (N - 1)/2 サンプル遅延します。
- `BIQUADLOW` と `BIQUADHIGH` は二次セクションを返し、`FILTERBIQUAD` が適用します。Q = 0.7071 で Butterworth 応答になります。
- `FILTERIIR` は任意の係数を受け付けます。不安定なフィルターが Double の範囲を超えるとエラーで停止します。
- `RESAMPLE` は線形補間を行い、フィルター処理は行いません。`RESAMPLE` または `DECIMATE` でサンプルレートを下げる前にローパスフィルターを使用してください。
- `SAMPLE` はプログラムの関数をサンプリングします。

**制限事項。** 音声や長い信号はブロック単位で処理する必要があります。

[実行可能なサンプル](../../../examples/libraries/aksignal.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 正弦波 |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 方形波 |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | のこぎり波 |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 三角波 |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | 周波数が F0 から F1 へ上がる正弦波 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | プログラムの関数の標本 |
| `Fcc_PEAK(Vector Sinal)` | Double | 絶対値の最大 |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | ピークを1にした信号 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | 平均を0にした信号 |
| `Fcc_ENERGY(Vector Sinal)` | Double | 2乗和 |
| `Fcc_RMS(Vector Sinal)` | Double | 2乗平均の平方根 |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | 完全な畳み込み |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | 完全な相互相関。遅れ0は Y の長さ−1 の位置 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | 窓関数 rect、hann、hamming、blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR ローパスフィルター |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR ハイパスフィルター |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR バンドパスフィルター |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | FIR フィルターを適用する |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | IIR フィルターを適用する |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | 2次ローパスの係数 |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | 2次ハイパスの係数 |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | 2次フィルターを適用する |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | 中心移動平均 |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | 中心移動中央値 |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | 線形補間でサンプル数を変える |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Fator 個ごとに1サンプルを残す |
<!-- fim -->
