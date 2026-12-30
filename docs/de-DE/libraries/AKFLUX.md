# AKFLUX

Ableitungen, Integrale und Interpolation. Der Vertrag jedes Verfahrens ist in [AKFLUX.md (Original)](../../../AKFLUX.md) dokumentiert.

[Ausführbares Beispiel](../../../examples/akflux.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Globale Polynominterpolation mit 2 bis 256 Stützstellen, ohne Extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Lineare Interpolation in streng steigendem X, ohne Extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Zentrale Ableitung mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Zusammengesetzte Simpson-Regel mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Zusammengesetzte Trapezregel mit dem wörtlichen Namen einer Double(Double)-Funktion |
