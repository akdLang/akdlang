# IMPORT no editor · Evidências

Compilação isolada de `e4abc324ec5fa22688dbf2b20604c0270b07afb4`, com 8.256 verificações antes desta entrega. As [capturas](evidencias/editor-modulos.jsonl) vão de CT-8257 a CT-8264. O [catálogo](README.md#import-no-editor) passa a 8.264 verificações em 415 cenários. Consulte a [rastreabilidade](evidencias/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-437](cenarios/CEN-437.md) · Editor | 8 | Arquivos que importam outros |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,58% | 65,45% |
| runtime.c linhas | 98,82% | 98,82% |
| runtime.c branches | 88,87% | 88,87% |

Os testes estão em [qa/test-modules.js](../../qa/test-modules.js). Os valores esperados derivam do [contrato](../SPRINT-09.md#import-no-editor). `medir-cobertura.sh` passou a exercitar a depuração e o erro em arquivos importados.

**Queda de cobertura.** [Análise](cobertura/sprint-09.md).
