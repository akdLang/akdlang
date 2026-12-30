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

## Exemples résolus

### Fcc_MATMUL

$$
\begin{gathered}
(AB)_{ij}=\sum_{k=1}^{p}a_{ik}b_{kj}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** Le nombre de colonnes de A doit être égal au nombre de lignes de B.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Matrix $VT_B[2][2] = {{5, 6}, {7, 8}};
    Psh >> Fcc_MATMUL($VT_A, $VT_B) \L;
    ret 0;
::EFcc
```
```output
[[19, 22], [43, 50]]
```

### Fcc_MATADD

$$
\begin{gathered}
(A+B)_{ij}=a_{ij}+b_{ij}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}+\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}6&8\\10&12\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** Les deux matrices doivent avoir les mêmes dimensions ; l’opération s’effectue élément par élément.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Matrix $VT_B[2][2] = {{5, 6}, {7, 8}};
    Psh >> Fcc_MATADD($VT_A, $VT_B) \L;
    ret 0;
::EFcc
```
```output
[[6, 8], [10, 12]]
```

### Fcc_MATSUB

$$
\begin{gathered}
(A-B)_{ij}=a_{ij}-b_{ij}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}-\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}-4&-4\\-4&-4\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** Les deux matrices doivent avoir les mêmes dimensions ; l’opération s’effectue élément par élément.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Matrix $VT_B[2][2] = {{5, 6}, {7, 8}};
    Psh >> Fcc_MATSUB($VT_A, $VT_B) \L;
    ret 0;
::EFcc
```
```output
[[-4, -4], [-4, -4]]
```

### Fcc_DET

$$
\begin{gathered}
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc\\
\det A=1\cdot4-2\cdot3=-2
\end{gathered}
$$

- **Domaine de l’exemple:** La matrice doit être carrée ; l’exemple utilise des coefficients finis.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Psh >> Fcc_FMTFIXED(Fcc_DET($VT_A), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_INV

$$
\begin{gathered}
AA^{-1}=A^{-1}A=I,\quad \det A\ne0\\
\begin{pmatrix}2&0\\0&4\end{pmatrix}^{-1}=\begin{pmatrix}1/2&0\\0&1/4\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** A doit être carrée et inversible. L’inverse retournée est une approximation numérique en Double.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{2, 0}, {0, 4}};
    Psh >> Fcc_INV($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[0.5, 0], [0, 0.25]]
```

### Fcc_TRANSPOSE

$$
\begin{gathered}
(A^{\mathsf T})_{ij}=a_{ji}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}^{\mathsf T}=\begin{pmatrix}1&3\\2&4\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** Les lignes et les colonnes sont permutées ; la matrice n’a pas besoin d’être carrée.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Psh >> Fcc_TRANSPOSE($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[1, 3], [2, 4]]
```

### Fcc_IDENTITY

$$
\begin{gathered}
(I_n)_{ij}=\begin{cases}1&i=j\\0&i\ne j\end{cases}\\
I_2=\begin{pmatrix}1&0\\0&1\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** L’ordre n est un entier positif, soumis à la limite du nombre d’éléments de la matrice.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_IDENTITY(2) \L;
    ret 0;
::EFcc
```
```output
[[1, 0], [0, 1]]
```

### Fcc_TRACE

$$
\begin{gathered}
\operatorname{tr}(A)=\sum_{i=1}^n a_{ii}\\
\operatorname{tr}(A)=1+4=5
\end{gathered}
$$

- **Domaine de l’exemple:** La matrice doit être carrée ; l’exemple utilise des coefficients finis.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Psh >> Fcc_FMTFIXED(Fcc_TRACE($VT_A), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_SOLVE

$$
\begin{gathered}
Ax=b,\quad x=A^{-1}b\quad(\det A\ne0)\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}1\\2\end{pmatrix}=\begin{pmatrix}5\\11\end{pmatrix}
\end{gathered}
$$

- **Domaine de l’exemple:** A est carrée et inversible ; b contient un élément par ligne. L’exemple admet une solution unique.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Vector $VT_B[2] = {5, 11};
    Psh >> Fcc_SOLVE($VT_A, $VT_B) \L;
    ret 0;
::EFcc
```
```output
[1, 2]
```

### Fcc_DOT

$$
\begin{gathered}
x\cdot y=\sum_{i=1}^{n}x_iy_i\\
1\cdot4+2\cdot5+3\cdot6=32
\end{gathered}
$$

- **Domaine de l’exemple:** Les deux vecteurs ont la même longueur ; le résultat est un scalaire.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {4, 5, 6};
    Psh >> Fcc_FMTFIXED(Fcc_DOT($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
32.000000
```

### Fcc_CROSS

$$
\begin{gathered}
x\times y=(x_2y_3-x_3y_2,\ x_3y_1-x_1y_3,\ x_1y_2-x_2y_1)\\
(1,2,3)\times(4,5,6)=(-3,6,-3)
\end{gathered}
$$

- **Domaine de l’exemple:** Les deux vecteurs doivent avoir exactement trois éléments ; le résultat est un vecteur.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {4, 5, 6};
    Psh >> Fcc_CROSS($VT_X, $VT_Y) \L;
    ret 0;
::EFcc
```
```output
[-3, 6, -3]
```

### Fcc_NORM

$$
\begin{gathered}
\|x\|_2=\sqrt{\sum_{i=1}^n x_i^2}\\
\|(3,4)\|_2=\sqrt{9+16}=5
\end{gathered}
$$

- **Domaine de l’exemple:** L’exemple utilise un vecteur réel à coefficients finis ; la norme euclidienne est positive ou nulle.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {3, 4};
    Psh >> Fcc_FMTFIXED(Fcc_NORM($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ROWS

$$
\begin{gathered}
A\in\mathbb R^{m\times n}\implies \operatorname{rows}(A)=m\\
\operatorname{rows}\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}=2
\end{gathered}
$$

- **Domaine de l’exemple:** La matrice possède deux lignes et trois colonnes ; la fonction retourne le nombre de lignes.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1, 2, 3}, {4, 5, 6}};
    Psh >> Fcc_ROWS($VT_A) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_COLS

$$
\begin{gathered}
A\in\mathbb R^{m\times n}\implies \operatorname{cols}(A)=n\\
\operatorname{cols}\begin{pmatrix}1&2&3\\4&5&6\end{pmatrix}=3
\end{gathered}
$$

- **Domaine de l’exemple:** La matrice possède deux lignes et trois colonnes ; la fonction retourne le nombre de colonnes.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1, 2, 3}, {4, 5, 6}};
    Psh >> Fcc_COLS($VT_A) \L;
    ret 0;
::EFcc
```
```output
3
```

### Fcc_LEN

$$
\begin{gathered}
x=(x_1,\ldots,x_n)\implies\operatorname{len}(x)=n\\
\operatorname{len}(1,2,3)=3
\end{gathered}
$$

- **Domaine de l’exemple:** L’exemple utilise un vecteur ; le résultat est le nombre d’éléments, et non la norme euclidienne.

Sortie attendue:

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_LEN($VT_X) \L;
    ret 0;
::EFcc
```
```output
3
```
