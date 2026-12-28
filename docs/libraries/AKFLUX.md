# AKFLUX

Derivatives, integrals and interpolation. For the original detailed numerical contracts and measurements, see the [historical technical record](https://github.com/thiagoalanjs/akdlang/blob/01937681643f8cd412b281c0820162e25902d906/AKFLUX.md).

[Runnable example](../../examples/akflux.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Global polynomial interpolation with 2 to 256 nodes, no extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Linear interpolation in strictly increasing X, no extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Central derivative with the literal name of a Double(Double) function |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Composite Simpson with the literal name of a Double(Double) function |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Composite trapezoids with the literal name of a Double(Double) function |
<!-- fim -->
