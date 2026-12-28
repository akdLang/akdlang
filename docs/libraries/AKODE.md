# AKODE

Initial-value problems y′ = f(t,y).

| Method | Scalar | System | Order |
|---|---|---|---|
| Euler | ODEEULER | ODEEULERSYS | 1 |
| Heun | ODEHEUN | ODEHEUNSYS | 2 |
| Classical Runge–Kutta | ODERK4 | ODERK4SYS | 4 |
| Adaptive Dormand–Prince | — | ODEADAPT | 5 |

Backward time integration is supported. ODEPATH returns all states with time in the first column; (steps+1) × (components+1) ≤ 8192 matrix elements. ODEADAPT tolerance is per-step error relative to max(1, |y|), not a global error guarantee. ODESTEPS/ODEREFUSED report accepted/rejected steps. Explicit methods may take very small steps on stiff problems and hit the step cap. Nonrepresentable results, steps below time precision, exhausted steps and derivative dimension mismatch are errors.

[Runnable example](../../examples/libraries/akode.akdl) · [All libraries](README.md)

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
<!-- fim -->
