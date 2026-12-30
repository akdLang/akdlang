# Installation

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang Standard Edition ist ein nativer Compiler für Linux x86-64. Das Debian-Paket wurde unter Ubuntu 24.04 LTS (amd64) getestet. Zur Nutzung des Pakets benötigen Sie weder einen C/C++-Compiler noch eine lokale Entwicklungskopie des Quellcodes.

## Auswahl der Version

- **SE 1.0.0-alpha.2-Kandidat:** Verwenden Sie das Artefakt `release-candidate` aus einem erfolgreichen [GitHub-Actions](https://github.com/akdLang/akdlang/actions)-Lauf für den betreffenden PR, oder erstellen Sie unten das Paket aus dem Quellcode. Es handelt sich um einen Vorabversionskandidaten, nicht um eine offiziell veröffentlichte Version.
- **Ältere veröffentlichte Version:** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (SV). Ihr Paket und ihre Erweiterung haben andere Versionsnummern. Mischen Sie die beiden Versionen nicht.

Das Repository ist privat: Zum Herunterladen der Dateien benötigen Sie Zugriff. Es wurde noch kein PPA veröffentlicht.

## Installation des alpha.2-Kandidaten

Entpacken Sie das Archiv `release-candidate` oder legen Sie die entsprechenden Release-Dateien in einem Ordner ab:

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix` (optionale VS-Code-Erweiterung)
- `SHA256SUMS` (Prüfsummen für beide Dateien)

Lassen Sie beide Dateien bei der Überprüfung des Manifests im Ordner. Öffnen Sie dort ein Terminal:

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

Die Architektur muss `x86_64` sein und beide Prüfsummen müssen vor der Installation OK melden. Wenn Sie das Paket lokal erstellt haben, verwenden Sie den Dateinamen unter `dist/` (mit `~alpha.2` statt `-alpha.2`) und überprüfen Sie das generierte Manifest.

Das Installationsprogramm fragt auf Englisch nach der Diagnosesprache; Englisch ist vorausgewählt. Bei unbeaufsichtigter Installation wird ebenfalls Englisch verwendet:

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

Die sieben Auswahlmöglichkeiten bleiben in ihrer jeweiligen Originalsprache benannt. Die Auswahl bestimmt die akdLang-Diagnosen, nicht die Sprache des Betriebssystems. Die umgebende Oberfläche der Paketverwaltung richtet sich nach der Systemsprache.

## Überprüfung der Installation

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

Beide Befehle sollten sich in `/usr/bin/` befinden. Die alpha.2-Version lautet:

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Speichern Sie den folgenden Code als `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

Beide Ausführungen sollten `42` ausgeben. Nur Quelldateien mit der Erweiterung `.akdl` werden unterstützt. Prüfen Sie, ob die alte Erweiterung abgelehnt wird:

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

Erwartete Diagnose: `o arquivo fonte deve usar a extensão .akdl` und Exitcode `2`. Zur Überprüfung von SQLite ohne laufenden Datenbankserver:

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

Erwartet werden zwei Produktzeilen (`café` und `d'água`). So ändern Sie die Meldungssprache nachträglich:

```bash
akdlang config set language pt-BR
akdlang config get language
```

Für VS Code (falls installiert) verwenden Sie die passende Erweiterung:

```bash
code --install-extension akdlang-0.9.102.vsix
```

Siehe [Debugging und Editor-Einrichtung](debugging.md).

## Abhängigkeiten

SQLite wird mit dem Paket ausgeliefert. Die Bibliotheken für HTTP, Bilder, Kryptografie und reguläre Ausdrücke sind empfohlene Pakete, die `apt` standardmäßig installiert. Die Clients anderer Datenbanken sind lediglich vorgeschlagene Pakete: Installieren Sie den tatsächlich verwendeten Client. **Es wird kein Datenbankserver installiert.**

| Bibliothek | Benötigt |
|---|---|
| AKDB mit SQLite | `libsqlite3-0`, wird immer installiert |
| AKDB mit anderen Datenbanken | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` oder `libhiredis1.1.0` |
| AKNET, für HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, für PNG und JPEG | `libpng16-16t64`, `libturbojpeg` |

## Erstellen aus dem Quellcode

Authentifizieren Sie sich unter Ubuntu 24.04 bei Bedarf bei GitHub, um Zugriff auf das private Repository zu erhalten.

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Dadurch wird `akdlangc` im selben Ordner erstellt. Führen Sie Programme mit `./akdlang exec program.akdl` aus. Erstellen Sie den Compiler nach dem Abrufen von Änderungen erneut; ein Compiler, der bereits im PATH oder in der lokalen Kopie vorhanden ist, kann älter als der Quellcode sein.

So erstellen und installieren Sie stattdessen das eigentliche Debian-Paket:

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

Für automatisierte Tests auf einem frisch eingerichteten Ubuntu-System mit verfügbarem Docker führen Sie `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb` aus. Siehe [Veröffentlichungsverfahren (Original)](../PUBLICACAO.md).

## Aktualisierung und Deinstallation

Installieren Sie zur Aktualisierung einer früheren Alpha-Version das neuere lokale Paket mit `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb`. Eine Aktualisierung erhält die gewählte Sprache.

```bash
sudo apt remove akdlang
```

Dadurch werden der Compiler und die installierten Paketdateien entfernt, die Systemkonfiguration hingegen bleibt erhalten. Um auch diese zu entfernen:

```bash
sudo apt purge akdlang
```

Bei der vollständigen Deinstallation mit `purge` wird `/etc/akdlang` entfernt; Projekte, kompilierte Programme, die VS-Code-Erweiterung und die persönliche Konfiguration in `~/.config/akdlang` bleiben hingegen unverändert. Um bei einer Neuinstallation die Spracheinstellung vollständig neu vorzunehmen, verwenden Sie ein neues Benutzerkonto (oder sichern Sie zuvor die bestehende Benutzerkonfiguration separat).
