# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

Raíces de funciones y sistemas lineales y no lineales. El contrato de cada método está en [AKSOLVER.md](../../../AKSOLVER.md) (documento original).

[Ejemplo ejecutable](../../../examples/gauss.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcula el determinante a partir de Fcc_LU, con el signo de las permutaciones. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Resuelve Ax=b reutilizando la matriz de factores devuelta por Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resuelve Ax=B por Jacobi desde X0. Exige tolerancia positiva finita, MaxIter positivo y diagonal segura. Comprueba el residuo en Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resuelve Ax=B por Gauss-Seidel secuencial desde X0. Exige tolerancia positiva finita, MaxIter positivo y diagonal segura. Comprueba el residuo en Double. |
| `Fcc_LU(Matrix)` | Matrix | Factoriza PA=LU con pivoteo parcial. La última columna guarda la permutación. |
| `Fcc_RANK(Matrix)` | Int | Rango numérico con corte relativo por columna. |
| `Fcc_RREF(Matrix)` | Matrix | Forma escalonada reducida de una matriz cuadrada o rectangular. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Resuelve Ax=b por Gauss-Jordan con pivoteo parcial y solución única. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariable con nombre literal de una función Vector(Vector), jacobiana centrada y tolerancia absoluta por ecuación. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson con función Double(Double), tolerancia y límite de iteraciones |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisección con función Double(Double), tolerancia y límite de iteraciones |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secante con función Double(Double), dos estimaciones, tolerancia y límite de iteraciones |
<!-- fim -->

## Ejemplos resueltos

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Determinante a partir de una factorización sin modificar devuelta por Fcc_LU; s es el número de intercambios de filas. La permutación impar produce signo negativo. Las matrices singulares o numéricamente singulares fallan al factorizarse; un determinante fuera de rango o factores modificados provocan un error.

Salida esperada:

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

Reutilice un objeto de factorización Fcc_LU auténtico y sin modificar con un término independiente finito de longitud compatible. La matriz original se conserva internamente; se comprueba el residuo de la solución. Un residuo pequeño no garantiza precisión en sistemas mal condicionados.

Salida esperada:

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

Todos los componentes nuevos usan la iteración anterior. A debe ser cuadrada (orden 1–90), con diagonal numéricamente segura; los vectores deben coincidir en tamaño. Tolerancia finita positiva y límite de iteraciones positivo. La dominancia diagonal estricta es suficiente, no necesaria. Si no converge, se produce un error, no una solución parcial.

Salida esperada:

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

Actualiza los componentes en orden y reutiliza inmediatamente los nuevos valores. Mismas dimensiones, requisitos de diagonal y restricciones de tolerancia que Jacobi. La convergencia depende de A y del orden; se comprueban residuo y variación, salvo que baste un residuo calculado exactamente nulo.

Salida esperada:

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

El pivoteo parcial devuelve n por n+1 celdas (orden 1–90). Las entradas inferiores almacenan L sin la diagonal unitaria; la diagonal y las superiores almacenan U; la última columna contiene índices de permutación desde cero. La factorización contiene metadatos privados; no la modifique ni reconstruya. Los pivotes singulares o inseguros provocan un error.

Salida esperada:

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

El rango numérico es el número de pivotes aceptados, no necesariamente el rango algebraico exacto cerca del umbral relativo. Matriz finita, incluso rectangular, de hasta 8192 elementos. Se puede descartar un pivote pequeño no nulo.

Salida esperada:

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

La forma escalonada reducida conserva la forma de la matriz, con pivoteo parcial y umbral numérico relativo. Matrices finitas rectangulares de hasta 8192 elementos. Cerca del umbral, el rango numérico y la idempotencia pueden no ser fiables.

Salida esperada:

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

Reduce un sistema aumentado para obtener su solución única. A puede ser rectangular con hasta 8192 elementos; b debe corresponder a sus filas. Los sistemas incompatibles o indeterminados y los resultados numéricamente inseguros provocan un error. Un residuo pequeño por sí solo no acota el error.

Salida esperada:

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

Newton resuelve un sistema lineal con una jacobiana estimada numéricamente (sin inversa explícita). Un nombre literal identifica una función de devolución Vector(Vector) determinista de tamaño compatible (1–90); tolerancia finita positiva y límite positivo de iteraciones. El punto inicial importa; no garantiza una raíz única. Reescale ecuaciones de distintas unidades.

Salida esperada:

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

Newton usa una derivada numérica central (distancia real entre puntos representables) de una función Double(Double) determinista identificada por nombre literal. Tolerancia finita positiva y 1–100 000 iteraciones. Requiere suavidad cerca de la raíz y evaluaciones seguras; puede fallar o converger a otra raíz. Resultado redondeado a seis decimales.

Salida esperada:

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

Elige en cada iteración la mitad con cambio de signo o devuelve un cero calculado exacto. Función Double(Double) por nombre literal, extremos finitos ordenados, función continua y tolerancia finita positiva; límite de 1–100 000 iteraciones. Un cambio de signo en una discontinuidad no establece una raíz. Se comparan signos sin multiplicar.

Salida esperada:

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

Estima la pendiente a partir de dos puntos distintos, sin exigir cambio de signo. Función Double(Double) por nombre literal, puntos iniciales finitos, tolerancia finita positiva y 1–100 000 iteraciones. Puede salir del intervalo; pendientes mal condicionadas, falta de convergencia o muestras inválidas provocan un error.

Salida esperada:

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
