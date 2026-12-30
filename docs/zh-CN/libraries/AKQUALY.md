# AKQUALY

[🇺🇸 English](../../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](../../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](../../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](AKQUALY.md)

用 akdLang 编写测试与质量证据。通过 `CALL_LIB AKQUALY;` 导入。

- `Qualy` 是具有引用语义、由垃圾回收器管理的库对象。每次调用 `Fcc_SUITE` 创建独立的测试套件；将一个变量赋值给另一个变量会共享该套件。
- `CHECK` 记录程序已经求值的条件。`ASSERT...` 函数返回 Bool，且不中断进程；若要记录这些结果，请使用 `CHECK` 或在 `TEST` 的回调中返回 Bool。语言的 `ASSERT` 语句保留原来的行为：致命失败以代码 2 退出，不被 AKQUALY 捕获。
- `TEST` 接收不带圆括号的 Bool() 函数名称（FBACK），立即执行，并使用单调时钟测量时间。`TESTWITH` 接收三个 Bool() 回调，并按测试前、测试用例和测试后顺序执行。如果测试前的回调失败，不执行用例，但仍会调用测试后的回调。任一回调返回 `FALSE` 时，该用例即失败。致命运行时错误会中断所有回调。
- `CHECK` 和 `SKIP` 记录的时间为 0，因为它们不执行测试代码。`TESTDURATION` 仅统计回调耗时总和，单位为纳秒。JUnit 报告使用带九位小数的秒数。
- `TESTEXIT` 在至少一个测试通过且没有失败时返回 0；任何失败、空套件或仅包含跳过用例的套件都会返回 1。请在 `Fcc_MAIN` 中返回此代码。如需禁止 CI 跳过任何用例，还须检查 `TESTSKIPPED`。
- Int 比较精确（64 位）；Str 按 UTF-8 字节比较，不执行规范化。`ASSERTNEAR` 使用扩展精度计算绝对差，接受有限、非负的容差，并拒绝 NaN、无穷大和无效容差。比较空引用时使用 `ASSERTTRUE(Objeto==NULL)`。
- 限制：每套件 1024 个用例；名称唯一且非空，最多 256 字节；原因最多 1024 字节。`SKIP` 要求非空原因。名称及原因须为能用 XML 1.0 表示的 UTF-8 内容，且不含禁止的控制字符。违规导致运行时错误；`Qualy` 为 `NULL` 时也会导致错误。
- `REPORTJSON` 和 `REPORTJUNIT` 以原子方式将快照写入指定路径，并返回 Bool。失败后 `QUALYERR` 给出原因；任何成功写入都会清除错误。JSON 包含用例、状态、原因及以纳秒为单位的时间。XML 对不受信任的内容进行转义；不会自动生成报告，程序须自行检查写入错误。
- 此初版 API 不支持测试文件发现、并行执行、自动模拟对象、截获致命错误、进程隔离或超时。需要测试进程的致命错误时，请使用外部测试运行器。参数化测试可用 FOR 迭代，并给每个用例不同名称。

[可执行示例](../../../examples/quality/akqualy.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | 创建独立测试套件 |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | 记录用例并返回条件 |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | 执行 Bool 回调并记录结果 |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | 执行准备、测试和清理 |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | 记录跳过的用例及原因 |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | 已记录用例数 |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | 通过的用例数 |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | 失败的用例数 |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | 跳过的用例数 |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | 至少一个通过且无失败时为零，否则为一 |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | 总耗时（纳秒） |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | 精确比较整数 |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | 检查整数不相等 |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 精确比较文本 |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | 检查文本不相等 |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | 检查条件为真 |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | 检查条件为假 |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | 按绝对容差比较有限值 |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | 检查文本是否包含子串 |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | 原子写入 JSON 报告 |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | 原子写入 JUnit XML 报告 |
| `Fcc_QUALYERR()` | Str | 最近一次写入失败的原因 |
<!-- fim -->
