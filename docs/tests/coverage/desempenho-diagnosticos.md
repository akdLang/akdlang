# Desempenho dos diagnósticos: investigação de cobertura

Base `98430bbdbd28037bf29180945c453da0beef5a1a`, proposta
`330b22f52e8849184f2fee53faa85d25de91bc20`, medidas na mesma máquina com gcov 13.3.0.

| Métrica | Base | Proposta |
| --- | ---: | ---: |
| akdlangc.cpp linhas | 99,96% | 99,96% |
| akdlangc.cpp branches | 79,47% (9687/12190) | 79,46% (9701/12208) |
| Branches sem os de exceção | 94,90% (8356/8805) | 94,91% (8369/8818) |
| runtime.c linhas | 99,39% | 99,39% |
| runtime.c branches | 96,94% | 96,94% |

## Análise

A mudança acrescenta 18 ramos, dos quais 14 são executados. Sem os ramos
marcados `(throw)` pelo gcov, são 13 novos e 13 executados a mais. O decréscimo
de 0,003 ponto, visível pelo arredondamento, vem dos caminhos de exceção que o
GCC gera para `insert`, `resize` e `erase` em `Asm::rollback`,
`Compiler::append`, `Compiler::declare` e `Compiler::stmt`. Eles só ocorrem
quando falta memória. Nesse caso `main` informa o erro e encerra, como antes.

O risco é baixo: `rollback` só reduz vetores, portanto não aloca. Nenhum teste
foi removido ou alterado para acomodar a queda. A justificativa depende da
aprovação do revisor.

## Equivalência dos diagnósticos

`python3 qa/compare-compilers.py BASE NOVO` comparou 267 execuções e 3.000
programas com erros gerados por mutação, sem diferenças. Uma versão que não
desfaz as variáveis da instrução com erro foi reprovada pelo mesmo teste.
