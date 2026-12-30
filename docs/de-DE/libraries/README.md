# akdLang-Bibliotheken

[🇺🇸 English](../../en/libraries/README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](../../es-ES/libraries/README.md) · [🇫🇷 Français](../../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](README.md) · [🇯🇵 日本語](../../ja-JP/libraries/README.md) · [🇨🇳 简体中文](../../zh-CN/libraries/README.md)

Die Standardbibliothek umfasst 31 Bibliotheken. Importieren Sie eine Bibliothek am Dateianfang mit `CALL_LIB NAME;`. Die mit ● gekennzeichneten Bibliotheken sowie die Erweiterung von AKFILE stammen aus Sprint 09.

| Bereich | Bibliotheken |
|---|---|
| Text und Daten | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| System und Kommunikation | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| Qualität | [AKQUALY](AKQUALY.md) |
| Mathematik | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| Naturwissenschaften | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| Signale und Bilder | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## Konventionen der neueren Bibliotheken

- **Programmierfehler** (Index außerhalb des gültigen Bereichs, ungültiges Argument) beenden das Programm wie an anderen Stellen der Sprache mit einer Meldung und Zeilenangabe.
- **Umgebungs- oder datenabhängige Fehler** (fehlende Datei, ungültiges JSON, nicht verfügbare Datenbank) liefern `NULL`, `FALSE`, -1 oder leeren Text zurück. Die Funktion mit der Endung `ERR` gibt den Grund an.
- Winkel werden im Bogenmaß angegeben.
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` und `StrList` sind Bibliothekstypen. Ein Typname steht nur in Dateien zur Verfügung, die die entsprechende Bibliothek importieren.
- Diese Objekte werden durch die Speicherbereinigung freigegeben. Für sie gilt eine gemeinsame Obergrenze von 256 MiB. Schließen Sie Verbindungen mit `DBCLOSE` und `NETCLOSE`, statt auf die Speicherbereinigung zu warten.
- Ein Callback ist der Name einer Programmfunktion oder ein FBACK-Parameter. Siehe [Klassen und Instanz-Callbacks](../objects.md).
- Matrix und Vector können bis zu 8.192 Elemente enthalten. Diese bereits bestehende Grenze gilt auch für AKFFT, AKSIGNAL, AKODE, `CSVVECTOR` und `IMGMATRIX`.

## Laufzeitabhängigkeiten

Ein Programm, das keine der in dieser Tabelle aufgeführten Bibliotheken nutzt, bleibt statisch und eigenständig. Andere Programme werden mit der glibc des Systems verknüpft und laden die Komponente bei der ersten Verwendung. Fehlt sie, nennt das Programm die Datei und das zugehörige Installationspaket.

| Bibliothek | Komponente | Paket unter Ubuntu 24.04 | Lizenz |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | BSD-3-Clause |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, nur HTTP und `URLENCODE` | libcurl 7.85 oder neuer | `libcurl4t64` | curl, ähnlich MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | Gemeinfrei |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL und MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc und libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | BSD-3-Clause |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | BSD-3-Clause und IJG |

Diese Komponenten werden weder mit akdLang ausgeliefert noch in das Benutzerprogramm eingebunden. Die getesteten Versionen und ihre Bewertung stehen in [Sprint 09 (Portugiesisch)](../../SPRINT-09.md#dependências).

Die [portugiesischen Originalverträge](../../libraries/README.md) bleiben als Referenz erhalten. Der [API-Katalog](../libraries.md) enthält alle exportierten Signaturen.
