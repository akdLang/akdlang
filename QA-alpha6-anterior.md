# QA — Akade 0.1-alpha.6

Resultados desta execução em Linux x86-64, não na máquina do usuário.

| Suíte | Aprovados | Falhas |
|---|---:|---:|
| Regressão original | 40 | 0 |
| Suíte ampliada (1655 anteriores + 512 novos) | 2167 | 0 |
| Diagnósticos | 25 | 0 |
| Integração de ferramentas, incluindo depuração real por DAP simulado | 24 | 0 |
| Snippets e arquivos vazios | 20 | 0 |
| Total | 2276 | 0 |

O teste opcional de compatibilidade com um compilador antigo não foi contado nesta execução. Os 512 casos novos incluem 120 inteiros, 100 racionais, 80 formatações decimais, 160 comparações de componentes complexas, 14 fronteiras, 10 empates de arredondamento, 6 resultados exatos, 1 argumento complexo, 14 erros de runtime, 6 rejeições em compilação e 1 função tipada. Oráculos: Python int, Fraction, Decimal e cmath, com semente fixa. cmath pode compartilhar libm com o runtime; não constitui prova de precisão independente de toda a implementação. Reproduzir com `./testar-completo.sh` e `./testar-ferramentas.sh`.

## GCOV medido nesta versão

| Arquivo | Linhas executadas | Branches executados | Branches percorridos pelo menos uma vez | Chamadas executadas |
|---|---:|---:|---:|---:|
| akadec.cpp | 94,67% | 82,83% | 53,14% | 72,19% |
| runtime.c | 88,57% | 90,08% | 77,63% | 81,71% |

A meta de 80% de branches efetivos do compilador não foi alcançada. A medição cobre a suíte da linguagem, não o modo debug ou os testes Node da extensão. Não é diretamente comparável à versão anterior por mudanças no código e ambiente. Não mede GMP/libm. Relatórios em qa-results/cobertura. Nenhuma promessa de ausência de bugs. Ainda faltam testes de memória e desempenho, fuzzing avançado, verificação da GUI VS Code e validação em outros ambientes. Os arquivos TESTES-alpha*.txt são históricos salvo o TESTES-alpha6.txt e TESTES-ferramentas-alpha6.txt.
