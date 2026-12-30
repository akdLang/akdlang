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
