# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFLUX.md)

Ableitungen, Integrale und Interpolation. Der Vertrag jedes Verfahrens ist in [AKFLUX.md (Original)](../../../AKFLUX.md) dokumentiert.

[Ausführbares Beispiel](../../../examples/akflux.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Globale Polynominterpolation mit 2 bis 256 Stützstellen, ohne Extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Lineare Interpolation in streng steigendem X, ohne Extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Zentrale Ableitung mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Zusammengesetzte Simpson-Regel mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Zusammengesetzte Trapezregel mit dem wörtlichen Namen einer Double(Double)-Funktion |

## Durchgerechnete Beispiele

### Fcc_LAGRANGE

$$
\begin{gathered}
P(q)=\sum_{i=1}^{n}y_i\prod_{j\ne i}\frac{q-x_j}{x_i-x_j}\\
P(1.5)=0\cdot(-0.125)+1\cdot0.75+4\cdot0.375=2.25
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Zwei gleich lange Vektoren mit 2 bis 256 endlichen Stützstellen und streng steigenden Abszissen; der Abfragepunkt muss in ihrem Intervall liegen. Die Formel verwendet die Lagrange-Basis.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_LAGRANGE($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_INTERPLIN

$$
\begin{gathered}
L(q)=y_i+\frac{q-x_i}{x_{i+1}-x_i}(y_{i+1}-y_i)\\
L(1.5)=1+\frac{1.5-1}{2-1}(4-1)=2.5
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Gleich lange Vektoren mit 2 bis 8192 endlichen Punkten und streng steigenden Abszissen; keine Extrapolation. Der Abfragepunkt liegt zwischen 1 und 2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_INTERPLIN($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_DERIV

$$
\begin{gathered}
D_h f(x)=\frac{f(x+h)-f(x-h)}{2h}\\
f(x)=x^2,\quad D_{0.125}f(2)=\frac{2.125^2-1.875^2}{0.25}=4
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Positive Schrittweite h; die abgetasteten Werte müssen endlich sein. Die Näherung verwendet zentrale Differenzen; weichen die darstellbaren Stützstellen von den idealen ab, wird ihr tatsächlicher Abstand verwendet.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DERIV("Fcc_QUAD", 2, 0.125), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
4.000000
```

### Fcc_SIMPSON

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih,\quad n=2m\\
S_n=\frac h3\left(f(x_0)+4\sum_{j=1}^{m}f(x_{2j-1})+2\sum_{j=1}^{m-1}f(x_{2j})+f(x_n)\right)\\
f(x)=x^2,\quad S_2=\frac{0.5}{3}(0+4\cdot0.25+1)=\frac13
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Die Zahl n der Teilintervalle muss gerade sein und zwischen 2 und 1.000.000 liegen; alle Abtastwerte müssen endlich sein. In exakter Arithmetik ist die Simpson-Regel für diese quadratische Funktion exakt; die Ausgabe ist gerundet.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIMPSON("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.333333
```

### Fcc_TRAPEZOID

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih\\
T_n=h\left(\frac{f(x_0)+f(x_n)}2+\sum_{i=1}^{n-1}f(x_i)\right)\\
f(x)=x^2,\quad T_2=0.5(0.5+0.25)=0.375
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Die Zahl n der Teilintervalle ist eine ganze Zahl von 1 bis 1.000.000; alle Abtastwerte müssen endlich sein. Das Ergebnis der Trapezregel ist eine Näherung, nicht das exakte Integral 1/3.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRAPEZOID("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.375000
```
