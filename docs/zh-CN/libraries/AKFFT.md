# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](AKFFT.md)

离散傅里叶变换。

- **最多 4096 个采样点**，数量不限于 2 的幂。此限制来自最多可容纳 8192 个元素的 Matrix。
- 频谱为 Matrix，每个频率对应一行，分别具有实部列与虚部列。`FFTBIN` 和 `FFTSETBIN` 在频谱的一行与 AKCOMPLEX 的 Complex 之间转换。
- 正变换不除以 N，逆变换除以 N。`IFFTREAL(FFT(x))` 返回 x。
- `FFTFREQ` 返回每行对应的频率。后半部分对应负频率。
- `IFFTREAL` 拒绝非实信号的频谱。
- `DFT` 按定义计算，用于结果校验。

**精度。** 对于 2 的幂大小，相对误差接近 1e-15；对于其他大小为 1e-14。

[可执行示例](../../../examples/libraries/akfft.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | 最多 4096 个样本的实信号频谱 |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | 两列复信号的频谱 |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | 逆变换,两列 |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | 由频谱得到的实信号 |
| `Fcc_DFT(Vector Sinal)` | Matrix | 按定义计算的频谱 |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | 各频率的幅值 |
| `Fcc_PHASE(Matrix Espectro)` | Vector | 各频率的相位(弧度) |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | 幅值平方除以 N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | 频谱每行对应的频率 |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | 将零频移到中心 |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | 该频率的 Complex 值 |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | 修改该频率的值 |
<!-- fim -->

## 计算示例

索引从 0 开始。N 为采样点数（1～4096），x 为实信号，z 为复信号，X 为频谱，a 和 b 分别为实部和虚部。频谱包含 N 行和两列。变换和频谱计算要求输入值有限，非有限结果会被拒绝。示例中的振幅为无量纲量，采样率单位为 Hz，相位单位为弧度。保留六位小数仅为显示格式，并非精度保证。

### Fcc_FFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

正向变换；按实部、虚部的顺序输出第二行。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_FFTCOMPLEX

$$
X_k=\sum_{n=0}^{N-1}z_n e^{-2\pi i kn/N},\quad z=(1+i,2-i)\Longrightarrow X_0=3,\ X_1=-1+2i
$$

复信号正向变换；输出两行，每行按实部、虚部的顺序输出。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,1},{2,-1}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTCOMPLEX($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[0][1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
0.000000
-1.000000
2.000000
```

### Fcc_IFFT

$$
z_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X=(3,-1+2i)\Longrightarrow z_1=2-i
$$

以 N 归一化的逆变换；输出第二个采样点。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,2}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_IFFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
-1.000000
```

### Fcc_IFFTREAL

$$
x_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X_{(-k)\bmod N}=\overline{X_k},\quad X=(3,-1)\Longrightarrow x=(1,2)
$$

实信号的逆变换要求共轭对称，检验容差为最大幅值的 10⁻⁹ 倍。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,0}};
    Vector $VT_R = Fcc_IFFTREAL($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
2.000000
```

### Fcc_DFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

根据定义直接计算同一变换，可作为短信号的验证基准。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_DFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_MAGNITUDE

$$
M_k=|X_k|=\sqrt{a_k^2+b_k^2},\quad X_0=3+4i\Longrightarrow M_0=5
$$

计算第一个频率分量的幅值。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{3,4}};
    Vector $VT_R = Fcc_MAGNITUDE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_PHASE

$$
\phi_k=\operatorname{atan2}(b_k,a_k),\quad X_0=i\Longrightarrow\phi_0=\frac{\pi}{2}\approx1.570796
$$

计算第一个频率分量的相位；零幅值时相位在数学上无定义。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{0,1}};
    Vector $VT_R = Fcc_PHASE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
1.570796
```

### Fcc_POWERSPECTRUM

$$
P_k=\frac{|X_k|^2}{N},\quad N=2,\ X_0=3+4i\Longrightarrow P_0=\frac{9+16}{2}=12.5
$$

计算第一个频率分量的功率；此归一化并非功率谱密度。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,4},{0,1}};
    Vector $VT_R = Fcc_POWERSPECTRUM($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
12.500000
```

### Fcc_FFTFREQ

$$
f_k=\frac{f_s}{N}\begin{cases}k&k<\lceil N/2\rceil\\{}k-N&k\ge\lceil N/2\rceil\end{cases},\quad N=4,\ f_s=8\Longrightarrow f=(0,2,-4,-2)
$$

采样率必须为有限正数；N 为偶数时，奈奎斯特频率对应负频率。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R = Fcc_FFTFREQ(4,8.0);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
2.000000
-4.000000
-2.000000
```

### Fcc_FFTSHIFT

$$
Y_{(k+\lfloor N/2\rfloor)\bmod N}=X_k,\quad X=(10,20,30,40)\Longrightarrow Y=(30,40,10,20)
$$

将各行循环移位 floor(N/2)，使直流分量位于中心。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[4][2] = {{10,0},{20,0},{30,0},{40,0}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTSHIFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3][0], 6) \L;
    ret 0;
::EFcc
```
```output
30.000000
40.000000
10.000000
20.000000
```

### Fcc_FFTBIN

$$
X_k=a_k+ib_k,\quad (a_1,b_1)=(3,4)\Longrightarrow X_1=3+4i
$$

读取第二个频率分量，分别输出实部和虚部。超出范围的索引会被拒绝。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Complex $VR_Z = Fcc_FFTBIN($VT_X,1);
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```

### Fcc_FFTSETBIN

$$
X'_j=\begin{cases}z&j=k\\X_j&j\ne k\end{cases},\quad X=(1,3+4i),\ k=1,\ z=5-2i\Longrightarrow X'=(1,5-2i)
$$

直接修改频谱中的第二个频率分量，第一个分量保持不变。超出范围的索引会被拒绝。

预期输出:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Fcc_FFTSETBIN($VT_X,1,Fcc_COMPLEX(5.0,-2.0));
    Psh >> Fcc_FMTFIXED($VT_X[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
5.000000
-2.000000
```
