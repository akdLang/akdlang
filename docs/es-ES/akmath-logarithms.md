# AKMATH: logaritmos

[🇺🇸 English](../en/akmath-logarithms.md) · [🇧🇷 Português (Brasil)](../pt-BR/akmath-logarithms.md) · [🇪🇸 Español](../es-ES/akmath-logarithms.md) · [🇫🇷 Français](../fr-FR/akmath-logarithms.md) · [🇩🇪 Deutsch](../de-DE/akmath-logarithms.md) · [🇯🇵 日本語](../ja-JP/akmath-logarithms.md) · [🇨🇳 简体中文](../zh-CN/akmath-logarithms.md)

`Fcc_LOG(Number)` y `Fcc_LOG10(Number)` devuelven el logaritmo en base 10; `Fcc_LN(Number)` devuelve el logaritmo natural. Las tres funciones devuelven `Double`. `Number` indica un argumento numérico admitido en la referencia de la API, no un tipo de declaración.

- Base 10: $\log_{10}(x)=y \iff 10^y=x$.
- Natural: $\ln(x)=y \iff e^y=x$.
- Ejemplo: $10^3=1000$, por tanto $\log_{10}(1000)=3$; $\ln(10)\approx 2.302585093$.

Para entradas reales finitas, el dominio matemático es `x > 0`. En cero, las funciones devuelven infinito negativo; para entradas negativas, devuelven NaN. Los resultados en coma flotante suelen tener error de redondeo; los seis decimales del ejemplo sirven para la presentación, no para una representación exacta.

## Ejemplo ejecutable

Salida esperada:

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

Funciones relacionadas: `Fcc_LOG2` (base 2), `Fcc_LOGBASE` (base elegida) y `Fcc_LOG1P` (logaritmo natural de 1 + x, útil cerca de cero).

[🇪🇸 Español](README.md) · [AKMATH — API reference](../en/libraries.md#akmath) · [AKMATH — current technical contract (Português)](../libraries/AKMATH.md)
