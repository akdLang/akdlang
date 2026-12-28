# AKPROB

Probability distributions.

[Runnable example](../../examples/estatistica.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exact Int64 factorial; 0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exact Int64 C(n,k), 0<=k<=n; overflow is rejected |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exact Int64 P(n,k), 0<=k<=n; overflow is rejected |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) of the binomial, 0<=n<=1000000, 0<=k<=n, 0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) of the Poisson, lambda>=0, 0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Normal density (not the CDF), deviation>0 |
<!-- fim -->
