<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · Nativer Compiler · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[Dokumentation](docs/de-DE/README.md) · [Schnellstart](#schnellstart) · [Bibliotheken](docs/de-DE/libraries.md) · [Anwendungen (Original)](applications/README.md) · [Qualität (Original)](QA.md)

[Entwicklungsplan des Ökosystems (Original)](docs/ECOSYSTEM.md)

## Über das Projekt

akdLang ist eine statisch typisierte Sprache, die prozedurale und objektorientierte Programmierung unterstützt und für wissenschaftliches Rechnen, Ingenieurwesen und Bildung entwickelt wurde. Ihr Compiler erzeugt unmittelbar native x86-64-Programme, ohne das Benutzerprogramm über C, einen Assembler oder einen Linker zu übersetzen. Der Compiler ist in C++ geschrieben, die Laufzeitumgebung und die Implementierungen der nativen Bibliotheken in C.

- **31 Standardbibliotheken, 700 Funktionen:** numerische Methoden, exakte Arithmetik, Matrizen, Statistik, Physik, Signale, Bilder, Dateien, Datenbanken, Netzwerke und Softwaretests.
- **Sprachfunktionen:** Funktionen, Module, Callbacks, `REF`, `STRUCT`, `LIVE STRUCT` und automatische Speicherverwaltung.
- **Entwicklungswerkzeuge:** [VS-Code-Erweiterung und Debugger](docs/de-DE/debugging.md), Befehlszeilendiagnosen und [AKQUALY](docs/de-DE/libraries/AKQUALY.md) für native Tests sowie JSON/JUnit-Berichte.
- **Diagnosen in sieben Sprachen:** English, Português, Español, Français, Deutsch, 日本語 und 简体中文. Die Programmiersyntax ist in allen sieben Sprachen gleich.

## Versionsstatus

| Element | Status |
|---|---|
| Edition | Standard Edition (SE) |
| Aktuelle Quellcodeversion | `1.0.0-alpha.2` |
| Entwicklungsphase | Betatests nach dem Einfrieren des Funktionsumfangs am 2026-12-24 |
| Zuletzt veröffentlichtes Paket | [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (Vorabversion) |
| Release-Kandidat | `1.0.0-alpha.2` (noch nicht veröffentlicht; siehe [Installation](docs/de-DE/install.md)) |
| Zielplattform | Linux x86-64; Paket für Ubuntu 24.04 |

Die Betatestphase bedeutet nicht, dass ein Betapaket veröffentlicht wurde. Die Versionsfolge bleibt `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`. **Noch nicht für den Produktiveinsatz geeignet.** Siehe [bekannte Einschränkungen](docs/de-DE/limitations.md).

## Schnellstart

Der offizielle Befehl lautet `akdlang`. Die Compiler-Binärdatei `akdlangc` steht für bestehende Build-Integrationen weiterhin zur Verfügung. Es werden nur `.akdl`-Quelldateien unterstützt.

Verwenden Sie auf einem frisch eingerichteten System die [Installationsanleitung](docs/de-DE/install.md), um das getestete Debian-Paket zu installieren, seine Prüfsumme zu überprüfen und die Sprache der Meldungen auszuwählen. Laden Sie nach einem erfolgreichen CI-Lauf des Release-Kandidaten das Paket aus dessen Artefakt herunter; alpha.2 ist noch keine veröffentlichte Version.

So erstellen Sie den Compiler alternativ aus dem Quellcode (Zugriff auf das Repository erforderlich):

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Speichern Sie die Datei als `root.akdl`:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

Erwartete Ausgabe: `1.414214`. Für die Installation mit einem Debian-Paket siehe die [Installationsanleitung](docs/de-DE/install.md).

## Das Projekt erkunden

| Bereich | Einstieg |
|---|---|
| Erste Schritte | [Erste Schritte](docs/de-DE/first-steps.md) · [Sprachreferenz](docs/de-DE/language.md) |
| Standardbibliotheken | [API-Referenz](docs/de-DE/libraries.md) · [Detaillierte Bibliotheksverträge](docs/de-DE/libraries/README.md) |
| Praxisprojekte | [Beispiele (Original)](examples/README.md) · [Neun vollständige Anwendungen (Original)](applications/README.md) |
| Entwicklungswerkzeuge | [Befehlszeile](docs/de-DE/cli.md) · [Debugging](docs/de-DE/debugging.md) · [Diagnosen](docs/de-DE/errors.md) |
| Qualität | [Testleitfaden und historische Berichte (Original)](QA.md) · [Mitwirken (Original)](CONTRIBUTING.md) |
| Projektinternes | [Repository-Übersicht und technische Aufzeichnungen (Original)](docs/README.md) |

## Lizenz

Copyright 2026 Thiago Alan. [Apache 2.0 mit der LLVM-Ausnahme](LICENSE). Kompilierte Programme enthalten auch Komponenten mit eigenen Lizenzen; beachten Sie vor der Weitergabe die [Lizenzinformationen](docs/de-DE/licensing.md).
