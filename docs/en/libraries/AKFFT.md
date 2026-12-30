# AKFFT

[🇺🇸 English](AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Discrete Fourier transform.

- **Up to 4,096 samples**, of any count, not only powers of 2. The limit comes from Matrix, which has up to 8,192 elements.
- A spectrum is a Matrix with one row per frequency and two columns for the real and imaginary parts. `FFTBIN` and `FFTSETBIN` exchange a row for a Complex from AKCOMPLEX.
- The forward transform does not divide by N, and the inverse does. `IFFTREAL(FFT(x))` returns x.
- `FFTFREQ` gives the frequency of each row. Those in the second half are negative.
- `IFFTREAL` rejects a spectrum that is not that of a real signal.
- `DFT` computes the direct transform from its definition and can be used for verification.

**Accuracy.** Relative error is near 1e-15 for powers of 2 and 1e-14 for other sizes.

[Executable example](../../../examples/libraries/akfft.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spectrum of a real signal of up to 4096 samples |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spectrum of a complex signal of two columns |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Inverse transform, with two columns |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Real signal of the spectrum |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spectrum by the definition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Magnitude of each frequency |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase of each frequency in radians |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Square of the magnitude divided by N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequency of each row of the spectrum |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Puts the zero frequency in the center |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Complex value of the frequency |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Changes the value of the frequency |

## Worked examples

Indices start at zero. Here N is the number of samples (1–4096); x is a real signal, z a complex signal, X the spectrum, and a and b its real and imaginary components. Spectra have N rows and two columns. Inputs to the transforms and spectrum calculations must be finite; nonfinite results are rejected. The examples use dimensionless amplitudes; the sample rate is in Hz, phase in radians. Six decimal places are formatting, not a precision guarantee.

### Fcc_FFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Forward transform; the second row is shown as real then imaginary part.

Expected output:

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

Complex forward transform; both rows are shown, real then imaginary.

Expected output:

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

Inverse transform with normalization by N; the second sample is shown.

Expected output:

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

The inverse for real signals requires conjugate symmetry, tested with a tolerance of 10⁻⁹ times the maximum magnitude.

Expected output:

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

Direct computation of the same transform; useful as a reference for small signals.

Expected output:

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

Magnitude of the first frequency bin.

Expected output:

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

Phase of the first frequency bin; the phase at zero magnitude has no mathematical meaning.

Expected output:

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

Power of the first bin; this normalization is not a power spectral density.

Expected output:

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

Positive finite sampling rate; for even N the Nyquist bin is negative.

Expected output:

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

Circular row shift by floor(N/2), placing the DC component at the center.

Expected output:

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

Read the second bin; the two components are shown separately. An out-of-range index is rejected.

Expected output:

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

Modify the second bin in place; the first bin remains unchanged. An out-of-range index is rejected.

Expected output:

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
