# AKTRIX

[🇺🇸 English](AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix and Vector of Double, with up to 8,192 elements per object and 64 MiB combined.

[Executable example](../../../examples/matrizes.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrix product: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Sum: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Difference: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinant of a square matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse of a non-singular square matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transpose: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n identity: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Trace of a square matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solution of Ax=b by Gauss with partial pivoting. Available in AKTRIX or AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Dot product of vectors of the same size: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Cross product of two vectors of 3 elements: Vector |
| `Fcc_NORM(Vector)` | Double | Euclidean norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Number of rows: Int |
| `Fcc_COLS(Matrix)` | Int | Number of columns: Int |
| `Fcc_LEN(Vector)` | Int | Size: Int. Also accepts a numeric array, without a library, and returns the total of elements |

## Worked examples

### Fcc_MATMUL

$$
\begin{gathered}
(AB)_{ij}=\sum_{k=1}^{p}a_{ik}b_{kj}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}
\end{gathered}
$$

- **Domain in the example:** The number of columns in A must equal the number of rows in B.

Expected output:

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

- **Domain in the example:** Both matrices must have the same dimensions; the operation is elementwise.

Expected output:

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

- **Domain in the example:** Both matrices must have the same dimensions; the operation is elementwise.

Expected output:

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

- **Domain in the example:** The matrix must be square; the example uses finite entries.

Expected output:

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

- **Domain in the example:** A must be square and nonsingular. The returned inverse is a numerical approximation in Double.

Expected output:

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

- **Domain in the example:** Rows and columns are exchanged; a square matrix is not required.

Expected output:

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

- **Domain in the example:** The order n is a positive integer, subject to the matrix element limit.

Expected output:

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

- **Domain in the example:** The matrix must be square; the example uses finite entries.

Expected output:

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

- **Domain in the example:** A is square and nonsingular; b has one entry per row. The example has a unique solution.

Expected output:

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

- **Domain in the example:** Both vectors have the same length; the result is a scalar.

Expected output:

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

- **Domain in the example:** Both vectors must have exactly three elements; the result is a vector.

Expected output:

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

- **Domain in the example:** The example uses a real vector with finite entries; the Euclidean norm is nonnegative.

Expected output:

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

- **Domain in the example:** The matrix has two rows and three columns; the function returns its row count.

Expected output:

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

- **Domain in the example:** The matrix has two rows and three columns; the function returns its column count.

Expected output:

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

- **Domain in the example:** The example uses a vector; the result is the number of elements, not the Euclidean norm.

Expected output:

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
