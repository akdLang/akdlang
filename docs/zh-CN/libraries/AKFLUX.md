# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](AKFLUX.md)

导数、积分及插值。每种方法的技术合同见 [AKFLUX.md（原文）](../../../AKFLUX.md)。

[可执行示例](../../../examples/akflux.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | 2 到 256 个节点的全局多项式插值,不外推 |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | 在严格递增的 X 上线性插值,不外推 |
| `Fcc_DERIV(Str, Number, Number)` | Double | 中心差分导数,传入 Double(Double) 函数的字面名称 |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | 复合辛普森法,传入 Double(Double) 函数的字面名称 |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | 复合梯形法,传入 Double(Double) 函数的字面名称 |
<!-- fim -->
