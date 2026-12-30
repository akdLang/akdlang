# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](AKPROB.md)

概率分布。

[可执行示例](../../../examples/estatistica.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 精确 Int64 阶乘;0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 精确 Int64 组合数 C(n,k),0<=k<=n;溢出会被拒绝 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 精确 Int64 排列数 P(n,k),0<=k<=n;溢出会被拒绝 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二项分布的 P(X=k),0<=n<=1000000,0<=k<=n,0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | 泊松分布的 P(X=k),lambda>=0,0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正态密度(非 CDF),偏差>0 |
<!-- fim -->
