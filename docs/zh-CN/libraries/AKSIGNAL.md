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

## 计算示例

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

以每秒4个采样点生成振幅为2、频率为1 Hz的正弦波的4个样本。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SINEWAVE(4, 1, 4, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 2.000000 0.000000 -2.000000
```

### Fcc_SAMPLE

$$
g(t)=t^2,\quad t_n=1+n/2,\quad (g(1),g(1.5),g(2))=(1,2.25,4)
$$

以每秒2个采样点对函数在1、1.5和2秒处取样。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Double Fcc_VALUE(Double $VR_T) ::
    ret $VR_T * $VR_T;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SAMPLE(Fcc_VALUE, 1, 2, 3);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.250000 4.000000
```

### Fcc_PEAK

$$
x=(-2,1,4),\quad \max_i|x_i|=\max(2,1,4)=4
$$

峰值是样本绝对值的最大值，而不是其索引。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_PEAK($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_NORMALIZE

$$
x=(-2,1,4),\quad y_i=x_i/\max_j|x_j|,\quad y=(-0.5,0.25,1)
$$

将此非零信号除以其峰值，使峰值为1。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_NORMALIZE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-0.500000 0.250000 1.000000
```

### Fcc_REMOVEMEAN

$$
x=(1,2,6),\quad \bar{x}=(1+2+6)/3=3,\quad y=x-\bar{x}=(-2,-1,3)
$$

从每个样本中减去算术平均值，结果的平均值为零。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 6};
    Vector $VT_R[1];
    $VT_R = Fcc_REMOVEMEAN($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 -1.000000 3.000000
```

### Fcc_ENERGY

$$
x=(-2,1,4),\quad E=\sum_i x_i^2=4+1+16=21
$$

将离散信号能量计算为平方和，不乘以采样间隔。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_ENERGY($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
21.000000
```

### Fcc_RMS

$$
x=(-2,1,4),\quad x_{\rm RMS}=\sqrt{\frac{4+1+16}{3}}=\sqrt7\approx2.645751
$$

均方根值是样本平方的平均值的平方根。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_RMS($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.645751
```

### Fcc_CONVOLVE

$$
x=(1,2),\ h=(3,4),\quad y_k=\sum_i x_i h_{k-i},\quad y=(3,4+6,8)=(3,10,8)
$$

完整卷积将各输入索引范围之外的值视为零，返回2+2−1 = 3个样本。

预期输出：

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {1, 2};
    Vector $VT_H[2] = {3, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_CONVOLVE($VT_X, $VT_H);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 10.000000 8.000000
```
