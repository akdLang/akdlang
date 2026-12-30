# AKREGEX

[🇺🇸 English](AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKREGEX.md)

Regular expressions using PCRE2, with Unicode.

- `REGEXTEST` searches anywhere. `REGEXMATCH` requires the entire text to match.
- `REGEXGROUPS` returns the match and groups. A capture group that did not participate in the match is empty.
- `REGEXREPLACE` substitutes every occurrence. In the replacement, `$1` is a group, `${nome}` is a named group and `$$` is a dollar sign.
- In akdLang, a backslash is written twice: `"\\d+"`.

**Limits.** An expression exceeding 1,000,000 steps stops with an error, which protects against runaway regular-expression computation.

**Depends on** `libpcre2-8.so.0`.

[Executable example](../../../examples/libraries/akregex.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Tells whether the expression is valid |
| `Fcc_REGEXERR()` | Str | Position and reason of the last invalid expression |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Tells whether the expression occurs in the text |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Tells whether the expression describes the whole text |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position of the first match, or -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Whole match and its groups, or NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | All the matches |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Replaces the matches. $1 is the first group and $$ a dollar sign |
