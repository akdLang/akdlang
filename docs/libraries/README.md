# Bibliotecas da akdLang

[🇺🇸 English](../en/libraries/README.md) · [🇧🇷 Português (Brasil)](README.md) · [🇪🇸 Español](../es-ES/libraries/README.md) · [🇫🇷 Français](../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](../de-DE/libraries/README.md) · [🇯🇵 日本語](../ja-JP/libraries/README.md) · [🇨🇳 简体中文](../zh-CN/libraries/README.md)

São 31. Importe cada uma com `CALL_LIB NOME;` no início do arquivo. As marcadas com ● são da Sprint 09, assim como a expansão da AKFILE.

| Área | Bibliotecas |
|---|---|
| Texto e dados | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| Sistema e comunicação | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| Qualidade | [AKQUALY](AKQUALY.md) |
| Matemática | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| Ciência | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| Sinais e imagens | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## Convenções das bibliotecas novas

- **Erro de programação** (índice fora dos limites, argumento sem sentido) termina o programa com mensagem e linha, como no resto da linguagem.
- **Falha que depende do ambiente ou dos dados** (arquivo ausente, JSON inválido, banco fora do ar) devolve `NULL`, `FALSE`, -1 ou texto vazio. A função terminada em `ERR` diz o motivo.
- Ângulos são em radianos.
- `Csv`, `Database`, `DbResult`, `HttpResponse`, `Image`, `Json`, `Socket` e `StrList` são tipos das bibliotecas. O nome só existe em um arquivo que importa uma delas.
- Esses objetos são liberados pelo coletor. Juntos, têm limite de 256 MiB. Feche conexões com `DBCLOSE` e `NETCLOSE` para não depender da coleta.
- Um callback é o nome de uma função do programa ou um parâmetro FBACK.
- Matrix e Vector têm até 8.192 elementos. Esse limite é anterior e vale para AKFFT, AKSIGNAL, AKODE, `CSVVECTOR` e `IMGMATRIX`.

## Dependências na execução

Um programa que não usa as bibliotecas desta tabela continua estático e independente. Os demais são ligados à glibc do sistema e carregam o componente no primeiro uso. Se ele faltar, o programa informa o arquivo e o pacote que o instala.

| Biblioteca | Componente | Pacote no Ubuntu 24.04 | Licença |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | BSD de 3 cláusulas |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET, só HTTP e `URLENCODE` | libcurl 7.85 ou mais novo | `libcurl4t64` | curl, semelhante à MIT |
| AKDB, SQLite | SQLite 3 | `libsqlite3-0` | Domínio público |
| AKDB, PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB, MySQL e MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB, MongoDB | libmongoc e libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB, Redis | hiredis 1 | `libhiredis1.1.0` | BSD de 3 cláusulas |
| AKPIXEL, PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL, JPEG | libjpeg-turbo | `libturbojpeg` | BSD de 3 cláusulas e IJG |

Nenhum desses componentes é distribuído com a akdLang nem ligado ao programa. As versões usadas nos testes e a avaliação estão na [Sprint 09](../SPRINT-09.md#dependências).
