# AKCOMPLEX

[🇺🇸 English](../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](AKCOMPLEX.md) · [🇪🇸 Español](../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKCOMPLEX.md)

Números complexos de precisão Double. Consulte também o [README](../pt-BR/libraries.md#akcomplex). A AKFFT troca valores com esta biblioteca por `FFTBIN` e `FFTSETBIN`.

[Exemplo executável](../../examples/complexos.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Cria numero complexo |
| `Fcc_REAL(Complex)` | Double | Parte real |
| `Fcc_IMAG(Complex)` | Double | Parte imaginaria |
| `Fcc_CABS(Complex)` | Double | Modulo complexo |
| `Fcc_CARG(Complex)` | Double | Argumento em radianos |
| `Fcc_CONJ(Complex)` | Complex | Conjugado |
| `Fcc_CADD(Complex, Complex)` | Complex | Soma complexa |
| `Fcc_CSUB(Complex, Complex)` | Complex | Subtracao complexa |
| `Fcc_CMUL(Complex, Complex)` | Complex | Multiplicacao complexa |
| `Fcc_CDIV(Complex, Complex)` | Complex | Divisao complexa |
| `Fcc_CSQRT(Complex)` | Complex | Raiz complexa principal |
| `Fcc_CEXP(Complex)` | Complex | Exponencial complexa |
| `Fcc_CLOG(Complex)` | Complex | Logaritmo complexo principal |
| `Fcc_CSIN(Complex)` | Complex | Seno complexo |
| `Fcc_CCOS(Complex)` | Complex | Cosseno complexo |
| `Fcc_CPOW(Complex, Complex)` | Complex | Potencia complexa |
<!-- fim -->

## Exemplos resolvidos

Cada programa independente utiliza números complexos sem unidades z=x+iy, com i²=−1. As componentes são valores Double finitos; resultados não finitos, divisão por zero e o logaritmo complexo de zero geram erros. Os ângulos são expressos em radianos. A raiz quadrada e o logaritmo usam valores principais; para potências, os exemplos usam uma base não nula. O argumento de zero está fora do domínio matemático utilizado aqui. Os resultados complexos são exibidos em duas linhas, com a parte real seguida da imaginária. Seis casas decimais são uma formatação de exibição, não uma garantia de precisão.

### Fcc_COMPLEX

$$
\begin{gathered}
z=x+iy,\quad i^2=-1 \\
 z=3+4i 
\end{gathered}
$$

- **Cálculo:** z = 3 + 4i.
- **Domínio no exemplo:** x,y ∈ ℝ.

Saída esperada:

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

- **Cálculo:** Re(3 + 4i) = 3.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** Im(3 + 4i) = 4.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** |3 + 4i| = √(3²+4²) = 5.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **Domínio no exemplo:** z ∈ ℂ; z ≠ 0.

Saída esperada:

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

- **Cálculo:** conj(3 + 4i) = 3 − 4i.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** (3+4i)+(1+2i) = 4+6i.
- **Domínio no exemplo:** z,w ∈ ℂ.

Saída esperada:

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

- **Cálculo:** (3+4i)−(1+2i) = 2+2i.
- **Domínio no exemplo:** z,w ∈ ℂ.

Saída esperada:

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

- **Cálculo:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **Domínio no exemplo:** z,w ∈ ℂ.

Saída esperada:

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

- **Cálculo:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **Domínio no exemplo:** z,w ∈ ℂ; w ≠ 0.

Saída esperada:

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

- **Cálculo:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **Domínio no exemplo:** z ∈ ℂ; z ≠ 0.

Saída esperada:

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

- **Cálculo:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **Domínio no exemplo:** z ∈ ℂ.

Saída esperada:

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

- **Cálculo:** (2+i)² = 4+4i−1 = 3+4i.
- **Domínio no exemplo:** z,w ∈ ℂ; z ≠ 0.

Saída esperada:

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
