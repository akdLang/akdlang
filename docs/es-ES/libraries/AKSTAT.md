# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Medidas estadísticas de muestras en Vector.

[Ejemplo ejecutable](../../../examples/estatistica.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Media aritmética: Double |
| `Fcc_MEDIAN(Vector)` | Double | Mediana: Double |
| `Fcc_MODE(Vector)` | Double | Moda: Double; en empate, el menor valor (aunque todos sean únicos) |
| `Fcc_VARIANCE(Vector)` | Double | Varianza poblacional (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Desviación estándar poblacional: Double |
| `Fcc_MIN(Vector)` | Double | Valor menor: Double |
| `Fcc_MAX(Vector)` | Double | Valor mayor: Double |
| `Fcc_SUM(Vector)` | Double | Suma compensada: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentil p entre 0 y 100; interpolación lineal h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covarianza poblacional: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Correlación de Pearson: Double; ninguno constante |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Regresión lineal y=a*x+b; devuelve Vector [a,b]; x no constante |
| `Fcc_GEOMEAN(Vector)` | Double | Media geométrica; valores estrictamente positivos |
| `Fcc_HARMEAN(Vector)` | Double | Media armónica; valores estrictamente positivos |
| `Fcc_QUARTILE(Vector, Int)` | Double | Cuartil 0 a 4, equivale al percentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Varianza muestral (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Desviación estándar muestral: Double; n>=2 |
<!-- fim -->
