# AKDB

[🇺🇸 English](../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](AKDB.md) · [🇪🇸 Español](../es-ES/libraries/AKDB.md) · [🇫🇷 Français](../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKDB.md)

Acesso a SQLite, PostgreSQL, MySQL/MariaDB, MongoDB e Redis pelos clientes de cada banco. Nenhum protocolo foi reescrito.

| Banco | Nome em `DBOPEN` | Conexão | Componente |
|---|---|---|---|
| SQLite | `sqlite` | Caminho do arquivo ou `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` e as demais opções da libpq, como `sslmode` | `libpq.so.5` |
| MySQL e MariaDB | `mysql` ou `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**Consultas**

- Os bancos SQL usam `DBEXEC` e `DBQUERY`. Os valores vão em um array Json, separados do comando, e nunca são lidos como SQL. O marcador é `?`, e `$1`, `$2` no PostgreSQL.
- Cada chamada aceita um comando.
- MongoDB e Redis usam `DBCOMMAND`, que recebe e devolve Json: `{"find":"produto","filter":{}}` ou `["SET","chave","valor"]`.
- `DBBEGIN`, `DBCOMMIT` e `DBROLLBACK` atendem os cinco. No MongoDB, exigem um conjunto de réplicas.
- Números decimais do banco chegam como texto em `DBTEXT`, sem perder dígitos. Conteúdo binário chega em hexadecimal.

**Falhas.** `DBOPEN` e `DBQUERY` devolvem `NULL`, e `DBEXEC`, -1. `DBERR` diz o motivo e nunca repete o texto da conexão. O tempo limite, em milissegundos, vale para a conexão e para cada comando.

**Segurança**

- Não escreva senhas no código. Leia-as com `Fcc_ENV`, da AKSYS.
- Homologado com o MySQL Community Server 8.4 da Oracle: `qa/test-mysql.py` roda nele os casos da suíte, que usa MariaDB, com a autenticação `caching_sha2_password`.
- MySQL só usa TLS, com verificação do certificado, quando `sslca` é informado. No PostgreSQL, use `sslmode=verify-full`. No MongoDB, `tls=true` no endereço.
- **O Redis é acessado sem TLS.** Use-o em rede local confiável.

**Limites.** O resultado inteiro fica na memória, até 256 MiB somados com os outros objetos. Uma linha por vez, conjuntos de conexões e `BLOB` como bytes ficam para a Beta.

[Exemplo executável](../../examples/libraries/akdb.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Abre sqlite, postgresql, mysql, mariadb, mongodb ou redis. NULL em caso de falha |
| `Fcc_DBCLOSE(Database Banco)` | Void | Fecha a conexão e desfaz a transação aberta |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Informa se o cliente do banco está instalado |
| `Fcc_DBERR()` | Str | Motivo da última falha |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Executa um comando SQL e devolve as linhas alteradas, ou -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Executa uma consulta SQL, ou devolve NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | Comando MongoDB em objeto ou Redis em array, ou NULL em caso de falha |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Inicia uma transação |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Confirma a transação |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Desfaz a transação |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Quantidade de linhas |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Quantidade de colunas |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Nome da coluna |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Posição da coluna com o nome, ou -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Informa se a célula é NULL |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Célula como texto |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Célula inteira |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Célula numérica |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array com um objeto por linha |
<!-- fim -->
