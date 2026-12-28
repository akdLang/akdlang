# Sprint 08 · Bibliotecas compiladas · Evidências

Base `d60ce72`, com 8.163 verificações em 408 cenários. A compilação isolada de `6a3efd76b4cfc724dd8468ac597e40bd93e3c431` produziu as [capturas](evidence/nativa.jsonl) de CT-8164 a CT-8256. O [catálogo](README.md#bibliotecas-compiladas) passa a 8.256 verificações em 414 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-08.md#bibliotecas-compiladas).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| Chamadas e tipos | [CEN-409](scenarios/CEN-409.md) | 21 | Exemplo da proposta, cada tipo, limites, até dez argumentos em registradores e pilha, estado e ordem da saída |
| Onde e como declarar | [CEN-410](scenarios/CEN-410.md) | 32 | `.so` ou declaração fora de LIB, sintaxe, nomes repetidos e cada tipo não aceito |
| Conferência na compilação | [CEN-411](scenarios/CEN-411.md) | 17 | Arquivo inexistente, inválido ou sem funções, função ausente ou ambígua, duas bibliotecas e link |
| Carregamento na execução | [CEN-412](scenarios/CEN-412.md) | 9 | Ordem de busca, biblioteca movida, trocada ou removida, função e dependência ausentes |
| Memória, callbacks e outras bibliotecas | [CEN-413](scenarios/CEN-413.md) | 13 | Cópia e nulo de Str, FBACK, AKSOLVER, underflow e linha do erro depois da chamada |
| Diagnósticos, depurador e saída | [CEN-414](scenarios/CEN-414.md) | 1 | Campo `file`, `--debug` e proteção da `.so` contra sobrescrita |

Os valores esperados derivam das regras, em [qa/native.py](../../qa/native.py). A suíte compila as bibliotecas dos casos a partir do código C que consta nas fichas. Ela também passou com `AKDLANG_GC_STRESS=1`. O validador não mudou. Conforme a estratégia da Alpha, não houve campanha combinatória.

**Valores esperados alterados.** Em [CEN-403](scenarios/CEN-403.md), `rejeita-so` e `rejeita-so-versionada` esperavam `biblioteca compilada ainda nao suportada`, mensagem que deixou de existir com esta entrega. Os arquivos desses casos não são bibliotecas de verdade e continuam rejeitados na mesma linha, agora como inválidos. As duas fichas trazem a nova captura.

**Verificações locais, fora da suíte:**

- O compilador da base e o de `6a3efd7` geraram executáveis e mensagens idênticos para os 80 arquivos de `examples/` e `tests/` da base, com e sem `--debug`.
- Com o runtime dinâmico forçado em todos os programas, passaram a suíte ampliada (7.949) e a de memória (63).
- 1.500 versões corrompidas ou truncadas de uma `.so` não travaram nem derrubaram o compilador, que aceitou ou rejeitou cada uma.

| Cobertura | Base | Bibliotecas compiladas |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 65,48% | 65,58% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |

`runtime_native.c` é novo e fica fora da comparação do validador. Ele tem 96,67% das linhas e 80,00% dos branches cobertos.
