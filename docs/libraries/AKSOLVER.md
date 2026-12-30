# AKSOLVER

[🇺🇸 English](../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](AKSOLVER.md) · [🇪🇸 Español](../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSOLVER.md)

Raízes de funções e sistemas lineares e não lineares. O contrato de cada método está em [AKSOLVER.md](../../AKSOLVER.md).

[Exemplo executável](../../examples/gauss.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcula o determinante a partir de Fcc_LU, incluindo o sinal das permutações. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Resolve Ax=b reutilizando a matriz de fatores retornada por Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Jacobi a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Gauss-Seidel sequencial a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_LU(Matrix)` | Matrix | Fatora PA=LU com pivotamento parcial. A última coluna guarda a permutação. |
| `Fcc_RANK(Matrix)` | Int | Posto numérico com corte relativo por coluna. |
| `Fcc_RREF(Matrix)` | Matrix | Forma escalonada reduzida de matriz quadrada ou retangular. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Resolve Ax=b por Gauss-Jordan com pivoteamento parcial e solução única. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariável com nome literal de função Vector(Vector), Jacobiana centrada e tolerância absoluta por equação. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson com função Double(Double), tolerância e limite de iterações |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisseção com função Double(Double), tolerância e limite de iterações |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secante com função Double(Double), duas estimativas, tolerância e limite de iterações |
<!-- fim -->
