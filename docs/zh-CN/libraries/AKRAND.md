# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](AKRAND.md)

使用种子生成可复现的伪随机数。不适用于安全用途；请使用 [AKCRYPTO](AKCRYPTO.md) 的 `RANDOMHEX`。

[可执行示例](../../../examples/montecarlo.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SEED(Int)` | Int | 设置种子;返回 Int 0 |
| `Fcc_RANDOM()` | Double | [0,1) 上的均匀 Double |
| `Fcc_RANDINT(Int, Int)` | Int | [a,b]（含端点）上的均匀 Int,可覆盖整个 Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | [a,b) 上的 Double;若相等则返回 a |
| `Fcc_NORMAL(Double, Double)` | Double | 正态样本;偏差 >=0,为零时返回均值 |
| `Fcc_SHUFFLE(Vector)` | Vector | 返回打乱后的新向量,不改变原向量 |
<!-- fim -->

## 计算示例

每个程序验证确定性的性质，而不假定某个特定的随机序列。条件成立时输出 1，否则输出 0。固定种子可在相同实现中复现随机序列，但不保证跨版本的可复现性。这些测试不验证分布质量或密码学安全性。

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **计算:** R₁ = R₂ (seed = 42).
- **示例定义域:** 整数种子；函数返回 0。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Int $VR_STATUS = Fcc_SEED(42);
    Double $VR_A = Fcc_RANDOM();
    Fcc_SEED(42);
    Double $VR_B = Fcc_RANDOM();
    IF $VR_STATUS == 0 && $VR_A == $VR_B ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDOM

$$
X\in[0,1)
$$

- **计算:** 0 ≤ x < 1.
- **示例定义域:** [0,1) 内的均匀随机值。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_RANDOM();
    IF $VR_X >= 0.0 && $VR_X < 1.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDINT

$$
\begin{gathered}
X\in\{a,a+1,\ldots,b\} \\
 3\le X\le7,\quad X\in\mathbb Z 
\end{gathered}
$$

- **计算:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **示例定义域:** 整数上下界 a ≤ b，包含两端。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Int $VR_X = Fcc_RANDINT(3, 7);
    IF $VR_X >= 3 && $VR_X <= 7 && Fcc_RANDINT(5, 5) == 5 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_UNIFORM

$$
\begin{gathered}
a\le X<b,\quad a<b \\
2\le X<5,\quad U(2,2)=2 
\end{gathered}
$$

- **计算:** 2 ≤ x < 5; U(2,2)=2.
- **示例定义域:** 有限上下界 a ≤ b；若相等，则返回 a。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_UNIFORM(2.0, 5.0);
    IF $VR_X >= 2.0 && $VR_X < 5.0 && Fcc_UNIFORM(2.0, 2.0) == 2.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_NORMAL

$$
\begin{gathered}
X=\mu+\sigma Z,\quad Z\sim\mathcal N(0,1) \\
\sigma=0\Rightarrow X=\mu=4 
\end{gathered}
$$

- **计算:** σ=0 ⇒ X=μ=4.
- **示例定义域:** 有限均值和有限标准差 σ ≥ 0；σ=0 时返回均值。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_NORMAL(4.0, 0.0);
    IF $VR_X == 4.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_SHUFFLE

$$
\begin{gathered}
Y=(x_{\pi(1)},\ldots,x_{\pi(n)}),\quad\pi\in S_n \\
 \operatorname{sort}(Y)=(1,2,3) 
\end{gathered}
$$

- **计算:** sort(Y)=[1,2,3]; X=[1,2,3].
- **示例定义域:** 返回向量为输入向量的一个排列；输入不变。

预期输出:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y = Fcc_SHUFFLE($VT_X);
    IF $VT_X[0] == 1.0 && $VT_X[1] == 2.0 && $VT_X[2] == 3.0 && ($VT_Y[0] == 1.0 || $VT_Y[1] == 1.0 || $VT_Y[2] == 1.0) && ($VT_Y[0] == 2.0 || $VT_Y[1] == 2.0 || $VT_Y[2] == 2.0) && ($VT_Y[0] == 3.0 || $VT_Y[1] == 3.0 || $VT_Y[2] == 3.0) ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```
