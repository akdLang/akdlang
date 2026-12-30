# AKREGEX

[🇺🇸 English](../../en/libraries/AKREGEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKREGEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKREGEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKREGEX.md) · [🇩🇪 Deutsch](AKREGEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKREGEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKREGEX.md)

Reguläre Ausdrücke mit PCRE2 und Unicode.

- `REGEXTEST` sucht an beliebiger Stelle. `REGEXMATCH` erfordert den gesamten Text.
- `REGEXGROUPS` gibt die Übereinstimmung und die Gruppen zurück. Eine nicht beteiligte Gruppe ist leer.
- `REGEXREPLACE` ersetzt alle Vorkommen. Beim Ersetzen bezeichnet `$1` eine Gruppe, `${nome}` eine benannte Gruppe und `$$` ein Dollarzeichen.
- In akdLang wird der Backslash doppelt geschrieben: `"\\d+"`.

**Grenzen.** Ein Ausdruck, der mehr als 1.000.000 Schritte benötigt, endet mit einem Fehler. Das schützt vor ausufernden Ausdrücken.

**Abhängigkeit:** `libpcre2-8.so.0`.

[Ausführbares Beispiel](../../../examples/libraries/akregex.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Gibt an, ob der Ausdruck gültig ist |
| `Fcc_REGEXERR()` | Str | Position und Grund des letzten ungültigen Ausdrucks |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Gibt an, ob der Ausdruck im Text vorkommt |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Gibt an, ob der Ausdruck den ganzen Text beschreibt |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position des ersten Vorkommens oder -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Gesamter Treffer und seine Gruppen oder NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Alle Vorkommen |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Ersetzt die Vorkommen. $1 ist die erste Gruppe und $$ ein Dollarzeichen |
