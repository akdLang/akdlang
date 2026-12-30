# AKSIGNAL

[🇺🇸 English](AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

Digital signals as Vectors with up to 8,192 samples. Rates are in samples per second.

- `CONVOLVE` and `CORRELATE` return the entire result, with N + M - 1 samples.
- `FIRLOW`, `FIRHIGH` and `FIRBAND` calculate coefficients, with a Hamming window, and `FILTERFIR` applies them. The number of coefficients is odd. The filtered signal is delayed by (N - 1)/2 samples.
- `BIQUADLOW` and `BIQUADHIGH` return a second-order section, and `FILTERBIQUAD` applies it. Q = 0.7071 gives the Butterworth response.
- `FILTERIIR` accepts any coefficients. An unstable filter stops with an error when it exceeds the Double range.
- `RESAMPLE` uses linear interpolation and does not filter. Before reducing the rate with `RESAMPLE` or `DECIMATE`, use a low-pass filter.
- `SAMPLE` samples a program function.

**Limitations.** Audio and long signals must be processed in blocks.

[Executable example](../../../examples/libraries/aksignal.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sine wave |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Square wave |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sawtooth wave |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Triangle wave |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sine wave with a frequency that rises from F0 to F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Samples of a function of the program |
| `Fcc_PEAK(Vector Sinal)` | Double | Highest absolute value |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal with peak 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal with zero mean |
| `Fcc_ENERGY(Vector Sinal)` | Double | Sum of the squares |
| `Fcc_RMS(Vector Sinal)` | Double | Root of the mean of the squares |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Full convolution |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Full cross-correlation. Lag 0 is at the position N of Y minus 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Window rect, hann, hamming or blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Low-pass FIR filter |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | High-pass FIR filter |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Band-pass FIR filter |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Applies the FIR filter |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Applies the IIR filter |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order low-pass coefficients |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Second-order high-pass coefficients |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Applies the second-order filter |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Centered moving average |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Centered moving median |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | New number of samples by linear interpolation |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Keeps one sample in every Fator |

## Worked examples

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

Generate four samples of a 1 Hz sine at 4 samples/s with amplitude 2.

Expected output:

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

Sample the function at 1, 1.5 and 2 seconds, at 2 samples/s.

Expected output:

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

The peak is the largest absolute sample value, not its index.

Expected output:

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

Divide this nonzero signal by its peak to obtain a peak of 1.

Expected output:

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

Subtract the arithmetic mean from every sample; the resulting mean is zero.

Expected output:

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

Compute discrete signal energy as the sum of squares, without scaling by the sampling interval.

Expected output:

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

The root mean square is the square root of the mean of squared samples.

Expected output:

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

Full convolution uses zero outside each input's index range and returns 2+2−1 = 3 samples.

Expected output:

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
