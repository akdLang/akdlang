# Bibliotecas de akdLang

[🇺🇸 English](../../en/libraries/README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](README.md) · [🇫🇷 Français](../../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](../../de-DE/libraries/README.md) · [🇯🇵 日本語](../../ja-JP/libraries/README.md) · [🇨🇳 简体中文](../../zh-CN/libraries/README.md)

Son 31. Importe cada una con `CALL_LIB NOME;` al comienzo del archivo. Las marcadas con ● pertenecen a la Sprint 09, al igual que la ampliación de AKFILE.

[API de la biblioteca estándar](../libraries.md) · [Manual del usuario](../README.md)

| Área | Bibliotecas |
|---|---|
| Texto y datos | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| Sistema y comunicación | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| Calidad | [AKQUALY](AKQUALY.md) |
| Matemáticas | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| Ciencia | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| Señales e imágenes | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## Convenciones de las nuevas bibliotecas

- Un **error de programación** (índice fuera de los límites, argumento sin sentido) termina el programa con mensaje y línea, como en el resto del lenguaje.
- Un **fallo que depende del entorno o de los datos** (archivo ausente, JSON no válido, base de datos caída) devuelve `NULL`, `FALSE`, -1 o texto vacío. La función terminada en `ERR` indica el motivo.
- Los ángulos se expresan en radianes.
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` y `StrList` son tipos de las bibliotecas. El nombre solo existe en un archivo que importe una de ellas.
- El recolector libera estos objetos. Juntos, tienen un límite de 256 MiB. Cierre las conexiones con `DBCLOSE` y `NETCLOSE` para no depender de la recolección.
- Un callback es el nombre de una función del programa o un parámetro FBACK.
- Matrix y Vector tienen hasta 8.192 elementos. Este límite es anterior y se aplica a AKFFT, AKSIGNAL, AKODE, `CSVVECTOR` e `IMGMATRIX`.

## Dependencias durante la ejecución

Un programa que no utiliza las bibliotecas de esta tabla sigue siendo estático e independiente. Los demás se enlazan con la glibc del sistema y cargan el componente al utilizarlo por primera vez. Si falta, el programa indica el archivo y el paquete que lo instala.

| Biblioteca | Componente | Paquete en Ubuntu 24.04 | Licencia |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | BSD de 3 cláusulas |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, solo HTTP y `URLENCODE` | libcurl 7.85 o posterior | `libcurl4t64` | curl, similar a MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | Dominio público |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL y MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc y libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | BSD de 3 cláusulas |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | BSD de 3 cláusulas e IJG |

Ninguno de estos componentes se distribuye con akdLang ni se enlaza con el programa. Las versiones utilizadas en las pruebas y la evaluación se encuentran en la [Sprint 09](../../SPRINT-09.md#dependências) (documento original).

Las traducciones de las fichas requieren revisión técnica y lingüística independiente antes de considerarse homologadas.
