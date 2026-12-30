# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Minima et maxima des fonctions du programme.

| Fonction | Méthode | Utilisation |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Une variable, dans un intervalle |
| `GOLDEN` | Section dorée | Une variable, convergence prévisible |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sans gradient, jusqu’à environ 10 variables |
| `GRADMIN` | BFGS avec gradient numérique | Fonction lisse |
| `GRADMINWITH` | BFGS avec gradient du programme | Fonction lisse, précision accrue |

- La fonction est passée par son nom, comme `Fcc_CUSTO`, ou par un paramètre FBACK.
- Ces méthodes trouvent un extremum **local**, minimum ou maximum selon la fonction appelée. Dans un intervalle qui en compte plusieurs, le résultat peut être n’importe lequel d’entre eux.
- **Vérifiez `OPTCONVERGED` après chaque recherche.** Si cette valeur est fausse, le résultat est le meilleur point trouvé, et `OPTSTATUS` indique pourquoi la recherche s’est arrêtée.
- Dans `GRADMIN`, la tolérance porte sur le gradient. Le gradient numérique permet rarement d’atteindre moins de 1e-7.

**Erreurs.** Intervalle inversé, tolérance non positive, fonction renvoyant NaN ou l’infini et gradient de dimension différente.

[Exemple exécutable](../../../examples/libraries/akopt.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum dans l'intervalle par la méthode de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Maximum dans l'intervalle par la méthode de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum dans l'intervalle par la section dorée |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum sans dérivées par la méthode de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Maximum sans dérivées par la méthode de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum par BFGS avec gradient numérique |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum par BFGS avec le gradient du programme |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradient numérique |
| `Fcc_OPTCONVERGED()` | Bool | Indique si la dernière recherche a atteint la tolérance |
| `Fcc_OPTITER()` | Int | Itérations de la dernière recherche |
| `Fcc_OPTVALUE()` | Double | Valeur de la fonction au point trouvé |
| `Fcc_OPTSTATUS()` | Str | Motif de fin de la dernière recherche |
<!-- fim -->

## Exemples détaillés

Tous les exemples sont sans dimension. Les recherches exigent une tolérance positive et finie et une limite de 1 à 10 000 000 d'itérations. L'intervalle scalaire doit être croissant. Vérifiez la convergence avant d'utiliser le résultat ; les méthodes locales ne garantissent pas, en général, un optimum global.

### Fcc_MINIMIZE1

$$
f(x)=(x-3)^2+5,\quad \underset{0\le x\le6}{\arg\min}\, f(x)=3
$$

La méthode de Brent explore l'intervalle [0, 6]. Le terme quadratique positif prouve que le minimum est atteint en 3. Affichez la convergence et la coordonnée.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MAXIMIZE1

$$
f(x)=5-(x-3)^2,\quad \underset{0\le x\le6}{\arg\max}\, f(x)=3
$$

La méthode de Brent explore l'intervalle [0, 6]. Le terme quadratique négatif prouve que le maximum est atteint en 3. Affichez la convergence et la coordonnée.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret 5 - ($VR_X - 3)^2;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MAXIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_GOLDEN

$$
\varphi=\frac{1+\sqrt5}{2},\quad f(x)=(x-3)^2+5,\quad x_* =3
$$

La méthode du nombre d'or réduit l'intervalle [0, 6] vers le minimum en 3. Affichez la convergence et la coordonnée.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_GOLDEN(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MINIMIZE

$$
f(x,y)=(x-3)^2+2(y+1)^2+5,\quad \arg\min f=(3,-1)
$$

À partir de (0, 0), Nelder–Mead effectue une recherche sans dérivées. Les deux termes quadratiques s'annulent en (3, −1) ; affichez la convergence et les coordonnées.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MINIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_MAXIMIZE

$$
f(x,y)=5-(x-3)^2-2(y+1)^2,\quad \arg\max f=(3,-1)
$$

À partir de (0, 0), Nelder–Mead maximise une fonction quadratique concave. Les deux termes quadratiques s'annulent en (3, −1) ; affichez la convergence et les coordonnées.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret 5 - ($VT_X[0] - 3)^2 - 2*($VT_X[1] + 1)^2;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MAXIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMIN

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS estime numériquement le gradient. La hessienne définie positive prouve que le minimum est unique et atteint en (3, −1). Affichez la convergence et les coordonnées.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMIN(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMINWITH

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

Fournissez le gradient analytique à BFGS. La hessienne définie positive prouve que le minimum est unique et atteint en (3, −1). Affichez la convergence et les coordonnées.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Vector Fcc_GRAD(Vector $VT_X) ::
    Vector $VT_G[2];
    $VT_G[0] = 2*($VT_X[0] - 3);
    $VT_G[1] = 4*($VT_X[1] + 1);
    ret $VT_G;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMINWITH(Fcc_COST, Fcc_GRAD, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADIENT

$$
\nabla f(0,0)=(2(0-3),4(0+1))=(-6,4)
$$

Estimez le gradient en (0, 0) de la fonction quadratique précédente. Les dérivées partielles exactes sont −6 et 4.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADIENT(Fcc_COST, $VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
-6.0000 4.0000
```

### Fcc_OPTCONVERGED

$$
x_*=3,\quad f(x_*)=5,\quad \varepsilon=10^{-8}
$$

Après la minimisation scalaire, vérifiez que la tolérance demandée a été atteinte ; 1 représente vrai.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTCONVERGED()) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTITER

$$
1\le n_{\mathrm{iter}}\le1000
$$

Après la minimisation scalaire, vérifiez que le nombre d'itérations est positif et ne dépasse pas la limite. Le nombre exact dépend de l'implémentation.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTITER() > 0 && Fcc_OPTITER() <= 1000) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTVALUE

$$
f(x_*)=f(3)=(3-3)^2+5=5
$$

Après la minimisation scalaire, lisez la valeur de la fonction objectif, et non la coordonnée du minimum.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_FMTFIXED(Fcc_OPTVALUE(), 4)) \L;
    ret 0;
::EFcc
```
```output
5.0000
```

### Fcc_OPTSTATUS

$$
x_*=3,\quad f(x_*)=5
$$

Après la minimisation scalaire, vérifiez que le message d'état n'est pas vide. Le texte peut varier selon la langue configurée.

Sortie attendue :

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTSTATUS() != "") \L;
    ret 0;
::EFcc
```
```output
1
```
