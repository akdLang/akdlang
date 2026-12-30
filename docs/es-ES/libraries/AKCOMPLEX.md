# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Números complejos con precisión Double. Consulte también el [README](../libraries.md#akcomplex) (documento original). AKFFT intercambia valores con esta biblioteca mediante `FFTBIN` y `FFTSETBIN`.

[Ejemplo ejecutable](../../../examples/complexos.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Crea un número complejo |
| `Fcc_REAL(Complex)` | Double | Parte real |
| `Fcc_IMAG(Complex)` | Double | Parte imaginaria |
| `Fcc_CABS(Complex)` | Double | Módulo de un complejo |
| `Fcc_CARG(Complex)` | Double | Argumento en radianes |
| `Fcc_CONJ(Complex)` | Complex | Conjugado |
| `Fcc_CADD(Complex, Complex)` | Complex | Suma compleja |
| `Fcc_CSUB(Complex, Complex)` | Complex | Resta compleja |
| `Fcc_CMUL(Complex, Complex)` | Complex | Producto complejo |
| `Fcc_CDIV(Complex, Complex)` | Complex | División compleja |
| `Fcc_CSQRT(Complex)` | Complex | Raíz compleja principal |
| `Fcc_CEXP(Complex)` | Complex | Exponencial compleja |
| `Fcc_CLOG(Complex)` | Complex | Logaritmo complejo principal |
| `Fcc_CSIN(Complex)` | Complex | Seno complejo |
| `Fcc_CCOS(Complex)` | Complex | Coseno complejo |
| `Fcc_CPOW(Complex, Complex)` | Complex | Potencia compleja |
<!-- fim -->

## Ejemplos resueltos

Cada programa independiente utiliza números complejos sin unidades z=x+iy, con i²=−1. Las componentes son valores Double finitos; los resultados no finitos, la división por cero y el logaritmo complejo de cero provocan errores. Los ángulos se expresan en radianes. La raíz cuadrada y el logaritmo usan valores principales; las potencias de los ejemplos tienen una base distinta de cero. El argumento de cero queda fuera del dominio matemático empleado aquí. Los resultados complejos se muestran en dos líneas, primero la parte real y después la imaginaria. Las seis cifras decimales son un formato de presentación, no una garantía de precisión.

### Fcc_COMPLEX

- **Cálculo:** z = 3 + 4i.
- **Dominio en el ejemplo:** x,y ∈ ℝ.

Salida esperada:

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

- **Cálculo:** Re(3 + 4i) = 3.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** Im(3 + 4i) = 4.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** |3 + 4i| = √(3²+4²) = 5.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **Dominio en el ejemplo:** z ∈ ℂ; z ≠ 0.

Salida esperada:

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

- **Cálculo:** conj(3 + 4i) = 3 − 4i.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** (3+4i)+(1+2i) = 4+6i.
- **Dominio en el ejemplo:** z,w ∈ ℂ.

Salida esperada:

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

- **Cálculo:** (3+4i)−(1+2i) = 2+2i.
- **Dominio en el ejemplo:** z,w ∈ ℂ.

Salida esperada:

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

- **Cálculo:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **Dominio en el ejemplo:** z,w ∈ ℂ.

Salida esperada:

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

- **Cálculo:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **Dominio en el ejemplo:** z,w ∈ ℂ; w ≠ 0.

Salida esperada:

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

- **Cálculo:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **Dominio en el ejemplo:** z ∈ ℂ; z ≠ 0.

Salida esperada:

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

- **Cálculo:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **Dominio en el ejemplo:** z ∈ ℂ.

Salida esperada:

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

- **Cálculo:** (2+i)² = 4+4i−1 = 3+4i.
- **Dominio en el ejemplo:** z,w ∈ ℂ; z ≠ 0.

Salida esperada:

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
