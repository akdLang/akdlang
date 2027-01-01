# Lizenzierung

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang steht unter der [Apache License 2.0 mit LLVM-Ausnahme](../../LICENSE), einschließlich der Dokumentation und Beispiele. Sie dürfen es nutzen, ändern und weitergeben, auch in kommerziellen Produkten. Diese Seite ist eine Zusammenfassung, keine Rechtsberatung.

## Ihre Programme

Der von Ihnen geschriebene Code gehört Ihnen und steht unter der von Ihnen gewählten Lizenz. Die ausführbare Datei enthält auch andere Bestandteile, für die Bedingungen gelten, **wenn Sie das Programm an andere weitergeben**:

| Bestandteil der ausführbaren Datei | Lizenz | Was zu beachten ist |
|---|---|---|
| Laufzeitbibliothek von akdLang | Apache 2.0 mit LLVM-Ausnahme | Nichts. Die Ausnahme erfasst die Bestandteile, die der Compiler in Ihr Programm einfügt |
| GNU C Library | LGPL 2.1 oder neuer | Hinweise und Lizenz beifügen; den entsprechenden Quellcode und eine Möglichkeit zum erneuten Linken mit einer geänderten Bibliothek gemäß LGPL bereitstellen |
| GNU MP Library | LGPL 3 oder neuer oder GPL 2 oder neuer | Entsprechend gelten die Anforderungen der gewählten LGPL-Fassung |
| GCC-Laufzeitbibliothek | GPL 3 mit Laufzeit-Ausnahme | Nichts |

Für Programme, die Sie ausschließlich selbst verwenden, bestehen keine dieser Verpflichtungen. Die Lizenztexte befinden sich in [licenses](../../licenses).

Die Bibliotheken für Datenbanken, HTTP, Bilder, Kryptografie und reguläre Ausdrücke sind nicht in der ausführbaren Datei enthalten. Sie werden aus dem System geladen.

Zum statischen Linken siehe den [Leitfaden zu Quellcode und erneutem Linken der Abhängigkeiten](../../licenses/GMP-BUILD.txt). Die LLVM-Ausnahme gilt für den eingebetteten akdLang-Code, nicht für Bibliotheken Dritter. Wer kompilierte Anwendungen weitergibt, muss die für die eigene Weitergabe geltenden Lizenzbedingungen prüfen.
