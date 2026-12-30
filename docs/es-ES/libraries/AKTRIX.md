# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix y Vector de Double, con hasta 8.192 elementos por objeto y 64 MiB sumados.

[Ejemplo ejecutable](../../../examples/matrizes.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Producto de matrices: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Suma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Resta: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de una matriz cuadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de una matriz cuadrada no singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Traspuesta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidad n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traza de una matriz cuadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solución de Ax=b por Gauss con pivoteo parcial. Disponible en AKTRIX o AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Producto escalar de vectores del mismo tamaño: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Producto vectorial de dos vectores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Número de filas: Int |
| `Fcc_COLS(Matrix)` | Int | Número de columnas: Int |
| `Fcc_LEN(Vector)` | Int | Tamaño: Int. También acepta un array numérico, sin biblioteca, y devuelve el total de elementos |
<!-- fim -->

## Ejemplos resueltos

### Fcc_MATMUL

$$
\begin{gathered}
(AB)_{ij}=\sum_{k=1}^{p}a_{ik}b_{kj}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}
\end{gathered}
$$

- **Dominio del ejemplo:** El número de columnas de A debe ser igual al número de filas de B.

Salida esperada:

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

- **Dominio del ejemplo:** Ambas matrices deben tener las mismas dimensiones; la operación se realiza elemento a elemento.

Salida esperada:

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

- **Dominio del ejemplo:** Ambas matrices deben tener las mismas dimensiones; la operación se realiza elemento a elemento.

Salida esperada:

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

- **Dominio del ejemplo:** La matriz debe ser cuadrada; el ejemplo utiliza elementos finitos.

Salida esperada:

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

- **Dominio del ejemplo:** A debe ser cuadrada y no singular. La inversa devuelta es una aproximación numérica en Double.

Salida esperada:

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

- **Dominio del ejemplo:** Se intercambian filas y columnas; no es necesario que la matriz sea cuadrada.

Salida esperada:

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

- **Dominio del ejemplo:** El orden n es un entero positivo, sujeto al límite de elementos de la matriz.

Salida esperada:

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

- **Dominio del ejemplo:** La matriz debe ser cuadrada; el ejemplo utiliza elementos finitos.

Salida esperada:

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

- **Dominio del ejemplo:** A es cuadrada y no singular; b tiene un elemento por fila. El ejemplo tiene una solución única.

Salida esperada:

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

- **Dominio del ejemplo:** Ambos vectores tienen la misma longitud; el resultado es un escalar.

Salida esperada:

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

- **Dominio del ejemplo:** Ambos vectores deben tener exactamente tres elementos; el resultado es un vector.

Salida esperada:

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

- **Dominio del ejemplo:** El ejemplo utiliza un vector real con elementos finitos; la norma euclídea es no negativa.

Salida esperada:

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

- **Dominio del ejemplo:** La matriz tiene dos filas y tres columnas; la función devuelve el número de filas.

Salida esperada:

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

- **Dominio del ejemplo:** La matriz tiene dos filas y tres columnas; la función devuelve el número de columnas.

Salida esperada:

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

- **Dominio del ejemplo:** El ejemplo utiliza un vector; el resultado es el número de elementos, no la norma euclídea.

Salida esperada:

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
