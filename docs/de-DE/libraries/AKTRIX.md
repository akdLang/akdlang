# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix und Vector mit Double-Werten, bis zu 8.192 Elemente pro Objekt und insgesamt 64 MiB.

[Ausführbares Beispiel](../../../examples/matrizes.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrixprodukt: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Summe: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Differenz: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante einer quadratischen Matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse einer regulären quadratischen Matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transponierte: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n-Einheitsmatrix: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Spur einer quadratischen Matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Lösung von Ax=b nach Gauß mit partieller Pivotisierung. Verfügbar in AKTRIX oder AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Skalarprodukt gleich langer Vektoren: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Kreuzprodukt zweier Vektoren mit 3 Elementen: Vector |
| `Fcc_NORM(Vector)` | Double | Euklidische Norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Anzahl der Zeilen: Int |
| `Fcc_COLS(Matrix)` | Int | Anzahl der Spalten: Int |
| `Fcc_LEN(Vector)` | Int | Größe: Int. Nimmt auch ein numerisches Array ohne Bibliothek und liefert die Gesamtzahl der Elemente |

## Durchgerechnete Beispiele

### Fcc_MATMUL

$$
\begin{gathered}
(AB)_{ij}=\sum_{k=1}^{p}a_{ik}b_{kj}\\
\begin{pmatrix}1&2\\3&4\end{pmatrix}\begin{pmatrix}5&6\\7&8\end{pmatrix}=\begin{pmatrix}19&22\\43&50\end{pmatrix}
\end{gathered}
$$

- **Definitionsbereich im Beispiel:** Die Spaltenzahl von A muss gleich der Zeilenzahl von B sein.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Beide Matrizen müssen dieselben Dimensionen haben; die Operation erfolgt elementweise.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Beide Matrizen müssen dieselben Dimensionen haben; die Operation erfolgt elementweise.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Die Matrix muss quadratisch sein; das Beispiel verwendet endliche Einträge.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** A muss quadratisch und invertierbar sein. Die zurückgegebene Inverse ist eine numerische Näherung in Double.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Zeilen und Spalten werden vertauscht; eine quadratische Matrix ist nicht erforderlich.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Die Ordnung n ist eine positive ganze Zahl; die Elementgrenze der Matrix ist zu beachten.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Die Matrix muss quadratisch sein; das Beispiel verwendet endliche Einträge.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** A ist quadratisch und invertierbar; b hat einen Eintrag pro Zeile. Das Beispiel hat eine eindeutige Lösung.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Beide Vektoren haben dieselbe Länge; das Ergebnis ist ein Skalar.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Beide Vektoren müssen genau drei Elemente haben; das Ergebnis ist ein Vektor.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Das Beispiel verwendet einen reellen Vektor mit endlichen Einträgen; die euklidische Norm ist nicht negativ.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Die Matrix hat zwei Zeilen und drei Spalten; die Funktion gibt die Zeilenzahl zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Die Matrix hat zwei Zeilen und drei Spalten; die Funktion gibt die Spaltenzahl zurück.

Erwartete Ausgabe:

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

- **Definitionsbereich im Beispiel:** Das Beispiel verwendet einen Vektor; das Ergebnis ist die Elementanzahl, nicht die euklidische Norm.

Erwartete Ausgabe:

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
