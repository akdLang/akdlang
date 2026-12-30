# AKCOMPLEX

[🇺🇸 English](AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Double-precision complex numbers. See also the [standard library API](../libraries.md#akcomplex). AKFFT exchanges values with this library through `FFTBIN` and `FFTSETBIN`.

[Executable example](../../../examples/complexos.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Creates a complex number |
| `Fcc_REAL(Complex)` | Double | Real part |
| `Fcc_IMAG(Complex)` | Double | Imaginary part |
| `Fcc_CABS(Complex)` | Double | Modulus of a complex number |
| `Fcc_CARG(Complex)` | Double | Argument in radians |
| `Fcc_CONJ(Complex)` | Complex | Conjugate |
| `Fcc_CADD(Complex, Complex)` | Complex | Complex sum |
| `Fcc_CSUB(Complex, Complex)` | Complex | Complex difference |
| `Fcc_CMUL(Complex, Complex)` | Complex | Complex product |
| `Fcc_CDIV(Complex, Complex)` | Complex | Complex division |
| `Fcc_CSQRT(Complex)` | Complex | Principal complex root |
| `Fcc_CEXP(Complex)` | Complex | Complex exponential |
| `Fcc_CLOG(Complex)` | Complex | Principal complex logarithm |
| `Fcc_CSIN(Complex)` | Complex | Complex sine |
| `Fcc_CCOS(Complex)` | Complex | Complex cosine |
| `Fcc_CPOW(Complex, Complex)` | Complex | Complex power |

## Worked examples

Each standalone program uses dimensionless complex numbers z=x+iy, with i²=−1. Components use finite Double values; nonfinite results, division by zero and the complex logarithm of zero cause errors. Angles are in radians. The square root and logarithm use principal values; for powers the examples use a nonzero base. The argument of zero is outside the mathematical domain used here. Complex results are displayed as their real and imaginary parts, on separate lines in that order. Six decimal places are display formatting, not a guarantee of accuracy.

### Fcc_COMPLEX

- **Calculation:** z = 3 + 4i.
- **Domain in the example:** x,y ∈ ℝ.

Expected output:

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

- **Calculation:** Re(3 + 4i) = 3.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** Im(3 + 4i) = 4.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** |3 + 4i| = √(3²+4²) = 5.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **Domain in the example:** z ∈ ℂ; z ≠ 0.

Expected output:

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

- **Calculation:** conj(3 + 4i) = 3 − 4i.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** (3+4i)+(1+2i) = 4+6i.
- **Domain in the example:** z,w ∈ ℂ.

Expected output:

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

- **Calculation:** (3+4i)−(1+2i) = 2+2i.
- **Domain in the example:** z,w ∈ ℂ.

Expected output:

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

- **Calculation:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **Domain in the example:** z,w ∈ ℂ.

Expected output:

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

- **Calculation:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **Domain in the example:** z,w ∈ ℂ; w ≠ 0.

Expected output:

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

- **Calculation:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **Domain in the example:** z ∈ ℂ; z ≠ 0.

Expected output:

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

- **Calculation:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **Domain in the example:** z ∈ ℂ.

Expected output:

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

- **Calculation:** (2+i)² = 4+4i−1 = 3+4i.
- **Domain in the example:** z,w ∈ ℂ; z ≠ 0.

Expected output:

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
