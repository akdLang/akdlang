# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](AKPROB.md)

概率分布。

[可执行示例](../../../examples/estatistica.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 精确 Int64 阶乘;0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 精确 Int64 组合数 C(n,k),0<=k<=n;溢出会被拒绝 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 精确 Int64 排列数 P(n,k),0<=k<=n;溢出会被拒绝 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二项分布的 P(X=k),0<=n<=1000000,0<=k<=n,0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | 泊松分布的 P(X=k),lambda>=0,0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正态密度(非 CDF),偏差>0 |
<!-- fim -->

## 计算示例

每个独立程序展示组合计数或概率分布。计数为精确的 Int 值；超过有符号 64 位整数上限的值会被拒绝。二项分布和泊松分布的结果是单点概率，而不是累积概率。Gaussian 返回概率密度，而不是概率或累积分布函数。此处 x、μ 和 σ 均为无量纲量；若 x 具有物理单位，μ 和 σ 具有相同单位，密度的单位为其倒数。浮点输入必须为有限值；六位小数仅是显示格式，并不保证精度。

### Fcc_FACTORIAL

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
5!=120 
\end{gathered}
$$

- **计算:** 5! = 5·4·3·2·1 = 120.
- **示例中的定义域:** n ∈ ℤ; 0 ≤ n ≤ 20.

预期输出:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_FACTORIAL(5) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_COMBINATION

$$
\begin{gathered}
\binom nk=\frac{n!}{k!(n-k)!} \\
\binom{10}{3}=120 
\end{gathered}
$$

- **计算:** C(10,3) = 10!/(3!·7!) = 120.
- **示例中的定义域:** n,k ∈ ℤ; 0 ≤ k ≤ n.

预期输出:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_COMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_PERMUTATION

$$
\begin{gathered}
P(n,k)=\frac{n!}{(n-k)!} \\
 P(10,3)=720 
\end{gathered}
$$

- **计算:** P(10,3) = 10!/7! = 720.
- **示例中的定义域:** n,k ∈ ℤ; 0 ≤ k ≤ n.

预期输出:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_PERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BINOMIAL

$$
\begin{gathered}
\Pr(X=k)=\binom nk p^k(1-p)^{n-k} \\
 \binom42(0.5)^4=\frac{6}{16}=0.375 
\end{gathered}
$$

- **计算:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **示例中的定义域:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

预期输出:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BINOMIAL(4, 2, 0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.375000
```

### Fcc_POISSON

$$
\begin{gathered}
\Pr(X=k)=e^{-\lambda}\frac{\lambda^k}{k!} \\
 e^{-2}\frac{2^3}{3!}\approx0.180447 
\end{gathered}
$$

- **计算:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **示例中的定义域:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

预期输出:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POISSON(2.0, 3), 6) \L;
    ret 0;
::EFcc
```
```output
0.180447
```

### Fcc_GAUSSIAN

$$
\begin{gathered}
f(x;\mu,\sigma)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right) \\
 f(0;0,1)=\frac1{\sqrt{2\pi}} 
\end{gathered}
$$

- **计算:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **示例中的定义域:** x,μ,σ ∈ ℝ; σ > 0.

预期输出:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAUSSIAN(0.0, 0.0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.398942
```
