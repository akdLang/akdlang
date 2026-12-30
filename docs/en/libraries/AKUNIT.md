# AKUNIT

[🇺🇸 English](AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Unit conversion with dimensional checks.

- A unit is expressed as a product of symbols raised to integer powers: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` is the same as `m/s^2`: each slash divides only by the next symbol.
- SI prefixes apply to SI units, from `y` to `Y`. An exact symbol takes precedence over a prefix: `min` is minute, and `cd` is candela.
- `degC` and `degF` have their own zero and are valid only by themselves. For differences in temperature, use `K` or `degR`.
- Radians and turns are dimensionless, so `rad/s` and `Hz` are compatible. Check their meaning.
- `kn` is knot. The factors are the exact ones from SI, CODATA 2022 and IAU.

**Errors.** Unknown unit, incompatible dimensions and temperature below absolute zero. `UNITVALID` and `UNITCOMPATIBLE` check beforehand.

[Executable example](../../../examples/libraries/akunit.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converts between units of the same quantity |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Tells whether the units measure the same quantity |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Tells whether the unit is recognized |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Value of the unit in the SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI base units, such as m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Reason of the last invalid unit |
