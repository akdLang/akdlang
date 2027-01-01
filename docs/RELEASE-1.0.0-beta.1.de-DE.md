# akdLang SE 1.0.0-beta.1 — Beta-Version für Abnahmetests

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**Status:** Am 31. Dezember 2026 als [Vorabversion](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1) für Beta-Abnahmetests veröffentlicht. Die unterstützte Paketplattform bleibt Ubuntu 24.04 LTS unter Linux x86-64; andere Distributionen bleiben experimentell.

## Einfrieren des Funktionsumfangs

Der Funktionsumfang der Sprache ist auf dem bestehenden Entwicklungsstand eingefroren: Klassen und Schnittstellen, Namensräume, Ausnahmen, List und Map sowie die 31 Standardbibliotheken. Bis zur stabilen Version sind nur Fehler- und Sicherheitskorrekturen, Dokumentation, Tests und Distributionsarbeiten vorgesehen. Neue Sprachfunktionen oder Bibliotheks-APIs sind nicht geplant.

## Abnahmekriterien

Das vollständige Quality Gate muss ohne Regression bestanden werden, einschließlich Speicher- und GC-Stresstests, Sanitizer, Editor, Dokumentation, Anwendungen und sauberer Paketinstallation. Paket und Editor-Erweiterung müssen aus genau der getesteten Quellcode-Revision stammen. Installation, Aktualisierung, Entfernung, Sprachauswahl und repräsentative praktische Anwendungen sind unabhängig zu überprüfen. Nicht unterstützte Distributionen und bekannte Einschränkungen sind zu dokumentieren. Die Beta ist nicht für den Produktiveinsatz geeignet.

## Artefakte und Veröffentlichung

Die Version enthält `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS`, `SOURCE_COMMIT` und `RELEASE_PROVENANCE.md`. Prüfen Sie Manifest, Version und Quellcode-Revision. Es handelt sich nicht um eine stabile Version; ein PPA oder eine digitale Signatur wird nicht behauptet.

[Installationsanleitung](de-DE/install.md) · [Bekannte Einschränkungen](de-DE/limitations.md)
