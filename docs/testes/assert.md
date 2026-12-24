# Sprint 04 · ASSERT · Evidências

Base `ea55ca080f6790009b19d0fc65fe0ed6de6d3d6b`, com 7.434 verificações em 368 cenários. A compilação isolada de `4b6b760176dbe4dd8b2b615b2390bf727f146dea` produziu as [capturas](evidencias/assert.jsonl) de CT-7435 a CT-7511. O [catálogo](README.md#assert) passa a 7.511 verificações em 372 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv) e o [contrato](../SPRINT-04.md).

| Regra aprovada | Cenário | Casos | O que confere |
|---|---|---:|---|
| Mesmas regras da condição do IF | [CEN-369](cenarios/CEN-369.md) | 18 | Doze formas de condição, cada uma também em um IF, avaliação única, blocos, coleta de memória e callback numérico |
| Encerra com código, linha e mensagem | [CEN-370](cenarios/CEN-370.md) | 27 | As doze formas quando falsas, com e sem mensagem, UTF-8, escapes, várias linhas, função, laço, entrada e callback |
| Mensagem opcional, só texto literal | [CEN-371](cenarios/CEN-371.md) | 27 | Condições e mensagens rejeitadas, delimitadores, palavra reservada e retorno obrigatório |
| Sempre ativo | [CEN-372](cenarios/CEN-372.md) | 5 | Falha na execução normal e no depurador, diagnósticos e snippet |

Os valores esperados derivam das regras aprovadas, em [qa/asserts.py](../../qa/asserts.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`.

| Cobertura | Base | ASSERT |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 63,86% | 63,93% |
| runtime.c, linhas | 98,80% | 98,80% |
| runtime.c, branches | 88,67% | 88,67% |

Nenhum teste ou valor esperado anterior mudou. Conforme a estratégia da Alpha, não houve campanha combinatória.
