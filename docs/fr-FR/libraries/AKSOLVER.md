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
