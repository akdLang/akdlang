# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

プログラムの関数の最小値・最大値。

| 関数 | 手法 | 用途 |
|---|---|---|
| `MINIMIZE1`、`MAXIMIZE1` | Brent 法 | 1 変数、区間内 |
| `GOLDEN` | 黄金分割法 | 1 変数、収束が予測可能 |
| `MINIMIZE`、`MAXIMIZE` | Nelder-Mead 法 | 勾配なし、約 10 変数まで |
| `GRADMIN` | 数値勾配を使用する BFGS 法 | 滑らかな関数 |
| `GRADMINWITH` | プログラム内の勾配を使用する BFGS 法 | 滑らかな関数、より高い精度 |

- 関数は `Fcc_CUSTO` のような名前、または FBACK パラメータで渡します。
- 最小化・最大化によって求められるのは、いずれも**局所的な極値**です。区間内に複数ある場合、そのいずれかが結果になります。
- **探索ごとに `OPTCONVERGED` を確認してください。** 偽であれば、結果は探索中に見つかった最良点であり、`OPTSTATUS` が停止した理由を返します。
- `GRADMIN` の許容誤差は勾配に対するものです。数値勾配では 1e-7 未満の精度を達成できることはまれです。

**エラー。** 上下限が逆の区間、非正の許容誤差、関数が NaN や無限大を返す場合、または勾配の次元が異なる場合。

[実行可能なサンプル](../../../examples/libraries/akopt.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | ブレント法による区間内の最小値 |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | ブレント法による区間内の最大値 |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | 黄金分割法による区間内の最小値 |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 導関数なしのネルダー・ミード法による最小値 |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 導関数なしのネルダー・ミード法による最大値 |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | 数値勾配を使う BFGS 法による最小値 |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | プログラムが与える勾配を使う BFGS 法による最小値 |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | 数値勾配 |
| `Fcc_OPTCONVERGED()` | Bool | 直前の探索が許容誤差に達したかどうか |
| `Fcc_OPTITER()` | Int | 直前の探索の反復回数 |
| `Fcc_OPTVALUE()` | Double | 見つかった点での関数値 |
| `Fcc_OPTSTATUS()` | Str | 直前の探索が終わった理由 |
<!-- fim -->
