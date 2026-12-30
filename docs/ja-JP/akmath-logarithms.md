# AKMATH：対数

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` と `Fcc_LOG10(Number)` は常用対数（底 10）を返し、`Fcc_LN(Number)` は自然対数を返します。3 つの関数はいずれも `Double` を返します。`Number` は API リファレンスで使用できる数値引数を表し、宣言用の型ではありません。

- 常用対数：$\log_{10}(x)=y \iff 10^y=x$。
- 自然対数：$\ln(x)=y \iff e^y=x$。
- 例：$10^3=1000$ なので $\log_{10}(1000)=3$。また、$\ln(10)\approx 2.302585093$。

有限の実数入力に対する数学的な定義域は `x > 0` です。0 の場合、関数は負の無限大を返し、負の入力には NaN を返します。浮動小数点演算の結果には一般に丸め誤差が生じます。例の小数点以下 6 桁は表示用であり、厳密な表現ではありません。

## 実行可能な例

期待される出力:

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

関連関数：`Fcc_LOG2`（底 2）、`Fcc_LOGBASE`（任意の底）、`Fcc_LOG1P`（1 + x の自然対数。0 に近い x に有用）。

[🇯🇵 日本語](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
