# AKRAND

[🇺🇸 English](AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Pseudorandom numbers reproducible from a seed. They are not suitable for security: use `RANDOMHEX`, from [AKCRYPTO](AKCRYPTO.md).

[Executable example](../../../examples/montecarlo.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Sets the seed; returns Int 0 |
| `Fcc_RANDOM()` | Double | Uniform Double in [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Uniform Int in [a,b], inclusive, even for the whole Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double in [a,b); if they are equal, returns a |
| `Fcc_NORMAL(Double, Double)` | Double | Normal sample; deviation >=0, if zero returns the mean |
| `Fcc_SHUFFLE(Vector)` | Vector | New shuffled vector; the original does not change |
