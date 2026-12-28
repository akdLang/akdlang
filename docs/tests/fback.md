# Sprint 07 · FBACK · Evidências

Base `dcc49bf`, com 7.820 verificações em 385 cenários. A compilação isolada de `349d0bf70cdb7de4ca6499ce67a7eae85f87d7e2` produziu as [capturas](evidence/fback.jsonl) de CT-7821 a CT-7926. O [catálogo](README.md#fback) passa a 7.926 verificações em 390 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-07.md#fback).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| A função recebida é a que executa | [CEN-386](scenarios/CEN-386.md) | 13 | Exemplo da proposta, ordem no arquivo, retorno VOID, parâmetros REF, array, STRUCT, LIVE STRUCT, ENUM, alias e conversão do argumento |
| O parâmetro pode ser chamado e repassado | [CEN-387](scenarios/CEN-387.md) | 11 | Repasse, tipos de mesma assinatura, FBACK que recebe FBACK, recursão, ordenação, erro na função e coleta |
| Nome sem aspas em AKSOLVER e AKFLUX | [CEN-388](scenarios/CEN-388.md) | 19 | Equivalência com o nome entre aspas e marcas de underflow em chamadas por FBACK |
| O que é rejeitado | [CEN-389](scenarios/CEN-389.md) | 55 | Texto, chamada, NULL, biblioteca, assinatura diferente, guardar, comparar, imprimir, retornar e declarações inválidas |
| Editor | [CEN-390](scenarios/CEN-390.md) | 8 | Diagnósticos, símbolos, depurador e snippet |

Os valores esperados derivam das regras, em [qa/fback.py](../../qa/fback.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`. Nenhum teste ou valor esperado anterior mudou. Conforme a estratégia da Alpha, não houve campanha combinatória.

O runtime não mudou. Por isso, as suítes de memória e de sanitizers não ganharam casos novos.

| Cobertura | Base | FBACK |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,43% | 64,62% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
