# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](AKFLUX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFLUX.md)

微分、積分、補間。個々の手法の仕様は [AKFLUX.md（原文）](../../../AKFLUX.md) にあります。

[実行可能なサンプル](../../../examples/akflux.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | 2~256 点の大域多項式補間。外挿なし |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | 狭義単調増加な X での線形補間。外挿なし |
| `Fcc_DERIV(Str, Number, Number)` | Double | 中心差分による微分。Double(Double) 関数名をリテラルで渡す |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | 複合シンプソン則。Double(Double) 関数名をリテラルで渡す |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | 複合台形則。Double(Double) 関数名をリテラルで渡す |
<!-- fim -->
