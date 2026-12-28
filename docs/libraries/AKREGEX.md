# AKREGEX

Unicode regular expressions via PCRE2 (libpcre2-8.so.0). REGEXTEST searches anywhere; REGEXMATCH requires the entire string. REGEXGROUPS returns match and groups; unmatched groups are empty. REGEXREPLACE replaces all matches; $1 denotes group 1, ${name} a named group, $$ a literal dollar. Escape backslashes in akdLang string literals. A 1,000,000-step cap bounds expensive matches.

[Runnable example](../../examples/libraries/akregex.akdl) · [All libraries](README.md)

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
<!-- fim -->
