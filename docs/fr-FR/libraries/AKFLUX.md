# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFLUX.md)

Dérivées, intégrales et interpolation. Le contrat de chaque méthode se trouve dans [AKFLUX.md](../../../AKFLUX.md) (document original).

[Exemple exécutable](../../../examples/akflux.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolation polynomiale globale avec 2 à 256 nœuds, sans extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolation linéaire en X strictement croissant, sans extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Dérivée centrale avec le nom littéral d'une fonction Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composite avec le nom littéral d'une fonction Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapèzes composites avec le nom littéral d'une fonction Double(Double) |
<!-- fim -->

## Exemples résolus

### Fcc_LAGRANGE

$$
\begin{gathered}
P(q)=\sum_{i=1}^{n}y_i\prod_{j\ne i}\frac{q-x_j}{x_i-x_j}\\
P(1.5)=0\cdot(-0.125)+1\cdot0.75+4\cdot0.375=2.25
\end{gathered}
$$

- **Domaine de l’exemple:** Deux vecteurs de même longueur, de 2 à 256 nœuds finis d’abscisses strictement croissantes ; le point de calcul doit appartenir à leur intervalle. La formule utilise la base de Lagrange.

Sortie attendue:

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

- **Domaine de l’exemple:** Vecteurs de même longueur, de 2 à 8 192 points finis d’abscisses strictement croissantes ; aucune extrapolation. Le point de calcul est compris entre 1 et 2.

Sortie attendue:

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

- **Domaine de l’exemple:** Pas h positif ; les valeurs échantillonnées doivent être finies. L’approximation utilise une différence centrée ; si les points représentables diffèrent des points idéaux, leur écart effectif est utilisé.

Sortie attendue:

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

- **Domaine de l’exemple:** Le nombre de sous-intervalles n doit être pair, de 2 à 1 000 000 ; toutes les valeurs échantillonnées doivent être finies. La règle de Simpson est exacte pour cette fonction quadratique en arithmétique exacte ; le résultat affiché est arrondi.

Sortie attendue:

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

- **Domaine de l’exemple:** Le nombre de sous-intervalles n est un entier compris entre 1 et 1 000 000 ; toutes les valeurs échantillonnées doivent être finies. Le résultat de la méthode des trapèzes est une approximation, et non l’intégrale exacte 1/3.

Sortie attendue:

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
