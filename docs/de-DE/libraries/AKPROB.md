# AKPROB

Wahrscheinlichkeitsverteilungen.

[Ausführbares Beispiel](../../../examples/estatistica.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exakte Int64-Fakultät; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exaktes C(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exaktes P(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) der Binomialverteilung, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) der Poisson-Verteilung, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Dichte der Normalverteilung (nicht CDF), Abweichung>0 |
