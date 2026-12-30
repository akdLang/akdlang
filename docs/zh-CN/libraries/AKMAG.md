# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](AKMAG.md)

通过 GMP 提供最多 16384 位的精确整数和分数。另请参阅[标准库 API 中的 AKMAG](../libraries.md#akmag)。

[可执行示例](../../../examples/precisao.akdl) · [所有库](../libraries.md)

## 容量限制

BigInt 最多 16384 位，至多 4933 个十进制数字。超出限制的结果会停止程序并给出 `limite de precisao AKMAG excedido` 错误（葡萄牙语消息）。数论和组合数学函数在计算之前检查大小；如果结果是大量因子的乘积，则逐个因子检查大小。因此极大的参数也不会耗费大量内存：`Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` 在原技术合同记录的测量中，约一毫秒后停止。

从 `BIGFIBONACCI` 开始新增的十个函数不保留名称。程序中已有自己的 `Fcc_BIGSQRT` 函数时仍使用该函数。

## 数论与组合数学

参数超出定义域会使程序报错终止。

| 函数 | 定义域 | 边界情况 |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N 为 0 至 23601 | 第 23602 项超出表示范围 |
| `Fcc_BIGCATALAN` | N 为 0 至 8202 | 第 8203 个数超出表示范围 |
| `Fcc_BIGCOMBINATION`、`Fcc_BIGPERMUTATION` | 0 <= K <= N | K = 0 时结果为 1。最大结果取决于 N 和 K |
| `Fcc_BIGLCM` | 所有整数 | 忽略符号；任一参数为零时结果为 0 |
| `Fcc_BIGSQRT` | N 不小于 0 | 向下取整：10 的平方根结果为 3 |
| `Fcc_BIGMODPOW` | 指数不小于 0 且模数大于零 | 接受负底数。模数为 1 时结果为 0；模数大于 1 且底数和指数均为 0 时结果为 1 |
| `Fcc_BIGMODINV` | 模数大于 1 且与 N 互素 | 接受负的 N |
| `Fcc_BIGISPRIME` | 所有整数 | 负数、0 和 1 返回 0 |
| `Fcc_BIGNEXTPRIME` | 所有整数 | N 小于 2 时返回 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## 素数

`Fcc_BIGISPRIME` 返回 Int，表示确定程度：

| 结果 | 含义 |
|---|---|
| 0 | 合数，或小于 2。结果确定无疑 |
| 1 | 概率素数，不能作为证明 |
| 2 | 已证明为素数。适用于所有小于 2^64 的 N |

从 2^64 开始，使用 Baillie-PSW 测试，再用对同一 N 可重复生成的伪随机底数执行一轮 Miller-Rabin 测试。虽然尚未发现通过 Baillie-PSW 测试的合数，但尚无证明能够排除这类合数的存在。因此返回 1。若只需判断是否可能为素数，请与 `> 0` 比较，而不是 `== 1`。

`Fcc_BIGNEXTPRIME` 采用相同类型的测试：小于 2^64 的结果确实为素数，大于等于该范围的结果为概率素数。被跳过且大于等于 2 的整数均为合数。

运行时间随数值大小迅速增长。`Fcc_BIGNEXTPRIME` 测试多个候选数：此前的测量表明，2048 位数值的耗时不到一秒，而从一个 16384 位数值开始的搜索耗时接近 15 分钟。实际耗时取决于输入和运行环境。如果找不到未超出范围的下一个素数，搜索也可能以容量限制错误结束。

## 密码学

**不要将 `Fcc_BIGMODPOW` 用于秘密密钥。** 计算时间取决于指数及其他数值，对运行时间的测量可能泄露密钥。同样的警告也适用于 `Fcc_BIGMODINV` 以及 AKMAG 的其他函数，它们同样不具备恒定执行时间。此外，数值在被垃圾回收前仍保留在内存中，并且不会被擦除。

这些函数适合学习、公共数据和运行时间不会泄露信息的计算。若需保护数据，请使用 [AKCRYPTO](AKCRYPTO.md)。

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | 由文本得到精确整数 |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | 精确整数加法 |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | 精确整数减法 |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | 精确整数乘法 |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | 截断的整数商 |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | 整数余数 |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | 非负整数幂 |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | 最大公约数 |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | 整数比较 -1、0、1 |
| `Fcc_BIGFACT(Int)` | BigInt | 精确阶乘 |
| `Fcc_BIGRAT(Str)` | BigRat | 由小数或分数文本得到精确有理数 |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | 由两个 BigInt 得到有理数 |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | 精确有理数加法 |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | 精确有理数减法 |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | 精确有理数乘法 |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | 精确有理数除法 |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | 有理数比较 -1、0、1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | 指定小数位的十进制文本,半数向偶数舍入 |
| `Fcc_RATNUM(BigRat)` | BigInt | 约分后的分子 |
| `Fcc_RATDEN(BigRat)` | BigInt | 约分后的正分母 |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | 斐波那契数列的精确第 N 项,N 为 0 到 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | 最小公倍数,不为负。含零时结果为零 |
| `Fcc_BIGISPRIME(BigInt N)` | Int | N 为合数或小于 2 时为 0,可能为素数时为 1,已证明为素数时为 2 |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | 大于 N 的下一个可能素数 |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Base 的 Expoente 次幂的余数,0 到 Modulo-1。请勿用于密钥 |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | N 在模下的逆元,1 到 Modulo-1。要求两数互素 |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | 整数平方根,向下取整 |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确组合数,0<=K<=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | 从 N 个元素中取 K 个的精确排列数,0<=K<=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | 精确的第 N 个卡特兰数,N 为 0 到 8202 |
<!-- fim -->

## 计算示例

以下示例涵盖 AKMAG 的全部 30 个函数。每个程序均可独立运行，使用无单位的精确整数或有理数运算。BigInt 的绝对值以及 BigRat 约分后的分子和正分母分别限制为 16,384 位。未初始化的值、无效输入、除以零以及超出大小限制的结果都会引发运行时错误。Fcc_BIGDECIMAL 返回按指定小数位数舍入的文本；需要舍入时，该文本并不表示精确的有理数。素数判定的确定性参见上文。此处的模运算仅使用公开数值，不用于秘密密钥。预期输出由所示计算推导得出。

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **计算:** 2⁶³ = 9223372036854775808.
- **定义域和限制:** 带可选符号的十进制整数字符串，不允许空白或指数表示法。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGINT("9223372036854775808") \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGADD

$$
\begin{gathered}
a+b \\
(2^{63}-1)+1=2^{63} 
\end{gathered}
$$

- **计算:** (2⁶³ − 1) + 1 = 2⁶³.
- **定义域和限制:** a,b ∈ ℤ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGADD(Fcc_BIGINT("9223372036854775807"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGSUB

$$
\begin{gathered}
a-b \\
10^{20}-1=99999999999999999999 
\end{gathered}
$$

- **计算:** 10²⁰ − 1 = 99999999999999999999.
- **定义域和限制:** a,b ∈ ℤ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSUB(Fcc_BIGINT("100000000000000000000"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
99999999999999999999
```

### Fcc_BIGMUL

$$
\begin{gathered}
ab \\
10^{10}\cdot10^{10}=10^{20} 
\end{gathered}
$$

- **计算:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **定义域和限制:** a,b ∈ ℤ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMUL(Fcc_BIGINT("10000000000"), Fcc_BIGINT("10000000000")) \L;
    ret 0;
::EFcc
```
```output
100000000000000000000
```

### Fcc_BIGQUOT

$$
\begin{gathered}
q=\operatorname{trunc}(a/b) \\
\operatorname{trunc}(-17/5)=-3 
\end{gathered}
$$

- **计算:** trunc(−17/5) = −3.
- **定义域和限制:** a,b ∈ ℤ; b ≠ 0. 商向零截断。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGQUOT(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_BIGMOD

$$
\begin{gathered}
r=a-b\operatorname{trunc}(a/b) \\
-17-5(-3)=-2 
\end{gathered}
$$

- **计算:** −17 − 5·(−3) = −2.
- **定义域和限制:** a,b ∈ ℤ; b ≠ 0. 向零截断除法的余数；余数非零时，其符号与被除数相同。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMOD(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-2
```

### Fcc_BIGPOW

$$
\begin{gathered}
a^e \\
2^{64}=18446744073709551616 
\end{gathered}
$$

- **计算:** 2⁶⁴ = 18446744073709551616.
- **定义域和限制:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPOW(Fcc_BIGINT("2"), 64) \L;
    ret 0;
::EFcc
```
```output
18446744073709551616
```

### Fcc_BIGGCD

$$
\begin{gathered}
\gcd(a,b)=\gcd(b,a\bmod b),\quad b>0 \\
\gcd(48,18)=6 
\end{gathered}
$$

- **计算:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **定义域和限制:** a,b ∈ ℤ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGGCD(Fcc_BIGINT("48"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_BIGCMP

$$
\begin{gathered}
\operatorname{cmp}(a,b)=\operatorname{sgn}(a-b) \\
\operatorname{cmp}(10,20)=-1 
\end{gathered}
$$

- **计算:** 10 < 20 ⇒ −1.
- **定义域和限制:** a,b ∈ ℤ. 根据数值的大小关系返回 −1、0 或 1。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCMP(Fcc_BIGINT("10"), Fcc_BIGINT("20")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGFACT

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
30!=265252859812191058636308480000000 
\end{gathered}
$$

- **计算:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **定义域和限制:** 0 ≤ n ≤ 1754 可表示；1755! 超出位数上限。输入检查拒绝 0…2000 范围之外的 n。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFACT(30) \L;
    ret 0;
::EFcc
```
```output
265252859812191058636308480000000
```

### Fcc_BIGRAT

$$
0.125=\frac{125}{1000}=\frac18
$$

- **计算:** 0.125 = 125/1000 = 1/8.
- **定义域和限制:** 带可选符号的十进制整数、有限小数或分数字符串；小数点为 '.'，分母不得为零。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGRAT("0.125") \L;
    ret 0;
::EFcc
```
```output
1/8
```

### Fcc_RATFROM

$$
\begin{gathered}
\frac{a}{b},\ b\ne0 \\
\frac6{-8}=-\frac34 
\end{gathered}
$$

- **计算:** 6/(−8) = −3/4.
- **定义域和限制:** a,b ∈ ℤ; b ≠ 0.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATFROM(Fcc_BIGINT("6"), Fcc_BIGINT("-8")) \L;
    ret 0;
::EFcc
```
```output
-3/4
```

### Fcc_RATADD

$$
\begin{gathered}
\frac ab+\frac cd=\frac{ad+bc}{bd} \\
\frac13+\frac16=\frac12 
\end{gathered}
$$

- **计算:** 1/3 + 1/6 = 3/6 = 1/2.
- **定义域和限制:** a,b ∈ ℚ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATADD(Fcc_BIGRAT("1/3"), Fcc_BIGRAT("1/6")) \L;
    ret 0;
::EFcc
```
```output
1/2
```

### Fcc_RATSUB

$$
\begin{gathered}
\frac ab-\frac cd=\frac{ad-bc}{bd} \\
\frac56-\frac14=\frac7{12} 
\end{gathered}
$$

- **计算:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **定义域和限制:** a,b ∈ ℚ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATSUB(Fcc_BIGRAT("5/6"), Fcc_BIGRAT("1/4")) \L;
    ret 0;
::EFcc
```
```output
7/12
```

### Fcc_RATMUL

$$
\begin{gathered}
\frac ab\frac cd=\frac{ac}{bd} \\
\frac23\cdot\frac9{10}=\frac35 
\end{gathered}
$$

- **计算:** (2/3)·(9/10) = 18/30 = 3/5.
- **定义域和限制:** a,b ∈ ℚ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATMUL(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("9/10")) \L;
    ret 0;
::EFcc
```
```output
3/5
```

### Fcc_RATDIV

$$
\begin{gathered}
\frac ab\div\frac cd=\frac{ad}{bc} \\
\frac34\div\frac25=\frac{15}8 
\end{gathered}
$$

- **计算:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **定义域和限制:** a,b ∈ ℚ; b ≠ 0.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDIV(Fcc_BIGRAT("3/4"), Fcc_BIGRAT("2/5")) \L;
    ret 0;
::EFcc
```
```output
15/8
```

### Fcc_RATCMP

$$
\begin{gathered}
\operatorname{cmp}(a/b,c/d)=\operatorname{sgn}(ad-bc),\quad b,d>0 \\
\operatorname{cmp}(2/3,3/4)=-1 
\end{gathered}
$$

- **计算:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **定义域和限制:** a,b ∈ ℚ. 根据数值的大小关系返回 −1、0 或 1。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATCMP(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("3/4")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGDECIMAL

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(1/8)=0.12 
\end{gathered}
$$

- **计算:** 1/8 = 0.125 → 0.12.
- **定义域和限制:** x ∈ ℚ; d ∈ ℤ. 小数位数为 0 ≤ d ≤ 4096；恰好处于中间值时，舍入到末位为偶数的相邻值，本例为 2。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGDECIMAL(Fcc_BIGRAT("1/8"), 2) \L;
    ret 0;
::EFcc
```
```output
0.12
```

### Fcc_RATNUM

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow p=-3 
\end{gathered}
$$

- **计算:** −6/8 = −3/4 ⇒ −3.
- **定义域和限制:** x ∈ ℚ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATNUM(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_RATDEN

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow q=4 
\end{gathered}
$$

- **计算:** −6/8 = −3/4 ⇒ 4.
- **定义域和限制:** x ∈ ℚ.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDEN(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGFIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_{10}=55 
\end{gathered}
$$

- **计算:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **定义域和限制:** n ∈ ℤ; 0 ≤ n ≤ 23601.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(10) \L;
    ret 0;
::EFcc
```
```output
55
```

### Fcc_BIGLCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(12,18)=36 
\end{gathered}
$$

- **计算:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **定义域和限制:** a,b ∈ ℤ. 任一参数为零时，结果为 0；否则最小公倍数为非负数。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGLCM(Fcc_BIGINT("12"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
36
```

### Fcc_BIGISPRIME

$$
\begin{gathered}
\sqrt{97}<10,\quad97\bmod2=1,\ 97\bmod3=1,\ 97\bmod5=2,\ 97\bmod7=6 \\
97\in\mathbb P 
\end{gathered}
$$

- **计算:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **定义域和限制:** n ∈ ℤ. n ≤ 1 时返回 0；2 表示已确定为素数，1 表示可能为素数。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGISPRIME(Fcc_BIGINT("97")) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_BIGNEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(13)=17 
\end{gathered}
$$

- **计算:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **定义域和限制:** n ∈ ℤ. 下一个素数候选值严格大于 n；n < 2 时返回 2。对于较大的数值，请参见上文有关确定性的说明。

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("13")) \L;
    ret 0;
::EFcc
```
```output
17
```

### Fcc_BIGMODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod1000=24 
\end{gathered}
$$

- **计算:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **定义域和限制:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L;
    ret 0;
::EFcc
```
```output
24
```

### Fcc_BIGMODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **计算:** 3·4 = 12 ≡ 1 (mod 11).
- **定义域和限制:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODINV(Fcc_BIGINT("3"), Fcc_BIGINT("11")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGSQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{10}\rfloor=3 
\end{gathered}
$$

- **计算:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **定义域和限制:** n ∈ ℤ; n ≥ 0.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSQRT(Fcc_BIGINT("10")) \L;
    ret 0;
::EFcc
```
```output
3
```

### Fcc_BIGCOMBINATION

$$
\begin{gathered}
\binom nk=\frac{n!}{k!(n-k)!} \\
\binom{10}{3}=120 
\end{gathered}
$$

- **计算:** C(10,3) = 10!/(3!·7!) = 120.
- **定义域和限制:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCOMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_BIGPERMUTATION

$$
\begin{gathered}
P(n,k)=\frac{n!}{(n-k)!} \\
 P(10,3)=720 
\end{gathered}
$$

- **计算:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **定义域和限制:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BIGCATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=14 
\end{gathered}
$$

- **计算:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **定义域和限制:** n ∈ ℤ; 0 ≤ n ≤ 8202.

预期输出:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```
