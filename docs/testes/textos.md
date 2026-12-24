# Textos, conversões, datas e arquivos · Evidências

Compilação isolada de `ba7e0ab7d91205961e7f5face9293201d1241ee3`, com 8.264 verificações antes desta entrega. As [capturas](evidencias/textos.jsonl) vão de CT-8265 a CT-8366. O [catálogo](README.md#textos-conversões-datas-e-arquivos) passa a 8.366 verificações em 420 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-415](cenarios/CEN-415.md) · AKSTR | 35 | Texto unicode, busca, troca e listas |
| [CEN-416](cenarios/CEN-416.md) · AKCONVERT | 22 | Conversões, bases e limites |
| [CEN-417](cenarios/CEN-417.md) · AKFORMAT | 11 | Formatação de números e textos |
| [CEN-418](cenarios/CEN-418.md) · AKTIME | 20 | Datas, fusos e durações |
| [CEN-419](cenarios/CEN-419.md) · AKFILE | 14 | Arquivos, pastas e dados binários |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,58% | 64,97% |
| runtime.c linhas | 98,82% | 98,82% |
| runtime.c branches | 88,87% | 88,88% |

Os valores esperados vêm do Python e do contrato de cada [biblioteca](../bibliotecas/README.md), nunca da saída do programa. Cada exemplo de `examples/bibliotecas` é também um caso. A suíte passou com `AKDLANG_GC_STRESS=1`.

**Queda de cobertura.** [Análise](cobertura/sprint-09.md).
