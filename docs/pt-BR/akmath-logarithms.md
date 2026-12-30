# AKMATH: logaritmos

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` e `Fcc_LOG10(Number)` retornam o logaritmo na base 10; `Fcc_LN(Number)` retorna o logaritmo natural. As três funções retornam `Double`. `Number` indica um argumento numérico aceito na referência da API, não um tipo de declaração.

- Base 10: $\log_{10}(x)=y \iff 10^y=x$.
- Natural: $\ln(x)=y \iff e^y=x$.
- Exemplo: $10^3=1000$, portanto $\log_{10}(1000)=3$; $\ln(10)\approx 2.302585093$.

Para entradas reais finitas, o domínio matemático é `x > 0`. Em zero, as funções retornam infinito negativo; para entradas negativas, retornam NaN. Resultados em ponto flutuante geralmente apresentam erro de arredondamento; as seis casas decimais do exemplo são para exibição, não uma representação exata.

## Exemplo executável

Saída esperada:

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

Funções relacionadas: `Fcc_LOG2` (base 2), `Fcc_LOGBASE` (base escolhida) e `Fcc_LOG1P` (logaritmo natural de 1 + x, útil perto de zero).

[🇧🇷 Português (Brasil)](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
