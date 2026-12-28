# LIVE STRUCT · Evidências

Sobre o branch da [STRUCT](struct.md), com 7.293 verificações em 354 cenários. A compilação isolada de `6f7b2be6eecf0b890787889004aa8fe7cf9253d0` produziu as [capturas](evidence/live-struct.jsonl) de CT-7294 a CT-7434. O [catálogo](README.md#live-struct) passa a 7.434 verificações em 368 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../LIVE-STRUCT.md).

## Critérios de aceite

| Nº | Critério | Cenário | Casos | Resultado |
|---:|---|---|---:|---|
| 1 | Declaração e instanciação | [CEN-355](scenarios/CEN-355.md) | 9 | Aprovado |
| 2 | Acesso e alteração de campos | [CEN-356](scenarios/CEN-356.md) | 19 | Aprovado |
| 3 | Atribuição por referência compartilhada | [CEN-357](scenarios/CEN-357.md) | 7 | Aprovado |
| 4 | Passagem de instâncias para funções | [CEN-358](scenarios/CEN-358.md) | 5 | Aprovado |
| 5 | Retorno de instâncias por funções | [CEN-359](scenarios/CEN-359.md) | 6 | Aprovado |
| 6 | Isolamento entre instâncias distintas | [CEN-360](scenarios/CEN-360.md) | 5 | Aprovado |
| 7 | Integração com NULL | [CEN-361](scenarios/CEN-361.md) | 11 | Aprovado |
| 8 | Integração com o Garbage Collector | [CEN-362](scenarios/CEN-362.md) | 4 | Aprovado |
| 9 | Referências aninhadas e circulares | [CEN-363](scenarios/CEN-363.md) | 6 | Aprovado |
| 10 | Ausência de coleta prematura | [CEN-364](scenarios/CEN-364.md) | 6 | Aprovado |
| 11 | Ausência de vazamentos de memória nos testes essenciais | [CEN-365](scenarios/CEN-365.md) | 18 | Aprovado |
| 12 | Preservação integral do comportamento de STRUCT | [CEN-366](scenarios/CEN-366.md) | 6 | Aprovado |

O critério 12 inclui também os 133 casos da STRUCT, que passaram sem alteração. [CEN-367](scenarios/CEN-367.md) reúne 31 rejeições na compilação, e [CEN-368](scenarios/CEN-368.md), 8 casos do editor.

Os valores esperados derivam das regras aprovadas, em [qa/live.py](../../qa/live.py). Todos os casos da suíte ampliada rodaram também com `AKDLANG_GC_STRESS=1`.

## Memória

Em seis cenários, uma função abandona de 1 a 303 objetos: instância simples, instância que aponta para si, par, anel de 300, ciclo por campo de STRUCT e troca por `NULL`. Uma última alocação pede a coleta. No modo forçado, a contagem de objetos vivos é exata: só permanecem os que o programa ainda usa.

- 100.000 pares circulares, com um Str cada, executaram com espaço de endereçamento limitado a 32 MiB.
- Uma lista de 200.000 instâncias foi marcada e percorrida com a pilha limitada a 256 KiB.
- 5.000 instâncias de 8.192 campos, cada uma apontando para si, executaram em 32 MiB. Mantidas vivas, 1.000 delas excedem o limite de 64 MiB e encerram com erro.
- No harness C, com ASan, UBSan e LeakSanitizer, um ciclo sobrevive por um endereço em qualquer byte da instância, e uma lista de 200.000 é recolhida por inteiro.

As 38 execuções de memória anteriores mantiveram a saída e as mesmas estatísticas do coletor: coletas, alocações, objetos recolhidos e pico.

Uma lista de 1.000.000 de instâncias de dois campos foi criada em 1,6 a 1,7 s, com 32 coletas, em três execuções. É uma medida informativa, no mesmo contêiner da campanha.

## Cobertura

A base é a `develop`, sem a STRUCT.

| Cobertura | Base | LIVE STRUCT |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 63,00% | 63,86% |
| runtime.c, linhas | 98,78% | 98,80% |
| runtime.c, branches | 88,20% | 88,67% |

Nenhum teste ou valor esperado anterior mudou. O teste de snippets passou a aceitar `LIVE STRUCT` antes da função principal.

Conforme a estratégia da Alpha, não houve campanha combinatória. Ficam para a Beta fuzzing, estresse prolongado e desempenho comparado.
