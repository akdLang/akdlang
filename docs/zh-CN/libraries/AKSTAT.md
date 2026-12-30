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

## 计算示例

所有示例均使用有限的无量纲数据。总体方差和总体协方差的除数为 n，样本方差的除数为 n−1。如果数据具有单位，则均值和标准差保留原单位，方差的单位为原单位的平方，协方差的单位为两个单位的乘积，而皮尔逊相关系数无量纲。回归返回 [斜率, 截距]。出现多个众数时，取最小值。保留六位小数仅为显示格式，并不保证计算精度。

公式中带括号的下标表示按升序排列后的数值：x₍₁₎ ≤ … ≤ x₍ₙ₎。不带括号的 xᵢ 和 yᵢ 表示按原顺序配对的观测值。

### Fcc_MEAN

$$
\begin{gathered}
\bar x=\frac1n\sum_{i=1}^{n}x_i \\
\bar x=\frac{1+2+3+4}{4}=2.5 
\end{gathered}
$$

- **计算:** (1+2+3+4)/4 = 2.5.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
\operatorname{Md}(x)=\begin{cases}x_{((n+1)/2)}&n\equiv1\pmod2\\\frac{x_{(n/2)}+x_{(n/2+1)}}2&n\equiv0\pmod2\end{cases} \\
\operatorname{Md}(1,2,4,8)=\frac{2+4}2=3 
\end{gathered}
$$

- **计算:** (2+4)/2 = 3.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
\operatorname{Mo}(x)=\min\left\{v:\#\{i:x_i=v\}=\max_{u\in x}\#\{i:x_i=u\}\right\} \\
\operatorname{Mo}(3,2,3,2)=2 
\end{gathered}
$$

- **计算:** freq(2)=freq(3)=2; min{2,3}=2.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
\sigma^2=\frac1n\sum_{i=1}^n(x_i-\bar x)^2 \\
\sigma^2(1,2,3)=\frac{1+0+1}3=\frac23 
\end{gathered}
$$

- **计算:** μ=2; σ²=((1−2)²+(2−2)²+(3−2)²)/3=2/3.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
\sigma=\sqrt{\frac1n\sum_{i=1}^n(x_i-\bar x)^2} \\
\sigma(1,2,3)=\sqrt{\frac23} 
\end{gathered}
$$

- **计算:** σ=√(2/3)≈0.816497.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
m=\min_{1\le i\le n}x_i \\
\min(4,-2,7)=-2 
\end{gathered}
$$

- **计算:** min{4,−2,7}=−2.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
m=\max_{1\le i\le n}x_i \\
\max(4,-2,7)=7 
\end{gathered}
$$

- **计算:** max{4,−2,7}=7.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
S=\sum_{i=1}^n x_i \\
1.5+2.25-0.5=3.25 
\end{gathered}
$$

- **计算:** 1.5+2.25−0.5=3.25.
- **示例定义域:** 由有限实数构成的非空向量。

预期输出:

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

$$
\begin{gathered}
h=(n-1)p/100,\ j=\lfloor h\rfloor,\ t=h-j;\quad Q(p)=(1-t)x_{(j+1)}+t x_{(\min(j+2,n))} \\
 Q(25)=10+0.75(20-10)=17.5 
\end{gathered}
$$

- **计算:** h=(4−1)·25/100=0.75; 10+0.75(20−10)=17.5.
- **示例定义域:** 非空向量；0 ≤ p ≤ 100。

预期输出:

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

$$
\begin{gathered}
\operatorname{cov}(X,Y)=\frac1n\sum_{i=1}^n(x_i-\bar x)(y_i-\bar y) \\
\operatorname{cov}(X,Y)=\frac{2+0+2}{3}=\frac43 
\end{gathered}
$$

- **计算:** μₓ=2; μᵧ=4; cov(X,Y)=((−1)(−2)+0+1·2)/3=4/3.
- **示例定义域:** 两个长度相等的非空向量。

预期输出:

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

$$
\begin{gathered}
r=\frac{\operatorname{cov}(X,Y)}{\sigma_X\sigma_Y} \\
 r=\frac{-2/3}{2/3}=-1 
\end{gathered}
$$

- **计算:** cov(X,Y)=−2/3; σₓ=σᵧ=√(2/3); r=−1.
- **示例定义域:** 两个长度相等的向量，均不能为常量向量。

预期输出:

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

$$
\begin{gathered}
a=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2},\quad b=\bar y-a\bar x \\
 (a,b)=(2,1) 
\end{gathered}
$$

- **计算:** Y=2X+1; a=2; b=1.
- **示例定义域:** 两个长度相等的向量；X 不能为常量向量。

预期输出:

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

$$
\begin{gathered}
G=\left(\prod_{i=1}^n x_i\right)^{1/n} \\
 G(1,4,16)=\sqrt[3]{64}=4 
\end{gathered}
$$

- **计算:** (1·4·16)^(1/3)=4.
- **示例定义域:** 所有数值严格大于零。

预期输出:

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

$$
\begin{gathered}
H=\frac n{\sum_{i=1}^n 1/x_i} \\
 H(2,4)=\frac2{1/2+1/4}=\frac83 
\end{gathered}
$$

- **计算:** 2/(1/2+1/4)=8/3.
- **示例定义域:** 所有数值严格大于零。

预期输出:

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

$$
\begin{gathered}
Q_q=Q(25q) \\
 Q_3=30+0.25(40-30)=32.5 
\end{gathered}
$$

- **计算:** p=25·3=75; h=2.25; 30+0.25(40−30)=32.5.
- **示例定义域:** 非空向量；q ∈ ℤ，0 ≤ q ≤ 4。

预期输出:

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

$$
\begin{gathered}
s^2=\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2 \\
 s^2(1,2,3)=\frac{1+0+1}{2}=1 
\end{gathered}
$$

- **计算:** s²=(1+0+1)/(3−1)=1.
- **示例定义域:** n ≥ 2。

预期输出:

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

$$
\begin{gathered}
s=\sqrt{\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2} \\
 s(1,2,3)=1 
\end{gathered}
$$

- **计算:** s=√((1+0+1)/(3−1))=1.
- **示例定义域:** n ≥ 2。

预期输出:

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
