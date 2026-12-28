# AKDB

Database access through existing client libraries; no database wire protocol is reimplemented.

| Database | DBOPEN identifier | Connection | Library |
|---|---|---|---|
| SQLite | sqlite | File path or :memory: | libsqlite3.so.0 |
| PostgreSQL | postgresql | libpq options, including host, port, user, password, dbname, sslmode | libpq.so.5 |
| MySQL / MariaDB | mysql or mariadb | host port user password dbname socket sslca | libmariadb.so.3 |
| MongoDB | mongodb | mongodb://server:port/database | libmongoc-1.0.so.0 |
| Redis | redis | host port user password dbname | libhiredis.so |

- SQL: DBEXEC and DBQUERY accept one statement and a separate Json array of bound values, never parsed as SQL. Placeholders are ? or PostgreSQL $1, $2. MongoDB and Redis use DBCOMMAND with JSON commands and responses.
- DBBEGIN, DBCOMMIT and DBROLLBACK support all five engines; MongoDB requires a replica set. DBTEXT preserves decimal digits as text and represents binary data in hex.
- DBOPEN/DBQUERY return NULL on failure, DBEXEC returns -1. DBERR does not echo connection strings. Timeouts are milliseconds for connection and each command.
- Keep passwords out of source control; use Fcc_ENV from AKSYS. MySQL 8.4 with caching_sha2_password is covered by qa/test-mysql.py; MariaDB is used by the main suite.
- MySQL certificate-verified TLS requires sslca; PostgreSQL use sslmode=verify-full; MongoDB use tls=true. Redis has no TLS: use only within a trusted local network.
- Complete results are held in memory within the shared 256 MiB library-object limit. Streaming rows, pooling and byte-valued BLOBs are not supported.

[Runnable example](../../examples/libraries/akdb.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Opens sqlite, postgresql, mysql, mariadb, mongodb or redis. NULL on failure |
| `Fcc_DBCLOSE(Database Banco)` | VOID | Closes the connection and undoes the open transaction |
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
<!-- fim -->
