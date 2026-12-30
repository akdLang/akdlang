# AKMATH : logarithmes

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` et `Fcc_LOG10(Number)` renvoient le logarithme décimal ; `Fcc_LN(Number)` renvoie le logarithme népérien. Les trois fonctions renvoient un `Double`. `Number` désigne un argument numérique accepté dans la référence de l’API, et non un type de déclaration.

- Base 10 : $\log_{10}(x)=y \iff 10^y=x$.
- Logarithme népérien : $\ln(x)=y \iff e^y=x$.
- Exemple : $10^3=1000$, donc $\log_{10}(1000)=3$ ; $\ln(10)\approx 2.302585093$.

Pour les entrées réelles finies, le domaine mathématique est `x > 0`. En zéro, les fonctions renvoient l’infini négatif ; pour une entrée négative, elles renvoient NaN. Les résultats en virgule flottante comportent généralement une erreur d’arrondi ; les six décimales de l’exemple servent à l’affichage et ne constituent pas une représentation exacte.

## Exemple exécutable

Sortie attendue:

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

Fonctions associées : `Fcc_LOG2` (base 2), `Fcc_LOGBASE` (base choisie) et `Fcc_LOG1P` (logarithme népérien de 1 + x, utile près de zéro).

[🇫🇷 Français](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
