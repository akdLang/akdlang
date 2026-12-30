# AKTRIX

[🇺🇸 English](../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](AKTRIX.md) · [🇪🇸 Español](../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKTRIX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKTRIX.md)

Matrix e Vector de Double, com até 8.192 elementos por objeto e 64 MiB somados.

[Exemplo executável](../../examples/matrizes.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Produto matricial: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Soma: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Subtração: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante de matriz quadrada: Double |
| `Fcc_INV(Matrix)` | Matrix | Inversa de matriz quadrada não singular: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transposta: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | Identidade n × n: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Traço de matriz quadrada: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Solução de Ax=b por Gauss com pivotamento parcial. Disponível em AKTRIX ou AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Produto escalar de vetores de mesmo tamanho: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Produto vetorial de dois vetores de 3 elementos: Vector |
| `Fcc_NORM(Vector)` | Double | Norma euclidiana: Double |
| `Fcc_ROWS(Matrix)` | Int | Dimensões: Int |
| `Fcc_COLS(Matrix)` | Int | Dimensões: Int |
| `Fcc_LEN(Vector)` | Int | Tamanho: Int. Também aceita um array numérico, sem biblioteca, e devolve o total de elementos |
<!-- fim -->
