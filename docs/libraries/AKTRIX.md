# AKTRIX

[🇺🇸 English](../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](AKTRIX.md) · [🇪🇸 Español](../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKTRIX.md)

Matrix e Vector de Double, com até 8.192 elementos por objeto e 64 MiB somados.

[Exemplo executável](../../examples/matrizes.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Produto matricial: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Soma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Subtração: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de matriz quadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de matriz quadrada não singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transposta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidade n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traço de matriz quadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solução de Ax=b por Gauss com pivotamento parcial. Disponível em AKTRIX ou AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Produto escalar de vetores de mesmo tamanho: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Produto vetorial de dois vetores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Dimensões: Int |
| `Fcc_COLS(Matrix)` | Int | Dimensões: Int |
| `Fcc_LEN(Vector)` | Int | Tamanho: Int. Também aceita um array numérico, sem biblioteca, e devolve o total de elementos |
<!-- fim -->

## Exemplos resolvidos

### Fcc_MATMUL

$$
\begin{gathered}
(AB)_{ij}=\sum_{k=1}^{p}a_{ik}b_{kj}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}
\end{gathered}
$$

- **Domínio no exemplo:** O número de colunas de A deve ser igual ao número de linhas de B.

Saída esperada:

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

- **Domínio no exemplo:** As duas matrizes devem ter as mesmas dimensões; a operação é elemento a elemento.

Saída esperada:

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

- **Domínio no exemplo:** As duas matrizes devem ter as mesmas dimensões; a operação é elemento a elemento.

Saída esperada:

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

- **Domínio no exemplo:** A matriz deve ser quadrada; o exemplo utiliza elementos finitos.

Saída esperada:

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

- **Domínio no exemplo:** A deve ser quadrada e não singular. A inversa retornada é uma aproximação numérica em Double.

Saída esperada:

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

- **Domínio no exemplo:** Linhas e colunas são trocadas; não é necessário que a matriz seja quadrada.

Saída esperada:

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

- **Domínio no exemplo:** A ordem n é um inteiro positivo, sujeito ao limite de elementos da matriz.

Saída esperada:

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

- **Domínio no exemplo:** A matriz deve ser quadrada; o exemplo utiliza elementos finitos.

Saída esperada:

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

- **Domínio no exemplo:** A é quadrada e não singular; b tem um elemento por linha. O exemplo tem solução única.

Saída esperada:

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

- **Domínio no exemplo:** Os dois vetores têm o mesmo comprimento; o resultado é um escalar.

Saída esperada:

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

- **Domínio no exemplo:** Os dois vetores devem ter exatamente três elementos; o resultado é um vetor.

Saída esperada:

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

- **Domínio no exemplo:** O exemplo utiliza um vetor real com elementos finitos; a norma euclidiana é não negativa.

Saída esperada:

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

- **Domínio no exemplo:** A matriz tem duas linhas e três colunas; a função retorna o número de linhas.

Saída esperada:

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

- **Domínio no exemplo:** A matriz tem duas linhas e três colunas; a função retorna o número de colunas.

Saída esperada:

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

- **Domínio no exemplo:** O exemplo utiliza um vetor; o resultado é a quantidade de elementos, não a norma euclidiana.

Saída esperada:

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
