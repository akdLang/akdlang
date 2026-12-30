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

## 計算例

各プログラムは単独で実行でき、単位を持たない複素数 z=x+iy（i²=−1）を使用します。各成分は有限の Double 値です。非有限の結果、ゼロ除算、ゼロの複素対数はエラーになります。角度の単位はラジアンです。平方根と対数は主値を使用し、べき乗の例では底をゼロ以外とします。ゼロの偏角はここで扱う数学的な定義域に含まれません。複素数の結果は実部、虚部の順に2行で表示します。小数点以下6桁は表示形式であり、精度を保証するものではありません。

### Fcc_COMPLEX

$$
\begin{gathered}
z=x+iy,\quad i^2=-1 \\
 z=3+4i 
\end{gathered}
$$

- **計算:** z = 3 + 4i.
- **例での定義域:** x,y ∈ ℝ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_COMPLEX(3.0, 4.0);
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```

### Fcc_REAL

$$
\begin{gathered}
\Re(x+iy)=x \\
\Re(3+4i)=3 
\end{gathered}
$$

- **計算:** Re(3 + 4i) = 3.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_REAL(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_IMAG

$$
\begin{gathered}
\Im(x+iy)=y \\
\Im(3+4i)=4 
\end{gathered}
$$

- **計算:** Im(3 + 4i) = 4.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_IMAG(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_CABS

$$
\begin{gathered}
|x+iy|=\sqrt{x^2+y^2} \\
|3+4i|=5 
\end{gathered}
$$

- **計算:** |3 + 4i| = √(3²+4²) = 5.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CABS(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_CARG

$$
\begin{gathered}
\arg(x+iy)=\operatorname{atan2}(y,x) \\
\arg(3+4i)\approx0.927295 
\end{gathered}
$$

- **計算:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **例での定義域:** z ∈ ℂ; z ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CARG(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
0.927295
```

### Fcc_CONJ

$$
\begin{gathered}
\overline{x+iy}=x-iy \\
\overline{3+4i}=3-4i 
\end{gathered}
$$

- **計算:** conj(3 + 4i) = 3 − 4i.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CONJ(Fcc_COMPLEX(3.0, 4.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
-4.000000
```

### Fcc_CADD

$$
\begin{gathered}
(a+ib)+(c+id)=(a+c)+i(b+d) \\
(3+4i)+(1+2i)=4+6i 
\end{gathered}
$$

- **計算:** (3+4i)+(1+2i) = 4+6i.
- **例での定義域:** z,w ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CADD(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
6.000000
```

### Fcc_CSUB

$$
\begin{gathered}
(a+ib)-(c+id)=(a-c)+i(b-d) \\
(3+4i)-(1+2i)=2+2i 
\end{gathered}
$$

- **計算:** (3+4i)−(1+2i) = 2+2i.
- **例での定義域:** z,w ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSUB(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
2.000000
```

### Fcc_CMUL

$$
\begin{gathered}
(a+ib)(c+id)=(ac-bd)+i(ad+bc) \\
(3+4i)(1+2i)=-5+10i 
\end{gathered}
$$

- **計算:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **例での定義域:** z,w ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CMUL(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
-5.000000
10.000000
```

### Fcc_CDIV

$$
\begin{gathered}
\frac{a+ib}{c+id}=\frac{(ac+bd)+i(bc-ad)}{c^2+d^2} \\
\frac{3+4i}{1+2i}=\frac{11-2i}{5} 
\end{gathered}
$$

- **計算:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **例での定義域:** z,w ∈ ℂ; w ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CDIV(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.200000
-0.400000
```

### Fcc_CSQRT

$$
\begin{gathered}
\sqrt z=\sqrt{|z|}e^{i\arg(z)/2},\quad z\ne0 \\
\sqrt{3+4i}=2+i 
\end{gathered}
$$

- **計算:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSQRT(Fcc_COMPLEX(3.0, 4.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
1.000000
```

### Fcc_CEXP

$$
\begin{gathered}
e^{x+iy}=e^x(\cos y+i\sin y) \\
 e^{1+i}\approx1.468694+2.287355i 
\end{gathered}
$$

- **計算:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CEXP(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
1.468694
2.287355
```

### Fcc_CLOG

$$
\begin{gathered}
\operatorname{Log}z=\ln|z|+i\arg z \\
\operatorname{Log}(2i)=\ln2+i\frac\pi2 
\end{gathered}
$$

- **計算:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **例での定義域:** z ∈ ℂ; z ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CLOG(Fcc_COMPLEX(0.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
0.693147
1.570796
```

### Fcc_CSIN

$$
\begin{gathered}
\sin(x+iy)=\sin x\cosh y+i\cos x\sinh y \\
\sin(1+i)=\sin1\cosh1+i\cos1\sinh1 
\end{gathered}
$$

- **計算:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSIN(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
1.298458
0.634964
```

### Fcc_CCOS

$$
\begin{gathered}
\cos(x+iy)=\cos x\cosh y-i\sin x\sinh y \\
\cos(1+i)=\cos1\cosh1-i\sin1\sinh1 
\end{gathered}
$$

- **計算:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **例での定義域:** z ∈ ℂ.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CCOS(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
0.833730
-0.988898
```

### Fcc_CPOW

$$
\begin{gathered}
z^w=e^{w\operatorname{Log}z} \\
(2+i)^2=3+4i 
\end{gathered}
$$

- **計算:** (2+i)² = 4+4i−1 = 3+4i.
- **例での定義域:** z,w ∈ ℂ; z ≠ 0.

期待される出力:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CPOW(Fcc_COMPLEX(2.0, 1.0), Fcc_COMPLEX(2.0, 0.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```
