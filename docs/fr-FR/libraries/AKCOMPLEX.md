# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](AKCOMPLEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Nombres complexes en précision Double. Consultez également le [README](../../../README.md) (document original). AKFFT échange des valeurs avec cette bibliothèque via `FFTBIN` et `FFTSETBIN`.

[Exemple exécutable](../../../examples/complexos.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Crée un nombre complexe |
| `Fcc_REAL(Complex)` | Double | Partie réelle |
| `Fcc_IMAG(Complex)` | Double | Partie imaginaire |
| `Fcc_CABS(Complex)` | Double | Module d'un complexe |
| `Fcc_CARG(Complex)` | Double | Argument en radians |
| `Fcc_CONJ(Complex)` | Complex | Conjugué |
| `Fcc_CADD(Complex, Complex)` | Complex | Somme complexe |
| `Fcc_CSUB(Complex, Complex)` | Complex | Différence complexe |
| `Fcc_CMUL(Complex, Complex)` | Complex | Produit complexe |
| `Fcc_CDIV(Complex, Complex)` | Complex | Division complexe |
| `Fcc_CSQRT(Complex)` | Complex | Racine complexe principale |
| `Fcc_CEXP(Complex)` | Complex | Exponentielle complexe |
| `Fcc_CLOG(Complex)` | Complex | Logarithme complexe principal |
| `Fcc_CSIN(Complex)` | Complex | Sinus complexe |
| `Fcc_CCOS(Complex)` | Complex | Cosinus complexe |
| `Fcc_CPOW(Complex, Complex)` | Complex | Puissance complexe |
<!-- fim -->

## Exemples détaillés

Chaque programme autonome utilise des nombres complexes sans unité z=x+iy, avec i²=−1. Les composantes sont des valeurs Double finies ; les résultats non finis, la division par zéro et le logarithme complexe de zéro provoquent des erreurs. Les angles sont exprimés en radians. La racine carrée et le logarithme utilisent les valeurs principales ; les exemples de puissances ont une base non nulle. L’argument de zéro est hors du domaine mathématique utilisé ici. Les résultats complexes sont affichés sur deux lignes, d’abord la partie réelle, puis la partie imaginaire. Les six décimales relèvent du format d’affichage, et ne garantissent pas la précision.

### Fcc_COMPLEX

$$
\begin{gathered}
z=x+iy,\quad i^2=-1 \\
 z=3+4i 
\end{gathered}
$$

- **Calcul:** z = 3 + 4i.
- **Domaine de l’exemple:** x,y ∈ ℝ.

Sortie attendue:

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

- **Calcul:** Re(3 + 4i) = 3.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** Im(3 + 4i) = 4.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** |3 + 4i| = √(3²+4²) = 5.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **Domaine de l’exemple:** z ∈ ℂ; z ≠ 0.

Sortie attendue:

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

- **Calcul:** conj(3 + 4i) = 3 − 4i.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** (3+4i)+(1+2i) = 4+6i.
- **Domaine de l’exemple:** z,w ∈ ℂ.

Sortie attendue:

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

- **Calcul:** (3+4i)−(1+2i) = 2+2i.
- **Domaine de l’exemple:** z,w ∈ ℂ.

Sortie attendue:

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

- **Calcul:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **Domaine de l’exemple:** z,w ∈ ℂ.

Sortie attendue:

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

- **Calcul:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **Domaine de l’exemple:** z,w ∈ ℂ; w ≠ 0.

Sortie attendue:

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

- **Calcul:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **Domaine de l’exemple:** z ∈ ℂ; z ≠ 0.

Sortie attendue:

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

- **Calcul:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **Domaine de l’exemple:** z ∈ ℂ.

Sortie attendue:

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

- **Calcul:** (2+i)² = 4+4i−1 = 3+4i.
- **Domaine de l’exemple:** z,w ∈ ℂ; z ≠ 0.

Sortie attendue:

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
