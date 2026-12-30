# AKSTAT

[🇺🇸 English](../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](AKSTAT.md) · [🇪🇸 Español](../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSTAT.md)

Medidas estatísticas de amostras em Vector.

[Exemplo executável](../../examples/estatistica.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Média aritmética: Double |
| `Fcc_MEDIAN(Vector)` | Double | Mediana: Double |
| `Fcc_MODE(Vector)` | Double | Moda: Double; em empate, menor valor (mesmo se todos únicos) |
| `Fcc_VARIANCE(Vector)` | Double | Variância populacional (divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Desvio padrão populacional: Double |
| `Fcc_MIN(Vector)` | Double | Extremos: Double |
| `Fcc_MAX(Vector)` | Double | Extremos: Double |
| `Fcc_SUM(Vector)` | Double | Soma compensada: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Percentil p entre 0 e 100; interpolação linear h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Covariância populacional: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Correlação de Pearson: Double; ambos não constantes |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Regressão linear y=a*x+b; retorna Vector [a,b]; x não constante |
| `Fcc_GEOMEAN(Vector)` | Double | Médias geométrica e harmônica; valores estritamente positivos |
| `Fcc_HARMEAN(Vector)` | Double | Médias geométrica e harmônica; valores estritamente positivos |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartil 0 a 4, equivalente ao percentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Variância amostral (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Desvio padrão amostral: Double; n>=2 |
<!-- fim -->
