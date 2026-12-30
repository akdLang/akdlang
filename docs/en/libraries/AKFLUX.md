# AKFLUX

[🇺🇸 English](AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFLUX.md)

Derivatives, integrals and interpolation. The contract of each method is in [AKFLUX.md (Portuguese)](../../../AKFLUX.md).

[Executable example](../../../examples/akflux.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Global polynomial interpolation with 2 to 256 nodes, no extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Linear interpolation in strictly increasing X, no extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Central derivative with the literal name of a Double(Double) function |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Composite Simpson with the literal name of a Double(Double) function |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Composite trapezoids with the literal name of a Double(Double) function |
