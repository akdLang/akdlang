# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](AKRAND.md)

使用种子生成可复现的伪随机数。不适用于安全用途；请使用 [AKCRYPTO](AKCRYPTO.md) 的 `RANDOMHEX`。

[可执行示例](../../../examples/montecarlo.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | 设置种子;返回 Int 0 |
| `Fcc_RANDOM()` | Double | [0,1) 上的均匀 Double |
| `Fcc_RANDINT(Int, Int)` | Int | [a,b]（含端点）上的均匀 Int,可覆盖整个 Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) 上的 Double;若相等则返回 a |
| `Fcc_NORMAL(Double, Double)` | Double | 正态样本;偏差 >=0,为零时返回均值 |
| `Fcc_SHUFFLE(Vector)` | Vector | 返回打乱后的新向量,不改变原向量 |
<!-- fim -->
