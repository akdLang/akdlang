# AKSOLVER

[🇺🇸 English](AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

Roots of functions, and linear and nonlinear systems. The contract for each method is in [AKSOLVER.md (Portuguese)](../../../AKSOLVER.md).

[Executable example](../../../examples/gauss.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Computes the determinant from Fcc_LU, including the sign of the permutations. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Solves Ax=b reusing the matrix of factors returned by Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Solves Ax=B by Jacobi from X0. Requires a positive finite tolerance, a positive MaxIter and a safe diagonal. Checks the residual in Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Solves Ax=B by sequential Gauss-Seidel from X0. Requires a positive finite tolerance, a positive MaxIter and a safe diagonal. Checks the residual in Double. |
| `Fcc_LU(Matrix)` | Matrix | Factors PA=LU with partial pivoting. The last column holds the permutation. |
| `Fcc_RANK(Matrix)` | Int | Numerical rank with a relative cut per column. |
| `Fcc_RREF(Matrix)` | Matrix | Reduced row echelon form of a square or rectangular matrix. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Solves Ax=b by Gauss-Jordan with partial pivoting and a unique solution. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Multivariable Newton with the literal name of a Vector(Vector) function, centered Jacobian and absolute tolerance per equation. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson with a Double(Double) function, tolerance and iteration limit |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisection with a Double(Double) function, tolerance and iteration limit |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secant with a Double(Double) function, two estimates, tolerance and iteration limit |

## Worked examples

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Determinant from an unchanged factor object returned by Fcc_LU; s is the number of row swaps. The odd permutation gives a negative sign. Singular or numerically singular input fails at factorization; out-of-range determinant and modified factors fail.

Expected output:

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

Reuse a genuine, unchanged Fcc_LU factor object with a finite right-hand side of matching length. The original matrix is preserved internally; the solution is checked against its residual. A small residual does not guarantee accuracy for ill-conditioned systems.

Expected output:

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

All new components use the previous iteration. A must be square (order 1–90) with a numerically safe diagonal; vectors must match. Use positive finite tolerance and positive iteration limit. Strict diagonal dominance is sufficient for convergence, not required. Failure to converge produces an error, not a partial solution.

Expected output:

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

Updates components in order, immediately reusing new values. Same dimensions, diagonal requirements and tolerance constraints as Jacobi. Convergence depends on A and ordering; residual and change are checked, except an exactly computed zero residual may suffice.

Expected output:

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

Partial pivoting returns n by n+1 cells (order 1–90). Lower entries store L without its unit diagonal; upper entries store U; last column stores zero-based permutation indices. The returned factor has private metadata; do not edit or reconstruct it. Singular or unsafe pivots cause an error.

Expected output:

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

Numerical rank is the number of accepted pivots, not necessarily exact algebraic rank near the relative cutoff. Finite matrix, possibly rectangular, at most 8192 entries. A small nonzero pivot can be discarded.

Expected output:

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

Reduced row echelon form preserves the matrix shape, with partial pivoting and a relative numerical cutoff. Finite rectangular matrices up to 8192 entries. Near the cutoff, numerical rank and idempotence can be unreliable.

Expected output:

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

Reduce an augmented system to obtain its unique solution. A may be rectangular with at most 8192 entries; b must match its rows. Inconsistent or underdetermined systems and unsafe results cause errors. A small residual alone is not an error bound.

Expected output:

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

Newton solves a linear system with a numerically estimated Jacobian (no explicit inverse). A literal name identifies a deterministic Vector(Vector) callback of matching size (1–90); finite positive tolerance, positive iteration limit. Starting point matters; no guarantee of finding a unique root. Scale equations with different units.

Expected output:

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

Newton uses a central numerical derivative (actual representable sample spacing) of a deterministic Double(Double) callback identified by a literal name. Positive finite tolerance and 1–100,000 iterations. Requires smoothness near the desired root and safe samples; may fail or converge to another root. Result rounded to six decimal places.

Expected output:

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

Select the half containing a sign change at each iteration, or return an exact computed zero. Literal Double(Double) callback, ordered finite endpoints, continuous function and positive finite tolerance; iteration limit 1–100,000. A sign change across a discontinuity does not establish a root. Implementation compares signs without multiplying.

Expected output:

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

Estimate the slope from two distinct points, with no required sign change. Literal Double(Double) callback, finite starting points, positive finite tolerance and 1–100,000 iterations. Can leave the interval; poorly conditioned slopes, nonconvergence or invalid samples cause errors.

Expected output:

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
