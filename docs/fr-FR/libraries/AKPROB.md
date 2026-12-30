# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Distributions de probabilité.

[Exemple exécutable](../../../examples/estatistica.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Factorielle exacte Int64 ; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | C(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_PERMUTATION(Int, Int)` | Int | P(n,k) exact Int64, 0&lt;=k&lt;=n ; dépassement refusé |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) binomiale, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) de Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Densité normale (pas la CDF), écart>0 |
<!-- fim -->
