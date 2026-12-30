# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Números pseudoaleatorios reproducibles a partir de una semilla. No sirven para seguridad: utilice `RANDOMHEX`, de [AKCRYPTO](AKCRYPTO.md).

[Ejemplo ejecutable](../../../examples/montecarlo.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Define la semilla; devuelve Int 0 |
| `Fcc_RANDOM()` | Double | Double uniforme en [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Int uniforme en [a,b], inclusivo, incluso todo Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double en [a,b); si son iguales, devuelve a |
| `Fcc_NORMAL(Double, Double)` | Double | Muestra normal; desviación >=0, si es cero devuelve la media |
| `Fcc_SHUFFLE(Vector)` | Vector | Nuevo vector barajado, sin cambiar el original |
<!-- fim -->
