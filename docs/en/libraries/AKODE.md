# AKODE

[🇺🇸 English](AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Initial-value problems of the form y' = f(t, y).

| Method | One equation | System | Order |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Improved Euler (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Classical Runge-Kutta | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince with adaptive step size | – | `ODEADAPT` | 5 |

- The final time may precede the initial time.
- `ODEPATH` returns the entire trajectory, with time in the first column. A Matrix has up to 8,192 elements, so (steps + 1) × (components + 1) cannot exceed that.
- In `ODEADAPT`, the tolerance is the error per step, relative to max(1, |y|). Accumulated error may be greater.
- `ODESTEPS` reports the accepted steps, and `ODEREFUSED` reports the retried steps.

**Limitations.** The methods are explicit. Stiff problems require very small steps and may stop at the limit.

**Errors.** Solution outside the Double range, step smaller than the precision of the time variable, step limit reached, and derivative of another dimension.

[Executable example](../../../examples/libraries/akode.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by Euler's method |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by the improved Euler method |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solution at T1 by fourth-order Runge-Kutta |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by Euler's method |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by the improved Euler method |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System by fourth-order Runge-Kutta |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trajectory by Runge-Kutta: t and state in each row |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | System with automatic step (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Steps accepted in the last solution |
| `Fcc_ODEREFUSED()` | Int | Steps repeated by the last adaptive solution |
