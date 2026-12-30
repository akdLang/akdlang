# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](AKSTAT.md)

以 Vector 表示的样本的统计量。

[可执行示例](../../../examples/estatistica.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | 算术平均值:Double |
| `Fcc_MEDIAN(Vector)` | Double | 中位数:Double |
| `Fcc_MODE(Vector)` | Double | 众数:Double;并列时取最小值(即使全部唯一) |
| `Fcc_VARIANCE(Vector)` | Double | 总体方差(除数 n):Double |
| `Fcc_STDDEV(Vector)` | Double | 总体标准差:Double |
| `Fcc_MIN(Vector)` | Double | 最小值:Double |
| `Fcc_MAX(Vector)` | Double | 最大值:Double |
| `Fcc_SUM(Vector)` | Double | 补偿求和:Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | 0 到 100 的百分位 p;线性插值 h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | 总体协方差:Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | 皮尔逊相关系数:Double;两者均不得为常量 |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | 线性回归 y=a*x+b;返回 Vector [a,b];x 不得为常量 |
| `Fcc_GEOMEAN(Vector)` | Double | 几何平均;值必须严格为正 |
| `Fcc_HARMEAN(Vector)` | Double | 调和平均;值必须严格为正 |
| `Fcc_QUARTILE(Vector, Int)` | Double | 四分位数 0 到 4,等于百分位 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | 样本方差(n-1):Double;n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | 样本标准差:Double;n>=2 |
<!-- fim -->
