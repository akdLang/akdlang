# AKQUALY

[🇺🇸 English](AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](../../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](../../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKQUALY.md)

Tests and quality evidence written in akdLang. Import with `CALL_LIB AKQUALY;`.

- `Qualy` is a library object with reference semantics, managed by the collector. Each `Fcc_SUITE` creates an independent suite; assigning one variable to another shares the same suite.
- `CHECK` records the condition, which has already been evaluated by the program. The `ASSERT...` functions return Bool without terminating the process; to record them, use `CHECK` or return the Bool from a `TEST` callback. The language instruction `ASSERT` retains its original behavior: a fatal failure exits with code 2 and is not caught by AKQUALY.
- `TEST` receives the name of a Bool() function without parentheses (FBACK); it executes immediately and measures monotonic time. `TESTWITH` receives three Bool() callbacks, executing before, test case and after in that order. If before fails, it does not execute the test case; after is still called. Any false return fails the test case. A fatal runtime error interrupts all callbacks.
- `CHECK` and `SKIP` record duration 0, since they execute no test code. `TESTDURATION` measures only the sum of the callbacks in nanoseconds. JUnit reports use seconds with nine decimal places.
- `TESTEXIT` returns 0 if at least one test passed and there are no failures; returns 1 for any failure, an empty suite or a suite with only skipped cases. Return this code in `Fcc_MAIN`. To disallow any skips in CI, also check `TESTSKIPPED`.
- Int comparisons are exact (64 bits); Str compares UTF-8 bytes without normalization. `ASSERTNEAR` uses absolute difference in extended precision, accepts a finite nonnegative tolerance and rejects NaN, infinity and invalid tolerance. To compare null references, use `ASSERTTRUE(Objeto==NULL)`.
- Limits: 1024 cases per suite, unique nonempty names of up to 256 bytes, reasons up to 1024 bytes. `SKIP` requires a nonempty reason. Names/reasons must be UTF-8 that can be represented in XML 1.0, without prohibited control characters. Violations are runtime errors; a null `Qualy` is also an error.
- `REPORTJSON` and `REPORTJUNIT` write atomic snapshots to the specified path and return Bool. After a failure, `QUALYERR` reports the reason; any successful write clears that error. JSON includes cases, state, reason and duration in nanoseconds. XML escapes untrusted content; reports are not emitted automatically and the program must check write errors.
- This first API does not implement file discovery, parallel execution, automatic mocks, interception of fatal errors, process isolation or timeouts. For process tests with fatal failures, use an external runner. For parameterization, iterate with FOR and give the cases different names.

[Executable example](../../../examples/quality/akqualy.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Creates an independent suite |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Records a case and returns the condition |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Runs a Bool callback and records its result |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Runs setup, test and teardown |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Records a skipped case with a reason |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Number of recorded cases |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Number of passed cases |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Number of failed cases |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Number of skipped cases |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zero with a pass and no failures; one otherwise |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Total duration in nanoseconds |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compares integers exactly |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Checks integer inequality |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compares texts exactly |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Checks text inequality |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Checks a true condition |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Checks a false condition |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compares finite values by absolute tolerance |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Checks whether text contains a substring |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Writes the JSON report atomically |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Writes the JUnit XML report atomically |
| `Fcc_QUALYERR()` | Str | Reason of the last write failure |
