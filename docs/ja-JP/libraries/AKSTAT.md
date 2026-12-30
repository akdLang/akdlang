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

## 計算例

すべての例では有限の無次元データを使用します。母分散と母共分散の除数は n、不偏分散の除数は n−1 です。データに単位がある場合、平均と標準偏差は元の単位を持ち、分散はその単位の二乗、共分散は二つの単位の積となります。ピアソンの相関係数は無次元です。回帰の戻り値は [傾き, 切片] です。最頻値が複数ある場合は最小値を採用します。小数点以下6桁は表示形式であり、精度を保証するものではありません。

### Fcc_MEAN

- **計算:** (1+2+3+4)/4 = 2.5.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 3, 4};
    Psh >> Fcc_FMTFIXED(Fcc_MEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_MEDIAN

- **計算:** (2+4)/2 = 3.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 4, 8};
    Psh >> Fcc_FMTFIXED(Fcc_MEDIAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_MODE

- **計算:** freq(2)=freq(3)=2; min{2,3}=2.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {3, 2, 3, 2};
    Psh >> Fcc_FMTFIXED(Fcc_MODE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
```

### Fcc_VARIANCE

- **計算:** μ=2; σ²=((1−2)²+(2−2)²+(3−2)²)/3=2/3.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_VARIANCE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.666667
```

### Fcc_STDDEV

- **計算:** σ=√(2/3)≈0.816497.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_STDDEV($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.816497
```

### Fcc_MIN

- **計算:** min{4,−2,7}=−2.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MIN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_MAX

- **計算:** max{4,−2,7}=7.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MAX($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
7.000000
```

### Fcc_SUM

- **計算:** 1.5+2.25−0.5=3.25.
- **例の定義域:** 有限の実数値からなる空でないベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1.5, 2.25, -0.5};
    Psh >> Fcc_FMTFIXED(Fcc_SUM($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.250000
```

### Fcc_PERCENTILE

- **計算:** h=(4−1)·25/100=0.75; 10+0.75(20−10)=17.5.
- **例の定義域:** 空でないベクトル。0 ≤ p ≤ 100。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_PERCENTILE($VT_X, 25.0), 6) \L;
    ret 0;
::EFcc
```
```output
17.500000
```

### Fcc_COVARIANCE

- **計算:** μₓ=2; μᵧ=4; cov(X,Y)=((−1)(−2)+0+1·2)/3=4/3.
- **例の定義域:** 長さが等しい空でない二つのベクトル。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {2, 4, 6};
    Psh >> Fcc_FMTFIXED(Fcc_COVARIANCE($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
1.333333
```

### Fcc_CORRELATION

- **計算:** cov(X,Y)=−2/3; σₓ=σᵧ=√(2/3); r=−1.
- **例の定義域:** 長さが等しい二つのベクトル。どちらも定数ベクトルではないこと。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 2, 1};
    Psh >> Fcc_FMTFIXED(Fcc_CORRELATION($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
-1.000000
```

### Fcc_REGRESSION

- **計算:** Y=2X+1; a=2; b=1.
- **例の定義域:** 長さが等しい二つのベクトル。X は定数ベクトルではないこと。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 5, 7};
    Vector $VT_MODEL = Fcc_REGRESSION($VT_X, $VT_Y);
    Psh >> Fcc_FMTFIXED($VT_MODEL[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_MODEL[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
1.000000
```

### Fcc_GEOMEAN

- **計算:** (1·4·16)^(1/3)=4.
- **例の定義域:** すべての値が厳密に正。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 4, 16};
    Psh >> Fcc_FMTFIXED(Fcc_GEOMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_HARMEAN

- **計算:** 2/(1/2+1/4)=8/3.
- **例の定義域:** すべての値が厳密に正。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {2, 4};
    Psh >> Fcc_FMTFIXED(Fcc_HARMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.666667
```

### Fcc_QUARTILE

- **計算:** p=25·3=75; h=2.25; 30+0.25(40−30)=32.5.
- **例の定義域:** 空でないベクトル。q ∈ ℤ、0 ≤ q ≤ 4。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_QUARTILE($VT_X, 3), 6) \L;
    ret 0;
::EFcc
```
```output
32.500000
```

### Fcc_SAMPLEVAR

- **計算:** s²=(1+0+1)/(3−1)=1.
- **例の定義域:** n ≥ 2。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLEVAR($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_SAMPLESTD

- **計算:** s=√((1+0+1)/(3−1))=1.
- **例の定義域:** n ≥ 2。

期待される出力:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLESTD($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```
