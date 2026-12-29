# akdLang · Renomeação de Akade

A linguagem se chama **akdLang**. O nome Akade saiu do compilador, das mensagens, do editor e da CI. A gramática, as bibliotecas e os resultados dos programas não mudaram.

| Antes | Agora |
|---|---|
| `./akadec` | `./akdlangc` |
| `akadec.cpp` | `akdlangc.cpp` |
| `Akade: erro:` | `akdLang: erro:` |
| `Akade runtime:` | `akdLang runtime:` |
| `AKADE_GC_STATS`, `AKADE_GC_STRESS`, `AKADE_SOLVER_STATS`, `AKADE_COMPILER` | `AKDLANG_GC_STATS`, `AKDLANG_GC_STRESS`, `AKDLANG_SOLVER_STATS`, `AKDLANG_COMPILER` |
| Job **Akade QA** | Job **akdLang QA** |
| Artefato `akade-<sha>-<tentativa>` | `akdlang-<sha>-<tentativa>` |

Não há atalho para os nomes antigos. Uma variável `AKADE_*` é ignorada **sem aviso**. Atualize scripts que chamam `./akadec` ou leem o prefixo das mensagens. Executáveis já compilados levam o runtime da época e continuam com o nome e as variáveis antigas até serem recompilados.

**Não mudaram** as extensões `.akd` e `.akdl`, os prefixos `AKD_DIAG` e `AKD_RUNTIME`, os códigos `AKD###`, as bibliotecas `AK*` e os códigos de saída.

## Extensão do VS Code

Desde a Sprint 10, a extensão completa é montada aqui, por [`extension/empacotar.sh`](../extension/empacotar.sh). Os módulos em `qa/` já usavam o nome novo:

| Identificador | Antes | Agora |
|---|---|---|
| Linguagem e tipo de debug | `akade` | `akdlang` |
| Configurações | `akade.compilerPath`, `akade.liveDiagnostics` | `akdlang.compilerPath`, `akdlang.liveDiagnostics` |
| Comandos | `akade.debug`, `akade.debugInput` | `akdlang.debug`, `akdlang.debugInput` |
| Snippets | `akade.json`, `Akade main` | `akdlang.json`, `akdLang main` |

Remova a extensão 0.1.13 antes de instalar a nova. Ela usa os identificadores antigos, e as duas disputariam os mesmos arquivos.

Os módulos novos ainda entendem as mensagens de um compilador `akadec` antigo.

## O que mantém o nome anterior

- Fichas, logs e relatórios de campanhas anteriores, inclusive `qa-results/` e [relatórios e logs arquivados](archive/qa/README.md). Eles registram commits em que o nome era Akade.
- Textos usados como dados em `tests/`, como `akade-test.txt`, para preservar os valores esperados.
- Referências históricas aos antigos endereços `thiagoalanjs/akade-lang` e `thiagoalanjs/akdlang`. Em 29/12/2026, o repositório foi transferido da conta pessoal para a organização do projeto. O endereço oficial atual é [akdLang/akdlang](https://github.com/akdLang/akdlang). Para atualizar um clone existente: `git remote set-url origin https://github.com/akdLang/akdlang.git`.

## Standard Edition

A denominação passa de Standard Version (SV) para **Standard Edition (SE)**. A mudança inicial de identidade não alterou a versão numérica nem o comportamento dos programas. A migração de extensão descrita abaixo é uma alteração separada. O pacote alpha já publicado conserva a nomenclatura usada na época; compile o código atualizado para ver o novo nome.

## Extensão única e comando oficial

A partir da revisão SE, fontes e módulos devem usar `.akdl`. A extensão legada `.akd` é rejeitada. Renomeie os arquivos e atualize os caminhos de `IMPORT`, `IMPORT_LIB`, scripts e configurações do editor. O comando oficial é `akdlang exec nome.akdl`; `akdlangc` continua disponível como compilador compatível para scripts existentes. Recompile e reinstale o editor/pacote antes de testar.
