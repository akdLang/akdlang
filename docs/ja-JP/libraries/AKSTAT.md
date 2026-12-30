# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTAT.md) · [🇯🇵 日本語](AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Vector 内の標本の統計量。

[実行可能なサンプル](../../../examples/estatistica.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | 算術平均:Double |
| `Fcc_MEDIAN(Vector)` | Double | 中央値:Double |
| `Fcc_MODE(Vector)` | Double | 最頻値:Double。同数なら最小値(すべて異なる場合も) |
| `Fcc_VARIANCE(Vector)` | Double | 母分散(除数 n):Double |
| `Fcc_STDDEV(Vector)` | Double | 母標準偏差:Double |
| `Fcc_MIN(Vector)` | Double | 最小値:Double |
| `Fcc_MAX(Vector)` | Double | 最大値:Double |
| `Fcc_SUM(Vector)` | Double | 補償付き総和:Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | 0~100 のパーセンタイル p。線形補間 h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | 母共分散:Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | ピアソン相関:Double。どちらも定数でないこと |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | 線形回帰 y=a*x+b。Vector [a,b] を返す。x は定数でないこと |
| `Fcc_GEOMEAN(Vector)` | Double | 幾何平均。値はすべて正 |
| `Fcc_HARMEAN(Vector)` | Double | 調和平均。値はすべて正 |
| `Fcc_QUARTILE(Vector, Int)` | Double | 四分位数 0~4。パーセンタイル 25q と同じ |
| `Fcc_SAMPLEVAR(Vector)` | Double | 標本分散(n-1):Double。n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | 標本標準偏差:Double。n>=2 |
<!-- fim -->
