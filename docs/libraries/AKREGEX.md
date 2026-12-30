# AKREGEX

[🇺🇸 English](../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](AKREGEX.md) · [🇪🇸 Español](../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKREGEX.md)

Expressões regulares pela PCRE2, com Unicode.

- `REGEXTEST` procura em qualquer ponto. `REGEXMATCH` exige o texto inteiro.
- `REGEXGROUPS` devolve a correspondência e os grupos. Um grupo que não participou vem vazio.
- `REGEXREPLACE` troca todas as ocorrências. Na troca, `$1` é um grupo, `${nome}` é um grupo com nome e `$$` é um cifrão.
- Na akdLang, a barra é escrita em dobro: `"\\d+"`.

**Limites.** Uma expressão que passa de 1.000.000 de passos termina com erro, o que protege de expressões que explodem.

**Depende de** `libpcre2-8.so.0`.

[Exemplo executável](../../examples/libraries/akregex.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Informa se a expressão é válida |
| `Fcc_REGEXERR()` | Str | Posição e motivo da última expressão inválida |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Informa se a expressão ocorre no texto |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Informa se a expressão descreve o texto inteiro |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Posição da primeira ocorrência, ou -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Ocorrência inteira e seus grupos, ou NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Todas as ocorrências |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Substitui as ocorrências. $1 é o primeiro grupo e $$ um cifrão |
<!-- fim -->
