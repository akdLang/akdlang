# AKMAG

[🇺🇸 English](AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

Exact integers and fractions, with up to 16384 bits, implemented using GMP. See also the [standard library API](../libraries.md#akmag).

[Executable example](../../../examples/precisao.akdl) · [All libraries](README.md)

## Size limit

A BigInt has up to 16384 bits, at most 4933 digits. A larger result stops the program with `limite de precisao AKMAG excedido`. The number-theory and combinatorics functions check the size before calculation or, when the result is the product of many factors, after each factor. Thus a huge argument does not consume excessive memory: `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` is reported to stop in about one millisecond in the source contract; this is not a universal timing guarantee.

The ten functions from `BIGFIBONACCI` onward do not reserve their names. A program that already defines `Fcc_BIGSQRT` continues to use its own function.

## Number theory and combinatorics

An argument outside the domain stops the program with an error.

| Function | Domain | At the boundaries |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N from 0 to 23601 | Term 23602 does not fit |
| `Fcc_BIGCATALAN` | N from 0 to 8202 | Number 8203 does not fit |
| `Fcc_BIGCOMBINATION`, `Fcc_BIGPERMUTATION` | 0 <= K <= N | With K = 0, gives 1. The largest result depends on N and K |
| `Fcc_BIGLCM` | All | Sign ignored. With zero, gives 0 |
| `Fcc_BIGSQRT` | N from 0 | Rounds down: the square root of 10 is 3 |
| `Fcc_BIGMODPOW` | Exponent from 0 and modulus greater than zero | Negative base accepted. Modulus 1 gives 0. Base 0 with exponent 0 gives 1 when modulus is greater than 1 |
| `Fcc_BIGMODINV` | Modulus greater than 1, with no common factor with N | Negative N accepted |
| `Fcc_BIGISPRIME` | All | Negative numbers, 0 and 1 give 0 |
| `Fcc_BIGNEXTPRIME` | All | For N less than 2, gives 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## Prime numbers

`Fcc_BIGISPRIME` returns an Int with the degree of certainty:

| Result | Meaning |
|---|---|
| 0 | Composite, or less than 2. Always certain |
| 1 | Probably prime. This is not a proof |
| 2 | Prime, with proof. Applies to every N less than 2^64 |

From 2^64 onward, the test is Baillie-PSW, followed by one round of Miller-Rabin with a pseudorandom base that is repeatable for the same N. No composite is known to pass Baillie-PSW, but there is also no proof that none exists. This is why the result is 1. To check simply whether it is considered prime, compare with `> 0`, not with `== 1`.

`Fcc_BIGNEXTPRIME` uses the same kind of test: a result less than 2^64 is certainly prime, and above it is probably prime. Every skipped integer greater than 1 is composite.

Time grows rapidly with size. `Fcc_BIGNEXTPRIME` tests multiple candidates: a historical measurement reported fractions of a second with 2048 bits and a search starting from a 16384-bit number took almost 15 minutes; timings depend on the input and environment. There the search may also stop with a size-limit error if no further prime fits.

## Cryptography

**Do not use `Fcc_BIGMODPOW` with secret keys.** The calculation time depends on the exponent and other values, and someone measuring that time may discover the key. The same caution applies to `Fcc_BIGMODINV` and the other AKMAG functions, which are also not constant-time. Moreover, values remain in memory until collection and are not wiped.

The functions are for study, public data and calculations where timing reveals nothing. To protect data, use [AKCRYPTO](AKCRYPTO.md).

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Exact integer from a text |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Exact integer sum |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Exact integer difference |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Exact integer product |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Truncated integer quotient |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Integer remainder |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Non-negative integer power |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Greatest common divisor |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Integer comparison -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Exact factorial |
| `Fcc_BIGRAT(Str)` | BigRat | Exact rational from a decimal or fraction in text |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Rational from two BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Exact rational sum |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Exact rational difference |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Exact rational product |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | Exact rational division |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Rational comparison -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Decimal with explicit places, rounding half to even |
| `Fcc_RATNUM(BigRat)` | BigInt | Reduced numerator |
| `Fcc_RATDEN(BigRat)` | BigInt | Reduced positive denominator |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Exact term N of the Fibonacci sequence, with N from 0 to 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Least common multiple, never negative. With zero, the result is zero |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0 if N is composite or less than 2, 1 if probably prime, 2 if proven prime |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Next probable prime, greater than N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Remainder of Base raised to Expoente, from 0 to Modulo-1. Do not use with secret keys |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverse of N in the modulus, from 1 to Modulo-1. Requires coprime numbers |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Integer square root, rounded down |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Exact combinations of N elements taken K at a time, with 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Exact permutations of N elements taken K at a time, with 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Exact Catalan number of order N, with N from 0 to 8202 |

## Worked examples

These examples cover all 30 AKMAG functions. Each program is standalone and uses exact, dimensionless integer or rational arithmetic. BigInt magnitudes and the reduced numerator and positive denominator of BigRat are limited to 16,384 bits each. Uninitialized values, invalid input, division by zero and results beyond the supported size cause a runtime error. Fcc_BIGDECIMAL returns text rounded at the requested decimal place, not an exact rational when rounding is needed. Prime-testing results have the certainty described above. Modular arithmetic here uses public values only, not secret keys. The expected outputs follow from the calculations shown.

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **Calculation:** 2⁶³ = 9223372036854775808.
- **Domain and limits:** Signed decimal integer text, without whitespace or exponent notation.

Expected output:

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

- **Calculation:** (2⁶³ − 1) + 1 = 2⁶³.
- **Domain and limits:** a,b ∈ ℤ.

Expected output:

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

- **Calculation:** 10²⁰ − 1 = 99999999999999999999.
- **Domain and limits:** a,b ∈ ℤ.

Expected output:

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

- **Calculation:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **Domain and limits:** a,b ∈ ℤ.

Expected output:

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

- **Calculation:** trunc(−17/5) = −3.
- **Domain and limits:** a,b ∈ ℤ; b ≠ 0. Quotient truncated toward zero.

Expected output:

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

- **Calculation:** −17 − 5·(−3) = −2.
- **Domain and limits:** a,b ∈ ℤ; b ≠ 0. Remainder of truncated division, with the sign of the dividend when nonzero.

Expected output:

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

- **Calculation:** 2⁶⁴ = 18446744073709551616.
- **Domain and limits:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

Expected output:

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

- **Calculation:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **Domain and limits:** a,b ∈ ℤ.

Expected output:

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

- **Calculation:** 10 < 20 ⇒ −1.
- **Domain and limits:** a,b ∈ ℤ. Result −1, 0 or 1 according to the ordering.

Expected output:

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

- **Calculation:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **Domain and limits:** 0 ≤ n ≤ 1754 fits; 1755! exceeds the bit limit. The input guard rejects n outside 0…2000.

Expected output:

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

- **Calculation:** 0.125 = 125/1000 = 1/8.
- **Domain and limits:** Signed decimal integer, finite decimal or fraction text using '.' for the decimal point; nonzero denominator.

Expected output:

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

- **Calculation:** 6/(−8) = −3/4.
- **Domain and limits:** a,b ∈ ℤ; b ≠ 0.

Expected output:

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

- **Calculation:** 1/3 + 1/6 = 3/6 = 1/2.
- **Domain and limits:** a,b ∈ ℚ.

Expected output:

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

- **Calculation:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **Domain and limits:** a,b ∈ ℚ.

Expected output:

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

- **Calculation:** (2/3)·(9/10) = 18/30 = 3/5.
- **Domain and limits:** a,b ∈ ℚ.

Expected output:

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

- **Calculation:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **Domain and limits:** a,b ∈ ℚ; b ≠ 0.

Expected output:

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

- **Calculation:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **Domain and limits:** a,b ∈ ℚ. Result −1, 0 or 1 according to the ordering.

Expected output:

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

- **Calculation:** 1/8 = 0.125 → 0.12.
- **Domain and limits:** x ∈ ℚ; d ∈ ℤ. 0 ≤ d ≤ 4096 decimal places; ties round to the nearest even last digit, here 2.

Expected output:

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

- **Calculation:** −6/8 = −3/4 ⇒ −3.
- **Domain and limits:** x ∈ ℚ.

Expected output:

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

- **Calculation:** −6/8 = −3/4 ⇒ 4.
- **Domain and limits:** x ∈ ℚ.

Expected output:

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

- **Calculation:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **Domain and limits:** n ∈ ℤ; 0 ≤ n ≤ 23601.

Expected output:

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

- **Calculation:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **Domain and limits:** a,b ∈ ℤ. For either argument zero, the result is 0; otherwise the least common multiple is nonnegative.

Expected output:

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

- **Calculation:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **Domain and limits:** n ∈ ℤ. For n ≤ 1 the result is 0; 2 means proven prime, 1 means probably prime.

Expected output:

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

- **Calculation:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **Domain and limits:** n ∈ ℤ. The next prime candidate is strictly greater than n; for n < 2 the result is 2. For large values consult the certainty caveat above.

Expected output:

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

- **Calculation:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **Domain and limits:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

Expected output:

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

- **Calculation:** 3·4 = 12 ≡ 1 (mod 11).
- **Domain and limits:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

Expected output:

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

- **Calculation:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **Domain and limits:** n ∈ ℤ; n ≥ 0.

Expected output:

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

- **Calculation:** C(10,3) = 10!/(3!·7!) = 120.
- **Domain and limits:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Expected output:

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

- **Calculation:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **Domain and limits:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Expected output:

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

- **Calculation:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **Domain and limits:** n ∈ ℤ; 0 ≤ n ≤ 8202.

Expected output:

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
