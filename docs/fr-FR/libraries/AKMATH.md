# AKMATH

[🇺🇸 English](../../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](AKMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMATH.md)

Fonctions mathématiques élémentaires sur Int et Double. Les angles sont exprimés en radians, et `PI` est une constante du langage.

[Exemple exécutable](../../../examples/calculo.akdl) · [Toutes les bibliothèques](README.md)

## Arrondir et tronquer

| Objectif | Fonction à utiliser |
|---|---|
| Nombre à N décimales, pour poursuivre le calcul | `Fcc_ROUND(Valor, N)` |
| Texte à N décimales, pour l’affichage | `Fcc_FMTFIXED(Valor, N)`, d’AKFORMAT |
| Entier le plus proche | `Fcc_ROUNDINT(Valor)`, d’AKCONVERT |
| Supprimer la partie décimale | `Int(Valor)` |
| Supprimer la partie décimale tout en conservant le type Double, même hors de l’intervalle d’Int | `Fcc_TRUNC(Valor)` |
| Uniquement la partie décimale | `Fcc_FRAC(Valor)` |
| Montants monétaires exacts | Centimes en Int et `Fcc_FMTMONEY`, ou BigRat |

`Fcc_ROUND` décide d’après la valeur binaire exacte, comme `Fcc_FMTFIXED`. C’est pourquoi 2.675 devient 2.67 : le Double le plus proche de 2.675 est légèrement inférieur à cette valeur.

Les fonctions ajoutées après les 14 premières, à partir de `ROUND`, ne réservent pas leur nom. Un programme ayant déjà une fonction `Fcc_ROUND` continue d’utiliser la sienne.

## Domaines et valeurs spéciales

Une fonction renvoyant Double n’arrête pas le programme à cause de la valeur : hors du domaine le résultat est NaN et un résultat trop grand est infini. `Fcc_SIGN` renvoie Int, qui ne peut représenter NaN ; elle arrête donc le programme avec une erreur lorsqu’elle reçoit cette valeur. Au sein d’une méthode d’AKSOLVER ou d’AKFLUX, les règles de sous-dépassement et de valeurs finies de la méthode s’appliquent également.

| Fonction | NaN lorsque | Aux limites |
|---|---|---|
| `Fcc_CBRT` | Jamais, sauf si elle reçoit NaN | Accepte les négatifs : -8 donne -2 |
| `Fcc_NROOT` | Ordre inférieur à 1, ou valeur négative avec un ordre pair | Un ordre impair accepte les négatifs : la racine cinquième de -32 est -2 |
| `Fcc_LOG2` | Valeur négative | Zéro donne −∞, comme dans `Fcc_LN` |
| `Fcc_LOGBASE` | Valeur négative, ou base inférieure ou égale à 0, égale à 1 ou infinie | Zéro donne −∞ avec une base supérieure à 1 et +∞ avec une base inférieure à 1 |
| `Fcc_LOG1P` | Valeur inférieure à -1 | -1 donne −∞ |
| `Fcc_FRAC` | Valeur infinie | Conserve le signe : -2.75 donne -0.75 |
| `Fcc_HYPOT` | Un côté vaut NaN et l’autre n’est pas infini | Un côté infini donne l’infini |
| `Fcc_SINH`, `Fcc_COSH`, `Fcc_EXPM1` | Jamais, sauf si elles reçoivent NaN | L’infini lorsque le résultat n’est pas représentable en Double |
| `Fcc_ACOSH` | Valeur inférieure à 1 | 1 donne 0 |
| `Fcc_ATANH` | Valeur hors de l’intervalle de -1 à 1 | -1 et 1 donnent respectivement −∞ et +∞ |
| `Fcc_HARMONIC` | N négatif | 0 donne 0 |

**Précision :** près de zéro, préférez `Fcc_LOG1P(X)` à `Fcc_LN(1+X)`, `Fcc_EXPM1(X)` à `Fcc_EXP(X)-1` et les fonctions hyperboliques aux formules utilisant `Fcc_EXP`. Ces dernières perdent des chiffres par annulation numérique. Les tests vérifient les fonctions avec une tolérance relative de 1e-15 par rapport à des valeurs calculées à 60 chiffres.

## Nombres entiers

Les fonctions de théorie des nombres utilisent Int et sont exactes. Un Int ne possède pas de valeur signifiant « hors du domaine » ; un argument non valide ou un résultat non représentable arrête donc le programme avec une erreur. Celles qui renvoient Bool répondent FALSE.

`Fcc_PRIMES`, `Fcc_DIVISORS` et `Fcc_PRIMEFACTORS` remplissent un tableau Int du programme et renvoient le nombre d’éléments. Les autres positions ne changent pas. Si les résultats ne tiennent pas, le programme s’arrête avec une erreur indiquant le nombre d’éléments. Il n’y a jamais de liste partielle.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| Fonction | Taille toujours suffisante |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 103680, pour tout Int ; 1344, pour les nombres jusqu’à 1 milliard |
| `Fcc_PRIMES` | Le nombre d’entiers de l’intervalle. De 1 à 1 000 000, il existe 78 498 nombres premiers |

| Fonction | Limites |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin avec des bases démontrant le résultat sur tout l’intervalle Int. Le test n’est pas probabiliste |
| `Fcc_PRIMES` | Jusqu’à 10 000 000 de nombres par appel, avec Inicio inférieur ou égal à Fim. Divisez un intervalle plus grand en plusieurs parties |
| `Fcc_PRIMEFACTORS`, `Fcc_DIVISORS`, `Fcc_TOTIENT` | Nombre strictement positif |
| `Fcc_GCD`, `Fcc_LCM` | Le résultat n’est jamais négatif. `Fcc_GCD(0, 0)` vaut 0 |
| `Fcc_MODPOW` | Exposant à partir de 0 et module strictement positif. Base négative acceptée |
| `Fcc_MODINV` | Module supérieur à 1 et nombres premiers entre eux |

**Sécurité :** `Fcc_MODPOW` et `Fcc_MODINV` ne sont pas destinées à la cryptographie. Le temps d’exécution dépend des valeurs et peut révéler une clé ; de plus, 63 bits sont insuffisants. Utilisez [AKCRYPTO](AKCRYPTO.md).

## Suites

Les suites commencent à l’indice 0. Celles qui renvoient Int sont exactes. Un indice négatif ou un terme non représentable en Int arrête le programme avec une erreur.

| Fonction | Premiers termes | Indice maximal |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` sélectionne les termes par leur **valeur** et `Fcc_FIBONACCI_TERMS` par leur **indice**. Les deux incluent les bornes, remplissent un tableau Int du programme et renvoient le nombre d’éléments, comme `Fcc_PRIMES`. Un tableau de 93 positions suffit toujours. Si sa taille est inférieure à celle nécessaire, le programme s’arrête avec une erreur indiquant le nombre de termes. La première borne doit être inférieure ou égale à la seconde : un intervalle inversé provoque aussi un arrêt sur erreur.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

Le terme 1 apparaît deux fois, aux indices 1 et 2, et `Fcc_FIBONACCI_RANGE` conserve les deux occurrences. L’intervalle de valeurs peut commencer par un nombre négatif et ne contenir aucun terme : dans ce cas, le nombre de termes est 0. `Fcc_ISFIBONACCI` répond FALSE pour les nombres négatifs.

`Fcc_HARMONIC` renvoie Double et accepte tout N à partir de 0, en temps constant. Jusqu’à 64, elle additionne les termes. Au-delà, elle utilise la série d’Euler-Maclaurin.

## Fonctions spéciales

Elles suivent la règle des fonctions renvoyant Double : NaN hors du domaine, infini lorsque la fonction tend vers l’infini ou lorsque le résultat n’est pas représentable. Un argument NaN donne NaN.

| Fonction | NaN lorsque | Aux limites |
|---|---|---|
| `Fcc_GAMMA` | Zéro, entier négatif ou −∞ | À partir de 171,63, donne l’infini. Utilisez `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | Jamais, sauf si elle reçoit NaN | Zéro, entier négatif et infini donnent l’infini. Le signe de Gamma est perdu |
| `Fcc_BETA` | Un argument négatif, ou zéro avec l’infini | Zéro donne l’infini et l’infini donne 0 |
| `Fcc_ERF`, `Fcc_ERFC` | Jamais, sauf si elles reçoivent NaN | `Fcc_ERFC` donne 0 à partir de 27,3 |
| `Fcc_BESSELJ` | Ordre négatif ou supérieur à 1000000 | X négatif accepté. L’infini donne 0 |
| `Fcc_BESSELY` | Même ordre, ou X négatif | Zéro donne −∞. L’infini donne 0 |
| `Fcc_ZETA` | X inférieur à 1 | 1 donne l’infini et l’infini donne 1 |
| `Fcc_LAMBERTW` | X inférieur à -1/e | -1/e donne -1 |

Le Double le plus proche de -1/e est légèrement inférieur à la valeur exacte. `Fcc_LAMBERTW` accepte ce Double comme -1/e, afin que `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` donne -1.

**Précision :** pour X grand, préférez `Fcc_ERFC(X)` à `1-Fcc_ERF(X)`, et `Fcc_BETA(X, Y)` à la formule avec `Fcc_GAMMA`, qui n’est pas représentable en Double, ou avec `Fcc_LGAMMA`, qui perd des chiffres. Le calcul utilise une précision étendue et l’erreur est de l’ordre d’une unité à la dernière place représentée. Les exceptions sont `Fcc_BESSELJ` et `Fcc_BESSELY` très proches d’un zéro : l’erreur relative augmente alors, mais l’erreur absolue reste inférieure à 1e-16 pour des résultats allant jusqu’à 1.

**Temps :** pour `Fcc_BESSELJ` et `Fcc_BESSELY`, le temps croît avec l’ordre. À l’ordre 1000000, un appel dure quelques millisecondes.

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Racine carrée |
| `Fcc_SIN(Number)` | Double | Sinus d'un angle en radians |
| `Fcc_COS(Number)` | Double | Cosinus d'un angle en radians |
| `Fcc_TAN(Number)` | Double | Tangente d'un angle en radians |
| `Fcc_LN(Number)` | Double | Logarithme naturel |
| `Fcc_LOG(Number)` | Double | Logarithme en base 10 |
| `Fcc_LOG10(Number)` | Double | Logarithme en base 10 |
| `Fcc_EXP(Number)` | Double | Exponentielle naturelle |
| `Fcc_ABS(Number)` | Int/Double | Valeur absolue (Int est conservé ; les autres renvoient Double) |
| `Fcc_POW(Number, Number)` | Double | Puissance en Double |
| `Fcc_FLOOR(Number)` | Double | Arrondit vers le bas (Double) |
| `Fcc_CEIL(Number)` | Double | Arrondit vers le haut (Double) |
| `Fcc_ISFINITE(Number)` | Int | Indique si la valeur est finie |
| `Fcc_ISNAN(Number)` | Int | Indique si la valeur est NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double le plus proche de la valeur avec le nombre de décimales donné, comme Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arc sinus en radians, de -PI/2 à PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arc cosinus en radians, de 0 à PI |
| `Fcc_ATAN(Double Valor)` | Double | Arc tangente en radians, de -PI/2 à PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Angle du point (X, Y) en radians, de -PI à PI |
| `Fcc_CBRT(Double Valor)` | Double | Racine cubique réelle, aussi des nombres négatifs |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Racine réelle d'ordre 1 ou plus. Nombres négatifs seulement avec un ordre impair |
| `Fcc_LOG2(Double Valor)` | Double | Logarithme en base 2 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logarithme dans une base positive différente de 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Logarithme naturel de 1 + Valor, précis près de zéro |
| `Fcc_EXPM1(Double Valor)` | Double | Exponentielle naturelle moins 1, précise près de zéro |
| `Fcc_SIGN(Double Valor)` | Int | Signe de la valeur : -1, 0 ou 1. NaN arrête le programme |
| `Fcc_TRUNC(Double Valor)` | Double | Supprime la partie fractionnaire, vers zéro (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Partie fractionnaire, avec le signe de la valeur |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hypoténuse, sans dépassement intermédiaire |
| `Fcc_ISINF(Double Valor)` | Bool | Indique si la valeur est infinie, positive ou négative |
| `Fcc_SINH(Double Valor)` | Double | Sinus hyperbolique |
| `Fcc_COSH(Double Valor)` | Double | Cosinus hyperbolique |
| `Fcc_TANH(Double Valor)` | Double | Tangente hyperbolique |
| `Fcc_ASINH(Double Valor)` | Double | Réciproque du sinus hyperbolique |
| `Fcc_ACOSH(Double Valor)` | Double | Réciproque du cosinus hyperbolique, pour les valeurs à partir de 1 |
| `Fcc_ATANH(Double Valor)` | Double | Réciproque de la tangente hyperbolique, de -1 à 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Indique si N est premier, avec preuve pour tout Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Remplit le tableau avec les nombres premiers de Inicio à Fim, dans l'ordre. Renvoie la quantité |
| `Fcc_NEXTPRIME(Int N)` | Int | Plus petit nombre premier supérieur à N |
| `Fcc_GCD(Int A, Int B)` | Int | Plus grand commun diviseur |
| `Fcc_LCM(Int A, Int B)` | Int | Plus petit commun multiple. Avec zéro, donne zéro |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Remplit le tableau avec les diviseurs positifs, dans l'ordre. Renvoie la quantité |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Remplit le tableau avec les facteurs premiers, dans l'ordre et avec répétition. Renvoie la quantité |
| `Fcc_TOTIENT(Int N)` | Int | Quantité d'entiers de 1 à N premiers avec N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Indique si N est pair |
| `Fcc_ISODD(Int N)` | Bool | Indique si N est impair |
| `Fcc_ISPERFECT(Int N)` | Bool | Indique si N est égal à la somme de ses diviseurs propres |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Indique si N est le carré d'un entier |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Reste de Base puissance Expoente, sans dépassement. Le résultat va de 0 à Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverse de N dans le module, de 1 à Modulo-1. Exige des nombres premiers entre eux |
| `Fcc_ISQRT(Int N)` | Int | Racine carrée entière, arrondie vers le bas |
| `Fcc_FIBONACCI(Int N)` | Int | Terme N de la suite de Fibonacci, avec N de 0 à 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Remplit le tableau avec les termes de Fibonacci de valeur entre Inicio et Fim. Renvoie la quantité |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Remplit le tableau avec les termes de Fibonacci de l'indice Primeiro à Ultimo. Renvoie la quantité |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Indique si N appartient à la suite de Fibonacci |
| `Fcc_LUCAS(Int N)` | Int | Terme N de la suite de Lucas (2, 1, 3, 4...), avec N de 0 à 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Terme N de la suite de Tribonacci (0, 0, 1, 1, 2...), avec N de 0 à 74 |
| `Fcc_CATALAN(Int N)` | Int | Nombre de Catalan d'ordre N, de 0 à 35 |
| `Fcc_BELL(Int N)` | Int | Nombre de partitions d'un ensemble de N éléments, avec N de 0 à 25 |
| `Fcc_PELL(Int N)` | Int | Terme N de la suite de Pell (0, 1, 2, 5...), avec N de 0 à 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Somme des entiers de 1 à N, avec N de 0 à 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Somme de 1/K pour K de 1 à N. Zéro donne 0 et un négatif donne NaN |
| `Fcc_GAMMA(Double X)` | Double | Fonction Gamma. Pour les entiers strictement positifs, la factorielle de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logarithme naturel de la valeur absolue de la fonction Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Fonction Bêta de nombres positifs |
| `Fcc_ERF(Double X)` | Double | Fonction d'erreur |
| `Fcc_ERFC(Double X)` | Double | Fonction d'erreur complémentaire, 1 - erf(X), précise aussi pour X grand |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Fonction de Bessel de première espèce, d'ordre 0 à 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Fonction de Bessel de deuxième espèce, d'ordre 0 à 1000000, pour X positif |
| `Fcc_ZETA(Double X)` | Double | Fonction zêta de Riemann, pour X à partir de 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Branche principale de la fonction W de Lambert : W avec W*exp(W) = X, pour X à partir de -1/e |
<!-- fim -->

## Exemples détaillés

Les exemples suivants couvrent toutes les fonctions d’AKMATH, y compris les alias. Chaque programme est autonome. Le domaine indiqué est le domaine mathématique usuel ou le sous-ensemble utilisé dans l’exemple ; le contrat ci-dessus précise les limites de l’implémentation et le traitement des valeurs particulières. Les arguments des fonctions trigonométriques et les résultats des fonctions trigonométriques réciproques sont exprimés en radians. Les autres exemples sont sans dimension ; pour HYPOT, le résultat a la même unité que les deux arguments. Les résultats de type Double sont affichés avec six décimales : il s’agit d’un format d’affichage, non d’une garantie de précision numérique. Les sorties attendues ont été obtenues indépendamment à partir des expressions mathématiques indiquées et sont vérifiées par les tests de documentation.

### Fcc_SQRT

$$
\begin{gathered}
\sqrt{x}=y,\quad y\ge0,\ y^2=x \\
 \sqrt{16}=4 
\end{gathered}
$$

- **Calcul:** √16 = 4.
- **Domaine:** x ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

$$
\begin{gathered}
\sin\theta=\frac yr,\quad x^2+y^2=r^2 \\
 \sin(\pi/6)=\frac12 
\end{gathered}
$$

- **Calcul:** sin(π/6) = 1/2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

$$
\begin{gathered}
\cos\theta=\frac xr,\quad x^2+y^2=r^2 \\
 \cos(\pi/3)=\frac12 
\end{gathered}
$$

- **Calcul:** cos(π/3) = 1/2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

$$
\begin{gathered}
\tan x=\frac{\sin x}{\cos x} \\
 \tan(\pi/4)=1 
\end{gathered}
$$

- **Calcul:** tan(π/4) = 1.
- **Domaine:** x ∉ {π/2 + kπ}.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

$$
\begin{gathered}
\ln x=y\Longleftrightarrow e^y=x \\
 \ln 10\approx2.302585 
\end{gathered}
$$

- **Calcul:** ln(10).
- **Domaine:** x > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Calcul:** log₁₀(1000) = 3.
- **Domaine:** x > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Calcul:** log₁₀(1000) = 3.
- **Domaine:** x > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

$$
\begin{gathered}
\exp(x)=e^x \\
 \exp(1)=e 
\end{gathered}
$$

- **Calcul:** e¹ = e.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

$$
\begin{gathered}
|x|=\begin{cases}x&x\ge0\\-x&x<0\end{cases} \\
 |-7|=7 
\end{gathered}
$$

- **Calcul:** abs(−7) = 7.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

$$
\begin{gathered}
f(x,y)=x^y \\
 2^{10}=1024 
\end{gathered}
$$

- **Calcul:** 2¹⁰ = 1024.
- **Domaine:** x > 0; y ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

$$
\begin{gathered}
\lfloor x\rfloor=\max\{k\in\mathbb Z:k\le x\} \\
 \lfloor-2.25\rfloor=-3 
\end{gathered}
$$

- **Calcul:** ⌊−2.25⌋ = −3.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

$$
\begin{gathered}
\lceil x\rceil=\min\{k\in\mathbb Z:k\ge x\} \\
 \lceil-2.25\rceil=-2 
\end{gathered}
$$

- **Calcul:** ⌈−2.25⌉ = −2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

$$
\begin{gathered}
\operatorname{isfinite}(x)=\mathbf1_{\mathbb R}(x) \\
\operatorname{isfinite}(1)=1 
\end{gathered}
$$

- **Calcul:** 1 ∈ ℝ.
- **Domaine:** x ∈ Double.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

$$
\begin{gathered}
\operatorname{isnan}(x)=\mathbf1_{\{\mathrm{NaN}\}}(x) \\
\operatorname{isnan}(1)=0 
\end{gathered}
$$

- **Calcul:** 1 ≠ NaN.
- **Domaine:** x ∈ Double.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(2.375)=2.38 
\end{gathered}
$$

- **Calcul:** 2.375 → 2.38.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

$$
\begin{gathered}
\sin y=x,\quad -\pi/2\le y\le\pi/2 \\
 \arcsin(1/2)=\pi/6 
\end{gathered}
$$

- **Calcul:** arcsin(1/2) = π/6.
- **Domaine:** −1 ≤ x ≤ 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

$$
\begin{gathered}
\cos y=x,\quad 0\le y\le\pi \\
 \arccos(1/2)=\pi/3 
\end{gathered}
$$

- **Calcul:** arccos(1/2) = π/3.
- **Domaine:** −1 ≤ x ≤ 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

$$
\begin{gathered}
\tan y=x,\quad -\pi/2<y<\pi/2 \\
 \arctan(1)=\pi/4 
\end{gathered}
$$

- **Calcul:** arctan(1) = π/4.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

$$
\begin{gathered}
\theta=\arg(x+iy) \\
 \operatorname{atan2}(1,-1)=3\pi/4 
\end{gathered}
$$

- **Calcul:** arg(−1+i) = 3π/4.
- **Domaine:** (x,y) ≠ (0,0).

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

$$
\begin{gathered}
y=\sqrt[3]{x}\Longleftrightarrow y^3=x \\
 \sqrt[3]{-8}=-2 
\end{gathered}
$$

- **Calcul:** ∛(−8) = −2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

$$
\begin{gathered}
y=\sqrt[n]{x},\quad y^n=x \\
 \sqrt[5]{-32}=-2 
\end{gathered}
$$

- **Calcul:** ⁵√(−32) = −2.
- **Domaine:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

$$
\begin{gathered}
\log_2x=y\Longleftrightarrow 2^y=x \\
 \log_2 32=5 
\end{gathered}
$$

- **Calcul:** log₂(32) = 5.
- **Domaine:** x > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

$$
\begin{gathered}
\log_b x=\frac{\ln x}{\ln b} \\
 \log_3 81=\frac{\ln81}{\ln3}=4 
\end{gathered}
$$

- **Calcul:** log₃(81) = 4.
- **Domaine:** x > 0; b > 0; b ≠ 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

$$
\begin{gathered}
f(x)=\ln(1+x) \\
 f(0.5)=\ln(1.5) 
\end{gathered}
$$

- **Calcul:** ln(1+1/2) = ln(1.5).
- **Domaine:** x > −1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

$$
\begin{gathered}
f(x)=e^x-1 \\
 f(1)=e-1 
\end{gathered}
$$

- **Calcul:** e¹−1.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

$$
\begin{gathered}
\operatorname{sgn}(x)=\begin{cases}-1&x<0\\0&x=0\\1&x>0\end{cases} \\
 \operatorname{sgn}(-3)=-1 
\end{gathered}
$$

- **Calcul:** sgn(−3) = −1.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

$$
\begin{gathered}
\operatorname{trunc}(x)=\operatorname{sgn}(x)\lfloor|x|\rfloor \\
 \operatorname{trunc}(-2.75)=-2 
\end{gathered}
$$

- **Calcul:** trunc(−2.75) = −2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

$$
\begin{gathered}
f(x)=x-\operatorname{trunc}(x) \\
 -2.75-(-2)=-0.75 
\end{gathered}
$$

- **Calcul:** −2.75 − (−2) = −0.75.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

$$
\begin{gathered}
h=\sqrt{a^2+b^2} \\
 \sqrt{3^2+4^2}=5 
\end{gathered}
$$

- **Calcul:** √(3²+4²) = 5.
- **Domaine:** a,b ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

$$
\begin{gathered}
\operatorname{isinf}(x)=(x=+\infty)\lor(x=-\infty) \\
\operatorname{isinf}(1)=\mathrm{false} 
\end{gathered}
$$

- **Calcul:** 1 ≠ ±∞.
- **Domaine:** x ∈ Double.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

$$
\begin{gathered}
\sinh x=\frac{e^x-e^{-x}}2 \\
\sinh1=\frac{e-e^{-1}}2 
\end{gathered}
$$

- **Calcul:** (e−1/e)/2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

$$
\begin{gathered}
\cosh x=\frac{e^x+e^{-x}}2 \\
\cosh1=\frac{e+e^{-1}}2 
\end{gathered}
$$

- **Calcul:** (e+1/e)/2.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

$$
\begin{gathered}
\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}} \\
\tanh1=\frac{e-e^{-1}}{e+e^{-1}} 
\end{gathered}
$$

- **Calcul:** (e−1/e)/(e+1/e).
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

$$
\begin{gathered}
\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1}) \\
\operatorname{arsinh}1=\ln(1+\sqrt2) 
\end{gathered}
$$

- **Calcul:** ln(1+√2).
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

$$
\begin{gathered}
\operatorname{arcosh}x=\ln(x+\sqrt{x^2-1}) \\
\operatorname{arcosh}2=\ln(2+\sqrt3) 
\end{gathered}
$$

- **Calcul:** ln(2+√3).
- **Domaine:** x ≥ 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

$$
\begin{gathered}
\operatorname{artanh}x=\frac12\ln\frac{1+x}{1-x} \\
\operatorname{artanh}(1/2)=\frac{\ln3}2 
\end{gathered}
$$

- **Calcul:** ln(3)/2.
- **Domaine:** −1 &lt; x &lt; 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

$$
\begin{gathered}
n\in\mathbb P\Longleftrightarrow n>1\land\{d\in\mathbb N:d\mid n\}=\{1,n\} \\
17\in\mathbb P 
\end{gathered}
$$

- **Calcul:** 17: {1,17}.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

$$
\begin{gathered}
P(a,b)=\{p\in\mathbb P:a\le p\le b\} \\
 P(2,10)=\{2,3,5,7\} 
\end{gathered}
$$

- **Calcul:** {2,3,5,7}.
- **Domaine:** a ≤ b; b−a+1 ≤ 10⁷.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(17)=19 
\end{gathered}
$$

- **Calcul:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

$$
\begin{gathered}
\gcd(a,b)=\max\{d\in\mathbb N:d\mid a,\ d\mid b\},\ (a,b)\ne(0,0) \\
 \gcd(18,24)=6 
\end{gathered}
$$

- **Calcul:** gcd(18,24) = 6.
- **Domaine:** a,b ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(18,24)=72 
\end{gathered}
$$

- **Calcul:** lcm(18,24) = 72.
- **Domaine:** a,b ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

$$
\begin{gathered}
D(n)=\{d\in\mathbb N_{>0}:d\mid n\} \\
 D(12)=\{1,2,3,4,6,12\} 
\end{gathered}
$$

- **Calcul:** {1,2,3,4,6,12}.
- **Domaine:** n > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

$$
\begin{gathered}
n=\prod_{j=1}^{k}p_j,\quad p_j\in\mathbb P \\
60=2^2\cdot3\cdot5 
\end{gathered}
$$

- **Calcul:** 60 = 2·2·3·5.
- **Domaine:** n > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

$$
\begin{gathered}
\varphi(n)=|\{k:1\le k\le n,\ \gcd(k,n)=1\}| \\
\varphi(12)=4 
\end{gathered}
$$

- **Calcul:** φ(12) = #{1,5,7,11} = 4.
- **Domaine:** n > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

$$
\begin{gathered}
n\equiv0\pmod2 \\
8=2\cdot4 
\end{gathered}
$$

- **Calcul:** 8 = 2·4.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

$$
\begin{gathered}
n\equiv1\pmod2 \\
7=2\cdot3+1 
\end{gathered}
$$

- **Calcul:** 7 = 2·3+1.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

$$
\begin{gathered}
n=\sum_{\substack{d\mid n\\1\le d<n}}d \\
28=1+2+4+7+14 
\end{gathered}
$$

- **Calcul:** 28 = 1+2+4+7+14.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

$$
\begin{gathered}
\exists k\in\mathbb Z:\ n=k^2 \\
49=7^2 
\end{gathered}
$$

- **Calcul:** 49 = 7².
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod7=2 
\end{gathered}
$$

- **Calcul:** 1024 mod 7 = 2.
- **Domaine:** e ≥ 0; m > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **Calcul:** 3·4 ≡ 1 (mod 11).
- **Domaine:** m > 1; gcd(n,m) = 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{20}\rfloor=4 
\end{gathered}
$$

- **Calcul:** ⌊√20⌋ = 4.
- **Domaine:** n ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_7=13 
\end{gathered}
$$

- **Calcul:** F₇ = 8+5 = 13.
- **Domaine:** 0 ≤ n ≤ 92.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

$$
\begin{gathered}
(F_k)_{k\ge0,\ a\le F_k\le b} \\
 (F_1,F_2,F_3,F_4,F_5)=(1,1,2,3,5) 
\end{gathered}
$$

- **Calcul:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **Domaine:** a ≤ b.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

$$
\begin{gathered}
(F_a,\ldots,F_b) \\
(F_2,F_3,F_4,F_5)=(1,2,3,5) 
\end{gathered}
$$

- **Calcul:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **Domaine:** 0 ≤ a ≤ b ≤ 92.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

$$
\begin{gathered}
\exists k\ge0:\ n=F_k \\
13=F_7 
\end{gathered}
$$

- **Calcul:** 13 = F₇.
- **Domaine:** n ∈ Int.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

$$
\begin{gathered}
L_0=2,\ L_1=1,\ L_n=L_{n-1}+L_{n-2} \\
 L_5=11 
\end{gathered}
$$

- **Calcul:** L₅ = 7+4 = 11.
- **Domaine:** 0 ≤ n ≤ 90.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

$$
\begin{gathered}
T_0=T_1=0,\ T_2=1,\ T_n=T_{n-1}+T_{n-2}+T_{n-3} \\
 T_5=4 
\end{gathered}
$$

- **Calcul:** T₅ = 2+1+1 = 4.
- **Domaine:** 0 ≤ n ≤ 74.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=\frac15\binom84=14 
\end{gathered}
$$

- **Calcul:** C₄ = (8!/(4!·4!))/5 = 14.
- **Domaine:** 0 ≤ n ≤ 35.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

$$
\begin{gathered}
B_n=\sum_{k=0}^n\left\{\begin{matrix}n\\k\end{matrix}\right\} \\
 B_3=1+3+1=5 
\end{gathered}
$$

- **Calcul:** B₃ = 1+3+1 = 5.
- **Domaine:** 0 ≤ n ≤ 25.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

$$
\begin{gathered}
P_0=0,\ P_1=1,\ P_n=2P_{n-1}+P_{n-2} \\
 P_5=29 
\end{gathered}
$$

- **Calcul:** P₅ = 2·12+5 = 29.
- **Domaine:** 0 ≤ n ≤ 50.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

$$
\begin{gathered}
S_n=\sum_{k=1}^n k=\frac{n(n+1)}2 \\
 S_6=21 
\end{gathered}
$$

- **Calcul:** 6·7/2 = 21.
- **Domaine:** 0 ≤ n ≤ 4294967295.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

$$
\begin{gathered}
H_n=\sum_{k=1}^n\frac1k \\
 H_4=\frac{25}{12} 
\end{gathered}
$$

- **Calcul:** 1+1/2+1/3+1/4 = 25/12.
- **Domaine:** n ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

$$
\begin{gathered}
\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt,\quad x>0 \\
\Gamma(5)=4!=24 
\end{gathered}
$$

- **Calcul:** Γ(5) = 4! = 24.
- **Domaine:** x ∉ {0,−1,−2,…}.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

$$
\begin{gathered}
f(x)=\ln|\Gamma(x)| \\
 f(5)=\ln24 
\end{gathered}
$$

- **Calcul:** ln(abs(Γ(5))) = ln(24).
- **Domaine:** x ∉ {0,−1,−2,…}.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

$$
\begin{gathered}
B(x,y)=\frac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)} \\
 B(2,3)=\frac{1!\,2!}{4!}=\frac1{12} 
\end{gathered}
$$

- **Calcul:** B(2,3) = 1!·2!/4! = 1/12.
- **Domaine:** x,y > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

$$
\begin{gathered}
\operatorname{erf}(x)=\frac2{\sqrt\pi}\int_0^x e^{-t^2}\,dt \\
\operatorname{erf}(1)\approx0.842701 
\end{gathered}
$$

- **Calcul:** (2/√π) ∫₀¹ exp(−t²) dt.
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

$$
\begin{gathered}
\operatorname{erfc}(x)=1-\operatorname{erf}(x) \\
\operatorname{erfc}(1)\approx0.157299 
\end{gathered}
$$

- **Calcul:** 1−erf(1).
- **Domaine:** x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

$$
\begin{gathered}
J_n(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!(n+k)!}\left(\frac x2\right)^{2k+n} \\
 J_0(0)=1 
\end{gathered}
$$

- **Calcul:** J₀(0) = 1.
- **Domaine:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

$$
\begin{gathered}
Y_n(x)=\lim_{\nu\to n}\frac{J_\nu(x)\cos(\pi\nu)-J_{-\nu}(x)}{\sin(\pi\nu)} \\
 Y_0(1)\approx0.088256964 
\end{gathered}
$$

- **Calcul:** Y₀(1) ≈ 0.088256964.
- **Domaine:** 0 ≤ n ≤ 10⁶; x > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

$$
\begin{gathered}
\zeta(s)=\sum_{n=1}^{\infty}n^{-s},\quad s>1 \\
\zeta(2)=\frac{\pi^2}{6} 
\end{gathered}
$$

- **Calcul:** ζ(2) = π²/6.
- **Domaine:** x > 1.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

$$
\begin{gathered}
W_0(x)e^{W_0(x)}=x,\quad W_0(x)\ge-1 \\
 W_0(0)=0 
\end{gathered}
$$

- **Calcul:** W₀(0) = 0; 0·exp(0) = 0.
- **Domaine:** x ≥ −1/e.

Sortie attendue:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
