# Sprint 02 · Evidências

Base `b5ce120`, com 6.847 verificações em 328 cenários. A compilação isolada de `d5ad899044dd86c2e32ae8e2ebf65c2bfb630f64` produziu as [capturas](evidencias/constenum.jsonl) de CT-6848 a CT-6993. O [catálogo](README.md#sprint-02) passa a 6.993 verificações em 336 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv) e o [contrato](../SPRINT-02.md).

| Cenário | Casos | Objetivo |
|---|---:|---|
| CEN-329 | 13 | Comentário entre tokens, em várias linhas, com aspas e UTF-8, sem aninhamento, sem fechamento e com linha preservada nos erros |
| CEN-330 | 24 | CONST em cada tipo aceito, sinais, bases, limites, laço, escopo, CASE, ramo não executado e callback numérico |
| CEN-331 | 10 | Atribuição, valor inicial, igualdade, funções, CONST, alias, vários ENUMs e 300 valores |
| CEN-332 | 6 | SWITCH com valores, listas, CONST, DEFAULT, BREAK e CONTINUE |
| CEN-333 | 35 | Cada forma de alterar uma CONST, valores não literais, tipos sem literal e CASE inválido |
| CEN-334 | 26 | Conversões, operadores, entrada, saída e CASE incompatíveis com o tipo próprio de ENUM |
| CEN-335 | 20 | Nomes repetidos, inclusive entre ENUMs, colisões, ordem de declaração, delimitadores e palavras reservadas |
| CEN-336 | 12 | Diagnósticos, correções automáticas, sugestão, navegação e snippets no editor |

Os valores esperados derivam das regras aprovadas e do contrato, em [qa/constenum.py](../../qa/constenum.py).

| Cobertura | Base | Sprint 02 |
|---|---:|---:|
| akadec.cpp, linhas | 99,64% | 100,00% |
| akadec.cpp, branches | 62,04% | 62,96% |
| runtime.c, linhas | 98,76% | 98,76% |
| runtime.c, branches | 87,96% | 87,97% |

A medição de cobertura ganhou duas verificações, fora da contagem do catálogo. Uma confere ENUM e CONST no depurador nativo. A outra confere a recuperação de erros léxicos, que só o editor exercitava. As verificações anteriores e seus valores esperados não foram alterados. O teste de snippets passou a colocar `ENUM` antes da função principal, como já fazia com `CALL_LIB`.

Não se aplicam tolerância numérica, convergência, NaN e infinito, pois a entrega não acrescenta operações matemáticas. Conforme a estratégia da Alpha, não houve campanha combinatória. Ficam para a Beta fuzzing das novas construções e desempenho de SWITCH com ENUMs grandes.
