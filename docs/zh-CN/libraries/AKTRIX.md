# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](AKTRIX.md)

由 Double 元素组成的 Matrix 和 Vector，每个对象最多含 8192 个元素，两种类型合计最多使用 64 MiB。

[可执行示例](../../../examples/matrizes.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | 矩阵乘积:Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | 和:Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | 差:Matrix |
| `Fcc_DET(Matrix)` | Double | 方阵的行列式:Double |
| `Fcc_INV(Matrix)` | Matrix | 非奇异方阵的逆:Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | 转置:Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n 单位矩阵:Matrix |
| `Fcc_TRACE(Matrix)` | Double | 方阵的迹:Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | 用部分主元高斯法求解 Ax=b。可由 AKTRIX 或 AKSOLVER 使用 |
| `Fcc_DOT(Vector, Vector)` | Double | 等长向量的点积:Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | 两个三元素向量的叉积:Vector |
| `Fcc_NORM(Vector)` | Double | 欧几里得范数:Double |
| `Fcc_ROWS(Matrix)` | Int | 行数:Int |
| `Fcc_COLS(Matrix)` | Int | 列数:Int |
| `Fcc_LEN(Vector)` | Int | 大小:Int。也接受数值数组(无需库),返回元素总数 |
<!-- fim -->
