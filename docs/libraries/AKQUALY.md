# AKQUALY

[🇺🇸 English](../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](AKQUALY.md) · [🇪🇸 Español](../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKQUALY.md)

Testes e evidências de qualidade escritos em akdLang. Importe com `CALL_LIB AKQUALY;`.

- `Qualy` é um objeto de biblioteca com semântica de referência, gerenciado pelo coletor. Cada `Fcc_SUITE` cria uma suíte independente; atribuir uma variável a outra compartilha a mesma suíte.
- `CHECK` registra a condição, que já foi avaliada pelo programa. As funções `ASSERT...` devolvem Bool sem interromper o processo; para registrá-las, use `CHECK` ou retorne o Bool de um callback de `TEST`. A instrução da linguagem `ASSERT` continua tendo seu comportamento original: uma falha fatal sai com código 2 e não é capturada pela AKQUALY.
- `TEST` recebe o nome da função Bool() sem parênteses (FBACK); executa imediatamente e mede seu tempo monotônico. `TESTWITH` recebe três callbacks Bool(), executando antes, caso e depois nessa ordem. Se antes falhar, não executa o caso; depois ainda é chamado. Qualquer retorno falso reprova o caso. Uma falha fatal de runtime interrompe todos os callbacks.
- `CHECK` e `SKIP` registram duração 0, pois não executam código de teste. `TESTDURATION` mede apenas a soma dos callbacks em nanossegundos. Relatórios JUnit usam segundos com nove casas.
- `TESTEXIT` devolve 0 se houver pelo menos um aprovado e nenhuma falha; devolve 1 para qualquer falha, suíte vazia ou exclusivamente ignorada. Retorne esse código em `Fcc_MAIN`. Para proibir qualquer ignorado no CI, verifique também `TESTSKIPPED`.
- Comparações Int são exatas (64 bits); Str compara bytes UTF-8, sem normalização. `ASSERTNEAR` usa diferença absoluta em precisão estendida, aceita tolerância finita não negativa e rejeita NaN, infinito e tolerância inválida. Para comparar referências nulas, use `ASSERTTRUE(Objeto==NULL)`.
- Limites: 1024 casos por suíte, nomes únicos não vazios de até 256 bytes, motivos até 1024 bytes. `SKIP` exige motivo não vazio. Nomes/motivos precisam ser UTF-8 representável em XML 1.0, sem controles proibidos. Violações são erros de runtime; `Qualy` nulo também é erro.
- `REPORTJSON` e `REPORTJUNIT` gravam snapshots atômicos no caminho indicado e devolvem Bool. Após falha, `QUALYERR` informa o motivo; qualquer gravação bem-sucedida limpa esse erro. O JSON inclui casos, estado, razão e duração em nanossegundos. O XML escapa conteúdo não confiável; relatórios não são lançados automaticamente e o programa precisa verificar erros de gravação.
- Esta primeira API não implementa discovery de arquivos, execução paralela, mocks automáticos, interceptação de erros fatais, isolamento de processos ou timeout. Para testes de processo com falha fatal, use um runner externo. Para parametrização, itere com FOR e dê nomes diferentes aos casos.

[Exemplo executável](../../examples/quality/akqualy.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Cria uma suíte independente |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Registra um caso e devolve a condição |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Executa um callback Bool e registra o resultado |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Executa preparação, teste e encerramento |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Registra um caso ignorado com justificativa |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Quantidade de casos registrados |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Quantidade de casos aprovados |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Quantidade de casos reprovados |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Quantidade de casos ignorados |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zero se há aprovação e nenhuma falha; um nos demais casos |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Duração acumulada em nanossegundos |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara inteiros exatamente |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compara inteiros por desigualdade |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos exatamente |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compara textos por desigualdade |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Verifica condição verdadeira |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Verifica condição falsa |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compara valores finitos por tolerância absoluta |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Verifica ocorrência de texto |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Grava relatório JSON de forma atômica |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Grava relatório JUnit XML de forma atômica |
| `Fcc_QUALYERR()` | Str | Motivo da última falha de gravação |
<!-- fim -->
