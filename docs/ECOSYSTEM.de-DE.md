# akdLang-Ökosystem auf GitHub

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## Verantwortungsbereiche der Repositories

Dies ist ein stufenweiser Organisationsplan, keine Behauptung, dass die vorgeschlagenen Repositories bereits existieren. Zum Zeitpunkt dieser Bestandsaufnahme ist [akdLang/akdlang](https://github.com/akdLang/akdlang) das private Repository der Organisation. Die beiden vorhandenen Demonstrations-Repositories werden im persönlichen Konto des Verantwortlichen verwaltet.

| Repository | Verantwortungsbereich | Status |
|---|---|---|
| `akdlang` | Compiler, Laufzeitumgebung, Implementierungen der Standardbibliotheken, ABI, Sprachspezifikation, Regressionstests und Release-Paketierung | Vorhanden; maßgebliches Repository und dessen Verlauf erhalten |
| `.github` | Organisationsprofil und Projektnavigation | Vorgeschlagen; nur genehmigte Informationen veröffentlichen |
| `documentation` | Versioniertes Benutzerhandbuch und Funktionsreferenz in sieben Sprachen | Vorgeschlagen; zunächst die Dokumentation im Kern-Repository stabilisieren |
| `guldin` | Guldin Framework, native Anwendungsarchitektur und wiederverwendbare Komponenten | Geplant; nicht implementierte Funktionen nicht als verfügbar darstellen |
| `vscode-akdlang` | Editor-Integration, Grammatik, Autovervollständigung, Diagnosen und Debugger | Ausgliederung nach Prüfung der Kompatibilität von Compiler und Editor vorgeschlagen |
| `examples` | Kleine Tutorials und eigenständige praxisbezogene Demonstrationen | Vorgeschlagen; Regressionstestdateien des Kerns verbleiben im Compiler-Repository |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | CRM-Demonstration | Vorhandenes persönliches Repository; Übertragung erst nach Prüfung der Remotes, Secrets und Workflows |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | Demonstration für Einzelhandel und Lagerbestand | Vorhandenes persönliches Repository; gleiche Vorsichtsmaßnahmen bei der Übertragung |

## Bibliotheken

Belassen Sie die mitgelieferten Standardbibliotheken (einschließlich AKMATH, AKMAG, AKTRIX und AKQUALY) in `akdlang`, solange sie Compiler-Registrierung, Laufzeitcode, Distribution und das obligatorische Quality Gate gemeinsam nutzen. Die Aufteilung von Repositories ist kein Grund, eine instabile ABI einzuführen oder Quellcode zu duplizieren. Unabhängig verteilte optionale Bibliotheken können eigene Repositories erhalten, sobald ihre API-, Abhängigkeits-, Paketierungs- und Kompatibilitätsverträge nachweislich erfüllt sind. Koppeln Sie Projekte über versionierte Release-Artefakte, nicht über einen veränderlichen Branch.

## Migrationskriterien

1. Erstellen Sie eine Übersicht der Organisation und eine Repository-Karte. Halten Sie das aktuelle Repository privat; neue Informationen dürfen nur mit Zustimmung des Maintainers veröffentlicht werden.
2. Führen Sie den [Dokumentationsstandard (Englisch)](DOCUMENTATION-STANDARD.md) ein und erproben Sie die sieben Sprachen. Erfassen Sie alle öffentlichen API-Symbole aus dem versionierten Compiler- und Bibliotheksregister.
3. Bereiten Sie neue Repositories gegebenenfalls privat vor, mit geklärten Eigentumsverhältnissen, Lizenzen, CI, Beitragsrichtlinien, Versionskompatibilität und geprüften Links. Erhalten Sie den Verlauf und Verweise auf Issues und PRs. Holen Sie vor dem Verschieben bestehender Repositories oder einer Änderung ihrer Sichtbarkeit eine Bestätigung ein.
4. Gliedern Sie Dokumentation, Editor oder Beispiele erst nach erfolgreicher Wiederholung der sauberen Installation, des vollständigen bestehenden Quality Gates und dem Nachweis der Kompatibilität zwischen Repositories aus. Erhalten Sie während der Umstellung vorhandene Einstiegspunkte und Links; dieser Vorschlag entfernt keine Kerndateien oder Branches.
5. Veröffentlichen Sie Releases über geprüfte PRs; kein Merge ohne Genehmigung des Maintainers. Stellen Sie ein Repository nicht allein deshalb heraus, weil es eine README-Datei besitzt.

Die Migration darf die laufende Entwicklung des Compilers oder der Bibliotheken nicht blockieren. Jede Änderung ist isoliert und unabhängig prüfbar.
