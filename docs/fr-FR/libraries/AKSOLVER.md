# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](AKSOLVER.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

Racines de fonctions et systèmes linéaires et non linéaires. Le contrat de chaque méthode se trouve dans [AKSOLVER.md](../../../AKSOLVER.md) (document original).

[Exemple exécutable](../../../examples/gauss.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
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
<!-- fim -->

## Exemples résolus

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Déterminant calculé à partir d’une factorisation intacte renvoyée par Fcc_LU ; s est le nombre d’échanges de lignes. La permutation impaire donne un signe négatif. Les matrices singulières ou numériquement singulières échouent à la factorisation ; un déterminant hors plage ou des facteurs modifiés provoquent une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_FMTFIXED(Fcc_LUDET(Fcc_LU($VT_A)), 6) \L;
    ret 0;
::EFcc
```
```output
-6.000000
```

### Fcc_LUSOLVE

$$
\begin{gathered}PA=LU,\quad Ly=Pb,\quad Ux=y\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ b=\begin{pmatrix}4\\11\end{pmatrix}\\x=\begin{pmatrix}1\\2\end{pmatrix},\quad Ax=b\end{gathered}
$$

Réutilisez un objet de factorisation Fcc_LU authentique et intact, avec un second membre fini de taille compatible. La matrice d’origine est conservée en interne ; le résidu de la solution est vérifié. Un petit résidu ne garantit pas la précision d’un système mal conditionné.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_LUSOLVE(Fcc_LU($VT_A), $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_JACOBI

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,7/3)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Toutes les nouvelles composantes utilisent l’itération précédente. A doit être carrée (ordre 1–90), avec une diagonale numériquement sûre ; les tailles des vecteurs doivent correspondre. Tolérance finie positive et nombre maximal d’itérations positif. La dominance diagonale stricte suffit à la convergence sans être nécessaire. Un échec de convergence provoque une erreur, pas une solution partielle.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_JACOBI($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_GAUSSSEIDEL

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,11/6)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Met à jour les composantes dans l’ordre, en réutilisant immédiatement les nouvelles valeurs. Mêmes dimensions, exigences de diagonale et contraintes de tolérance que Jacobi. La convergence dépend de A et de l’ordre ; le résidu et la variation sont vérifiés, sauf si un résidu calculé exactement nul suffit.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_GAUSSSEIDEL($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_LU

$$
\begin{gathered}PA=LU,\quad A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ P=\begin{pmatrix}0&1\\1&0\end{pmatrix}\\L=I_2,\quad U=\begin{pmatrix}3&4\\0&2\end{pmatrix},\quad p=(1,0)\\F=\begin{pmatrix}3&4&1\\0&2&0\end{pmatrix}\end{gathered}
$$

Le pivotage partiel renvoie n par n+1 cellules (ordre 1–90). Les termes inférieurs stockent L sans sa diagonale unitaire ; la diagonale et les termes supérieurs stockent U ; la dernière colonne contient les indices de permutation à partir de zéro. La factorisation porte des métadonnées privées : ne la modifiez ni ne la reconstruisez. Les pivots singuliers ou peu sûrs provoquent une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_LU($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[3, 4, 1], [0, 2, 0]]
```

### Fcc_RANK

$$
\begin{gathered}\operatorname{rank}(A)=\#\{\text{pivots}\}\\A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix},\quad R_2=2R_1\\\operatorname{rank}(A)=1\end{gathered}
$$

Le rang numérique est le nombre de pivots acceptés, pas nécessairement le rang algébrique exact près du seuil relatif. Matrice finie, éventuellement rectangulaire, de 8192 éléments au maximum. Un petit pivot non nul peut être écarté.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RANK($VT_A) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RREF

$$
\begin{gathered}A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}\\R_2\gets R_2-2R_1\quad\Longrightarrow\quad\operatorname{rref}(A)=\begin{pmatrix}1&2&3\\0&0&0\end{pmatrix}\end{gathered}
$$

La forme échelonnée réduite conserve les dimensions de la matrice, avec pivotage partiel et seuil numérique relatif. Matrices finies rectangulaires de 8192 éléments au maximum. Près du seuil, le rang numérique et l’idempotence peuvent manquer de fiabilité.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RREF($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[1, 2, 3], [0, 0, 0]]
```

### Fcc_GAUSSJORDAN

$$
\begin{gathered}[A\mid b]=\left(\begin{array}{cc|c}0&2&4\\3&4&11\end{array}\right)\\\operatorname{rref}([A\mid b])=\left(\begin{array}{cc|c}1&0&1\\0&1&2\end{array}\right),\quad x=(1,2)^T\end{gathered}
$$

Réduit un système augmenté pour obtenir sa solution unique. A peut être rectangulaire (8192 éléments au maximum) ; b doit correspondre à ses lignes. Les systèmes incompatibles ou indéterminés et les résultats numériquement peu sûrs provoquent une erreur. Un petit résidu seul ne borne pas l’erreur.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_GAUSSJORDAN($VT_A, $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_NEWTONSYSTEM

$$
\begin{gathered}J(x_k)\Delta_k=-F(x_k),\quad x_{k+1}=x_k+\Delta_k\\F(x,y)=\begin{pmatrix}x^2+y^2-25\\x-y-1\end{pmatrix}\\F(4,3)=(0,0)^T,\quad x_0=(3,2)^T\end{gathered}
$$

Newton résout un système linéaire avec une jacobienne estimée numériquement (sans inversion explicite). Un nom littéral désigne une fonction de rappel Vector(Vector) déterministe de taille compatible (1–90) ; tolérance finie positive et limite positive d’itérations. Le point initial importe ; aucune garantie d’une racine unique. Normalisez les équations d’unités différentes.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Vector Fcc_SYSTEM(Vector $VT_X) ::
    Vector $VT_F[2];
    $VT_F[0] = $VT_X[0]*$VT_X[0] + $VT_X[1]*$VT_X[1] - 25;
    $VT_F[1] = $VT_X[0] - $VT_X[1] - 1;
    ret $VT_F;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X0[2] = {3,2};
    Vector $VT_X = Fcc_NEWTONSYSTEM("Fcc_SYSTEM", $VT_X0, 1e-12, 100);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
4.000000 3.000000
```

### Fcc_NEWTON

$$
\begin{gathered}D_hf(x)\approx\frac{f(x+h)-f(x-h)}{2h},\quad x_{k+1}=x_k-\frac{f(x_k)}{D_hf(x_k)}\\f(x)=x^2-2,\quad x_0=1,\quad x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Newton utilise une dérivée numérique centrée (distance réelle entre les points représentables) d’une fonction de rappel Double(Double) déterministe désignée par un nom littéral. Tolérance finie positive et 1 à 100 000 itérations. La fonction doit être suffisamment régulière près de la racine et les évaluations sûres ; le calcul peut échouer ou converger vers une autre racine. Résultat arrondi à six décimales.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NEWTON("Fcc_F", 1, 1e-12, 50), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_BISECTION

$$
\begin{gathered}f(a_k)f(b_k)<0,\quad m_k=a_k+(b_k-a_k)/2\\f(x)=x^2-2,\quad [a_0,b_0]=[0,2],\quad m_0=1\\{}[a_1,b_1]=[1,2],\quad m_k\to\sqrt2\approx1.414214\end{gathered}
$$

Choisit à chaque itération la moitié contenant un changement de signe, ou renvoie un zéro calculé exact. Fonction Double(Double) désignée par un nom littéral, bornes finies ordonnées, fonction continue et tolérance finie positive ; limite de 1 à 100 000 itérations. Un changement de signe à une discontinuité ne prouve pas une racine. Les signes sont comparés sans multiplication.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_SECANT

$$
\begin{gathered}x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}\\f(x)=x^2-2,\quad x_0=0,\ x_1=2,\ x_2=1\\x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Estime la pente à partir de deux points distincts, sans exiger de changement de signe. Fonction Double(Double) désignée par un nom littéral, points initiaux finis, tolérance finie positive et 1 à 100 000 itérations. Peut sortir de l’intervalle ; une pente mal conditionnée, la non-convergence ou des évaluations invalides provoquent une erreur.

Sortie attendue :

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```
