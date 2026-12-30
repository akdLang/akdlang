# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Statistische Kenngrößen von Stichproben in Vector.

[Ausführbares Beispiel](../../../examples/estatistica.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Arithmetisches Mittel: Double |
| `Fcc_MEDIAN(Vector)` | Double | Median: Double |
| `Fcc_MODE(Vector)` | Double | Modus: Double; bei Gleichstand der kleinste Wert (auch wenn alle verschieden sind) |
| `Fcc_VARIANCE(Vector)` | Double | Varianz der Grundgesamtheit (Divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Standardabweichung der Grundgesamtheit: Double |
| `Fcc_MIN(Vector)` | Double | Kleinster Wert: Double |
| `Fcc_MAX(Vector)` | Double | Größter Wert: Double |
| `Fcc_SUM(Vector)` | Double | Kompensierte Summe: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Perzentil p zwischen 0 und 100; lineare Interpolation h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Kovarianz der Grundgesamtheit: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Pearson-Korrelation: Double; keiner darf konstant sein |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Lineare Regression y=a*x+b; liefert Vector [a,b]; x nicht konstant |
| `Fcc_GEOMEAN(Vector)` | Double | Geometrisches Mittel; streng positive Werte |
| `Fcc_HARMEAN(Vector)` | Double | Harmonisches Mittel; streng positive Werte |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartil 0 bis 4, entspricht dem Perzentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Stichprobenvarianz (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Stichproben-Standardabweichung: Double; n>=2 |
