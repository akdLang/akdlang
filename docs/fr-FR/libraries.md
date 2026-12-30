# Bibliothèques

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 bibliothèques, 700 fonctions. Écrivez `CALL_LIB NAME;` en début de fichier. Les noms des paramètres suivent le compilateur. Consultez les contrats pour connaître les limites et hypothèses.

- [AKMATH](#akmath): Mathématiques
- [AKFILE](#akfile): Fichiers et dossiers
- [AKTRIX](#aktrix): Matrices et vecteurs
- [AKSOLVER](#aksolver): Systèmes linéaires et racines
- [AKSTAT](#akstat): Statistiques
- [AKRAND](#akrand): Nombres aléatoires
- [AKPROB](#akprob): Probabilités
- [AKCOMPLEX](#akcomplex): Nombres complexes
- [AKMAG](#akmag): Nombres exacts à précision arbitraire
- [AKFLUX](#akflux): Interpolation, dérivées et intégrales
- [AKSTR](#akstr): Textes et listes de textes
- [AKCONVERT](#akconvert): Conversions
- [AKFORMAT](#akformat): Formatage
- [AKTIME](#aktime): Dates et heures
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): Tableaux CSV
- [AKSYS](#aksys): Système d’exploitation
- [AKGEOMATH](#akgeomath): Géométrie
- [AKUNIT](#akunit): Unités de mesure
- [AKPHYS](#akphys): Physique
- [AKASTRO](#akastro): Astronomie
- [AKOPT](#akopt): Optimisation
- [AKODE](#akode): Équations différentielles
- [AKFFT](#akfft): Transformée de Fourier
- [AKSIGNAL](#aksignal): Signaux et filtres
- [AKPIXEL](#akpixel): Images
- [AKQUALY](#akqualy): Tests et rapports de qualité
- [AKREGEX](#akregex): Expressions régulières
- [AKCRYPTO](#akcrypto): Cryptographie
- [AKDB](#akdb): Bases de données
- [AKNET](#aknet): Réseau et HTTP

## AKMATH

Mathématiques. [Contrat et limites (portugais)](../libraries/AKMATH.md).

| Fonction | Retour | Description |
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
| `Fcc_GAMMA(Double X)` | Double | Fonction Gamma. Pour les entiers, la factorielle de X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Logarithme naturel de la valeur absolue de la fonction Gamma |
| `Fcc_BETA(Double X, Double Y)` | Double | Fonction Bêta de nombres positifs |
| `Fcc_ERF(Double X)` | Double | Fonction d'erreur |
| `Fcc_ERFC(Double X)` | Double | Fonction d'erreur complémentaire, 1 - erf(X), précise aussi pour X grand |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Fonction de Bessel de première espèce, d'ordre 0 à 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Fonction de Bessel de deuxième espèce, d'ordre 0 à 1000000, pour X positif |
| `Fcc_ZETA(Double X)` | Double | Fonction zêta de Riemann, pour X à partir de 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Branche principale de la fonction W de Lambert : W avec W*exp(W) = X, pour X à partir de -1/e |

## AKFILE

Fichiers et dossiers. [Contrat et limites (portugais)](../libraries/AKFILE.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File ; NULL en cas d'échec ; modes r (lire), w (tronquer et écrire), a (ajouter) |
| `Fcc_CLOSE(File)` | Int | Int 1 si la fermeture a réussi, 0 en cas d'erreur |
| `Fcc_READ(File)` | Str | Str avec le texte restant, sauts de ligne conservés |
| `Fcc_WRITE(File, Str)` | Int | Int nombre d'octets écrits ; n'ajoute pas de saut de ligne |
| `Fcc_EOF(File)` | Int | Int 1 à la fin, 0 sinon (lecture anticipée) |
| `Fcc_DELETE(Str)` | Int | Int 1 si le fichier a été supprimé, 0 sinon ; ne supprime pas les dossiers |
| `Fcc_EXISTS(Str)` | Int | Int 1 si le fichier ordinaire existe, 0 sinon |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 si une ligne (même vide) a été lue, 0 à EOF ; met à jour la variable Str ; retire LF et CR finaux |
| `Fcc_FILEERR()` | Str | Motif du dernier échec d'AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Taille en octets, ou -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instant de la dernière modification, ou -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permission, ou -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Modifie les permissions |
| `Fcc_CANREAD(Str Caminho)` | Bool | Indique si le chemin peut être lu |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Indique si le chemin peut être modifié |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copie un fichier en remplaçant la destination |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Déplace un fichier, même entre disques |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renomme un fichier ou un dossier |
| `Fcc_ISDIR(Str Caminho)` | Bool | Indique si le chemin est un dossier |
| `Fcc_MKDIR(Str Caminho)` | Bool | Crée un dossier |
| `Fcc_RMDIR(Str Caminho)` | Bool | Supprime un dossier vide |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Noms du dossier, triés, ou NULL. Le type StrList vient d'AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Ouvre avec r, w, a, r+, w+ ou a+. NULL en cas d'échec |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lit jusqu'à remplir le tableau Int. Renvoie le nombre, 0 à la fin ou -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Écrit les premiers octets du tableau Int, ou renvoie -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Va à la position en octets |
| `Fcc_TELL(File Arquivo)` | Int | Position actuelle en octets, ou -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Remet au système les données en attente |

## AKTRIX

Matrices et vecteurs. [Contrat et limites (portugais)](../libraries/AKTRIX.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Produit matriciel : Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Somme : Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Différence : Matrix |
| `Fcc_DET(Matrix)` | Double | Déterminant d'une matrice carrée : Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse d'une matrice carrée non singulière : Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transposée : Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identité n × n : Matrix |
| `Fcc_TRACE(Matrix)` | Double | Trace d'une matrice carrée : Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solution de Ax=b par Gauss avec pivot partiel. Disponible dans AKTRIX ou AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Produit scalaire de vecteurs de même taille : Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Produit vectoriel de deux vecteurs de 3 éléments : Vector |
| `Fcc_NORM(Vector)` | Double | Norme euclidienne : Double |
| `Fcc_ROWS(Matrix)` | Int | Nombre de lignes : Int |
| `Fcc_COLS(Matrix)` | Int | Nombre de colonnes : Int |
| `Fcc_LEN(Vector)` | Int | Taille : Int. Accepte aussi un tableau numérique, sans bibliothèque, et renvoie le nombre total d'éléments |

## AKSOLVER

Systèmes linéaires et racines. [Contrat et limites (portugais)](../libraries/AKSOLVER.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcule le déterminant à partir de Fcc_LU, avec le signe des permutations. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Résout Ax=b en réutilisant la matrice de facteurs renvoyée par Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Résout Ax=B par Jacobi à partir de X0. Exige une tolérance positive finie, MaxIter positif et une diagonale sûre. Vérifie le résidu en Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Résout Ax=B par Gauss-Seidel séquentiel à partir de X0. Exige une tolérance positive finie, MaxIter positif et une diagonale sûre. Vérifie le résidu en Double. |
| `Fcc_LU(Matrix)` | Matrix | Factorise PA=LU avec pivot partiel. La dernière colonne contient la permutation. |
| `Fcc_RANK(Matrix)` | Int | Rang numérique avec seuil relatif par colonne. |
| `Fcc_RREF(Matrix)` | Matrix | Forme échelonnée réduite d'une matrice carrée ou rectangulaire. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Résout Ax=b par Gauss-Jordan avec pivot partiel et solution unique. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariable avec le nom littéral d'une fonction Vector(Vector), jacobienne centrée et tolérance absolue par équation. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson avec fonction Double(Double), tolérance et limite d'itérations |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Dichotomie avec fonction Double(Double), tolérance et limite d'itérations |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Sécante avec fonction Double(Double), deux estimations, tolérance et limite d'itérations |

## AKSTAT

Statistiques. [Contrat et limites (portugais)](../libraries/AKSTAT.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Moyenne arithmétique : Double |
| `Fcc_MEDIAN(Vector)` | Double | Médiane : Double |
| `Fcc_MODE(Vector)` | Double | Mode : Double ; en cas d'égalité, la plus petite valeur (même si toutes sont uniques) |
| `Fcc_VARIANCE(Vector)` | Double | Variance de la population (diviseur n) : Double |
| `Fcc_STDDEV(Vector)` | Double | Écart type de la population : Double |
| `Fcc_MIN(Vector)` | Double | Plus petite valeur : Double |
| `Fcc_MAX(Vector)` | Double | Plus grande valeur : Double |
| `Fcc_SUM(Vector)` | Double | Somme compensée : Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentile p entre 0 et 100 ; interpolation linéaire h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covariance de la population : Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Corrélation de Pearson : Double ; aucun ne doit être constant |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Régression linéaire y=a*x+b ; renvoie Vector [a,b] ; x non constant |
| `Fcc_GEOMEAN(Vector)` | Double | Moyenne géométrique ; valeurs strictement positives |
| `Fcc_HARMEAN(Vector)` | Double | Moyenne harmonique ; valeurs strictement positives |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartile 0 à 4, équivalent au percentile 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Variance d'échantillon (n-1) : Double ; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Écart type d'échantillon : Double ; n>=2 |

## AKRAND

Nombres aléatoires. [Contrat et limites (portugais)](../libraries/AKRAND.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Définit la graine ; renvoie Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme dans [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme dans [a,b], bornes incluses, même tout Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double dans [a,b) ; s'ils sont égaux, renvoie a |
| `Fcc_NORMAL(Double, Double)` | Double | Tirage normal ; écart >=0, si nul renvoie la moyenne |
| `Fcc_SHUFFLE(Vector)` | Vector | Nouveau vecteur mélangé, sans modifier l'original |

## AKPROB

Probabilités. [Contrat et limites (portugais)](../libraries/AKPROB.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorielle exacte Int64 ; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomiale, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densité normale (pas la CDF), écart>0 |

## AKCOMPLEX

Nombres complexes. [Contrat et limites (portugais)](../libraries/AKCOMPLEX.md).

| Fonction | Retour | Description |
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

## AKMAG

Nombres exacts à précision arbitraire. [Contrat et limites (portugais)](../libraries/AKMAG.md).

| Fonction | Retour | Description |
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
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Décimal avec nombre de décimales explicite, arrondi du demi au pair |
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

## AKFLUX

Interpolation, dérivées et intégrales. [Contrat et limites (portugais)](../libraries/AKFLUX.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolation polynomiale globale avec 2 à 256 nœuds, sans extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolation linéaire en X strictement croissant, sans extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Dérivée centrale avec le nom littéral d'une fonction Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composite avec le nom littéral d'une fonction Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapèzes composites avec le nom littéral d'une fonction Double(Double) |

## AKSTR

Textes et listes de textes. [Contrat et limites (portugais)](../libraries/AKSTR.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Nombre de caractères Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Nombre d'octets en UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Indique si le texte est de l'UTF-8 valide |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatène deux textes |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Partie du texte, limitée à la fin |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Caractère à la position, à partir de 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position de la première occurrence à partir de Inicio, ou -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position de la dernière occurrence, ou -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Nombre d'occurrences sans chevauchement |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Remplace toutes les occurrences |
| `Fcc_UPPER(Str Texto)` | Str | Majuscules, accents compris |
| `Fcc_LOWER(Str Texto)` | Str | Minuscules, accents compris |
| `Fcc_TRIM(Str Texto)` | Str | Retire les espaces des deux côtés |
| `Fcc_LTRIM(Str Texto)` | Str | Retire les espaces du début |
| `Fcc_RTRIM(Str Texto)` | Str | Retire les espaces de la fin |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Découpe le texte. Un séparateur vide découpe par caractère |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Assemble les éléments de la liste |
| `Fcc_LISTNEW()` | StrList | Liste de textes vide |
| `Fcc_LISTLEN(StrList Lista)` | Int | Nombre d'éléments |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Élément de la liste, à partir de 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Remplace un élément de la liste |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Ajoute un élément à la fin |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 ou 1 selon l'ordre des codes Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparaison sans tenir compte de la casse |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Indique si le texte commence par Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Indique si le texte se termine par Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Répète le texte |
| `Fcc_STRREVERSE(Str Texto)` | Str | Inverse l'ordre des caractères |

## AKCONVERT

Conversions. [Contrat et limites (portugais)](../libraries/AKCONVERT.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Indique si le texte est un Int valide dans la base |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Texte vers Int en base 2 à 36, avec préfixe 0x, 0b ou 0o facultatif |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Indique si Double(Texte) est accepté |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int signé en base 2 à 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadécimal des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binaire des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Octal des 64 bits, complété par des zéros jusqu'à Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Indique si le texte est TRUE, FALSE, true, false, 1 ou 0 |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Texte vers Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE ou FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Indique si le Double est entier et tient dans Int |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Indique si l'Int tient dans Byte |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Indique si l'Int est un caractère Unicode |
| `Fcc_ISEXACT(Int Valor)` | Bool | Indique si l'Int tient dans Double sans perte |
| `Fcc_ROUNDINT(Double Valor)` | Int | Int le plus proche. Les demis s'éloignent de zéro |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Limite la valeur à l'intervalle |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Texte avec Digitos chiffres significatifs. Avec 0, le plus court qui restitue la valeur |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Les 64 bits IEEE 754 du Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double avec les 64 bits indiqués |

## AKFORMAT

Formatage. [Contrat et limites (portugais)](../libraries/AKFORMAT.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Nombre avec décimales fixes |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Notation scientifique |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int avec séparateur de milliers |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Nombre avec les séparateurs indiqués |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Pourcentage : 0.125 avec 1 décimale donne 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Montant exact, en centimes |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Aligne à droite en remplissant le début |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Aligne à gauche en remplissant la fin |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Centre le texte |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int avec zéros à gauche |

## AKTIME

Dates et heures. [Contrat et limites (portugais)](../libraries/AKTIME.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_NOW()` | Int | Instant actuel en secondes Unix |
| `Fcc_NOWMS()` | Int | Instant actuel en millisecondes Unix |
| `Fcc_MONOTONIC()` | Int | Horloge monotone en nanosecondes, pour mesurer des intervalles |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instant d'une date UTC |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Instant d'une date dans le fuseau local |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 est dimanche) ou yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Texte avec %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | Texte ISO 8601 en UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Indique si le texte est une date valide dans le format |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Instant d'un texte avec %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Différence en secondes |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Différence en jours calendaires UTC |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Ajoute des jours de 24 heures |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Ajoute des mois en UTC, le jour étant limité à la fin du mois |
| `Fcc_ISLEAP(Int Ano)` | Bool | Indique si l'année est bissextile |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Nombre de jours du mois |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Décalage du fuseau local par rapport à UTC, en secondes |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Suspend le programme |

## AKJSON

JSON. [Contrat et limites (portugais)](../libraries/AKJSON.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Document du texte, ou NULL s'il est invalide |
| `Fcc_JSONVALID(Str Texto)` | Bool | Indique si le texte est du JSON valide |
| `Fcc_JSONERR()` | Str | Ligne, colonne et motif du dernier échec |
| `Fcc_JSONSTR(Json Documento)` | Str | Texte JSON compact |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texte JSON indenté |
| `Fcc_JSONOBJECT()` | Json | Objet vide |
| `Fcc_JSONARRAY()` | Json | Tableau vide |
| `Fcc_JSONNULL()` | Json | Valeur null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valeur de texte |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valeur entière |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valeur réelle finie |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valeur booléenne |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array ou object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Indique si c'est null ou absent |
| `Fcc_JSONTEXT(Json Valor)` | Str | Contenu d'un texte |
| `Fcc_JSONINT(Json Valor)` | Int | Contenu d'un entier |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Contenu d'un nombre |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Contenu d'un booléen |
| `Fcc_JSONLEN(Json Valor)` | Int | Nombre d'éléments ou de propriétés |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Indique si la propriété existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copie de la propriété, ou NULL si elle n'existe pas |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copie de l'élément |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nom de la propriété à la position |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copie de la partie désignée par un chemin /nom/0 (RFC 6901), ou NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Crée ou modifie une propriété |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Supprime une propriété |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Ajoute un élément à la fin |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Remplace un élément |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Supprime un élément |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compare les valeurs. L'ordre des propriétés n'importe pas |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lit un document, ou NULL en cas d'échec |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Écrit le document avec indentation |

## AKCSV

Tableaux CSV. [Contrat et limites (portugais)](../libraries/AKCSV.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Table du texte, ou NULL s'il est invalide |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lit une table, ou NULL en cas d'échec |
| `Fcc_CSVERR()` | Str | Ligne et motif du dernier échec |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Table vide |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texte CSV, avec guillemets si nécessaire |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Écrit la table |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Nombre de lignes, sans l'en-tête |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Nombre de colonnes |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Ajoute une ligne vide |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texte de la cellule |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Modifie la cellule |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nom de la colonne |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Modifie le nom de la colonne |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position de la colonne portant ce nom, ou -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Cellule en Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Cellule en Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Colonne numérique en Vector, pour AKSTAT |

## AKSYS

Système d’exploitation. [Contrat et limites (portugais)](../libraries/AKSYS.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_OSNAME()` | Str | Nom du système d'exploitation |
| `Fcc_OSVERSION()` | Str | Version du noyau |
| `Fcc_OSARCH()` | Str | Architecture de la machine |
| `Fcc_HOSTNAME()` | Str | Nom de la machine |
| `Fcc_CPUCOUNT()` | Int | Processeurs actifs |
| `Fcc_PAGESIZE()` | Int | Octets d'une page mémoire |
| `Fcc_MEMTOTAL()` | Int | Octets de mémoire de la machine |
| `Fcc_MEMFREE()` | Int | Octets de mémoire disponibles |
| `Fcc_MEMUSED()` | Int | Octets de mémoire du programme |
| `Fcc_DISKFREE(Str Caminho)` | Int | Octets libres sur le disque du chemin, ou -1 |
| `Fcc_UPTIME()` | Int | Secondes depuis le démarrage de la machine |
| `Fcc_CPUTIME()` | Double | Secondes de processeur utilisées par le programme |
| `Fcc_PID()` | Int | Numéro du processus |
| `Fcc_PARENTPID()` | Int | Numéro du processus parent |
| `Fcc_USERID()` | Int | Numéro de l'utilisateur |
| `Fcc_PROGRAMPATH()` | Str | Chemin du programme |
| `Fcc_ARGCOUNT()` | Int | Nombre d'arguments, sans le nom du programme |
| `Fcc_ARG(Int Indice)` | Str | Argument à la position, à partir de 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Indique si la variable d'environnement existe |
| `Fcc_ENV(Str Nome)` | Str | Variable d'environnement, ou texte vide |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Modifie la variable seulement dans ce programme |
| `Fcc_CWD()` | Str | Dossier actuel |
| `Fcc_CHDIR(Str Caminho)` | Bool | Change le dossier actuel |
| `Fcc_SYSERR()` | Str | Motif du dernier échec |

## AKGEOMATH

Géométrie. [Contrat et limites (portugais)](../libraries/AKGEOMATH.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Degrés vers radians |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radians vers degrés |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Même angle entre -PI et PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Point du plan |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Point de l'espace |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distance entre points |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Milieu |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Angle entre deux vecteurs, de 0 à PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance à la droite passant par A et B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distance au segment de A à B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plan par trois points : normale unitaire et décalage |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distance au plan |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Intersection de la droite et du plan |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Indique si les vecteurs sont parallèles |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Intersection des droites AB et CD dans le plan |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Indique si les segments AB et CD se touchent |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Nombre d'intersections de la droite avec le cercle ou la sphère |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Intersections de la droite avec le cercle ou la sphère, une par ligne |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Aire du disque |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Longueur de la circonférence |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Aire du secteur circulaire |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Aire de l'ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Aire du trapèze |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Aire du triangle par ses côtés |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Aire du triangle par ses sommets |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Aire du polygone simple, un sommet par ligne |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Périmètre du polygone |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centre de gravité du polygone |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Indique si le point est dans le polygone ou sur le bord |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Surface de la sphère |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume de la sphère |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Surface totale du cylindre |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume du cylindre |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Surface totale du cône |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume du cône |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Surface du parallélépipède |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume du parallélépipède |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume de la pyramide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume du tétraèdre |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume du tore |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polaires vers cartésiennes |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartésiennes vers polaires |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Sphériques vers cartésiennes. L'angle polaire part de l'axe z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartésiennes vers sphériques |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cylindriques vers cartésiennes |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartésiennes vers cylindriques |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotation du plan |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotation autour de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotation autour de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotation autour de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotation autour d'un axe |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotation Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Échelle par axe |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformation 4x4 : matrice 3x3 puis translation |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Applique la transformation 2x2, 3x3 ou 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] de la rotation |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produit de quaternions : d'abord Q, puis P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Fait tourner le point |

## AKUNIT

Unités de mesure. [Contrat et limites (portugais)](../libraries/AKUNIT.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Convertit entre unités de même grandeur |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Indique si les unités mesurent la même grandeur |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Indique si l'unité est reconnue |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valeur de l'unité dans le SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unités de base du SI, comme m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motif de la dernière unité invalide |

## AKPHYS

Physique. [Contrat et limites (portugais)](../libraries/AKPHYS.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | Constante CODATA 2022 : c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g ou atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Position en mouvement uniformément accéléré |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Vitesse en mouvement uniformément accéléré |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Vitesse après le déplacement |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Portée du tir sans traînée |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Hauteur maximale du tir |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Durée de vol du tir |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] du tir |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Force résultante, ou poids avec la gravité |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Force de frottement |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Accélération sur le plan incliné |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Quantité de mouvement |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Force du ressort |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Traînée quadratique |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Vitesse limite |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Vitesses après le choc élastique |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Vitesse après le choc parfaitement inélastique |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Énergie cinétique |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Énergie potentielle de pesanteur |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Énergie élastique |
| `Fcc_MASSENERGY(Double Massa)` | Double | Énergie au repos |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Travail |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Puissance moyenne |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Force gravitationnelle |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Champ gravitationnel |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Énergie potentielle entre deux masses |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Accélération centripète |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Vitesse angulaire |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Période de l'oscillateur |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Période du pendule aux petites oscillations |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Pression dans le liquide |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Poussée d'Archimède |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Pression du gaz parfait |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Chaleur sensible |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Longueur après la dilatation |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Rendement maximal entre températures absolues |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Flux de chaleur |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Puissance rayonnée |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Vitesse quadratique moyenne |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Pression après la transformation adiabatique |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Travail du gaz dans la transformation isotherme |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Variation d'entropie |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Force électrique. Positive en répulsion |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Champ électrique |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Potentiel électrique |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Tension |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Puissance dissipée |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Résistance en série |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Résistance en parallèle |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Énergie du condensateur |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Capacité de plaques parallèles |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Tension du condensateur en charge |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Champ magnétique du fil droit |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Champ magnétique du solénoïde |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Force électromotrice induite |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Force sur la charge |
| `Fcc_PHOTON(Double Frequencia)` | Double | Énergie du photon |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Longueur d'onde |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Facteur de Lorentz |

## AKASTRO

Astronomie. [Contrat et limites (portugais)](../libraries/AKASTRO.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Paramètre gravitationnel : sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano ou netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masse |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Rayon moyen |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Demi-grand axe de l'orbite |
| `Fcc_PARALLAX(Double Segundos)` | Double | Distance en parsecs par la parallaxe en secondes d'arc |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Distance en parsecs par les magnitudes |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Magnitude absolue |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Vitesse radiale relativiste |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Période orbitale |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Vitesse de l'orbite circulaire |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Vitesse de libération |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Vitesse en un point de l'orbite |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Demi-grand axe par la période |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Plus petite distance |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Plus grande distance |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Période synodique |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Rayon de la sphère de Hill |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Limite de Roche du satellite rigide |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Rayon de Schwarzschild |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Anomalie excentrique |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Anomalie vraie |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Anomalie moyenne depuis le périastre |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Distance au foyer |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Deux variations de vitesse et la durée du transfert |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Position et vitesse à partir de [a, e, i, nœud, argument, anomalie] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Éléments orbitaux à partir de la position et de la vitesse |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Date julienne |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Temps sidéral moyen local en radians |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Équatoriales vers écliptiques J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Écliptiques vers équatoriales J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Équatoriales vers galactiques |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galactiques vers équatoriales |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimut, du nord vers l'est, et hauteur |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Ascension droite et déclinaison |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Séparation angulaire |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Ascension droite en radians |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Angle en radians. Le signe est celui des degrés |

## AKOPT

Optimisation. [Contrat et limites (portugais)](../libraries/AKOPT.md).

| Fonction | Retour | Description |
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

## AKODE

Équations différentielles. [Contrat et limites (portugais)](../libraries/AKODE.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par la méthode d'Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par la méthode d'Euler améliorée |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution en T1 par Runge-Kutta d'ordre 4 |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par la méthode d'Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par la méthode d'Euler améliorée |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Système par Runge-Kutta d'ordre 4 |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajectoire par Runge-Kutta : t et état sur chaque ligne |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Système à pas automatique (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Pas acceptés dans la dernière solution |
| `Fcc_ODEREFUSED()` | Int | Pas refaits par la dernière solution adaptative |

## AKFFT

Transformée de Fourier. [Contrat et limites (portugais)](../libraries/AKFFT.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spectre d'un signal réel de 4096 échantillons au plus |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spectre d'un signal complexe à deux colonnes |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Transformée inverse, avec deux colonnes |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Signal réel du spectre |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spectre par la définition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Amplitude de chaque fréquence |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase de chaque fréquence en radians |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Carré de l'amplitude divisé par N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Fréquence de chaque ligne du spectre |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Place la fréquence zéro au centre |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Valeur Complex de la fréquence |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Modifie la valeur de la fréquence |

## AKSIGNAL

Signaux et filtres. [Contrat et limites (portugais)](../libraries/AKSIGNAL.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde sinusoïdale |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde carrée |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde en dents de scie |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Onde triangulaire |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sinusoïde de fréquence croissante de F0 à F1 |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Échantillons d'une fonction du programme |
| `Fcc_PEAK(Vector Sinal)` | Double | Plus grande valeur absolue |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal de crête 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal de moyenne nulle |
| `Fcc_ENERGY(Vector Sinal)` | Double | Somme des carrés |
| `Fcc_RMS(Vector Sinal)` | Double | Racine de la moyenne des carrés |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Convolution complète |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Corrélation croisée complète. Le décalage 0 est à la position N de Y moins 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Fenêtre rect, hann, hamming ou blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtre FIR passe-bas |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | Filtre FIR passe-haut |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | Filtre FIR passe-bande |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Applique le filtre FIR |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Applique le filtre IIR |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Coefficients passe-bas du second ordre |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Coefficients passe-haut du second ordre |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Applique le filtre du second ordre |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Moyenne mobile centrée |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Médiane mobile centrée |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Nouveau nombre d'échantillons par interpolation linéaire |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Garde un échantillon sur Fator |

## AKPIXEL

Images. [Contrat et limites (portugais)](../libraries/AKPIXEL.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Couleur opaque 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Couleur avec transparence |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Canal de la couleur : 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Image remplie d'une couleur |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Copie indépendante |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Largeur |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Hauteur |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Couleur du pixel |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Modifie le pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Niveaux de gris (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Négatif |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Luminosité |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Contraste |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Noir et blanc |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Rognage |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Redimensionne avec interpolation ou moyenne de surface |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Redimensionne par le pixel le plus proche |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Tourne par quarts de tour dans le sens horaire |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Tourne de n'importe quel angle en radians, dans le sens horaire |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Miroir horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Miroir vertical |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Applique un noyau de dimensions impaires |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Flou gaussien |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Netteté |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Contours (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Canal en Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Image en niveaux de gris |
| `Fcc_IMGERR()` | Str | Motif du dernier échec |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Lit PNG, JPEG, BMP, PPM ou PGM, ou renvoie NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Écrit PNG, JPEG, BMP ou PPM, selon l'extension |

## AKQUALY

Tests et rapports de qualité. [Contrat et limites (portugais)](../libraries/AKQUALY.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Crée une suite indépendante |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Enregistre un cas et renvoie la condition |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Exécute un callback Bool et enregistre le résultat |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Exécute la préparation, le test et le nettoyage |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Enregistre un cas ignoré avec sa raison |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Nombre de cas enregistrés |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Nombre de cas réussis |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Nombre de cas échoués |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Nombre de cas ignorés |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zéro avec un succès et aucun échec, sinon un |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Durée totale en nanosecondes |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compare exactement des entiers |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Vérifie l’inégalité des entiers |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compare exactement des textes |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Vérifie l’inégalité des textes |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Vérifie une condition vraie |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Vérifie une condition fausse |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compare des valeurs finies avec une tolérance absolue |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Vérifie si un texte contient une sous-chaîne |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Écrit le rapport JSON de manière atomique |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Écrit le rapport JUnit XML de manière atomique |
| `Fcc_QUALYERR()` | Str | Motif du dernier échec d’écriture |

## AKREGEX

Expressions régulières. [Contrat et limites (portugais)](../libraries/AKREGEX.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Indique si l'expression est valide |
| `Fcc_REGEXERR()` | Str | Position et motif de la dernière expression invalide |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Indique si l'expression apparaît dans le texte |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Indique si l'expression décrit tout le texte |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position de la première occurrence, ou -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Occurrence entière et ses groupes, ou NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Toutes les occurrences |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Remplace les occurrences. $1 est le premier groupe et $$ un signe dollar |

## AKCRYPTO

Cryptographie. [Contrat et limites (portugais)](../libraries/AKCRYPTO.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 du texte, en hexadécimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 du texte, en hexadécimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 d'octets en hexadécimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 d'un fichier, ou texte vide en cas d'échec |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Octets aléatoires sûrs, en hexadécimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Clé dérivée avec PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Clé dérivée avec scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Clé dérivée avec HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM avec nonce aléatoire : nonce, données et authentification en hexadécimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Indique si la clé, les données et le contexte concordent |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texte original. Arrête le programme si l'authentification échoue |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compare des empreintes en temps constant |
| `Fcc_CRYPTOERR()` | Str | Motif du dernier échec |

## AKDB

Bases de données. [Contrat et limites (portugais)](../libraries/AKDB.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Ouvre sqlite, postgresql, mysql, mariadb, mongodb ou redis. NULL en cas d'échec |
| `Fcc_DBCLOSE(Database Banco)` | Void | Ferme la connexion et annule la transaction ouverte |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Indique si le client de la base est installé |
| `Fcc_DBERR()` | Str | Motif du dernier échec |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Exécute une commande SQL et renvoie les lignes modifiées, ou -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Exécute une requête SQL, ou renvoie NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Commande MongoDB en objet ou Redis en tableau, ou NULL en cas d'échec |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Démarre une transaction |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Valide la transaction |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Annule la transaction |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Nombre de lignes |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Nombre de colonnes |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nom de la colonne |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position de la colonne portant ce nom, ou -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Indique si la cellule est NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Cellule en texte |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Cellule entière |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Cellule numérique |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Tableau avec un objet par ligne |

## AKNET

Réseau et HTTP. [Contrat et limites (portugais)](../libraries/AKNET.md).

| Fonction | Retour | Description |
|---|---|---|
| `Fcc_NETERR()` | Str | Motif du dernier échec |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Se connecte en IPv4 ou IPv6, ou renvoie NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Ouvre un serveur. Le port 0 en choisit un libre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Attend un client, ou renvoie NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envoie tout le texte |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Reçoit ce qui est arrivé. Texte vide à la fin ou en cas d'échec |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Reçoit une ligne sans sa fin de ligne |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envoie les premiers octets du tableau Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Reçoit des octets dans le tableau Int. Renvoie le nombre, 0 à la fin ou -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Indique si l'autre côté a terminé |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Modifie le délai limite |
| `Fcc_NETPORT(Socket Socket)` | Int | Port local |
| `Fcc_NETPEER(Socket Socket)` | Str | Adresse et port de l'autre côté |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Ferme le socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Ouvre un socket UDP. Le port 0 en choisit un libre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envoie un datagramme |
| `Fcc_UDPRECV(Socket Socket)` | Str | Reçoit un datagramme. Fcc_NETERR est vide sans échec et Fcc_NETPEER contient l'expéditeur |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Adresses du nom, ou NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Indique si c'est une adresse IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Indique si c'est une adresse IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Requête HTTP ou HTTPS, ou NULL en cas d'échec |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sans en-têtes propres |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code de la réponse |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Octets du corps |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Corps en texte |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Corps en Json, ou NULL s'il est invalide |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | En-tête de la réponse, ou texte vide |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Écrit le corps, même binaire |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Taille maximale des prochaines réponses. La valeur initiale est 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirections suivies dans les prochaines requêtes. La valeur initiale est 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Fichier PEM des autorités acceptées, ou vide pour celles du système |
| `Fcc_URLENCODE(Str Texto)` | Str | Texte encodé pour une URL |
