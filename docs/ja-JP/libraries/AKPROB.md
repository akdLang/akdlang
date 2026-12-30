# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKPROB.md) · [🇯🇵 日本語](AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

確率分布。

[実行可能なサンプル](../../../examples/estatistica.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | 正確な Int64 階乗。0<=n<=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | 正確な Int64 の C(n,k)、0<=k<=n。オーバーフローは拒否 |
| `Fcc_PERMUTATION(Int, Int)` | Int | 正確な Int64 の P(n,k)、0<=k<=n。オーバーフローは拒否 |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | 二項分布の P(X=k)、0<=n<=1000000、0<=k<=n、0<=p<=1 |
| `Fcc_POISSON(Double, Int)` | Double | ポアソン分布の P(X=k)、lambda>=0、0<=k<=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | 正規分布の確率密度（累積分布関数ではない）。標準偏差 > 0 |
<!-- fim -->

## 計算例

各プログラムは単独で実行でき、組合せの個数または確率分布を示します。個数は厳密な Int 値で、符号付き64ビット整数の上限を超える場合は拒否されます。二項分布とポアソン分布の結果は各点の確率であり、累積確率ではありません。Gaussian は確率や累積分布関数ではなく確率密度を返します。ここで x、μ、σ は無次元です。x が物理的な単位を持つ場合、μ と σ は同じ単位を持ち、密度の単位はその逆数になります。浮動小数点の入力は有限値でなければなりません。小数点以下6桁は表示形式であり、精度を保証するものではありません。

### Fcc_FACTORIAL

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
5!=120 
\end{gathered}
$$

- **計算:** 5! = 5·4·3·2·1 = 120.
- **例での定義域:** n ∈ ℤ; 0 ≤ n ≤ 20.

期待される出力:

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

- **計算:** C(10,3) = 10!/(3!·7!) = 120.
- **例での定義域:** n,k ∈ ℤ; 0 ≤ k ≤ n.

期待される出力:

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

- **計算:** P(10,3) = 10!/7! = 720.
- **例での定義域:** n,k ∈ ℤ; 0 ≤ k ≤ n.

期待される出力:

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

- **計算:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **例での定義域:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

期待される出力:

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

- **計算:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **例での定義域:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

期待される出力:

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

- **計算:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **例での定義域:** x,μ,σ ∈ ℝ; σ > 0.

期待される出力:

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
