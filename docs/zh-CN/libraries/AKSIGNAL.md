# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](AKSIGNAL.md)

以 Vector 表示数字信号，最多 8192 个采样点。采样率使用每秒采样数。

- `CONVOLVE` 和 `CORRELATE` 返回完整结果，包含 N + M - 1 个采样点。
- `FIRLOW`、`FIRHIGH` 和 `FIRBAND` 使用 Hamming 窗计算系数，由 `FILTERFIR` 应用滤波。系数个数为奇数。滤波后的信号延迟 (N - 1)/2 个采样点。
- `BIQUADLOW` 和 `BIQUADHIGH` 返回一个二阶滤波节，由 `FILTERBIQUAD` 应用滤波。Q = 0.7071 得到 Butterworth 响应。
- `FILTERIIR` 接受任意系数。不稳定的滤波器在超出 Double 数值范围时报错终止。
- `RESAMPLE` 使用线性插值，不执行滤波。使用 `RESAMPLE` 或 `DECIMATE` 降低采样率前，请先使用低通滤波器。
- `SAMPLE` 对程序函数进行采样。

**限制。** 音频及长信号须按块处理。

[可执行示例](../../../examples/libraries/aksignal.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 正弦波 |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 方波 |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 锯齿波 |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | 三角波 |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | 频率从 F0 升至 F1 的正弦波 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | 程序函数的采样 |
| `Fcc_PEAK(Vector Sinal)` | Double | 最大绝对值 |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | 峰值为 1 的信号 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | 均值为零的信号 |
| `Fcc_ENERGY(Vector Sinal)` | Double | 平方和 |
| `Fcc_RMS(Vector Sinal)` | Double | 均方根 |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | 完整卷积 |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | 完整互相关;零延迟位于 Y 的长度减 1 处 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | 窗函数 rect、hann、hamming 或 blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR 低通滤波器 |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR 高通滤波器 |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR 带通滤波器 |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | 应用 FIR 滤波器 |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | 应用 IIR 滤波器 |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | 二阶低通系数 |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | 二阶高通系数 |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | 应用二阶滤波器 |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | 中心移动平均 |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | 中心移动中位数 |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | 用线性插值改变样本数 |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | 每 Fator 个样本保留一个 |
<!-- fim -->
