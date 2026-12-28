# Sprint 03 · Evidências

Base `48d2cde`, com 6.741 verificações em 322 cenários. A compilação isolada de `742293bcd3e70131f7a91ebc28b4683f38a611d9` produziu as [capturas](evidencias/controlflow.jsonl) de CT-6746 a CT-6847. O [catálogo](README.md#sprint-03) passa a 6.843 verificações em 327 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

CEN-323 e CT-6742 a CT-6745 estão reservados ao PR 30 (CORE-005), ainda não integrado nesta base.

| Cenário | Casos | Objetivo |
|---|---:|---|
| CEN-324 | 9 | Primeira execução incondicional, aninhamento, condição Double, coleta de memória e retorno em DO |
| CEN-325 | 23 | Seleção Int e Char, listas, limites, avaliação única, ausência de passagem, alias, retorno e callback numérico |
| CEN-326 | 21 | BREAK e CONTINUE em FOR, WHILE e DO, diretos, dentro de SWITCH e em laço interno |
| CEN-327 | 41 | Tipos, constantes, repetição, ordem de DEFAULT, delimitadores, desvios fora de laço, retorno e palavras reservadas |
| CEN-328 | 8 | Diagnósticos, correções automáticas e snippets no editor |

Os valores esperados derivam das regras aprovadas, em [qa/controlflow.py](../../qa/controlflow.py).

| Cobertura | Base | Sprint 03 |
|---|---:|---:|
| akadec.cpp, linhas | 99,58% | 99,64% |
| akadec.cpp, branches | 60,98% | 62,04% |
| runtime.c, linhas | 98,76% | 98,76% |
| runtime.c, branches | 87,96% | 87,96% |

A medição de cobertura ganhou uma verificação da recuperação de erros: um ponto e vírgula ausente não esconde os diagnósticos das instruções seguintes. Ela não entra na contagem do catálogo. As verificações anteriores não foram alteradas.

Conforme a estratégia da Alpha, não houve campanha combinatória. Ficam para a Beta fuzzing das novas construções e desempenho de SWITCH com muitas constantes.
