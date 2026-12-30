# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Problemas de valor inicial, y' = f(t, y).

| Método | Una ecuación | Sistema | Orden |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Euler mejorado (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Runge-Kutta clásico | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince con paso adaptativo | – | `ODEADAPT` | 5 |

- El tiempo final puede ser anterior al inicial.
- `ODEPATH` devuelve toda la trayectoria, con el tiempo en la primera columna. Una Matrix tiene hasta 8.192 elementos, por lo que (pasos + 1) × (componentes + 1) no puede superar esa cantidad.
- En `ODEADAPT`, la tolerancia es el error por paso, relativo a max(1, |y|). El error acumulado puede ser mayor.
- `ODESTEPS` informa de los pasos aceptados y `ODEREFUSED`, de los repetidos.

**Limitaciones.** Los métodos son explícitos. Los problemas rígidos requieren pasos muy pequeños y pueden detenerse en el límite.

**Errores.** Una solución que sale del intervalo de Double, paso menor que la precisión del tiempo, límite de pasos alcanzado y derivada con otra dimensión.

[Ejemplo ejecutable](../../../examples/libraries/akode.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por el método de Euler mejorado |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Solución en T1 por Runge-Kutta de cuarto orden |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por el método de Euler mejorado |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | Sistema por Runge-Kutta de cuarto orden |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Trayectoria por Runge-Kutta: t y estado en cada fila |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | Sistema con paso adaptativo (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Pasos aceptados en la última solución |
| `Fcc_ODEREFUSED()` | Int | Pasos repetidos por la última solución adaptativa |
<!-- fim -->
