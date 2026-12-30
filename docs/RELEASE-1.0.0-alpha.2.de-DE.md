# akdLang SE 1.0.0-alpha.2 — Release-Kandidat

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**Status:** Vorab-Release-Kandidat in Abnahmetests. Zuletzt veröffentlichte Version: alpha.1.  
**Zielplattform:** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## Änderungen seit alpha.1

- **Standard Edition (SE)** ersetzt Standard Version (SV); `--version` enthält die Zielplattform.
- Offizielle Befehlszeile: `akdlang`; `akdlangc` bleibt kompatibel. Nur `.akdl`-Quelldateien und -Module werden akzeptiert.
- Mehrfachdeklarationen lokaler skalarer Variablen mit optionalen Initialisierungen, die von links nach rechts ausgewertet werden; siehe [Grammatik und Beispiele (portugiesisches Original)](DECLARACOES-MULTIPLAS.md).
- AKQUALY: native Testsuiten, Zusicherungen und JSON/JUnit-Berichte.
- Die VS-Code-Erweiterung 0.9.102 erkennt die aktualisierte Grammatik und den Bibliothekskatalog.
- Das Installationsprogramm zeigt die SE-Version und eine englische Sprachauswahl auch bei einer Terminalgröße von 80×24 an.
- Maßgebliches Repository: [akdLang/akdlang](https://github.com/akdLang/akdlang).

## Abnahme-Checkliste

Führen Sie die Prüfungen mit einem normalen Benutzerkonto auf einer sauberen Ubuntu-24.04-amd64-Installation aus. Verwenden Sie die Artefakte des erfolgreichen CI-Laufs.

| Prüfung | Erwartetes Ergebnis |
|---|---|
| `SHA256SUMS` prüfen | Beide Artefakte OK |
| Mit `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` installieren | Kein Fehler; Sprachauswahl auf Englisch |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| hello aus der [Installationsanleitung](de-DE/install.md) ausführen und kompilieren | Beide Ausführungen geben 42 aus |
| Eine Kopie von hello in .akd umbenennen und auszuführen versuchen | Exitcode 2, Diagnose zur Dateierweiterung |
| `akdlang config set language pt-BR` | Nachfolgende Diagnosen auf Portugiesisch |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite funktioniert ohne separaten Server |
| Passendes VSIX in VS Code installieren | .akdl, AKQUALY und Mehrfachdeklarationen werden erkannt |
| Entfernen, erneut installieren und vollständig entfernen (purge) | Paket entfernt; purge entfernt die Systemkonfiguration, Benutzerkonfiguration und Projekte bleiben erhalten |

Halten Sie Ubuntu-Version, Architektur, genaue Quellcode-Revision und Ausführungsergebnisse fest. Fügen Sie Bildschirmfotos des Installationsprogramms und von VS Code sowie bei Fehlern die Befehlsausgabe bei.

## Veröffentlichung

Der Verantwortliche genehmigt die Veröffentlichung erst nach bestandenem Quality Gate des PRs und Abnahmetests auf einem sauberen System. Bauen Sie aus der endgültigen main-Revision und befolgen Sie das [Veröffentlichungsverfahren (portugiesisches Original)](PUBLICACAO.md). Verwenden Sie keine alpha.1-Binärdateien erneut und versehen Sie kein früheres Paket mit einem neuen Versionsetikett. Ein PPA oder signiertes Release wird nicht beansprucht.
