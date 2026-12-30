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
