# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

シードから再現可能な疑似乱数。セキュリティ用途には適しません。[AKCRYPTO](AKCRYPTO.md) の `RANDOMHEX` を使用してください。

[実行可能なサンプル](../../../examples/montecarlo.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | シードを設定し、Int 0 を返す |
| `Fcc_RANDOM()` | Double | [0,1) の一様な Double |
| `Fcc_RANDINT(Int, Int)` | Int | 区間 [a,b] の一様乱数（両端を含む Int）。Int64 の全範囲に対応 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) の Double。等しければ a |
| `Fcc_NORMAL(Double, Double)` | Double | 正規乱数。標準偏差 >= 0、0 の場合は平均を返す |
| `Fcc_SHUFFLE(Vector)` | Vector | シャッフルした新しいベクトル。元は変わらない |
<!-- fim -->
