# Sinais, imagens e protótipo C · Evidências

Compilação isolada de `3778c2b5fd045e78dcbfe6ce572c312a8ad57a4a`, com 8.697 verificações antes desta entrega. As [capturas](evidence/sinais.jsonl) vão de CT-8698 a CT-8906. O [catálogo](README.md#sinais-imagens-e-protótipo-c) passa a 8.906 verificações em 439 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv).

| Cenário | Casos | O que confere |
|---|---:|---|
| [CEN-433](scenarios/CEN-433.md) · AKFFT | 27 | Transformadas e espectros |
| [CEN-434](scenarios/CEN-434.md) · AKSIGNAL | 54 | Sinais, janelas e filtros |
| [CEN-435](scenarios/CEN-435.md) · AKPIXEL | 77 | Imagens, filtros e formatos |
| [CEN-436](scenarios/CEN-436.md) · IMPORT_LIB | 24 | Protótipo c e int de 32 bits |
| [CEN-438](scenarios/CEN-438.md) · Editor | 5 | Bibliotecas da sprint 09 |
| [CEN-439](scenarios/CEN-439.md) · Bibliotecas | 22 | ASan, UBSan e LeakSanitizer |

| Cobertura | Base | Esta entrega |
|---|---:|---:|
| akdlangc.cpp linhas | 100,00% | 100,00% |
| akdlangc.cpp branches | 65,58% | 65,15% |
| runtime.c linhas | 98,82% | 98,82% |
| runtime.c branches | 88,87% | 88,92% |

Origem dos valores esperados: a definição da transformada, calculada em Python com `cmath`, para a AKFFT; fórmulas de janelas e filtros para a AKSIGNAL; codificadores próprios em Python, com `struct` e `zlib`, para os arquivos da AKPIXEL.

O teste com sanitizers chama as funções de todas as bibliotecas da Sprint e lê cerca de 85 mil entradas corrompidas de JSON, CSV, imagens e expressões. Ele encontrou um defeito, já corrigido na entrega de dados: `Fcc_REGEXREPLACE` encerrava o programa quando um grupo opcional não participava da correspondência.

**Queda de cobertura.** [Análise](coverage/sprint-09.md).
