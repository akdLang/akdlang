# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Mesures statistiques d’échantillons dans Vector.

[Exemple exécutable](../../../examples/estatistica.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Moyenne arithmétique : Double |
| `Fcc_MEDIAN(Vector)` | Double | Médiane : Double |
| `Fcc_MODE(Vector)` | Double | Mode : Double ; en cas d'égalité, la plus petite valeur (même si toutes sont uniques) |
| `Fcc_VARIANCE(Vector)` | Double | Variance de la population (diviseur n) : Double |
| `Fcc_STDDEV(Vector)` | Double | Écart type de la population : Double |
| `Fcc_MIN(Vector)` | Double | Plus petite valeur : Double |
| `Fcc_MAX(Vector)` | Double | Plus grande valeur : Double |
| `Fcc_SUM(Vector)` | Double | Somme compensée : Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentile p entre 0 et 100 ; interpolation linéaire h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covariance de la population : Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Corrélation de Pearson : Double ; aucun ne doit être constant |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Régression linéaire y=a*x+b ; renvoie Vector [a,b] ; x non constant |
| `Fcc_GEOMEAN(Vector)` | Double | Moyenne géométrique ; valeurs strictement positives |
| `Fcc_HARMEAN(Vector)` | Double | Moyenne harmonique ; valeurs strictement positives |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartile 0 à 4, équivalent au percentile 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Variance d'échantillon (n-1) : Double ; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Écart type d'échantillon : Double ; n>=2 |
<!-- fim -->
