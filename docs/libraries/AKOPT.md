# AKOPT

Local numerical optimization.

| Function | Method |
|---|---|
| MINIMIZE1/MAXIMIZE1 | Brent, bounded univariate |
| GOLDEN | Golden-section search |
| MINIMIZE/MAXIMIZE | Nelder–Mead, derivative-free; about 10 variables |
| GRADMIN | BFGS, numerical gradient |
| GRADMINWITH | BFGS, user gradient |

Pass a function name or FBACK. Multiple local optima are possible; always check OPTCONVERGED and OPTSTATUS. A failed search returns its best point. GRADMIN tolerance applies to the gradient; numerical gradients rarely support tolerances below 1e-7. Reversed intervals, nonpositive tolerance, nonfinite objective and wrong gradient dimension are errors.

[Runnable example](../../examples/libraries/akopt.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum in the interval by Brent's method |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Maximum in the interval by Brent's method |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum in the interval by the golden section |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum without derivatives by the Nelder-Mead method |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Maximum without derivatives by the Nelder-Mead method |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum by BFGS with a numerical gradient |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum by BFGS with the gradient of the program |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Numerical gradient |
| `Fcc_OPTCONVERGED()` | Bool | Tells whether the last search reached the tolerance |
| `Fcc_OPTITER()` | Int | Iterations of the last search |
| `Fcc_OPTVALUE()` | Double | Value of the function at the point found |
| `Fcc_OPTSTATUS()` | Str | Reason why the last search ended |
<!-- fim -->
