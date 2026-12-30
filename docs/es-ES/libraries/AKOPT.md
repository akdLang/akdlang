# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Mínimos y máximos de funciones del programa.

| Función | Método | Cuándo utilizar |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Una variable, en un intervalo |
| `GOLDEN` | Sección áurea | Una variable, convergencia previsible |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sin gradiente, hasta unas 10 variables |
| `GRADMIN` | BFGS con gradiente numérico | Función suave |
| `GRADMINWITH` | BFGS con gradiente del programa | Función suave, mayor precisión |

- La función se pasa por nombre, como `Fcc_CUSTO`, o mediante un parámetro FBACK.
- Todos encuentran un mínimo **local**. En un intervalo con varios, el resultado puede ser cualquiera de ellos.
- **Compruebe `OPTCONVERGED` después de cada búsqueda.** Si es falso, el resultado es el mejor punto encontrado, y `OPTSTATUS` indica por qué terminó la búsqueda.
- En `GRADMIN`, la tolerancia se aplica al gradiente. El gradiente numérico rara vez permite menos de 1e-7.

**Errores.** Intervalo invertido, tolerancia no positiva, función que devuelve NaN o infinito y gradiente con otra dimensión.

[Ejemplo ejecutable](../../../examples/libraries/akopt.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por el método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo en el intervalo por el método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo en el intervalo por la sección áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sin derivadas por el método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sin derivadas por el método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS con el gradiente del programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Indica si la última búsqueda alcanzó la tolerancia |
| `Fcc_OPTITER()` | Int | Iteraciones de la última búsqueda |
| `Fcc_OPTVALUE()` | Double | Valor de la función en el punto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo del fin de la última búsqueda |
<!-- fim -->
