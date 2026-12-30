# Meldungssprachen

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

Die Fehler und Meldungen des Compilers, der kompilierten Programme und der Erweiterung sind in sieben Sprachen verfügbar: `en-US`, `pt-BR`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP` und `zh-CN`.

**Die Programmiersprache selbst ändert sich nicht.** Schlüsselwörter, Typen, Funktionen, Bibliotheken und Texte im eigenen Code bleiben überall gleich. Derselbe Quellcode erzeugt in allen Sprachen dieselbe ausführbare Datei und dieselben Ergebnisse.

## Auswahl der verwendeten Sprache

Es gilt die erste vorhandene Einstellung:

1. `--lang` für einen einzelnen Befehl. Die Erweiterung verwendet ebenfalls diese Einstellungsebene.
2. Die Benutzerauswahl: `akdlang config set language de-DE`.
3. Die bei der Installation getroffene Auswahl.
4. Englisch.

Die Systemsprache wird nie verwendet. `pt_BR` wird als `pt-BR` akzeptiert.

Ein kompiliertes Programm enthält alle sieben Sprachen und folgt auf dem Rechner, auf dem es ausgeführt wird, derselben Reihenfolge. So kann es Meldungen in der Sprache der ausführenden Person ausgeben.

## In Ihren Programmen

Funktionen wie `Fcc_DBERR()` geben einen Text in der ausgewählten Sprache zurück. Zeigen Sie diesen Text an, vergleichen Sie ihn jedoch nicht im Programmcode: Prüfen Sie stattdessen den Funktionsrückgabewert wie `NULL`, `-1` oder `FALSE`.

Texte des Betriebssystems, der Datenbanken und anderer Bibliotheken werden unverändert und ohne Übersetzung angezeigt.

## Stand der Übersetzungen

Die Meldungen wurden mithilfe künstlicher Intelligenz erstellt und automatisiert geprüft: Alle Meldungen existieren in den sieben Sprachen mit denselben Parametern. **Sie wurden noch nicht von Muttersprachlern geprüft**; diese Prüfung ist für die Beta geplant. Korrekturen in `locales/` sind willkommen: Jede Sprache hat eine Datei, die mit `python3 locales/gerar.py --check` geprüft werden kann.
