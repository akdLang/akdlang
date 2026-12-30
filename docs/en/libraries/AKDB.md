# AKDB

[🇺🇸 English](AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](../../es-ES/libraries/AKDB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKDB.md)

Access to SQLite, PostgreSQL, MySQL/MariaDB, MongoDB and Redis through their respective database clients. No protocols have been reimplemented.

| Database | Name in `DBOPEN` | Connection | Component |
|---|---|---|---|
| SQLite | `sqlite` | File path or `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` and other libpq options, such as `sslmode` | `libpq.so.5` |
| MySQL and MariaDB | `mysql` or `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**Queries**

- SQL databases use `DBEXEC` and `DBQUERY`. Values go in a Json array, separate from the command, and are never read as SQL. The placeholder is `?`, or `$1`, `$2` in PostgreSQL.
- Each call accepts a single command.
- MongoDB and Redis use `DBCOMMAND`, which receives and returns Json: `{"find":"produto","filter":{}}` or `["SET","chave","valor"]`.
- `DBBEGIN`, `DBCOMMIT` and `DBROLLBACK` support all five databases. In MongoDB they require a replica set.
- Decimal numbers from the database arrive as text in `DBTEXT`, without losing digits. Binary content arrives in hexadecimal.

**Failures.** `DBOPEN` and `DBQUERY` return `NULL`, and `DBEXEC` returns -1. `DBERR` reports the reason and never repeats the connection text. The timeout, in milliseconds, applies to the connection and every command.

**Security**

- Do not write passwords in the code. Read them with `Fcc_ENV`, from AKSYS.
- Validated with Oracle MySQL Community Server 8.4: `qa/test-mysql.py` runs the suite's cases on it, using MariaDB with `caching_sha2_password` authentication.
- MySQL only uses TLS with certificate verification when `sslca` is supplied. In PostgreSQL, use `sslmode=verify-full`. In MongoDB, use `tls=true` in the address.
- **Redis is accessed without TLS.** Use it on a trusted local network.

**Limits.** The entire result is held in memory, up to 256 MiB combined with other objects. Reading one row at a time, connection pools and `BLOB` as bytes are left for the Beta.

[Executable example](../../../examples/libraries/akdb.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Opens sqlite, postgresql, mysql, mariadb, mongodb or redis. NULL on failure |
| `Fcc_DBCLOSE(Database Banco)` | Void | Closes the connection and undoes the open transaction |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Tells whether the client of the database is installed |
| `Fcc_DBERR()` | Str | Reason of the last failure |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Runs an SQL command and returns the changed rows, or -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Runs an SQL query, or returns NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB command as an object or Redis command as an array, or NULL on failure |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Starts a transaction |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirms the transaction |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Undoes the transaction |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Number of rows |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Number of columns |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Name of the column |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position of the column with the name, or -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Tells whether the cell is NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Cell as text |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Integer cell |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Numeric cell |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array with one object per row |
