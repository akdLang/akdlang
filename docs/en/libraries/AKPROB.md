# AKPROB

[🇺🇸 English](AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Probability distributions.

[Executable example](../../../examples/estatistica.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exact Int64 factorial; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exact Int64 C(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exact Int64 P(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) of the binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) of the Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Normal density (not the CDF), deviation>0 |
