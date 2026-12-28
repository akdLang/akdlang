# Sprint 08 · IMPORT · Evidências

Base `5c5103f`, com 7.947 verificações em 391 cenários. A compilação isolada de `949d4f8a3ebd18601fc25ff8796b021eccfd3441` produziu as [capturas](evidence/import.jsonl) de CT-7948 a CT-8082. O [catálogo](README.md#import) passa a 8.082 verificações em 401 cenários. Consulte a [rastreabilidade](evidence/rastreabilidade.tsv) e o [contrato](../SPRINT-08.md).

| Regra | Cenário | Casos | O que confere |
|---|---|---:|---|
| 1. Caminho relativo a quem importa | [CEN-392](scenarios/CEN-392.md) | 20 | Subpasta, pasta acima, posição junto de CALL_LIB, caminho absoluto e sintaxe inválida |
| 2. Cada arquivo uma vez só | [CEN-393](scenarios/CEN-393.md) | 8 | Diamante, IMPORT repetido, caminhos diferentes, link simbólico e cópia com os mesmos nomes |
| 3. Importação circular | [CEN-394](scenarios/CEN-394.md) | 6 | Cadeia sem ciclo, ciclos de um, dois e três arquivos, com o principal e por link |
| 4. Nomes repetidos | [CEN-395](scenarios/CEN-395.md) | 18 | Cada tipo de declaração, entre módulos, com o principal e em arquivo não visível |
| 5 e 6. Fcc_MAIN, inexistente e ilegível | [CEN-396](scenarios/CEN-396.md) | 11 | Fcc_MAIN em módulo direto e indireto, arquivo ausente, link quebrado, pasta e linha do IMPORT |
| 7. Arquivo e linha dos erros | [CEN-397](scenarios/CEN-397.md) | 17 | Erros léxico, sintático, semântico e de execução, na ida, na volta e em callbacks |
| CALL_LIB por arquivo e visibilidade | [CEN-398](scenarios/CEN-398.md) | 32 | Biblioteca de cada arquivo, conflito com nome importado e IMPORT não transitivo |
| Declarações que atravessam | [CEN-399](scenarios/CEN-399.md) | 12 | Função, ENUM, STRUCT, LIVE STRUCT, FBACK, DEFINITION, coleta e callbacks |
| Palavra reservada | [CEN-400](scenarios/CEN-400.md) | 8 | IMPORT como nome de tipo ou valor, nomes parecidos e mensagem de um arquivo só |
| Depurador, diagnósticos e saída | [CEN-401](scenarios/CEN-401.md) | 3 | `--debug` só no principal, campo `file` e proteção do módulo contra sobrescrita |

Os valores esperados derivam das regras, em [qa/imports.py](../../qa/imports.py). A suíte ampliada também passou com `AKDLANG_GC_STRESS=1`. Nenhum teste ou valor esperado anterior mudou, nem o validador. Conforme a estratégia da Alpha, não houve campanha combinatória.

**Mudança no executor.** `qa/suite.py` passa a criar subpastas e links simbólicos para os arquivos auxiliares de um caso. Os casos anteriores não usam nenhum dos dois.

**Um arquivo só.** O compilador da base e o de `949d4f8` geraram executáveis e mensagens idênticos para todos os programas de `examples/` e `tests/`, com e sem `--debug`. A comparação foi local e não integra a suíte.

**Limites.** Arquivo sem permissão de leitura não tem caso próprio, porque a execução como root ignora a permissão. A pasta e o link em ciclo cobrem a mesma mensagem.

O runtime não mudou. Por isso, as suítes de memória e de sanitizers não ganharam casos novos.

| Cobertura | Base | IMPORT |
|---|---:|---:|
| akdlangc.cpp, linhas | 100,00% | 100,00% |
| akdlangc.cpp, branches | 64,69% | 65,38% |
| runtime.c, linhas | 98,82% | 98,82% |
| runtime.c, branches | 88,87% | 88,87% |
