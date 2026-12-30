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
