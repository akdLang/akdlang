# AKMATH

[🇺🇸 English](AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMATH.md)

Elementary mathematical functions on Int and Double. Angles are in radians, and `PI` is a language constant.

[Executable example](../../../examples/calculo.akdl) · [All libraries](README.md)

## Rounding and truncation

| I need | Use |
|---|---|
| A number with N decimal places, to continue calculating | `Fcc_ROUND(Valor, N)` |
| Text with N decimal places, for display | `Fcc_FMTFIXED(Valor, N)`, from AKFORMAT |
| Nearest integer | `Fcc_ROUNDINT(Valor)`, from AKCONVERT |
| Remove the fractional part | `Int(Valor)` |
| Remove the fractional part while retaining Double, including outside the Int range | `Fcc_TRUNC(Valor)` |
| Only the fractional part | `Fcc_FRAC(Valor)` |
| Exact monetary amounts | Cents in Int and `Fcc_FMTMONEY`, or BigRat |

`Fcc_ROUND` decides according to the exact binary value, like `Fcc_FMTFIXED`. Thus 2.675 becomes 2.67: the closest representable Double to 2.675 is slightly below it.

The functions added after the first 14, starting from `ROUND`, do not reserve their names. A program that already defines `Fcc_ROUND` continues to use its own function.

## Domains and special values

A function that returns Double does not stop the program because of the value: outside the domain, its result is NaN; a result that is too large is infinite. `Fcc_SIGN` returns Int, which cannot represent NaN, so it stops with an error when given one. Within an AKSOLVER or AKFLUX method, the method's rules on underflow and finite values also apply.

| Function | NaN when | At the boundaries |
|---|---|---|
| `Fcc_CBRT` | Never, except for NaN input | Accepts negatives: -8 gives -2 |
| `Fcc_NROOT` | Order less than 1, or a negative value with even order | Odd orders accept negatives: the fifth root of -32 is -2 |
| `Fcc_LOG2` | Negative value | Zero gives -infinity, as in `Fcc_LN` |
| `Fcc_LOGBASE` | Negative value, or base less than or equal to 0, equal to 1 or infinite | Zero gives -infinity with a base greater than 1 and +infinity with a smaller base |
| `Fcc_LOG1P` | Value less than -1 | -1 gives -infinity |
| `Fcc_FRAC` | Infinite value | Preserves the sign: -2.75 gives -0.75 |
| `Fcc_HYPOT` | One argument is NaN and the other is not infinite | An infinite argument gives infinity |
| `Fcc_SINH`, `Fcc_COSH`, `Fcc_EXPM1` | Never, except for NaN input | Infinity when the result exceeds the Double range |
| `Fcc_ACOSH` | Value less than 1 | 1 gives 0 |
| `Fcc_ATANH` | Value outside -1 to 1 | -1 and 1 give -infinity and +infinity |
| `Fcc_HARMONIC` | Negative N | 0 gives 0 |

**Accuracy:** near zero, prefer `Fcc_LOG1P(X)` to `Fcc_LN(1+X)`, `Fcc_EXPM1(X)` to `Fcc_EXP(X)-1`, and the hyperbolic functions to formulas using `Fcc_EXP`. The formulas lose digits due to cancellation. Tests compare the functions against values calculated with 60 digits, using a relative tolerance of 1e-15.

## Integers

The number-theory functions work with Int and are exact. An Int has no value that means "outside the domain", so an invalid argument or a result that does not fit stops the program with an error. Functions that return Bool respond with FALSE.

`Fcc_PRIMES`, `Fcc_DIVISORS` and `Fcc_PRIMEFACTORS` fill an Int array of the program and return the count. The remaining positions are unchanged. If the results do not fit, the program stops with an error that reports how many there are. A partial list is never returned.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| Function | Size that is always sufficient |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 103680 for any Int; 1344 for numbers up to 1 billion |
| `Fcc_PRIMES` | The count of numbers in the interval. There are 78,498 primes from 1 to 1,000,000 |

| Function | Limits |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin with bases that prove the result for every Int. It is not probabilistic |
| `Fcc_PRIMES` | Up to 10,000,000 numbers per call, with Inicio less than or equal to Fim. Split a larger interval into parts |
| `Fcc_PRIMEFACTORS`, `Fcc_DIVISORS`, `Fcc_TOTIENT` | Number greater than zero |
| `Fcc_GCD`, `Fcc_LCM` | The result is never negative. `Fcc_GCD(0, 0)` is 0 |
| `Fcc_MODPOW` | Exponent at least 0 and modulus greater than 0. Accepts a negative base |
| `Fcc_MODINV` | Modulus greater than 1 and coprime numbers |

**Security:** `Fcc_MODPOW` and `Fcc_MODINV` are not suitable for cryptography. Execution time depends on the values and may reveal a key, and 63 bits are too few. Use [AKCRYPTO](AKCRYPTO.md).

## Sequences

The sequences start at index 0. Those returning Int are exact. A negative index or a term that does not fit in Int stops the program with an error.

| Function | First terms | Highest index |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` selects terms by **value** and `Fcc_FIBONACCI_TERMS` by **index**. Both include the endpoints, fill an Int array of the program and return the count, like `Fcc_PRIMES`. An array of 93 positions is always sufficient. If it is too small, the program stops with an error that reports how many terms there are. The first bound must be less than or equal to the second; a reversed interval also stops the program with an error.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

The term 1 appears twice, at indices 1 and 2, and `Fcc_FIBONACCI_RANGE` preserves both occurrences. The value interval can start at a negative value and may contain no terms; in that case the count is 0. `Fcc_ISFIBONACCI` responds with FALSE for negatives.

`Fcc_HARMONIC` returns Double and accepts any N from 0, in constant time. Up to 64 it sums the terms; above that it uses the Euler-Maclaurin series.

## Special functions

These follow the rule for functions returning Double: NaN outside the domain and infinity when the function tends to infinity or the result does not fit. NaN input gives NaN.

| Function | NaN when | At the boundaries |
|---|---|---|
| `Fcc_GAMMA` | Zero, negative integer or -infinity | From 171.63 gives infinity. Use `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | Never, except for NaN input | Zero, negative integers and infinity give infinity. The sign of Gamma is lost |
| `Fcc_BETA` | Either argument is negative, or zero with infinity | Zero gives infinity and infinity gives 0 |
| `Fcc_ERF`, `Fcc_ERFC` | Never, except for NaN input | `Fcc_ERFC` gives 0 from 27.3 |
| `Fcc_BESSELJ` | Negative order or order greater than 1000000 | Accepts negative X. Infinity gives 0 |
| `Fcc_BESSELY` | Same order constraints, or negative X | Zero gives -infinity. Infinity gives 0 |
| `Fcc_ZETA` | X less than 1 | 1 gives infinity and infinity gives 1 |
| `Fcc_LAMBERTW` | X less than -1/e | -1/e gives -1 |

The nearest Double to -1/e is slightly below the exact value. `Fcc_LAMBERTW` accepts this Double as -1/e, so that `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` gives -1.

**Accuracy:** for large X, prefer `Fcc_ERFC(X)` to `1-Fcc_ERF(X)`, and `Fcc_BETA(X, Y)` to the formula with `Fcc_GAMMA`, which does not fit in Double, or with `Fcc_LGAMMA`, which loses digits. The calculation uses extended precision and the error is around one unit in the last digit. The exception is `Fcc_BESSELJ` and `Fcc_BESSELY` very close to a zero: there the relative error grows, but the absolute error remains below 1e-16 for results up to 1.

**Time:** for `Fcc_BESSELJ` and `Fcc_BESSELY`, execution time grows with the order. At order 1000000, the source contract reports a few milliseconds per call; actual timing depends on the environment.

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Square root |
| `Fcc_SIN(Number)` | Double | Sine of an angle in radians |
| `Fcc_COS(Number)` | Double | Cosine of an angle in radians |
| `Fcc_TAN(Number)` | Double | Tangent of an angle in radians |
| `Fcc_LN(Number)` | Double | Natural logarithm |
| `Fcc_LOG(Number)` | Double | Base-10 logarithm |
| `Fcc_LOG10(Number)` | Double | Base-10 logarithm |
| `Fcc_EXP(Number)` | Double | Natural exponential |
| `Fcc_ABS(Number)` | Int/Double | Absolute value (Int is preserved; other types return Double) |
| `Fcc_POW(Number, Number)` | Double | Double power |
| `Fcc_FLOOR(Number)` | Double | Rounds down (Double) |
| `Fcc_CEIL(Number)` | Double | Rounds up (Double) |
| `Fcc_ISFINITE(Number)` | Int | Tells whether the value is finite |
| `Fcc_ISNAN(Number)` | Int | Tells whether the value is NaN |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Double nearest to the value with the given decimal places, as in Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arc sine in radians, from -PI/2 to PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arc cosine in radians, from 0 to PI |
| `Fcc_ATAN(Double Valor)` | Double | Arc tangent in radians, from -PI/2 to PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Angle of the point (X, Y) in radians, from -PI to PI |
| `Fcc_CBRT(Double Valor)` | Double | Real cube root, also of negative numbers |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Real root of order 1 or greater. Negative numbers only with an odd order |
| `Fcc_LOG2(Double Valor)` | Double | Base-2 logarithm |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logarithm in a positive base other than 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Natural logarithm of 1 + Valor, accurate near zero |
| `Fcc_EXPM1(Double Valor)` | Double | Natural exponential minus 1, accurate near zero |
| `Fcc_SIGN(Double Valor)` | Int | Sign of the value: -1, 0 or 1. NaN stops the program |
| `Fcc_TRUNC(Double Valor)` | Double | Removes the fractional part, towards zero (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Fractional part, with the sign of the value |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hypotenuse, without intermediate overflow or underflow |
| `Fcc_ISINF(Double Valor)` | Bool | Tells whether the value is infinite, positive or negative |
| `Fcc_SINH(Double Valor)` | Double | Hyperbolic sine |
| `Fcc_COSH(Double Valor)` | Double | Hyperbolic cosine |
| `Fcc_TANH(Double Valor)` | Double | Hyperbolic tangent |
| `Fcc_ASINH(Double Valor)` | Double | Inverse hyperbolic sine |
| `Fcc_ACOSH(Double Valor)` | Double | Inverse hyperbolic cosine, for values from 1 |
| `Fcc_ATANH(Double Valor)` | Double | Inverse hyperbolic tangent, from -1 to 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Tells whether N is prime, with proof for every Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Fills the array with the primes from Inicio to Fim, in order. Returns the count |
| `Fcc_NEXTPRIME(Int N)` | Int | Smallest prime greater than N |
| `Fcc_GCD(Int A, Int B)` | Int | Greatest common divisor |
| `Fcc_LCM(Int A, Int B)` | Int | Least common multiple. With zero, the result is zero |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Fills the array with the positive divisors, in order. Returns the count |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Fills the array with the prime factors, in order and with repetition. Returns the count |
| `Fcc_TOTIENT(Int N)` | Int | Count of integers from 1 to N coprime with N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Tells whether N is even |
| `Fcc_ISODD(Int N)` | Bool | Tells whether N is odd |
| `Fcc_ISPERFECT(Int N)` | Bool | Tells whether N equals the sum of its proper divisors |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Tells whether N is the square of an integer |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Remainder of Base raised to Expoente, without overflow. The result goes from 0 to Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverse of N in the modulus, from 1 to Modulo-1. Requires coprime numbers |
| `Fcc_ISQRT(Int N)` | Int | Integer square root, rounded down |
| `Fcc_FIBONACCI(Int N)` | Int | Term N of the Fibonacci sequence, with N from 0 to 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Fills the array with the Fibonacci terms whose value is from Inicio to Fim. Returns the count |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Fills the array with the Fibonacci terms from index Primeiro to Ultimo. Returns the count |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Tells whether N belongs to the Fibonacci sequence |
| `Fcc_LUCAS(Int N)` | Int | Term N of the Lucas sequence (2, 1, 3, 4...), with N from 0 to 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Term N of the Tribonacci sequence (0, 0, 1, 1, 2...), with N from 0 to 74 |
| `Fcc_CATALAN(Int N)` | Int | Catalan number of order N, from 0 to 35 |
| `Fcc_BELL(Int N)` | Int | Number of partitions of a set of N elements, with N from 0 to 25 |
| `Fcc_PELL(Int N)` | Int | Term N of the Pell sequence (0, 1, 2, 5...), with N from 0 to 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Sum of the integers from 1 to N, with N from 0 to 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Sum of 1/K for K from 1 to N. Zero gives 0 and a negative gives NaN |
| `Fcc_GAMMA(Double X)` | Double | Gamma function. For positive integers, the factorial of X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Natural logarithm of the absolute value of the Gamma function |
| `Fcc_BETA(Double X, Double Y)` | Double | Beta function of positive numbers |
| `Fcc_ERF(Double X)` | Double | Error function |
| `Fcc_ERFC(Double X)` | Double | Complementary error function, 1 - erf(X), also accurate for large X |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Bessel function of the first kind, of order 0 to 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Bessel function of the second kind, of order 0 to 1000000, for positive X |
| `Fcc_ZETA(Double X)` | Double | Riemann zeta function, for X from 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Principal branch of the Lambert W function: W with W*exp(W) = X, for X from -1/e |

## Worked examples

The following examples cover every AKMATH function, including aliases. Each program is standalone. The domain shown is the ordinary mathematical domain or the subset used in the example; the contract above specifies implementation limits and special-value handling. Trigonometric arguments and inverse-trigonometric results use radians. Other examples are dimensionless; for HYPOT, the result has the same unit as both inputs. Double results are displayed to six decimal places; this is formatting, not a guarantee of numerical accuracy. Expected outputs were derived independently from the stated mathematics and are checked by documentation QA.

### Fcc_SQRT

$$
\begin{gathered}
\sqrt{x}=y,\quad y\ge0,\ y^2=x \\
 \sqrt{16}=4 
\end{gathered}
$$

- **Calculation:** √16 = 4.
- **Domain:** x ≥ 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

$$
\begin{gathered}
\sin\theta=\frac yr,\quad x^2+y^2=r^2 \\
 \sin(\pi/6)=\frac12 
\end{gathered}
$$

- **Calculation:** sin(π/6) = 1/2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

$$
\begin{gathered}
\cos\theta=\frac xr,\quad x^2+y^2=r^2 \\
 \cos(\pi/3)=\frac12 
\end{gathered}
$$

- **Calculation:** cos(π/3) = 1/2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

$$
\begin{gathered}
\tan x=\frac{\sin x}{\cos x} \\
 \tan(\pi/4)=1 
\end{gathered}
$$

- **Calculation:** tan(π/4) = 1.
- **Domain:** x ∉ {π/2 + kπ}.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

$$
\begin{gathered}
\ln x=y\Longleftrightarrow e^y=x \\
 \ln 10\approx2.302585 
\end{gathered}
$$

- **Calculation:** ln(10).
- **Domain:** x > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Calculation:** log₁₀(1000) = 3.
- **Domain:** x > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Calculation:** log₁₀(1000) = 3.
- **Domain:** x > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

$$
\begin{gathered}
\exp(x)=e^x \\
 \exp(1)=e 
\end{gathered}
$$

- **Calculation:** e¹ = e.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

$$
\begin{gathered}
|x|=\begin{cases}x&x\ge0\\-x&x<0\end{cases} \\
 |-7|=7 
\end{gathered}
$$

- **Calculation:** abs(−7) = 7.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

$$
\begin{gathered}
f(x,y)=x^y \\
 2^{10}=1024 
\end{gathered}
$$

- **Calculation:** 2¹⁰ = 1024.
- **Domain:** x > 0; y ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

$$
\begin{gathered}
\lfloor x\rfloor=\max\{k\in\mathbb Z:k\le x\} \\
 \lfloor-2.25\rfloor=-3 
\end{gathered}
$$

- **Calculation:** ⌊−2.25⌋ = −3.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

$$
\begin{gathered}
\lceil x\rceil=\min\{k\in\mathbb Z:k\ge x\} \\
 \lceil-2.25\rceil=-2 
\end{gathered}
$$

- **Calculation:** ⌈−2.25⌉ = −2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

$$
\begin{gathered}
\operatorname{isfinite}(x)=\mathbf1_{\mathbb R}(x) \\
\operatorname{isfinite}(1)=1 
\end{gathered}
$$

- **Calculation:** 1 ∈ ℝ.
- **Domain:** x ∈ Double.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

$$
\begin{gathered}
\operatorname{isnan}(x)=\mathbf1_{\{\mathrm{NaN}\}}(x) \\
\operatorname{isnan}(1)=0 
\end{gathered}
$$

- **Calculation:** 1 ≠ NaN.
- **Domain:** x ∈ Double.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(2.375)=2.38 
\end{gathered}
$$

- **Calculation:** 2.375 → 2.38.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

$$
\begin{gathered}
\sin y=x,\quad -\pi/2\le y\le\pi/2 \\
 \arcsin(1/2)=\pi/6 
\end{gathered}
$$

- **Calculation:** arcsin(1/2) = π/6.
- **Domain:** −1 ≤ x ≤ 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

$$
\begin{gathered}
\cos y=x,\quad 0\le y\le\pi \\
 \arccos(1/2)=\pi/3 
\end{gathered}
$$

- **Calculation:** arccos(1/2) = π/3.
- **Domain:** −1 ≤ x ≤ 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

$$
\begin{gathered}
\tan y=x,\quad -\pi/2<y<\pi/2 \\
 \arctan(1)=\pi/4 
\end{gathered}
$$

- **Calculation:** arctan(1) = π/4.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

$$
\begin{gathered}
\theta=\arg(x+iy) \\
 \operatorname{atan2}(1,-1)=3\pi/4 
\end{gathered}
$$

- **Calculation:** arg(−1+i) = 3π/4.
- **Domain:** (x,y) ≠ (0,0).

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

$$
\begin{gathered}
y=\sqrt[3]{x}\Longleftrightarrow y^3=x \\
 \sqrt[3]{-8}=-2 
\end{gathered}
$$

- **Calculation:** ∛(−8) = −2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

$$
\begin{gathered}
y=\sqrt[n]{x},\quad y^n=x \\
 \sqrt[5]{-32}=-2 
\end{gathered}
$$

- **Calculation:** ⁵√(−32) = −2.
- **Domain:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

$$
\begin{gathered}
\log_2x=y\Longleftrightarrow 2^y=x \\
 \log_2 32=5 
\end{gathered}
$$

- **Calculation:** log₂(32) = 5.
- **Domain:** x > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

$$
\begin{gathered}
\log_b x=\frac{\ln x}{\ln b} \\
 \log_3 81=\frac{\ln81}{\ln3}=4 
\end{gathered}
$$

- **Calculation:** log₃(81) = 4.
- **Domain:** x > 0; b > 0; b ≠ 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

$$
\begin{gathered}
f(x)=\ln(1+x) \\
 f(0.5)=\ln(1.5) 
\end{gathered}
$$

- **Calculation:** ln(1+1/2) = ln(1.5).
- **Domain:** x > −1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

$$
\begin{gathered}
f(x)=e^x-1 \\
 f(1)=e-1 
\end{gathered}
$$

- **Calculation:** e¹−1.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

$$
\begin{gathered}
\operatorname{sgn}(x)=\begin{cases}-1&x<0\\0&x=0\\1&x>0\end{cases} \\
 \operatorname{sgn}(-3)=-1 
\end{gathered}
$$

- **Calculation:** sgn(−3) = −1.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

$$
\begin{gathered}
\operatorname{trunc}(x)=\operatorname{sgn}(x)\lfloor|x|\rfloor \\
 \operatorname{trunc}(-2.75)=-2 
\end{gathered}
$$

- **Calculation:** trunc(−2.75) = −2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

$$
\begin{gathered}
f(x)=x-\operatorname{trunc}(x) \\
 -2.75-(-2)=-0.75 
\end{gathered}
$$

- **Calculation:** −2.75 − (−2) = −0.75.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

$$
\begin{gathered}
h=\sqrt{a^2+b^2} \\
 \sqrt{3^2+4^2}=5 
\end{gathered}
$$

- **Calculation:** √(3²+4²) = 5.
- **Domain:** a,b ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

$$
\begin{gathered}
\operatorname{isinf}(x)=(x=+\infty)\lor(x=-\infty) \\
\operatorname{isinf}(1)=\mathrm{false} 
\end{gathered}
$$

- **Calculation:** 1 ≠ ±∞.
- **Domain:** x ∈ Double.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

$$
\begin{gathered}
\sinh x=\frac{e^x-e^{-x}}2 \\
\sinh1=\frac{e-e^{-1}}2 
\end{gathered}
$$

- **Calculation:** (e−1/e)/2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

$$
\begin{gathered}
\cosh x=\frac{e^x+e^{-x}}2 \\
\cosh1=\frac{e+e^{-1}}2 
\end{gathered}
$$

- **Calculation:** (e+1/e)/2.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

$$
\begin{gathered}
\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}} \\
\tanh1=\frac{e-e^{-1}}{e+e^{-1}} 
\end{gathered}
$$

- **Calculation:** (e−1/e)/(e+1/e).
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

$$
\begin{gathered}
\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1}) \\
\operatorname{arsinh}1=\ln(1+\sqrt2) 
\end{gathered}
$$

- **Calculation:** ln(1+√2).
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

$$
\begin{gathered}
\operatorname{arcosh}x=\ln(x+\sqrt{x^2-1}) \\
\operatorname{arcosh}2=\ln(2+\sqrt3) 
\end{gathered}
$$

- **Calculation:** ln(2+√3).
- **Domain:** x ≥ 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

$$
\begin{gathered}
\operatorname{artanh}x=\frac12\ln\frac{1+x}{1-x} \\
\operatorname{artanh}(1/2)=\frac{\ln3}2 
\end{gathered}
$$

- **Calculation:** ln(3)/2.
- **Domain:** −1 &lt; x &lt; 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

$$
\begin{gathered}
n\in\mathbb P\Longleftrightarrow n>1\land\{d\in\mathbb N:d\mid n\}=\{1,n\} \\
17\in\mathbb P 
\end{gathered}
$$

- **Calculation:** 17: {1,17}.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

$$
\begin{gathered}
P(a,b)=\{p\in\mathbb P:a\le p\le b\} \\
 P(2,10)=\{2,3,5,7\} 
\end{gathered}
$$

- **Calculation:** {2,3,5,7}.
- **Domain:** a ≤ b; b−a+1 ≤ 10⁷.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(17)=19 
\end{gathered}
$$

- **Calculation:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

$$
\begin{gathered}
\gcd(a,b)=\max\{d\in\mathbb N:d\mid a,\ d\mid b\},\ (a,b)\ne(0,0) \\
 \gcd(18,24)=6 
\end{gathered}
$$

- **Calculation:** gcd(18,24) = 6.
- **Domain:** a,b ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(18,24)=72 
\end{gathered}
$$

- **Calculation:** lcm(18,24) = 72.
- **Domain:** a,b ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

$$
\begin{gathered}
D(n)=\{d\in\mathbb N_{>0}:d\mid n\} \\
 D(12)=\{1,2,3,4,6,12\} 
\end{gathered}
$$

- **Calculation:** {1,2,3,4,6,12}.
- **Domain:** n > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

$$
\begin{gathered}
n=\prod_{j=1}^{k}p_j,\quad p_j\in\mathbb P \\
60=2^2\cdot3\cdot5 
\end{gathered}
$$

- **Calculation:** 60 = 2·2·3·5.
- **Domain:** n > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

$$
\begin{gathered}
\varphi(n)=|\{k:1\le k\le n,\ \gcd(k,n)=1\}| \\
\varphi(12)=4 
\end{gathered}
$$

- **Calculation:** φ(12) = #{1,5,7,11} = 4.
- **Domain:** n > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

$$
\begin{gathered}
n\equiv0\pmod2 \\
8=2\cdot4 
\end{gathered}
$$

- **Calculation:** 8 = 2·4.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

$$
\begin{gathered}
n\equiv1\pmod2 \\
7=2\cdot3+1 
\end{gathered}
$$

- **Calculation:** 7 = 2·3+1.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

$$
\begin{gathered}
n=\sum_{\substack{d\mid n\\1\le d<n}}d \\
28=1+2+4+7+14 
\end{gathered}
$$

- **Calculation:** 28 = 1+2+4+7+14.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

$$
\begin{gathered}
\exists k\in\mathbb Z:\ n=k^2 \\
49=7^2 
\end{gathered}
$$

- **Calculation:** 49 = 7².
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod7=2 
\end{gathered}
$$

- **Calculation:** 1024 mod 7 = 2.
- **Domain:** e ≥ 0; m > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **Calculation:** 3·4 ≡ 1 (mod 11).
- **Domain:** m > 1; gcd(n,m) = 1.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{20}\rfloor=4 
\end{gathered}
$$

- **Calculation:** ⌊√20⌋ = 4.
- **Domain:** n ≥ 0.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_7=13 
\end{gathered}
$$

- **Calculation:** F₇ = 8+5 = 13.
- **Domain:** 0 ≤ n ≤ 92.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

$$
\begin{gathered}
(F_k)_{k\ge0,\ a\le F_k\le b} \\
 (F_1,F_2,F_3,F_4,F_5)=(1,1,2,3,5) 
\end{gathered}
$$

- **Calculation:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **Domain:** a ≤ b.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

$$
\begin{gathered}
(F_a,\ldots,F_b) \\
(F_2,F_3,F_4,F_5)=(1,2,3,5) 
\end{gathered}
$$

- **Calculation:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **Domain:** 0 ≤ a ≤ b ≤ 92.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

$$
\begin{gathered}
\exists k\ge0:\ n=F_k \\
13=F_7 
\end{gathered}
$$

- **Calculation:** 13 = F₇.
- **Domain:** n ∈ Int.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

$$
\begin{gathered}
L_0=2,\ L_1=1,\ L_n=L_{n-1}+L_{n-2} \\
 L_5=11 
\end{gathered}
$$

- **Calculation:** L₅ = 7+4 = 11.
- **Domain:** 0 ≤ n ≤ 90.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

$$
\begin{gathered}
T_0=T_1=0,\ T_2=1,\ T_n=T_{n-1}+T_{n-2}+T_{n-3} \\
 T_5=4 
\end{gathered}
$$

- **Calculation:** T₅ = 2+1+1 = 4.
- **Domain:** 0 ≤ n ≤ 74.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=\frac15\binom84=14 
\end{gathered}
$$

- **Calculation:** C₄ = (8!/(4!·4!))/5 = 14.
- **Domain:** 0 ≤ n ≤ 35.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

$$
\begin{gathered}
B_n=\sum_{k=0}^n\left\{\begin{matrix}n\\k\end{matrix}\right\} \\
 B_3=1+3+1=5 
\end{gathered}
$$

- **Calculation:** B₃ = 1+3+1 = 5.
- **Domain:** 0 ≤ n ≤ 25.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

$$
\begin{gathered}
P_0=0,\ P_1=1,\ P_n=2P_{n-1}+P_{n-2} \\
 P_5=29 
\end{gathered}
$$

- **Calculation:** P₅ = 2·12+5 = 29.
- **Domain:** 0 ≤ n ≤ 50.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

$$
\begin{gathered}
S_n=\sum_{k=1}^n k=\frac{n(n+1)}2 \\
 S_6=21 
\end{gathered}
$$

- **Calculation:** 6·7/2 = 21.
- **Domain:** 0 ≤ n ≤ 4294967295.

Expected output:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

$$
\begin{gathered}
H_n=\sum_{k=1}^n\frac1k \\
 H_4=\frac{25}{12} 
\end{gathered}
$$

- **Calculation:** 1+1/2+1/3+1/4 = 25/12.
- **Domain:** n ≥ 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

$$
\begin{gathered}
\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt,\quad x>0 \\
\Gamma(5)=4!=24 
\end{gathered}
$$

- **Calculation:** Γ(5) = 4! = 24.
- **Domain:** x ∉ {0,−1,−2,…}.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

$$
\begin{gathered}
f(x)=\ln|\Gamma(x)| \\
 f(5)=\ln24 
\end{gathered}
$$

- **Calculation:** ln(abs(Γ(5))) = ln(24).
- **Domain:** x ∉ {0,−1,−2,…}.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

$$
\begin{gathered}
B(x,y)=\frac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)} \\
 B(2,3)=\frac{1!\,2!}{4!}=\frac1{12} 
\end{gathered}
$$

- **Calculation:** B(2,3) = 1!·2!/4! = 1/12.
- **Domain:** x,y > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

$$
\begin{gathered}
\operatorname{erf}(x)=\frac2{\sqrt\pi}\int_0^x e^{-t^2}\,dt \\
\operatorname{erf}(1)\approx0.842701 
\end{gathered}
$$

- **Calculation:** (2/√π) ∫₀¹ exp(−t²) dt.
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

$$
\begin{gathered}
\operatorname{erfc}(x)=1-\operatorname{erf}(x) \\
\operatorname{erfc}(1)\approx0.157299 
\end{gathered}
$$

- **Calculation:** 1−erf(1).
- **Domain:** x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

$$
\begin{gathered}
J_n(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!(n+k)!}\left(\frac x2\right)^{2k+n} \\
 J_0(0)=1 
\end{gathered}
$$

- **Calculation:** J₀(0) = 1.
- **Domain:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

$$
\begin{gathered}
Y_n(x)=\lim_{\nu\to n}\frac{J_\nu(x)\cos(\pi\nu)-J_{-\nu}(x)}{\sin(\pi\nu)} \\
 Y_0(1)\approx0.088256964 
\end{gathered}
$$

- **Calculation:** Y₀(1) ≈ 0.088256964.
- **Domain:** 0 ≤ n ≤ 10⁶; x > 0.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

$$
\begin{gathered}
\zeta(s)=\sum_{n=1}^{\infty}n^{-s},\quad s>1 \\
\zeta(2)=\frac{\pi^2}{6} 
\end{gathered}
$$

- **Calculation:** ζ(2) = π²/6.
- **Domain:** x > 1.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

$$
\begin{gathered}
W_0(x)e^{W_0(x)}=x,\quad W_0(x)\ge-1 \\
 W_0(0)=0 
\end{gathered}
$$

- **Calculation:** W₀(0) = 0; 0·exp(0) = 0.
- **Domain:** x ≥ −1/e.

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
