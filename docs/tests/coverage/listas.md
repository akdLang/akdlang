# Listas: investigação de cobertura

Base `286918c014c77758b0120546663d6013412e9d5d`, proposta `3c92835eb838dc4d46cf4b7d1082de16b234e9d0`, medidas na mesma máquina com gcov 13.3.0.

| Métrica | Base | Proposta |
| --- | ---: | ---: |
| akdlangc.cpp linhas | 99,96% | 99,97% |
| akdlangc.cpp branches | 79,47% (9703/12210) | 78,85% (10077/12780) |
| Desvios sem os de exceção | 94,91% (8371/8820) | 94,72% (8744/9231) |
| runtime.c linhas | 99,40% | 99,41% |
| runtime.c branches | 96,97% | 97,03% |
| libraries/lista.c, linhas e desvios | não existia | 100% |

## Análise

A mudança acrescenta 570 desvios ao compilador, dos quais 374 são executados. Dos 196 restantes, 158 são os que o gcov marca `(throw)`: caminhos de exceção que o GCC gera para textos, vetores e listas de inicialização, e que só ocorrem quando falta memória.

Os outros 38 estão em `lists.cpp` (25), `conversion.cpp` (11), `objects.cpp` (2) e `statements.cpp` (1), com um a menos em `variables.cpp`. A maior parte vem da construção e da destruição de textos temporários em `tyName` e nas mensagens, e da criação das tabelas estáticas de `listCall`. Há também combinações de condições sem teste, como uma atribuição composta em que o símbolo seguinte é um texto literal.

Todas as linhas de `lists.cpp` são executadas. Nenhum teste foi removido para acomodar a queda. Os testes de falta de memória do compilador também passam. A justificativa depende da aprovação do revisor.
