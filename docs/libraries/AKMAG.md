# AKMAG

Exact arbitrary-size integers and rational numbers backed by GMP. See the [language reference](../en/language.md) and [limits](../en/limitations.md).

[Runnable example](../../examples/precisao.akdl) · [All libraries](README.md)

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
<!-- fim -->
