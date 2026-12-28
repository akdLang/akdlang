# Sprint 08 · LIB e IMPORT_LIB · Evidências

Base `7c3d01b`, com 8.082 verificações em 401 cenários. A compilação isolada de `d41ba817af024cd9945bcebe3004d0e529b2e9e6` produziu as [capturas](evidence/lib.jsonl) de CT-8083 a CT-8163. O [catálogo](README.md#lib-e-import_lib) passa a 8.163 verificações em 408 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-08.md#lib-e-import_lib).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| Estrutura do arquivo | [CEN-402](scenarios/CEN-402.md) | 20 | Exemplo da proposta, LIB vazia, declarações fora do bloco, segunda LIB, ELIB ausente e LIB como programa |
| Comando certo para cada arquivo | [CEN-403](scenarios/CEN-403.md) | 8 | IMPORT de LIB, IMPORT_LIB de arquivo comum, nos dois sentidos, e rejeição de `.so` |
| Conteúdo público e visibilidade | [CEN-404](scenarios/CEN-404.md) | 12 | Tipos, FBACK, REF, callback, partes internas, LIB que usa LIB e CALL_LIB por arquivo |
| Nomes | [CEN-405](scenarios/CEN-405.md) | 18 | Duas bibliotecas, função, tipo e LIB repetidos, nome interno repetido e nomes inválidos |
| Regras comuns ao IMPORT | [CEN-406](scenarios/CEN-406.md) | 15 | Caminho, diamante, link, ciclo, Fcc_MAIN, arquivo inexistente e origem dos erros |
| Palavras reservadas | [CEN-407](scenarios/CEN-407.md) | 7 | LIB, ELIB e IMPORT_LIB como nome, e nomes parecidos |
| Diagnósticos, depurador e saída | [CEN-408](scenarios/CEN-408.md) | 1 | Campo `file`, verificação da própria LIB, `--debug` e proteção contra sobrescrita |

Os valores esperados derivam das regras, em [qa/libraries.py](../../qa/libraries.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`. Nenhum teste ou valor esperado anterior mudou, nem o validador. Conforme a estratégia da Alpha, não houve campanha combinatória.

**Defeitos achados pelos testes durante o desenvolvimento.** O compilador aceitava `LIB Fcc_X` e, com a LIB fora do lugar, sugeria `IMPORT` em vez de apontar o erro. Os dois foram corrigidos antes desta execução.

**Programas sem LIB.** O compilador da base e o de `d41ba81` geraram executáveis e mensagens idênticos para os 78 arquivos de `examples/` e `tests/` da base, com e sem `--debug`. A comparação foi local e não integra a suíte.

O runtime não mudou. Por isso, as suítes de memória e de sanitizers não ganharam casos novos.

| Cobertura | Base | LIB |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 65,38% | 65,48% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
