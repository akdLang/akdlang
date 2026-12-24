# Sprint 02 · Conversões · Evidências

Base `b7079e5`, com 6.993 verificações em 336 cenários. A compilação isolada de `0e994053c7631419cd860fcaf863a74b69dcdd55` produziu as [capturas](evidencias/conversions.jsonl) de CT-6994 a CT-7160. O [catálogo](README.md#sprint-02--conversões) passa a 7.160 verificações em 346 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv) e o [contrato](../SPRINT-02.md#conversões).

| Cenário | Casos | Objetivo |
|---|---:|---|
| CEN-337 | 16 | Int a partir de cada origem, truncamento, sinal e limites |
| CEN-338 | 30 | Float e Double a partir de cada origem, arredondamento e texto |
| CEN-339 | 11 | Bool com zero, −0, subnormal, NaN e infinito |
| CEN-340 | 12 | Str com o mesmo texto de Psh |
| CEN-341 | 6 | Posição e nome de ENUM, inclusive com 300 valores |
| CEN-342 | 18 | Ida e volta, avaliação única, GC, marcas de underflow em callback e conversões automáticas |
| CEN-343 | 35 | Origens e formas rejeitadas na compilação |
| CEN-344 | 35 | Texto inválido e valores fora do intervalo na execução |
| CEN-345 | 3 | Diagnósticos no editor |
| CEN-346 | 1 | Limites e textos longos com ASan, UBSan e LeakSanitizer |

## Valores esperados

Os oráculos de [qa/conversions.py](../../qa/conversions.py) vêm do contrato e do Python: inteiros exatos, `float()` para binary64, `struct` para binary32 e formatação `%.17g` e `%.9g`. A comparação é exata, sem tolerância. O caso `float-str-arredondamento-unico` usa um texto logo acima do ponto médio entre 1 e 1+2⁻²³, que daria outro valor se passasse antes por Double. Convergência não se aplica.

## Testes alterados

[CT-6207](cenarios/CEN-292.md#ct-6207) e [CT-6208](cenarios/CEN-292.md#ct-6208) exigiam que `Str(1)` e `Int(1.5)` falhassem na compilação. O contrato aprovado em 24/12/2026 aceita as duas formas, com resultado 1. Os identificadores, os nomes e as capturas históricas foram preservados. As demais verificações anteriores não mudaram.

| Cobertura | Base | Conversões |
|---|---:|---:|
| akadec.cpp, linhas | 100,00% | 100,00% |
| akadec.cpp, branches | 62,96% | 63,00% |
| runtime.c, linhas | 98,76% | 98,78% |
| runtime.c, branches | 87,97% | 88,20% |

Conforme a estratégia da Alpha, não houve campanha combinatória. Ficam para a Beta fuzzing do texto numérico e desempenho das conversões.
