# AKOPT

[🇺🇸 English](AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Finding minima and maxima of functions defined by the program.

| Function | Method | When to use |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | One variable, in an interval |
| `GOLDEN` | Golden section | One variable, predictable convergence |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Without gradients, up to about 10 variables |
| `GRADMIN` | BFGS with numerical gradient | Smooth function |
| `GRADMINWITH` | BFGS with gradient from the program | Smooth function, greater accuracy |

- The function is passed by name, such as `Fcc_CUSTO`, or through an FBACK parameter.
- These methods search for a **local** optimum. In an interval with several local optima, the result may be any one of them.
- **Check `OPTCONVERGED` after every search.** If false, the result is the best point found and `OPTSTATUS` reports why the search stopped.
- In `GRADMIN`, the tolerance applies to the gradient. A numerical gradient rarely permits less than 1e-7.

**Errors.** Reversed interval, nonpositive tolerance, function that returns NaN or infinity, and gradient of another dimension.

[Executable example](../../../examples/libraries/akopt.akdl) · [All libraries](README.md)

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
