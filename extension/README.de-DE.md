# akdLang für Visual Studio Code

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Syntaxhervorhebung, Snippets, Codevervollständigung, Signaturhilfe, Dokumentation beim Überfahren mit der Maus, Navigation zu Definitionen, Live-Diagnosen mit Schnellkorrekturen und Debugging mit Haltepunkten, schrittweiser Ausführung und lokalen Variablen für `.akdl`-Dateien.

Installieren Sie das zur Compilerversion passende VSIX (alpha.2 verwendet die Erweiterung 0.9.102). Siehe die [offizielle Installationsdokumentation](../docs/de-DE/install.md).

Benötigt den akdLang-Compiler `akdlangc` unter Linux x86-64. Installieren Sie das Paket `akdlang` oder geben Sie den Pfad in der Einstellung `akdlang.compilerPath` an.

- **Run File** und **Debug File** befinden sich in der Titelleiste des Editors.
- Für `Scn` geben Sie während der Ausführung `input 42` in Debug Console ein oder verwenden **Send Input to Scn**.
- **Select Message Language** bietet 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文. Standardmäßig wird die Compilersprache verwendet (`akdlang config get language`). Die Befehlsnamen richten sich nach der Sprache von VS Code.

## Eine neue Quelldatei beginnen

Erstellen Sie eine leere `.akdl`-Datei und drücken Sie **Ctrl+Space**, um ein vollständiges `main`-Gerüst oder Hello-World-Programm auszuwählen. Alternativ geben Sie `main` oder `hello` ein und übernehmen das Snippet mit Enter oder Tab. Bei Eingabe von `Int Fcc_M` wird ebenfalls das Gerüst der Hauptfunktion angeboten. Der Cursor springt in den bearbeitbaren Funktionskörper; Tab navigiert durch die Platzhalter. Ohne Ihre Auswahl wird nichts eingefügt.

Zu den Einstiegs-Snippets gehören auch `void`, `namespace`, `var` und `readint`. Verwenden Sie die vorhandenen Snippets `if`, `for`, `while`, `class` und `ref`, um den Rest des Programms zu erstellen. `Void` verwendet dieselbe Hervorhebungskategorie für Typen wie `Int`, `Float`, `Double` und `Str`; das gewählte VS-Code-Design bestimmt die tatsächliche Farbe.

## Diagnosen und Schnellkorrekturen

Klicken Sie auf die Sprachflagge in der Statusleiste (oder führen Sie **akdLang: Select Message Language** aus), um die Sprache der Diagnosen, Hover-Dokumentation und Korrekturtitel zu ändern. Wählen Sie **Same as the compiler**, um der gespeicherten Compilersprache zu folgen; die Erweiterung aktualisiert sie, wenn VS Code wieder den Fokus erhält. Englisch ist die Ausweichsprache. Diese Einstellung übersetzt keine Schlüsselwörter des Quellcodes.

Drücken Sie bei einer unterstrichenen Diagnose **Ctrl+.** und wählen Sie eine akdLang-Aktion. Die Erweiterung kann beispielsweise ein fehlendes Semikolon, einen falschen Psh/Scn-Operator oder einen fehlenden Bibliotheksimport korrigieren. Sie kann auch das Einfügen von REF in einen Aufruf vorschlagen, wenn der Compiler bestätigt, dass das Argument dadurch gültig wird. Bei AKD302 (doppelte oder reservierte Funktion) wird der Funktionsname unterstrichen, nicht die öffnende Klammer. Die ausdrückliche Umbenennungsaktion ändert nur diese Deklaration in einen in der Datei und den importierten Modulen freien Namen; überprüfen Sie selbst die Aufrufstellen. Wenn zwei MAIN-ähnliche Funktionen, aber kein tatsächlicher Einstiegspunkt vorhanden sind, kann eine ausdrückliche Einstiegspunktaktion angeboten werden. Diese semantischen Aktionen werden nicht automatisch angewendet. Die Aktion **Fix** von VS Code oder Copilot ist unabhängig von akdLang Quick Fix.

Der Compiler läuft nur in einem vertrauenswürdigen Arbeitsbereich. Solange Sie ihm nicht vertrauen, ist die automatische Sprache Englisch; Ausführen, Erstellen und Debuggen werden verweigert.

## Lizenz

Copyright 2026 Thiago Alan. Apache-Lizenz 2.0 mit der LLVM-Ausnahme.
