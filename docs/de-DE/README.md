# Dokumentation der akdLang Standard Edition

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

Englisch ist die Referenzsprache. Das Benutzerhandbuch, die API- und Diagnosereferenzen sowie die detaillierten Bibliotheksverträge sind in allen sieben Sprachen verfügbar. Die Übersetzungen wurden mit KI-Unterstützung geprüft, jedoch nicht von menschlichen Muttersprachlern freigegeben. Noch nicht für jede Funktion gibt es ein durchgerechnetes Beispiel; die historischen Entwicklungsunterlagen werden getrennt geführt.

**Academic Knowledge Development Language (SE)** für Linux x86-64. Die aktuelle Version des Quellcodes ist `1.0.0-beta.1`; der Funktionsumfang ist für die Beta-Abnahmetests eingefroren; vorgesehen sind nur Korrekturen, Tests, Dokumentation und Paketierung. Verwenden Sie bei dieser Version den Befehl `akdlang` und Quelldateien mit der Erweiterung `.akdl`. Die [technischen Aufzeichnungen](../README.md) sind überwiegend auf Portugiesisch.

## Einstieg in die Programmierung

[Klassen und Instanz-Callbacks](objects.md)

- [Installation](install.md): getestetes Release-Kandidatenpaket, Erstellen aus dem Quellcode und Überprüfung auf einem frisch eingerichteten System
- [Versionshinweise zum Kandidaten Beta.1](../RELEASE-1.0.0-beta.1.de-DE.md)
- [Versionshinweise zum Kandidaten Alpha.2](../RELEASE-1.0.0-alpha.2.de-DE.md)
- [Erste Schritte](first-steps.md): erstes Programm, Funktionen, Vektoren und Matrizen
- [Sprachreferenz](language.md): Typen, Operatoren, Kontrollfluss, Module, Strukturen und Speicher
- [Beispiele](../../examples/README.de-DE.md) und [neun Anwendungen](../../applications/README.de-DE.md)

## Referenz und Werkzeuge

- [Befehlszeile](cli.md)
- [API der Standardbibliotheken](libraries.md): 31 Bibliotheken, 700 Funktionen
- [Detaillierte Bibliotheksverträge](libraries/README.md)
- [AKMATH: Logarithmen (Rechenbeispiele)](akmath-logarithms.md)
- [Dokumentationsstandard (Original)](../DOCUMENTATION-STANDARD.md) und [Entwicklungsplan des Ökosystems](../ECOSYSTEM.de-DE.md)
- [Debugging und VS Code](debugging.md) · [Anleitung zur VS-Code-Erweiterung](../../extension/README.de-DE.md)
- [Fehler und Meldungen](errors.md) und [Meldungssprachen](languages.md)
- [Qualität und Tests (Original)](../../QA.md), einschließlich [AKQUALY](libraries/AKQUALY.md)

## Verteilung und Einschränkungen

- [Bekannte Einschränkungen](limitations.md)
- [Lizenzierung](licensing.md)
- [Mitwirken (Original)](../../CONTRIBUTING.md)

Die Codebeispiele in diesem Handbuch werden von `qa/test-docs.py` kompiliert und ausgeführt. Auch relative Links und generierte Referenzseiten werden geprüft.
