# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix y Vector de Double, con hasta 8.192 elementos por objeto y 64 MiB sumados.

[Ejemplo ejecutable](../../../examples/matrizes.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Producto de matrices: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Suma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Resta: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de una matriz cuadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de una matriz cuadrada no singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Traspuesta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidad n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traza de una matriz cuadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solución de Ax=b por Gauss con pivoteo parcial. Disponible en AKTRIX o AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Producto escalar de vectores del mismo tamaño: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Producto vectorial de dos vectores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Número de filas: Int |
| `Fcc_COLS(Matrix)` | Int | Número de columnas: Int |
| `Fcc_LEN(Vector)` | Int | Tamaño: Int. También acepta un array numérico, sin biblioteca, y devuelve el total de elementos |
<!-- fim -->
