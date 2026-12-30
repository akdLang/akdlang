# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

Entiers et fractions exacts jusqu’à 16384 bits grâce à GMP. Consultez également le [README](../../../README.md) (document original).

[Exemple exécutable](../../../examples/precisao.akdl) · [Toutes les bibliothèques](README.md)

## Limite de taille

Un BigInt représente un entier sur au plus 16384 bits, soit au maximum 4933 chiffres. Un résultat plus grand arrête le programme avec le diagnostic `limite de precisao AKMAG excedido` (exemple du message portugais). Les fonctions de théorie des nombres et de combinatoire vérifient la taille avant le calcul ou, lorsque le résultat est un produit de nombreux facteurs, à chaque facteur. Ainsi, un argument énorme n’entraîne pas une consommation de mémoire excessive : `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` s’arrête en environ une milliseconde (mesure du contrat d’origine).

Les dix fonctions à partir de `BIGFIBONACCI` ne réservent pas leur nom. Un programme qui possède déjà une fonction `Fcc_BIGSQRT` continue d’utiliser la sienne.

## Théorie des nombres et combinatoire

Un argument hors du domaine arrête le programme avec une erreur.

| Fonction | Domaine | Aux limites |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N de 0 à 23601 | Le terme 23602 dépasse la capacité |
| `Fcc_BIGCATALAN` | N de 0 à 8202 | Le nombre 8203 dépasse la capacité |
| `Fcc_BIGCOMBINATION`, `Fcc_BIGPERMUTATION` | 0 <= K <= N | Avec K = 0, le résultat vaut 1. Le plus grand résultat dépend de N et de K |
| `Fcc_BIGLCM` | Tous | Signe ignoré. Avec zéro, le résultat vaut 0 |
| `Fcc_BIGSQRT` | N à partir de 0 | Arrondit vers le bas : la racine de 10 vaut 3 |
| `Fcc_BIGMODPOW` | Exposant à partir de 0 et module strictement positif | Base négative acceptée. Le module 1 donne 0. La base 0 avec l’exposant 0 donne 1 |
| `Fcc_BIGMODINV` | Module supérieur à 1, premier avec N | N négatif accepté |
| `Fcc_BIGISPRIME` | Tous | Les nombres négatifs, 0 et 1 donnent 0 |
| `Fcc_BIGNEXTPRIME` | Tous | Pour N inférieur à 2, le résultat vaut 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## Nombres premiers

`Fcc_BIGISPRIME` renvoie un Int représentant le degré de certitude :

| Résultat | Signification |
|---|---|
| 0 | Composé, ou inférieur à 2. Toujours certain |
| 1 | Probablement premier. Ce n’est pas une preuve |
| 2 | Premier, avec preuve. Valable pour tout N inférieur à 2^64 |

À partir de 2^64, le test est le test de Baillie-PSW, suivi d’un tour de Miller-Rabin avec une base pseudo-aléatoire, identique pour une même valeur de N. On ne connaît pas de nombre composé passant le test de Baillie-PSW, mais il n’existe pas non plus de preuve qu’un tel nombre soit impossible. Le résultat est donc 1. Pour savoir seulement si un nombre est premier ou probablement premier, comparez avec `> 0`, et non avec `== 1`.

`Fcc_BIGNEXTPRIME` utilise le même type de test : un résultat inférieur à 2^64 est certainement premier, au-delà il est probablement premier. Tout nombre sauté est composé.

Le temps croît rapidement avec la taille. `Fcc_BIGNEXTPRIME` teste plusieurs candidats : une mesure antérieure a indiqué des fractions de seconde à 2048 bits ; une recherche à partir d’un nombre de 16384 bits a pris près de 15 minutes. Les durées dépendent des données d’entrée et de l’environnement. À cette limite, la recherche peut également se terminer par une erreur de capacité s’il n’existe pas d’autre nombre premier représentable.

## Cryptographie

**N’utilisez pas `Fcc_BIGMODPOW` avec des clés secrètes.** Le temps de calcul dépend de l’exposant et des autres nombres ; quelqu’un qui mesure ce temps peut découvrir la clé. La même précaution vaut pour `Fcc_BIGMODINV` et pour les autres fonctions d’AKMAG, qui ne sont pas non plus à temps constant. De plus, les valeurs demeurent en mémoire jusqu’à la récupération automatique et ne sont pas effacées.

Ces fonctions sont destinées à l’étude, aux données publiques et aux calculs dont le temps ne révèle rien. Pour protéger les données, utilisez [AKCRYPTO](AKCRYPTO.md).

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Entier exact à partir d'un texte |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Somme entière exacte |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Différence entière exacte |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Produit entier exact |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Quotient entier tronqué |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Reste entier |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Puissance entière non négative |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Plus grand commun diviseur |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Comparaison entière -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Factorielle exacte |
| `Fcc_BIGRAT(Str)` | BigRat | Rationnel exact à partir d'un décimal ou d'une fraction en texte |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Rationnel à partir de deux BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Somme rationnelle exacte |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Différence rationnelle exacte |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Produit rationnel exact |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | Division rationnelle exacte |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Comparaison rationnelle -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Nombre décimal avec un nombre explicite de décimales, arrondi des valeurs à mi-chemin vers le chiffre pair |
| `Fcc_RATNUM(BigRat)` | BigInt | Numérateur réduit |
| `Fcc_RATDEN(BigRat)` | BigInt | Dénominateur positif réduit |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Terme N exact de la suite de Fibonacci, avec N de 0 à 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Plus petit commun multiple, jamais négatif. Avec zéro, donne zéro |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 si N est composé ou inférieur à 2, 1 s'il est probablement premier, 2 s'il est premier avec preuve |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Prochain nombre premier probable, supérieur à N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Reste de Base puissance Expoente, de 0 à Modulo-1. Ne pas utiliser avec des clés secrètes |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverse de N dans le module, de 1 à Modulo-1. Exige des nombres premiers entre eux |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Racine carrée entière, arrondie vers le bas |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Combinaisons exactes de N éléments pris K à K, avec 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Arrangements exacts de N éléments pris K à K, avec 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Nombre de Catalan exact d'ordre N, avec N de 0 à 8202 |
<!-- fim -->

## Exemples détaillés

Ces exemples couvrent les 30 fonctions d’AKMAG. Chaque programme est autonome et utilise une arithmétique entière ou rationnelle exacte, sans unité. La valeur absolue de BigInt ainsi que le numérateur réduit et le dénominateur positif de BigRat sont limités à 16 384 bits chacun. Les valeurs non initialisées, les entrées non valides, la division par zéro et les résultats dépassant la taille autorisée provoquent une erreur d’exécution. Fcc_BIGDECIMAL renvoie du texte arrondi au nombre de décimales demandé, et non une fraction exacte lorsqu’un arrondi est nécessaire. Les tests de primalité présentent les degrés de certitude décrits ci-dessus. L’arithmétique modulaire utilise ici uniquement des valeurs publiques, pas de clés secrètes. Les sorties attendues découlent des calculs présentés.

### Fcc_BIGINT

- **Calcul:** 2⁶³ = 9223372036854775808.
- **Domaine et limites:** Texte représentant un entier décimal, avec signe facultatif, sans espace ni notation exponentielle.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGINT("9223372036854775808") \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGADD

- **Calcul:** (2⁶³ − 1) + 1 = 2⁶³.
- **Domaine et limites:** a,b ∈ ℤ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGADD(Fcc_BIGINT("9223372036854775807"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGSUB

- **Calcul:** 10²⁰ − 1 = 99999999999999999999.
- **Domaine et limites:** a,b ∈ ℤ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSUB(Fcc_BIGINT("100000000000000000000"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
99999999999999999999
```

### Fcc_BIGMUL

- **Calcul:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **Domaine et limites:** a,b ∈ ℤ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMUL(Fcc_BIGINT("10000000000"), Fcc_BIGINT("10000000000")) \L;
    ret 0;
::EFcc
```
```output
100000000000000000000
```

### Fcc_BIGQUOT

- **Calcul:** trunc(−17/5) = −3.
- **Domaine et limites:** a,b ∈ ℤ; b ≠ 0. Quotient tronqué vers zéro.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGQUOT(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_BIGMOD

- **Calcul:** −17 − 5·(−3) = −2.
- **Domaine et limites:** a,b ∈ ℤ; b ≠ 0. Reste de la division tronquée, de même signe que le dividende s’il est non nul.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMOD(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-2
```

### Fcc_BIGPOW

- **Calcul:** 2⁶⁴ = 18446744073709551616.
- **Domaine et limites:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPOW(Fcc_BIGINT("2"), 64) \L;
    ret 0;
::EFcc
```
```output
18446744073709551616
```

### Fcc_BIGGCD

- **Calcul:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **Domaine et limites:** a,b ∈ ℤ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGGCD(Fcc_BIGINT("48"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_BIGCMP

- **Calcul:** 10 < 20 ⇒ −1.
- **Domaine et limites:** a,b ∈ ℤ. Résultat −1, 0 ou 1 selon l’ordre des valeurs.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCMP(Fcc_BIGINT("10"), Fcc_BIGINT("20")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGFACT

- **Calcul:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **Domaine et limites:** 0 ≤ n ≤ 1754 est représentable ; 1755! dépasse la limite de bits. Le contrôle d’entrée rejette n hors de 0…2000.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFACT(30) \L;
    ret 0;
::EFcc
```
```output
265252859812191058636308480000000
```

### Fcc_BIGRAT

- **Calcul:** 0.125 = 125/1000 = 1/8.
- **Domaine et limites:** Texte représentant un entier, un décimal fini ou une fraction, avec signe facultatif et point décimal '.' ; dénominateur non nul.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGRAT("0.125") \L;
    ret 0;
::EFcc
```
```output
1/8
```

### Fcc_RATFROM

- **Calcul:** 6/(−8) = −3/4.
- **Domaine et limites:** a,b ∈ ℤ; b ≠ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATFROM(Fcc_BIGINT("6"), Fcc_BIGINT("-8")) \L;
    ret 0;
::EFcc
```
```output
-3/4
```

### Fcc_RATADD

- **Calcul:** 1/3 + 1/6 = 3/6 = 1/2.
- **Domaine et limites:** a,b ∈ ℚ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATADD(Fcc_BIGRAT("1/3"), Fcc_BIGRAT("1/6")) \L;
    ret 0;
::EFcc
```
```output
1/2
```

### Fcc_RATSUB

- **Calcul:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **Domaine et limites:** a,b ∈ ℚ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATSUB(Fcc_BIGRAT("5/6"), Fcc_BIGRAT("1/4")) \L;
    ret 0;
::EFcc
```
```output
7/12
```

### Fcc_RATMUL

- **Calcul:** (2/3)·(9/10) = 18/30 = 3/5.
- **Domaine et limites:** a,b ∈ ℚ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATMUL(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("9/10")) \L;
    ret 0;
::EFcc
```
```output
3/5
```

### Fcc_RATDIV

- **Calcul:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **Domaine et limites:** a,b ∈ ℚ; b ≠ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDIV(Fcc_BIGRAT("3/4"), Fcc_BIGRAT("2/5")) \L;
    ret 0;
::EFcc
```
```output
15/8
```

### Fcc_RATCMP

- **Calcul:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **Domaine et limites:** a,b ∈ ℚ. Résultat −1, 0 ou 1 selon l’ordre des valeurs.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATCMP(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("3/4")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGDECIMAL

- **Calcul:** 1/8 = 0.125 → 0.12.
- **Domaine et limites:** x ∈ ℚ; d ∈ ℤ. 0 ≤ d ≤ 4096 décimales ; en cas d’égalité, l’arrondi retient le dernier chiffre pair le plus proche, ici 2.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGDECIMAL(Fcc_BIGRAT("1/8"), 2) \L;
    ret 0;
::EFcc
```
```output
0.12
```

### Fcc_RATNUM

- **Calcul:** −6/8 = −3/4 ⇒ −3.
- **Domaine et limites:** x ∈ ℚ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATNUM(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_RATDEN

- **Calcul:** −6/8 = −3/4 ⇒ 4.
- **Domaine et limites:** x ∈ ℚ.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDEN(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGFIBONACCI

- **Calcul:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **Domaine et limites:** n ∈ ℤ; 0 ≤ n ≤ 23601.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(10) \L;
    ret 0;
::EFcc
```
```output
55
```

### Fcc_BIGLCM

- **Calcul:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **Domaine et limites:** a,b ∈ ℤ. Si l’un des arguments vaut zéro, le résultat vaut 0 ; sinon, le plus petit commun multiple est non négatif.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGLCM(Fcc_BIGINT("12"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
36
```

### Fcc_BIGISPRIME

- **Calcul:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **Domaine et limites:** n ∈ ℤ. Pour n ≤ 1, le résultat vaut 0 ; 2 indique un nombre premier avéré et 1, un nombre probablement premier.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGISPRIME(Fcc_BIGINT("97")) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_BIGNEXTPRIME

- **Calcul:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **Domaine et limites:** n ∈ ℤ. Le candidat premier suivant est strictement supérieur à n ; pour n < 2, le résultat vaut 2. Pour les grandes valeurs, voir la réserve relative à la certitude ci-dessus.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("13")) \L;
    ret 0;
::EFcc
```
```output
17
```

### Fcc_BIGMODPOW

- **Calcul:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **Domaine et limites:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L;
    ret 0;
::EFcc
```
```output
24
```

### Fcc_BIGMODINV

- **Calcul:** 3·4 = 12 ≡ 1 (mod 11).
- **Domaine et limites:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODINV(Fcc_BIGINT("3"), Fcc_BIGINT("11")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGSQRT

- **Calcul:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **Domaine et limites:** n ∈ ℤ; n ≥ 0.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSQRT(Fcc_BIGINT("10")) \L;
    ret 0;
::EFcc
```
```output
3
```

### Fcc_BIGCOMBINATION

- **Calcul:** C(10,3) = 10!/(3!·7!) = 120.
- **Domaine et limites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCOMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_BIGPERMUTATION

- **Calcul:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **Domaine et limites:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BIGCATALAN

- **Calcul:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **Domaine et limites:** n ∈ ℤ; 0 ≤ n ≤ 8202.

Sortie attendue:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```
