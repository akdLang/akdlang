# AKTRIX

[🇺🇸 English](../../en/libraries/AKTRIX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKTRIX.md) · [🇪🇸 Español](../../es-ES/libraries/AKTRIX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKTRIX.md) · [🇩🇪 Deutsch](AKTRIX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKTRIX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKTRIX.md)

Matrix und Vector mit Double-Werten, bis zu 8.192 Elemente pro Objekt und insgesamt 64 MiB.

[Ausführbares Beispiel](../../../examples/matrizes.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrixprodukt: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Summe: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Differenz: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante einer quadratischen Matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse einer regulären quadratischen Matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transponierte: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n-Einheitsmatrix: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Spur einer quadratischen Matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Lösung von Ax=b nach Gauß mit partieller Pivotisierung. Verfügbar in AKTRIX oder AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Skalarprodukt gleich langer Vektoren: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Kreuzprodukt zweier Vektoren mit 3 Elementen: Vector |
| `Fcc_NORM(Vector)` | Double | Euklidische Norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Anzahl der Zeilen: Int |
| `Fcc_COLS(Matrix)` | Int | Anzahl der Spalten: Int |
| `Fcc_LEN(Vector)` | Int | Größe: Int. Nimmt auch ein numerisches Array ohne Bibliothek und liefert die Gesamtzahl der Elemente |
