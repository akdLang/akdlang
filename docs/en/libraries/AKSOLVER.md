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
