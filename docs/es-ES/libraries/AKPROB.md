# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Distribuciones de probabilidad.

[Ejemplo ejecutable](../../../examples/estatistica.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorial exacto Int64; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exacto Int64, 0&lt;=k&lt;=n; rechaza el desbordamiento |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densidad normal (no CDF), desviación>0 |
<!-- fim -->
