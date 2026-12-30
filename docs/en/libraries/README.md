# akdLang libraries

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](../../es-ES/libraries/README.md) · [🇫🇷 Français](../../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](../../de-DE/libraries/README.md) · [🇯🇵 日本語](../../ja-JP/libraries/README.md) · [🇨🇳 简体中文](../../zh-CN/libraries/README.md)

The standard library consists of 31 libraries. Import each with `CALL_LIB NOME;` at the top of the file. The libraries marked ● are from Sprint 09, as is the expansion of AKFILE.

| Area | Libraries |
|---|---|
| Text and data | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| System and communication | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| Quality | [AKQUALY](AKQUALY.md) |
| Mathematics | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| Science | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| Signals and images | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## Conventions of the newer libraries

- **Programming errors** (out-of-bounds index, nonsensical argument) stop the program with a message and line, as elsewhere in the language.
- **Failures dependent on the environment or data** (missing file, invalid JSON, database unavailable) return `NULL`, `FALSE`, -1 or empty text. The function ending in `ERR` reports the reason.
- Angles are in radians.
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` and `StrList` are library types. A type name exists only in a file that imports its library.
- These objects are released by the collector. Together, they have a 256 MiB limit. Close connections with `DBCLOSE` and `NETCLOSE` rather than relying on collection.
- A callback is the name of a program function or an FBACK parameter. See [classes and instance callbacks](../objects.md).
- Matrix and Vector have up to 8,192 elements. This limit existed earlier and applies to AKFFT, AKSIGNAL, AKODE, `CSVVECTOR` and `IMGMATRIX`.

## Runtime dependencies

A program that does not use the libraries in this table remains static and independent. Other programs are linked to the system glibc and load the component the first time it is used. If it is missing, the program reports the file and the package that installs it.

| Library | Component | Package on Ubuntu 24.04 | License |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | 3-clause BSD |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, HTTP and `URLENCODE` only | libcurl 7.85 or later | `libcurl4t64` | curl, similar to MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | Public domain |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL and MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc and libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | 3-clause BSD |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | 3-clause BSD and IJG |

None of these components are distributed with akdLang or linked into the user's program. Versions used in testing and the assessment are in [Sprint 09 (Portuguese)](../../SPRINT-09.md#dependências).

The full [Portuguese technical contracts](../../libraries/README.md) are retained for reference. The [API catalog](../libraries.md) lists all exported signatures.
