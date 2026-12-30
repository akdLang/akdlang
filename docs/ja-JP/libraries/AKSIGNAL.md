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

## 計算例

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

振幅2、周波数1 Hzの正弦波を毎秒4点でサンプリングし、4点を生成します。

期待される出力：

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

毎秒2点のサンプリングで、時刻1、1.5、2秒の関数値を求めます。

期待される出力：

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

ピーク値はサンプルの絶対値の最大値であり、そのインデックスではありません。

期待される出力：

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

この非ゼロ信号をピーク値で割り、ピーク値を1にします。

期待される出力：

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

各サンプルから算術平均を引くと、結果の平均は0になります。

期待される出力：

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

サンプリング間隔を掛けず、二乗和として離散信号のエネルギーを計算します。

期待される出力：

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

実効値は、サンプルの二乗の平均の平方根です。

期待される出力：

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

全畳み込みでは各入力のインデックス範囲外を0とし、2+2−1 = 3点を返します。

期待される出力：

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
