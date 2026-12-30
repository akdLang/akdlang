# AKDB

[🇺🇸 English](../../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](AKDB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKDB.md)

Acceso a SQLite, PostgreSQL, MySQL/MariaDB, MongoDB y Redis mediante los clientes de cada base de datos. No se ha reescrito ningún protocolo.

| Base de datos | Nombre en `DBOPEN` | Conexión | Componente |
|---|---|---|---|
| SQLite | `sqlite` | Ruta del archivo o `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` y las demás opciones de libpq, como `sslmode` | `libpq.so.5` |
| MySQL y MariaDB | `mysql` o `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**Consultas**

- Las bases de datos SQL utilizan `DBEXEC` y `DBQUERY`. Los valores van en un array Json, separados del comando, y nunca se leen como SQL. El marcador es `?`, y `$1`, `$2` en PostgreSQL.
- Cada llamada admite un comando.
- MongoDB y Redis utilizan `DBCOMMAND`, que recibe y devuelve Json: `{"find":"produto","filter":{}}` o `["SET","chave","valor"]`.
- `DBBEGIN`, `DBCOMMIT` y `DBROLLBACK` sirven para las cinco. En MongoDB, requieren un conjunto de réplicas.
- Los números decimales de la base de datos llegan como texto en `DBTEXT`, sin perder dígitos. El contenido binario llega en hexadecimal.

**Fallos.** `DBOPEN` y `DBQUERY` devuelven `NULL`, y `DBEXEC`, -1. `DBERR` indica el motivo y nunca repite el texto de la conexión. El tiempo límite, en milisegundos, se aplica a la conexión y a cada comando.

**Seguridad**

- No escriba contraseñas en el código. Léalas con `Fcc_ENV`, de AKSYS.
- Validado con MySQL Community Server 8.4 de Oracle: `qa/test-mysql.py` ejecuta en él los casos de la suite, que utiliza MariaDB, con la autenticación `caching_sha2_password`.
- MySQL solo utiliza TLS, con verificación del certificado, cuando se especifica `sslca`. En PostgreSQL, utilice `sslmode=verify-full`. En MongoDB, `tls=true` en la dirección.
- **Se accede a Redis sin TLS.** Utilícelo en una red local de confianza.

**Límites.** El resultado completo permanece en memoria, hasta 256 MiB sumados a los demás objetos. La lectura de una fila por vez, los conjuntos de conexiones y `BLOB` como bytes quedan para la Beta.

[Ejemplo ejecutable](../../../examples/libraries/akdb.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Abre sqlite, postgresql, mysql, mariadb, mongodb o redis. NULL si falla |
| `Fcc_DBCLOSE(Database Banco)` | Void | Cierra la conexión y deshace la transacción abierta |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Indica si el cliente de la base de datos está instalado |
| `Fcc_DBERR()` | Str | Motivo del último fallo |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Ejecuta un comando SQL y devuelve las filas cambiadas, o -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Ejecuta una consulta SQL, o devuelve NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Comando MongoDB en objeto o Redis en array, o NULL si falla |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Inicia una transacción |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirma la transacción |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Deshace la transacción |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Cantidad de filas |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Cantidad de columnas |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nombre de la columna |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Posición de la columna con el nombre, o -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Indica si la celda es NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Celda como texto |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Celda entera |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Celda numérica |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array con un objeto por fila |
<!-- fim -->
