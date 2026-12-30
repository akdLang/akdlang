# AKFLUX

[🇺🇸 English](../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](AKFLUX.md) · [🇪🇸 Español](../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKFLUX.md)

Derivadas, integrais e interpolação. O contrato de cada método está em [AKFLUX.md](../../AKFLUX.md).

[Exemplo executável](../../examples/akflux.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Interpolação polinomial global com 2 a 256 nós, sem extrapolação |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Interpolação linear em X estritamente crescente, sem extrapolação |
| `Fcc_DERIV(Str, Number, Number)` | Double | Derivada central com nome literal de função Double(Double) |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Simpson composto com nome literal de função Double(Double) |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Trapézios compostos com nome literal de função Double(Double) |
<!-- fim -->
