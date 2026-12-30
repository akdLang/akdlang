# AKFLUX

[🇺🇸 English](../../en/libraries/AKFLUX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFLUX.md) · [🇪🇸 Español](../../es-ES/libraries/AKFLUX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFLUX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFLUX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFLUX.md) · [🇨🇳 简体中文](AKFLUX.md)

导数、积分及插值。每种方法的技术合同见 [AKFLUX.md（原文）](../../../AKFLUX.md)。

[可执行示例](../../../examples/akflux.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | 2 到 256 个节点的全局多项式插值,不外推 |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | 在严格递增的 X 上线性插值,不外推 |
| `Fcc_DERIV(Str, Number, Number)` | Double | 中心差分导数,传入 Double(Double) 函数的字面名称 |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | 复合辛普森法,传入 Double(Double) 函数的字面名称 |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | 复合梯形法,传入 Double(Double) 函数的字面名称 |
<!-- fim -->

## 计算示例

### Fcc_LAGRANGE

$$
\begin{gathered}
P(q)=\sum_{i=1}^{n}y_i\prod_{j\ne i}\frac{q-x_j}{x_i-x_j}\\
P(1.5)=0\cdot(-0.125)+1\cdot0.75+4\cdot0.375=2.25
\end{gathered}
$$

- **示例的适用条件:** 两个向量长度相同，包含 2 至 256 个有限节点，横坐标严格递增；查询点必须位于节点区间内。公式采用拉格朗日基函数。

预期输出:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_LAGRANGE($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_INTERPLIN

$$
\begin{gathered}
L(q)=y_i+\frac{q-x_i}{x_{i+1}-x_i}(y_{i+1}-y_i)\\
L(1.5)=1+\frac{1.5-1}{2-1}(4-1)=2.5
\end{gathered}
$$

- **示例的适用条件:** 两个向量长度相同，包含 2 至 8192 个有限点，横坐标严格递增；不允许外推。查询点位于 1 和 2 之间。

预期输出:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {0, 1, 2};
    Vector $VT_Y[3] = {0, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_INTERPLIN($VT_X, $VT_Y, 1.5), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_DERIV

$$
\begin{gathered}
D_h f(x)=\frac{f(x+h)-f(x-h)}{2h}\\
f(x)=x^2,\quad D_{0.125}f(2)=\frac{2.125^2-1.875^2}{0.25}=4
\end{gathered}
$$

- **示例的适用条件:** 步长 h 为正，采样值必须有限。采用中心差分近似；若可表示的采样点不同于理想采样点，则使用实际间距。

预期输出:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DERIV("Fcc_QUAD", 2, 0.125), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
4.000000
```

### Fcc_SIMPSON

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih,\quad n=2m\\
S_n=\frac h3\left(f(x_0)+4\sum_{j=1}^{m}f(x_{2j-1})+2\sum_{j=1}^{m-1}f(x_{2j})+f(x_n)\right)\\
f(x)=x^2,\quad S_2=\frac{0.5}{3}(0+4\cdot0.25+1)=\frac13
\end{gathered}
$$

- **示例的适用条件:** 子区间数 n 必须为 2 至 1,000,000 之间的偶数，所有采样值必须有限。在精确算术下，辛普森法对该二次函数给出精确值；显示结果已舍入。

预期输出:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIMPSON("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.333333
```

### Fcc_TRAPEZOID

$$
\begin{gathered}
h=\frac{b-a}{n},\quad x_i=a+ih\\
T_n=h\left(\frac{f(x_0)+f(x_n)}2+\sum_{i=1}^{n-1}f(x_i)\right)\\
f(x)=x^2,\quad T_2=0.5(0.5+0.25)=0.375
\end{gathered}
$$

- **示例的适用条件:** 子区间数 n 为 1 至 1,000,000 之间的整数，所有采样值必须有限。梯形法的结果是近似值，而不是精确积分值 1/3。

预期输出:

```akdlang
CALL_LIB AKFLUX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRAPEZOID("Fcc_QUAD", 0, 1, 2), 6) \L;
    ret 0;
::EFcc

Double Fcc_QUAD(Double $VR_X) ::
    ret $VR_X * $VR_X;
::EFcc
```
```output
0.375000
```
