# AKMATH: logarithms

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` and `Fcc_LOG10(Number)` return the base-10 logarithm; `Fcc_LN(Number)` returns the natural logarithm. All three return `Double`. `Number` denotes an accepted numeric argument in the API reference, not a declaration type.

- Base 10: $\log_{10}(x)=y \iff 10^y=x$.
- Natural: $\ln(x)=y \iff e^y=x$.
- Example: $10^3=1000$, hence $\log_{10}(1000)=3$; $\ln(10)\approx 2.302585093$.

For finite real inputs, the mathematical domain is `x > 0`. At zero, the functions return negative infinity; for negative input, they return NaN. Floating-point results generally have rounding error; six decimal places in the example are for display, not an exact representation.

## Executable example

Expected output:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
3.000000
2.302585
```

Related: `Fcc_LOG2` (base 2), `Fcc_LOGBASE` (chosen base), and `Fcc_LOG1P` (natural logarithm of 1 + x, useful near zero).

[🇺🇸 English](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
