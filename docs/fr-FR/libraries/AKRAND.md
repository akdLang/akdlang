# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Nombres pseudo-aléatoires reproductibles à partir d’une graine. Ils ne conviennent pas à la sécurité : utilisez `RANDOMHEX`, d’[AKCRYPTO](AKCRYPTO.md).

[Exemple exécutable](../../../examples/montecarlo.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Définit la graine ; renvoie Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme dans [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme dans [a,b], bornes incluses, même tout Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double dans [a,b) ; s'ils sont égaux, renvoie a |
| `Fcc_NORMAL(Double, Double)` | Double | Tirage normal ; écart >=0, si nul renvoie la moyenne |
| `Fcc_SHUFFLE(Vector)` | Vector | Nouveau vecteur mélangé, sans modifier l'original |
<!-- fim -->

## Exemples détaillés

Chaque programme vérifie une propriété déterministe, sans supposer une suite aléatoire particulière. Il affiche 1 si la propriété est satisfaite et 0 sinon. Une graine fixe permet de reproduire la suite avec la même implémentation, mais ne garantit pas sa reproductibilité d’une version à l’autre. Ces tests ne valident ni la qualité de la distribution ni la sécurité cryptographique.

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **Calcul:** R₁ = R₂ (seed = 42).
- **Domaine de l’exemple:** Graine entière ; la fonction renvoie 0.

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Int $VR_STATUS = Fcc_SEED(42);
    Double $VR_A = Fcc_RANDOM();
    Fcc_SEED(42);
    Double $VR_B = Fcc_RANDOM();
    IF $VR_STATUS == 0 && $VR_A == $VR_B ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDOM

$$
X\in[0,1)
$$

- **Calcul:** 0 ≤ x < 1.
- **Domaine de l’exemple:** Valeur uniforme dans [0,1).

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_RANDOM();
    IF $VR_X >= 0.0 && $VR_X < 1.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDINT

$$
\begin{gathered}
X\in\{a,a+1,\ldots,b\} \\
 3\le X\le7,\quad X\in\mathbb Z 
\end{gathered}
$$

- **Calcul:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **Domaine de l’exemple:** Bornes entières a ≤ b, toutes deux incluses.

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Int $VR_X = Fcc_RANDINT(3, 7);
    IF $VR_X >= 3 && $VR_X <= 7 && Fcc_RANDINT(5, 5) == 5 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_UNIFORM

$$
\begin{gathered}
a\le X<b,\quad a<b \\
2\le X<5,\quad U(2,2)=2 
\end{gathered}
$$

- **Calcul:** 2 ≤ x < 5; U(2,2)=2.
- **Domaine de l’exemple:** Bornes finies a ≤ b ; si elles sont égales, renvoie a.

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_UNIFORM(2.0, 5.0);
    IF $VR_X >= 2.0 && $VR_X < 5.0 && Fcc_UNIFORM(2.0, 2.0) == 2.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_NORMAL

$$
\begin{gathered}
X=\mu+\sigma Z,\quad Z\sim\mathcal N(0,1) \\
\sigma=0\Rightarrow X=\mu=4 
\end{gathered}
$$

- **Calcul:** σ=0 ⇒ X=μ=4.
- **Domaine de l’exemple:** Moyenne et écart-type finis, σ ≥ 0 ; si σ=0, renvoie la moyenne.

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_NORMAL(4.0, 0.0);
    IF $VR_X == 4.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_SHUFFLE

$$
\begin{gathered}
Y=(x_{\pi(1)},\ldots,x_{\pi(n)}),\quad\pi\in S_n \\
 \operatorname{sort}(Y)=(1,2,3) 
\end{gathered}
$$

- **Calcul:** sort(Y)=[1,2,3]; X=[1,2,3].
- **Domaine de l’exemple:** Le vecteur renvoyé est une permutation ; l’entrée reste inchangée.

Sortie attendue:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y = Fcc_SHUFFLE($VT_X);
    IF $VT_X[0] == 1.0 && $VT_X[1] == 2.0 && $VT_X[2] == 3.0 && ($VT_Y[0] == 1.0 || $VT_Y[1] == 1.0 || $VT_Y[2] == 1.0) && ($VT_Y[0] == 2.0 || $VT_Y[1] == 2.0 || $VT_Y[2] == 2.0) && ($VT_Y[0] == 3.0 || $VT_Y[1] == 3.0 || $VT_Y[2] == 3.0) ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```
