# AKDB

[🇺🇸 English](../../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](../../es-ES/libraries/AKDB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](AKDB.md)

通过各数据库的客户端访问 SQLite、PostgreSQL、MySQL/MariaDB、MongoDB 及 Redis。未重新编写任何数据库协议。

| 数据库 | `DBOPEN` 中的名称 | 连接 | 组件 |
|---|---|---|---|
| SQLite | `sqlite` | 文件路径或 `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` 以及诸如 `sslmode` 等 libpq 选项 | `libpq.so.5` |
| MySQL 和 MariaDB | `mysql` 或 `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**查询**

- SQL 数据库使用 `DBEXEC` 和 `DBQUERY`。参数值通过 Json 数组传入，与命令分开，绝不会被解释为 SQL。占位符为 `?`，PostgreSQL 则使用 `$1`、`$2`。
- 每次调用接受一条命令。
- MongoDB 和 Redis 使用 `DBCOMMAND`，接收与返回 Json：`{"find":"produto","filter":{}}` 或 `["SET","chave","valor"]`。
- `DBBEGIN`、`DBCOMMIT` 和 `DBROLLBACK` 支持五种数据库；MongoDB 需要副本集。
- 数据库中的十进制数通过 `DBTEXT` 以文本形式返回，不丢失有效数字。二进制内容以十六进制返回。

**失败。** `DBOPEN` 和 `DBQUERY` 返回 `NULL`，`DBEXEC` 返回 -1。`DBERR` 说明原因，绝不重复连接文本。以毫秒为单位的超时适用于连接及每条命令。

**安全**

- 不要将密码写入代码。通过 AKSYS 的 `Fcc_ENV` 读取密码。
- 通过 Oracle MySQL Community Server 8.4 验证：`qa/test-mysql.py` 在该服务器上运行原本针对 MariaDB 的测试用例，并采用 `caching_sha2_password` 认证。
- MySQL 仅在指定 `sslca` 时使用验证证书的 TLS。PostgreSQL 请使用 `sslmode=verify-full`。MongoDB 在连接地址中使用 `tls=true`。
- **Redis 使用未加 TLS 的连接。** 请在受信任的本地网络中使用。

**限制。** 完整结果保存在内存中，与其他对象合计最多 256 MiB。逐行读取、连接池及以字节形式处理 `BLOB` 计划在 Beta 中支持。

[可执行示例](../../../examples/libraries/akdb.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | 打开 sqlite、postgresql、mysql、mariadb、mongodb 或 redis;失败为 NULL |
| `Fcc_DBCLOSE(Database Banco)` | Void | 关闭连接并撤销未提交的事务 |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | 判断数据库客户端是否已安装 |
| `Fcc_DBERR()` | Str | 最近一次失败的原因 |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | 执行 SQL 命令并返回受影响行数,或 -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | 执行 SQL 查询,失败返回 NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | 以对象表示的 MongoDB 命令或以数组表示的 Redis 命令;失败为 NULL |
| `Fcc_DBBEGIN(Database Banco)` | Bool | 开始事务 |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | 提交事务 |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | 回滚事务 |
| `Fcc_DBROWS(DbResult Resultado)` | Int | 行数 |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | 列数 |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | 列名 |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | 具有该名称的列位置,或 -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | 判断单元格是否为 NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | 以文本取单元格 |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | 整数单元格 |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | 数值单元格 |
| `Fcc_DBJSON(DbResult Resultado)` | Json | 每行一个对象的数组 |
<!-- fim -->
