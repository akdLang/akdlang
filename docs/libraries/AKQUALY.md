# AKQUALY

Test suites and quality evidence written in akdLang. Import with CALL_LIB AKQUALY;.

- Qualy is a garbage-collected reference object. Each Fcc_SUITE creates an independent suite; assigning a reference shares it.
- CHECK records an evaluated condition. ASSERT functions return Bool; record them via CHECK or return them from TEST callbacks. The language ASSERT statement remains fatal (exit 2) and cannot be intercepted.
- TEST immediately invokes a Bool() FBACK by name (no parentheses) and measures monotonic duration. TESTWITH runs before, case, after; a failed setup skips the case but runs teardown. Any false callback fails the case. Fatal runtime errors interrupt all callbacks.
- CHECK/SKIP durations are zero; TESTDURATION sums callback nanoseconds. JUnit uses seconds with nine decimals.
- TESTEXIT returns 0 only if at least one passed and none failed, otherwise 1 (empty or all skipped included). Return this from Fcc_MAIN. To forbid skips in CI, also check TESTSKIPPED.
- Int comparisons are exact 64-bit. Text comparisons are UTF-8 bytewise, without normalization. ASSERTNEAR uses absolute difference in extended precision and rejects NaN, infinity and invalid tolerance. Check null references with ASSERTTRUE(object==NULL).
- Max 1024 cases per suite; unique nonempty names ≤ 256 bytes, reasons ≤ 1024 bytes. SKIP requires a reason; names/reasons must be valid XML 1.0 UTF-8. Violations and null Qualy are runtime errors.
- REPORTJSON/REPORTJUNIT write atomic snapshots and return Bool; QUALYERR reports failure and clears on success. JSON includes cases, state, reason and nanoseconds. XML escapes untrusted content. Verify report writes explicitly.
- No discovery, parallel execution, automatic mocks, fatal-error interception, process isolation or timeout. Use an external process runner for fatal cases. Parameterize with FOR and distinct names.

[Runnable example](../../examples/quality/akqualy.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Creates an independent suite |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Records a case and returns the condition |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Runs a Bool callback and records its result |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Runs setup, test and teardown |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | VOID | Records a skipped case with a reason |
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
<!-- fim -->
