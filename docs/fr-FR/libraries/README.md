# Bibliothèques d’akdLang

[🇺🇸 English](../../en/libraries/README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](../../es-ES/libraries/README.md) · [🇫🇷 Français](README.md) · [🇩🇪 Deutsch](../../de-DE/libraries/README.md) · [🇯🇵 日本語](../../ja-JP/libraries/README.md) · [🇨🇳 简体中文](../../zh-CN/libraries/README.md)

Elles sont au nombre de 31. Importez chacune avec `CALL_LIB NOME;` au début du fichier. Celles marquées d’un ● font partie du Sprint 09, de même que l’extension d’AKFILE.

| Domaine | Bibliothèques |
|---|---|
| Texte et données | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| Système et communication | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| Qualité | [AKQUALY](AKQUALY.md) |
| Mathématiques | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| Sciences | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| Signaux et images | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

[Catalogue des fonctions](../libraries.md) · [Manuel français](../README.md)

## Conventions des nouvelles bibliothèques

- Une **erreur de programmation** (indice hors limites, argument dépourvu de sens) met fin au programme avec un message et la ligne, comme dans le reste du langage.
- Un **échec dépendant de l’environnement ou des données** (fichier absent, JSON non valide, base de données indisponible) renvoie `NULL`, `FALSE`, -1 ou un texte vide. La fonction dont le nom se termine en `ERR` indique la raison.
- Les angles sont exprimés en radians.
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` et `StrList` sont des types des bibliothèques. Le nom n’existe que dans un fichier qui en importe une.
- Ces objets sont libérés automatiquement par le récupérateur de mémoire. Ensemble, ils sont limités à 256 Mio. Fermez les connexions avec `DBCLOSE` et `NETCLOSE` pour ne pas dépendre de la récupération automatique.
- Un rappel est le nom d’une fonction du programme ou un paramètre FBACK.
- Matrix et Vector contiennent jusqu’à 8 192 éléments. Cette limite préexistante s’applique à AKFFT, AKSIGNAL, AKODE, `CSVVECTOR` et `IMGMATRIX`.

## Dépendances à l’exécution

Un programme n’utilisant pas les bibliothèques de ce tableau reste statique et indépendant. Les autres sont liés à la glibc du système et chargent le composant à la première utilisation. S’il manque, le programme indique le fichier et le paquet qui permet de l’installer.

| Bibliothèque | Composant | Paquet sous Ubuntu 24.04 | Licence |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | BSD à 3 clauses |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, uniquement HTTP et `URLENCODE` | libcurl 7.85 ou ultérieure | `libcurl4t64` | curl, similaire à MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | Domaine public |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL et MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc et libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | BSD à 3 clauses |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | BSD à 3 clauses et IJG |

Aucun de ces composants n’est distribué avec akdLang ni lié statiquement au programme. Les versions utilisées dans les tests et l’évaluation figurent dans le [Sprint 09](../../SPRINT-09.md#dependências) (document original).
