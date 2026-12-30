# AKMATH: Logarithmen

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` und `Fcc_LOG10(Number)` geben den Zehnerlogarithmus zurück; `Fcc_LN(Number)` gibt den natürlichen Logarithmus zurück. Alle drei Funktionen liefern `Double`. `Number` bezeichnet in der API-Referenz ein zulässiges numerisches Argument, keinen Deklarationstyp.

- Basis 10: $\log_{10}(x)=y \iff 10^y=x$.
- Natürlich: $\ln(x)=y \iff e^y=x$.
- Beispiel: $10^3=1000$, also $\log_{10}(1000)=3$; $\ln(10)\approx 2.302585093$.

Für endliche reelle Eingaben ist der mathematische Definitionsbereich `x > 0`. Bei null liefern die Funktionen negative Unendlichkeit, bei negativen Eingaben NaN. Gleitkommaergebnisse weisen im Allgemeinen Rundungsfehler auf; die sechs Nachkommastellen im Beispiel dienen der Anzeige und sind keine exakte Darstellung.

## Ausführbares Beispiel

Erwartete Ausgabe:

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

Verwandte Funktionen: `Fcc_LOG2` (Basis 2), `Fcc_LOGBASE` (gewählte Basis) und `Fcc_LOG1P` (natürlicher Logarithmus von 1 + x, nützlich nahe null).

[🇩🇪 Deutsch](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
