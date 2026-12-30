# AKPROB

[🇺🇸 English](AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Probability distributions.

[Executable example](../../../examples/estatistica.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exact Int64 factorial; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exact Int64 C(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exact Int64 P(n,k), 0&lt;=k&lt;=n; overflow is rejected |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) of the binomial, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) of the Poisson, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Normal density (not the CDF), deviation>0 |

## Worked examples

Each standalone program demonstrates a combinatorial count or a probability distribution. Counts are exact Int values; values above the signed 64-bit limit are rejected. Binomial and Poisson results are probability masses, not cumulative probabilities. Gaussian returns a probability density, not a probability or cumulative distribution. Here x, μ and σ are dimensionless; when x has a physical unit, μ and σ have the same unit and the density has its reciprocal. All floating-point inputs must be finite; the six decimal places are display formatting, not an accuracy guarantee.

### Fcc_FACTORIAL

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
5!=120 
\end{gathered}
$$

- **Calculation:** 5! = 5·4·3·2·1 = 120.
- **Domain in the example:** n ∈ ℤ; 0 ≤ n ≤ 20.

Expected output:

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

- **Calculation:** C(10,3) = 10!/(3!·7!) = 120.
- **Domain in the example:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Expected output:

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

- **Calculation:** P(10,3) = 10!/7! = 720.
- **Domain in the example:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Expected output:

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

- **Calculation:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **Domain in the example:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

Expected output:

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

- **Calculation:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **Domain in the example:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

Expected output:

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

- **Calculation:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **Domain in the example:** x,μ,σ ∈ ℝ; σ > 0.

Expected output:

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
