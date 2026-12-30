# AKSTAT

[🇺🇸 English](AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Statistical measures of samples in a Vector.

[Executable example](../../../examples/estatistica.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Arithmetic mean: Double |
| `Fcc_MEDIAN(Vector)` | Double | Median: Double |
| `Fcc_MODE(Vector)` | Double | Mode: Double; on a tie, the lowest value (even if all are unique) |
| `Fcc_VARIANCE(Vector)` | Double | Population variance (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Population standard deviation: Double |
| `Fcc_MIN(Vector)` | Double | Lowest value: Double |
| `Fcc_MAX(Vector)` | Double | Highest value: Double |
| `Fcc_SUM(Vector)` | Double | Compensated sum: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentile p between 0 and 100; linear interpolation h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Population covariance: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Pearson correlation: Double; neither may be constant |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Linear regression y=a*x+b; returns Vector [a,b]; x not constant |
| `Fcc_GEOMEAN(Vector)` | Double | Geometric mean; strictly positive values |
| `Fcc_HARMEAN(Vector)` | Double | Harmonic mean; strictly positive values |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartile 0 to 4, equal to percentile 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Sample variance (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Sample standard deviation: Double; n>=2 |
