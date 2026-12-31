# akdLang SE 1.0.0-beta.1 — Beta-Abnahmekandidat

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**Status:** Unveröffentlichter Beta-Kandidat für Tests. Zuletzt veröffentlichte Version: Alpha.1. Die unterstützte Paketplattform bleibt Ubuntu 24.04 LTS unter Linux x86-64; andere Distributionen bleiben bis zur Überprüfung experimentell.

## Einfrieren des Funktionsumfangs

Der Funktionsumfang der Sprache ist auf dem bestehenden Entwicklungsstand eingefroren: Klassen und Schnittstellen, Namensräume, Ausnahmen, List und Map sowie die 31 Standardbibliotheken. Bis zur stabilen Version sind nur Fehler- und Sicherheitskorrekturen, Dokumentation, Tests und Distributionsarbeiten vorgesehen. Neue Sprachfunktionen oder Bibliotheks-APIs sind nicht geplant.

## Abnahmekriterien

Das vollständige Quality Gate muss ohne Regression bestanden werden, einschließlich Speicher- und GC-Stresstests, Sanitizer, Editor, Dokumentation, Anwendungen und sauberer Paketinstallation. Paket und Editor-Erweiterung müssen aus genau der getesteten Quellcode-Revision stammen. Installation, Aktualisierung, Entfernung, Sprachauswahl und repräsentative praktische Anwendungen sind unabhängig zu überprüfen. Nicht unterstützte Distributionen und bekannte Einschränkungen sind zu dokumentieren. Die Beta ist nicht für den Produktiveinsatz geeignet.

## Artefakte und Veröffentlichung

Die erwarteten Kandidatenartefakte sind `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS` und `SOURCE_COMMIT`. Prüfen Sie Manifest, Version und Quellcode-Revision. Der Verantwortliche muss die endgültige main-Revision vor dem Erstellen eines Tags oder der Veröffentlichung freigeben; es wird weder ein PPA noch eine Signatur oder öffentliche Version behauptet.

[Installationsanleitung](de-DE/install.md) · [Bekannte Einschränkungen](de-DE/limitations.md)
