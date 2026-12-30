# Debugging und die VS-Code-Erweiterung

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

Installieren Sie die zu Ihrem Compiler passende VSIX-Datei. Für den Kandidaten alpha.2 finden Sie diese zusammen mit dem Debian-Paket in der [Installationsanleitung](install.md). Sie kann auch mit `extension/empacotar.sh` erstellt werden:

```bash
code --install-extension akdlang-0.9.102.vsix
```

Die alpha.1-Erweiterung (`0.9.101`) ist älter. Installieren Sie nach einer Compiler-Aktualisierung die passende VSIX-Datei erneut und führen Sie dann in VS Code **Developer: Reload Window** aus.

Die Erweiterung sucht die kompatible Compilerdatei `akdlangc` im `PATH`. Um den gerade im Stammverzeichnis des Repositorys erstellten Compiler zu verwenden, setzen Sie `akdlang.compilerPath` in der Datei `.vscode/settings.json` des Arbeitsbereichs:

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

Wenn sich der Pfad in Ihrem Arbeitsbereich nicht auflösen lässt, verwenden Sie den absoluten Pfad zum neu erstellten Compiler. Laden Sie das VS-Code-Fenster nach der Änderung neu. Erstellen und installieren Sie die Erweiterung erneut, wenn sich ihr Katalog ändert.

## Beim Schreiben

- Syntaxhervorhebung, Codeausschnitte, Autovervollständigung und Parameter der einzelnen Funktionen.
- Fehler werden beim Tippen unterstrichen und erläutert. **Ctrl+.** bietet bei häufigen Fehlern eine Korrektur an.
- Halten Sie den Mauszeiger über einen Namen, um Informationen darüber anzuzeigen. **F12** springt zur Definition, auch in einer importierten Datei.

## Ausführen und Debuggen

**Run File** und **Debug File** befinden sich oben rechts im Editor. Zum Debuggen:

1. Klicken Sie links neben eine Zeilennummer oder drücken Sie **F9**, um einen Haltepunkt zu setzen.
2. Wählen Sie **akdLang: Debug File**. Das Programm hält an der ersten Anweisung.
3. **F5** setzt die Ausführung fort, **F10** führt eine Zeile aus, **F11** springt in die Funktion und **Shift+F11** verlässt sie.
4. Die lokalen Variablen stehen unter **Variables**.

Liest das Programm mit `Scn`, geben Sie während der Ausführung `input 42` in die Debug Console ein oder verwenden Sie **akdLang: Send Input to Scn**.

## Sprache der Meldungen

Klicken Sie auf die Flagge in der Statusleiste oder verwenden Sie **akdLang: Select Message Language**. Die Namen der Befehle richten sich nach der Sprache von VS Code selbst.

## Einschränkungen

- Linux x86-64, in einem vertrauenswürdigen Arbeitsbereich.
- Der Aufrufstapel zeigt nur die aktuelle Funktion, und Variablen lassen sich bei angehaltenem Programm nicht ändern.
- Um in einer importierten Datei anzuhalten, muss in der Startkonfiguration `"modules": true` gesetzt sein (Standardeinstellung).
