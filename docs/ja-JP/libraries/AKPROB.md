# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

確率分布。

[実行可能なサンプル](../../../examples/estatistica.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 正確な Int64 階乗。0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 正確な Int64 の C(n,k)、0<=k<=n。オーバーフローは拒否 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 正確な Int64 の P(n,k)、0<=k<=n。オーバーフローは拒否 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二項分布の P(X=k)、0<=n<=1000000、0<=k<=n、0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | ポアソン分布の P(X=k)、lambda>=0、0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正規分布の確率密度（累積分布関数ではない）。標準偏差 > 0 |
<!-- fim -->
