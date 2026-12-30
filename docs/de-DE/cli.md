# Befehlszeile

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

Verwenden Sie im Normalbetrieb `akdlang`; `akdlangc` bleibt als kompatibler Einstiegspunkt des Compilers erhalten. Nach dem Erstellen aus dem Quellcode steht `./akdlang` zur Verfügung; das Debian-Paket installiert beide Befehle.

| Befehl | Funktion |
|---|---|
| `akdlang prog.akdl -o prog` | Kompiliert und schreibt die ausführbare Datei `prog` |
| `akdlang prog.akdl` | Dasselbe, mit dem Namen der Quelldatei |
| `akdlang exec prog.akdl [arguments]` | Kompiliert und führt aus, ohne Dateien zurückzulassen |
| `akdlang --check prog.akdl` | Sucht den ersten Fehler, schreibt keine Dateien |
| `akdlang --check-all prog.akdl` | Zeigt bis zu 20 Fehler an |
| `akdlang --debug prog.akdl -o prog` | Kompiliert für den Debugger in VS Code |
| `akdlang --libs` | Listet die Bibliotheken auf |
| `akdlang --version` | Zeigt Edition und Version an |
| `akdlang --help` | Zeigt die Hilfe an |
| `akdlang config set language pt-BR` | Speichert die Meldungssprache |
| `akdlang config get language` | Zeigt die verwendete Sprache an |
| `akdlang config reset language` | Stellt die bei der Installation ausgewählte Sprache wieder her |
| `akdlang --lang pt-BR …` | Verwendet eine Sprache nur für diesen Befehl |

Beim Kandidatenpaket alpha.2 oder einem neu aus dem aktuellen Quellcode erstellten Compiler meldet `akdlang --version`:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Die ältere Version alpha.1 gibt `SV` / Standard Version aus. In einem interaktiven Terminal erscheinen Name und Version in Violett, die Edition in Hellgrau. Umgeleitete Ausgaben und die Verwendung von `NO_COLOR` bleiben ohne Farbcodes.

## Exitcodes

| Code | Bedeutung |
|---|---|
| 0 | Erfolg |
| 1 | Fehler im Programm oder in einer Datei |
| 2 | Ungültiger Befehl |

Bei `exec` ist der Exitcode derjenige Ihres Programms. Wird es durch ein Signal beendet, ergibt sich der Code aus 128 plus der Signalnummer.

## Für Werkzeuge

Kompilierungsfehler werden zusätzlich als Zeile ausgegeben, die mit `AKD_DIAG` beginnt, gefolgt von JSON: `line`, `offset`, `length`, `token` und `message` (ein stabiler technischer Text). Bei Verwendung einer der sieben Sprachen enthält `id` die Kennung der Meldung und `text` ihre Übersetzung. Laufzeitfehler erscheinen als `AKD_RUNTIME file:line: message`.
