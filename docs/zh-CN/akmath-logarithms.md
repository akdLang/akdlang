# AKMATH：对数

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` 和 `Fcc_LOG10(Number)` 返回以 10 为底的对数；`Fcc_LN(Number)` 返回自然对数。三个函数均返回 `Double`。`Number` 是 API 参考中表示可接受数值参数的记号，而不是声明类型。

- 常用对数：$\log_{10}(x)=y \iff 10^y=x$。
- 自然对数：$\ln(x)=y \iff e^y=x$。
- 示例：$10^3=1000$，因此 $\log_{10}(1000)=3$；$\ln(10)\approx 2.302585093$。

对于有限实数输入，数学定义域为 `x > 0`。输入为零时，函数返回负无穷；输入为负数时返回 NaN。浮点运算结果通常存在舍入误差；示例中的六位小数仅用于显示，并非精确表示。

## 可执行示例

预期输出:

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

相关函数：`Fcc_LOG2`（底数为 2）、`Fcc_LOGBASE`（指定底数）和 `Fcc_LOG1P`（1 + x 的自然对数，适用于接近零的 x）。

[🇨🇳 简体中文](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
