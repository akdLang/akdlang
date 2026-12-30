# AKREGEX

[🇺🇸 English](../../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](AKREGEX.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKREGEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKREGEX.md)

Expressions régulières avec Unicode, via PCRE2.

- `REGEXTEST` recherche une correspondance n’importe où. `REGEXMATCH` exige que le texte entier corresponde.
- `REGEXGROUPS` renvoie la correspondance et les groupes. Un groupe qui n’a pas participé est renvoyé vide.
- `REGEXREPLACE` remplace toutes les occurrences. Dans le remplacement, `$1` désigne un groupe, `${nome}` un groupe nommé et `$$` le signe dollar.
- Dans akdLang, la barre oblique inverse s’écrit en double : `"\\d+"`.

**Limites.** Une expression dépassant 1 000 000 de pas s’arrête avec une erreur, ce qui protège contre les expressions à explosion combinatoire.

**Dépendance :** `libpcre2-8.so.0`.

[Exemple exécutable](../../../examples/libraries/akregex.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Indique si l'expression est valide |
| `Fcc_REGEXERR()` | Str | Position et motif de la dernière expression invalide |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Indique si l'expression apparaît dans le texte |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Indique si l'expression décrit tout le texte |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position de la première occurrence, ou -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Occurrence entière et ses groupes, ou NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Toutes les occurrences |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Remplace les occurrences. $1 est le premier groupe et $$ un signe dollar |
<!-- fim -->
