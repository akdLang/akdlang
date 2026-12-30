# AKFLUX

Dérivées, intégrales et interpolation. Le contrat de chaque méthode se trouve dans [AKFLUX.md](../../../AKFLUX.md) (document original).

[Exemple exécutable](../../../examples/akflux.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolation polynomiale globale avec 2 à 256 nœuds, sans extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolation linéaire en X strictement croissant, sans extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Dérivée centrale avec le nom littéral d'une fonction Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composite avec le nom littéral d'une fonction Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapèzes composites avec le nom littéral d'une fonction Double(Double) |
<!-- fim -->
