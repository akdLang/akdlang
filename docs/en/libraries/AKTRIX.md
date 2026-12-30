# AKTRIX

[🇺🇸 English](AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix and Vector of Double, with up to 8,192 elements per object and 64 MiB combined.

[Executable example](../../../examples/matrizes.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrix product: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Sum: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Difference: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinant of a square matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse of a non-singular square matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transpose: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n identity: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Trace of a square matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solution of Ax=b by Gauss with partial pivoting. Available in AKTRIX or AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Dot product of vectors of the same size: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Cross product of two vectors of 3 elements: Vector |
| `Fcc_NORM(Vector)` | Double | Euclidean norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Number of rows: Int |
| `Fcc_COLS(Matrix)` | Int | Number of columns: Int |
| `Fcc_LEN(Vector)` | Int | Size: Int. Also accepts a numeric array, without a library, and returns the total of elements |
