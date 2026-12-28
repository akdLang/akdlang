# Standard libraries

Import any of the 31 libraries with `CALL_LIB NAME;` at the top of a file. See the [complete API reference](../en/libraries.md).

| Area | Libraries |
|---|---|
| Text and data | [AKSTR](AKSTR.md), [AKCONVERT](AKCONVERT.md), [AKFORMAT](AKFORMAT.md), [AKJSON](AKJSON.md), [AKCSV](AKCSV.md), [AKREGEX](AKREGEX.md) |
| Systems and communication | [AKFILE](AKFILE.md), [AKTIME](AKTIME.md), [AKSYS](AKSYS.md), [AKDB](AKDB.md), [AKNET](AKNET.md), [AKCRYPTO](AKCRYPTO.md) |
| Quality | [AKQUALY](AKQUALY.md) |
| Mathematics | [AKMATH](AKMATH.md), [AKTRIX](AKTRIX.md), [AKSOLVER](AKSOLVER.md), [AKFLUX](AKFLUX.md), [AKMAG](AKMAG.md), [AKCOMPLEX](AKCOMPLEX.md), [AKSTAT](AKSTAT.md), [AKPROB](AKPROB.md), [AKRAND](AKRAND.md), [AKOPT](AKOPT.md), [AKODE](AKODE.md) |
| Science | [AKGEOMATH](AKGEOMATH.md), [AKUNIT](AKUNIT.md), [AKPHYS](AKPHYS.md), [AKASTRO](AKASTRO.md) |
| Signals and images | [AKFFT](AKFFT.md), [AKSIGNAL](AKSIGNAL.md), [AKPIXEL](AKPIXEL.md) |

## Conventions

Programming errors terminate the program with a diagnostic and source line. Environmental or data failures return NULL, FALSE, -1 or empty text; the corresponding ERR function explains the failure. Angles use radians. Library objects are garbage-collected and share a 256 MiB limit; close external resources explicitly. Matrix and Vector are limited to 8192 elements. Functions and compatible FBACK values are accepted as callbacks.

## Optional runtime components (Ubuntu 24.04)

| Library | Package |
|---|---|
| AKREGEX | libpcre2-8-0 |
| AKCRYPTO | libssl3t64 |
| AKNET HTTP | libcurl4t64 |
| AKDB SQLite | libsqlite3-0 |
| AKDB PostgreSQL | libpq5 |
| AKDB MySQL/MariaDB | libmariadb3 |
| AKDB MongoDB | libmongoc-1.0-0t64 |
| AKDB Redis | libhiredis1.1.0 |
| AKPIXEL PNG | libpng16-16t64 |
| AKPIXEL JPEG | libturbojpeg |

Programs not using these libraries remain static and independent. The others use system glibc and load the component on first use. Missing dependencies produce a diagnostic identifying the file and package. These components are not bundled. See [licensing](../en/licensing.md).
