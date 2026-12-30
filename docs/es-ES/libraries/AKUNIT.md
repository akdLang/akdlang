# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Conversión de unidades con comprobación de dimensiones.

- Una unidad es un producto de símbolos con potencias enteras: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` es lo mismo que `m/s^2`: cada barra divide solo el símbolo siguiente.
- Los prefijos del SI son válidos para las unidades del SI, de `y` a `Y`. Un símbolo exacto prevalece sobre un prefijo: `min` es minuto y `cd`, candela.
- `degC` y `degF` tienen su propio cero y solo son válidas por sí solas. Para diferencias de temperatura, utilice `K` o `degR`.
- El radián y la vuelta no tienen dimensión, así que `rad/s` y `Hz` son compatibles. Compruebe el sentido.
- `kn` es nudo. Los factores son los exactos del SI, de CODATA 2022 y de la IAU.

**Errores.** Unidad desconocida, dimensiones diferentes y temperatura inferior al cero absoluto. `UNITVALID` y `UNITCOMPATIBLE` comprueban antes.

[Ejemplo ejecutable](../../../examples/libraries/akunit.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Convierte entre unidades de la misma magnitud |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Indica si las unidades miden la misma magnitud |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Indica si se reconoce la unidad |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor de la unidad en el SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base del SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo de la última unidad no válida |
<!-- fim -->
