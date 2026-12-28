# Sprint 07 · REF · Evidências

Base `e95fd02`, com 7.690 verificações em 379 cenários. A compilação isolada de `55920c7ccbc3f5167513d04c8f4bda074155cae8` produziu as [capturas](evidence/ref.jsonl) de CT-7691 a CT-7820. O [catálogo](README.md#ref) passa a 7.820 verificações em 385 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-07.md).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| O argumento original muda, para todos os tipos | [CEN-380](scenarios/CEN-380.md) | 21 | Exemplo da proposta, cada tipo declarável, alias, operadores, entrada e laço |
| Aceita variável, campo ou elemento de array | [CEN-381](scenarios/CEN-381.md) | 17 | Arrays da pilha e do heap, campos aninhados, STRUCT e LIVE STRUCT inteiras, índice avaliado uma vez e erros de execução |
| Pode ser repassado, e os argumentos seguem a ordem | [CEN-382](scenarios/CEN-382.md) | 10 | Repasse, recursão, mesma variável duas vezes, mistura com valor, STRUCT e array |
| A referência continua válida durante a chamada | [CEN-383](scenarios/CEN-383.md) | 35 | Coleta com o alvo já solto por quem chamou, memória e marcas de underflow em callbacks |
| O que é rejeitado | [CEN-384](scenarios/CEN-384.md) | 38 | Falta de REF, literal, expressão, CONST, tipo diferente, variável local, campo, retorno e callback |
| Editor | [CEN-385](scenarios/CEN-385.md) | 9 | Diagnósticos, símbolos, depurador e snippet |

Os valores esperados derivam das regras, em [qa/refs.py](../../qa/refs.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`. Nenhum teste ou valor esperado anterior mudou. Conforme a estratégia da Alpha, não houve campanha combinatória.

O harness de sanitizers não ganhou caso novo, porque REF não acrescenta função ao runtime. Ele só mudou no depurador, coberto por CEN-385 e por `medir-cobertura.sh`.

| Cobertura | Base | REF |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,27% | 64,43% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,86% | 88,87% |
