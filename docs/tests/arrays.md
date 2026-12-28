# Sprint 06 · Arrays dinâmicos e de duas dimensões · Evidências

Base `27507262e4861f3c0ea2c2a738d4a61266d3035c`, com 7.511 verificações em 372 cenários. A compilação isolada de `b4b2c0879a793b9b90d8cda98a5d85a5b345ffb9` produziu as [capturas](evidence/arrays.jsonl) de CT-7512 a CT-7690. O [catálogo](README.md#arrays) passa a 7.690 verificações em 379 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-06.md).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| Tamanho é qualquer expressão Int e não muda | [CEN-373](scenarios/CEN-373.md) | 30 | Variável, CONST, chamada, literais, avaliação única, laço, tamanhos menores que 1 e o limite de memória |
| Até duas dimensões, índices a partir de zero | [CEN-374](scenarios/CEN-374.md) | 40 | Os três tipos, posição de cada elemento em cinco formatos, inicialização e índices fora dos limites |
| Funções compartilham os dados | [CEN-375](scenarios/CEN-375.md) | 16 | Arrays do heap e da pilha, repasse, recursão, argumentos misturados e STRUCT copiada |
| Fcc_LEN devolve o total | [CEN-376](scenarios/CEN-376.md) | 11 | Uma e duas dimensões, parâmetro, convivência com AKTRIX e com função do programa |
| Heap sob o coletor, com limite próprio | [CEN-377](scenarios/CEN-377.md) | 28 | Sobrevivência, recolhimento, limite, sanitizers e marcas de underflow por elemento |
| O que fica de fora | [CEN-378](scenarios/CEN-378.md) | 45 | Três dimensões, Str, retorno, atribuição, campo e argumentos incompatíveis |
| Editor | [CEN-379](scenarios/CEN-379.md) | 9 | Diagnósticos, símbolos, depurador e snippet |

Os valores esperados derivam das regras, em [qa/arrays.py](../../qa/arrays.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`.

## Valores esperados que mudaram

Três casos afirmavam que o tamanho só podia ser um literal decimal até 8192. A regra nova aceita qualquer expressão Int, portanto o esperado passou de rejeição para compilação e execução, com `Fcc_LEN` conferindo o tamanho. Os identificadores foram mantidos, e as fichas antigas continuam descrevendo a revisão que registram.

| Caso | Tamanho | Antes | Agora | Caso novo equivalente |
|---|---|---|---|---|
| [CT-0394](scenarios/CEN-016.md#ct-0394) `array_max` | `8193` | Rejeitado | 8193 elementos | [CT-7524](scenarios/CEN-373.md#ct-7524) |
| [CT-0395](scenarios/CEN-016.md#ct-0395) `array_expr` | `1+2` | Rejeitado | 3 elementos | [CT-7515](scenarios/CEN-373.md#ct-7515) |
| [CT-6727](scenarios/CEN-321.md#ct-6727) `dim-array` | `0x2` | Rejeitado | 2 elementos | [CT-7517](scenarios/CEN-373.md#ct-7517) |

Nenhum outro teste ou valor esperado anterior mudou. Conforme a estratégia da Alpha, não houve campanha combinatória.

| Cobertura | Base | Arrays |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 63,93% | 64,27% |
| runtime.c, linhas | 98,80% | 98,82% |
| runtime.c, branches | 88,67% | 88,86% |
