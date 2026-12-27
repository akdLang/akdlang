# AKPROB

Distribuições de probabilidade.

[Exemplo executável](../../examples/estatistica.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Fatorial exato Int64; 0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exato Int64, 0<=k<=n; overflow rejeitado |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exato Int64, 0<=k<=n; overflow rejeitado |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k), 0<=n<=1000000, 0<=k<=n, 0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k), lambda>=0, 0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densidade normal (não CDF), desvio>0 |
<!-- fim -->
