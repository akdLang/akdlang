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
