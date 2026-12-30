# AKSOLVER

[🇺🇸 English](../../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSOLVER.md) · [🇪🇸 Español](../../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](AKSOLVER.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSOLVER.md)

Nullstellen von Funktionen sowie lineare und nichtlineare Gleichungssysteme. Der Vertrag des jeweiligen Verfahrens ist in [AKSOLVER.md (Original)](../../../AKSOLVER.md) dokumentiert.

[Ausführbares Beispiel](../../../examples/gauss.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Berechnet die Determinante aus Fcc_LU, einschließlich des Vorzeichens der Permutationen. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Löst Ax=b mit der von Fcc_LU gelieferten Faktormatrix. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach Jacobi ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach dem sequenziellen Gauß-Seidel-Verfahren ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_LU(Matrix)` | Matrix | Zerlegt PA=LU mit partieller Pivotisierung. Die letzte Spalte enthält die Permutation. |
| `Fcc_RANK(Matrix)` | Int | Numerischer Rang mit relativer Schwelle je Spalte. |
| `Fcc_RREF(Matrix)` | Matrix | Reduzierte Stufenform einer quadratischen oder rechteckigen Matrix. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Löst Ax=b nach Gauß-Jordan mit partieller Pivotisierung und eindeutiger Lösung. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Mehrdimensionales Newton-Verfahren mit dem wörtlichen Namen einer Vector(Vector)-Funktion, zentraler Jacobi-Matrix und absoluter Toleranz je Gleichung. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisektion mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Sekantenverfahren mit Double(Double)-Funktion, zwei Schätzwerten, Toleranz und Iterationsgrenze |
