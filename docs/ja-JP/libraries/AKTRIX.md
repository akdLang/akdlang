# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Double 型の Matrix と Vector。1 オブジェクト当たり最大 8,192 要素で、合計 64 MiB です。

[実行可能なサンプル](../../../examples/matrizes.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | 行列積:Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | 和:Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | 差:Matrix |
| `Fcc_DET(Matrix)` | Double | 正方行列の行列式:Double |
| `Fcc_INV(Matrix)` | Matrix | 正則な正方行列の逆行列:Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | 転置行列:Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n の単位行列:Matrix |
| `Fcc_TRACE(Matrix)` | Double | 正方行列の跡:Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | 部分ピボット選択付きガウス法で Ax=b を解く。AKTRIX または AKSOLVER で利用可 |
| `Fcc_DOT(Vector, Vector)` | Double | 同じ長さのベクトルの内積:Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | 3要素ベクトル同士の外積:Vector |
| `Fcc_NORM(Vector)` | Double | ユークリッドノルム:Double |
| `Fcc_ROWS(Matrix)` | Int | 行数:Int |
| `Fcc_COLS(Matrix)` | Int | 列数:Int |
| `Fcc_LEN(Vector)` | Int | サイズ:Int。数値配列もライブラリなしで受け取り、全要素数を返す |
<!-- fim -->
