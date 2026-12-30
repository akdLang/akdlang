# AKREGEX

[🇺🇸 English](../../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](AKREGEX.md)

通过 PCRE2 实现支持 Unicode 的正则表达式。

- `REGEXTEST` 在任意位置查找。 `REGEXMATCH` 要求匹配完整文本。
- `REGEXGROUPS` 返回匹配及捕获组。未参与匹配的捕获组为空。
- `REGEXREPLACE` 替换所有匹配项。替换文本中，`$1` 为捕获组，`${nome}` 为命名捕获组，`$$` 表示美元符号。
- 在 akdLang 中，反斜杠必须写两次：`"\\d+"`。

**限制。** 超过 1,000,000 步的表达式会报错终止，从而防止表达式的计算复杂度失控。

**依赖** `libpcre2-8.so.0`。

[可执行示例](../../../examples/libraries/akregex.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | 判断表达式是否有效 |
| `Fcc_REGEXERR()` | Str | 最近一个无效表达式的位置和原因 |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | 判断表达式是否出现在文本中 |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | 判断表达式是否匹配整个文本 |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | 首次匹配的位置,或 -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | 整个匹配及其分组,或 NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | 所有匹配 |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | 替换匹配;$1 为第一个分组,$$ 为美元符号 |
<!-- fim -->
