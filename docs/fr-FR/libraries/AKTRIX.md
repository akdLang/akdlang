# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix et Vector de Double, avec jusqu’à 8 192 éléments par objet et 64 Mio cumulés.

[Exemple exécutable](../../../examples/matrizes.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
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
<!-- fim -->
