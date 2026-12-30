# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](AKCOMPLEX.md)

Double 精度的复数。另请参阅[标准库 API 中的 AKCOMPLEX](../libraries.md#akcomplex)。AKFFT 通过 `FFTBIN` 和 `FFTSETBIN` 与本库交换数值。

[可执行示例](../../../examples/complexos.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | 创建复数 |
| `Fcc_REAL(Complex)` | Double | 实部 |
| `Fcc_IMAG(Complex)` | Double | 虚部 |
| `Fcc_CABS(Complex)` | Double | 复数的模 |
| `Fcc_CARG(Complex)` | Double | 辐角(弧度) |
| `Fcc_CONJ(Complex)` | Complex | 共轭 |
| `Fcc_CADD(Complex, Complex)` | Complex | 复数加法 |
| `Fcc_CSUB(Complex, Complex)` | Complex | 复数减法 |
| `Fcc_CMUL(Complex, Complex)` | Complex | 复数乘法 |
| `Fcc_CDIV(Complex, Complex)` | Complex | 复数除法 |
| `Fcc_CSQRT(Complex)` | Complex | 复数主平方根 |
| `Fcc_CEXP(Complex)` | Complex | 复指数函数 |
| `Fcc_CLOG(Complex)` | Complex | 复对数主值 |
| `Fcc_CSIN(Complex)` | Complex | 复正弦 |
| `Fcc_CCOS(Complex)` | Complex | 复余弦 |
| `Fcc_CPOW(Complex, Complex)` | Complex | 复数幂 |
<!-- fim -->

## 计算示例

每个程序均可独立运行，使用无量纲复数 z=x+iy，其中 i²=−1。各分量为有限的 Double 值；非有限结果、除以零和零的复对数都会引发错误。角度以弧度表示。平方根和对数采用主值；幂运算示例使用非零底数。零的辐角不在此处采用的数学定义域内。复数结果分两行显示，先实部后虚部。六位小数仅是显示格式，并不保证精度。

### Fcc_COMPLEX

$$
\begin{gathered}
z=x+iy,\quad i^2=-1 \\
 z=3+4i 
\end{gathered}
$$

- **计算:** z = 3 + 4i.
- **示例中的定义域:** x,y ∈ ℝ.

预期输出:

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

- **计算:** Re(3 + 4i) = 3.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** Im(3 + 4i) = 4.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** |3 + 4i| = √(3²+4²) = 5.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **示例中的定义域:** z ∈ ℂ; z ≠ 0.

预期输出:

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

- **计算:** conj(3 + 4i) = 3 − 4i.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** (3+4i)+(1+2i) = 4+6i.
- **示例中的定义域:** z,w ∈ ℂ.

预期输出:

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

- **计算:** (3+4i)−(1+2i) = 2+2i.
- **示例中的定义域:** z,w ∈ ℂ.

预期输出:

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

- **计算:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **示例中的定义域:** z,w ∈ ℂ.

预期输出:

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

- **计算:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **示例中的定义域:** z,w ∈ ℂ; w ≠ 0.

预期输出:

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

- **计算:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **示例中的定义域:** z ∈ ℂ; z ≠ 0.

预期输出:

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

- **计算:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **示例中的定义域:** z ∈ ℂ.

预期输出:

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

- **计算:** (2+i)² = 4+4i−1 = 3+4i.
- **示例中的定义域:** z,w ∈ ℂ; z ≠ 0.

预期输出:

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
