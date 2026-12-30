# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFLUX.md)

Derivadas, integrales e interpolación. El contrato de cada método está en [AKFLUX.md](../../../AKFLUX.md) (documento original).

[Ejemplo ejecutable](../../../examples/akflux.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolación polinómica global con 2 a 256 nodos, sin extrapolación |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolación lineal en X estrictamente creciente, sin extrapolación |
| `Fcc_DERIV(Str, Number, Number)` | Double | Derivada central con nombre literal de una función Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson compuesto con nombre literal de una función Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapecios compuestos con nombre literal de una función Double(Double) |
<!-- fim -->
