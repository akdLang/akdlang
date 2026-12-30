# AKDB

[🇺🇸 English](../../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](../../es-ES/libraries/AKDB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKDB.md) · [🇯🇵 日本語](AKDB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKDB.md)

各データベースのクライアントを通じて SQLite、PostgreSQL、MySQL/MariaDB、MongoDB、Redis にアクセスします。プロトコルを独自実装していません。

| データベース | `DBOPEN` での名前 | 接続 | コンポーネント |
|---|---|---|---|
| SQLite | `sqlite` | ファイルパスまたは `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` および `sslmode` などの libpq の他のオプション | `libpq.so.5` |
| MySQL と MariaDB | `mysql` または `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**クエリ**

- SQL データベースには `DBEXEC` と `DBQUERY` を使います。値はコマンドと分離して Json 配列で渡し、SQL として解釈されることはありません。プレースホルダーは `?`、PostgreSQL の場合は `$1`、`$2` です。
- 各呼び出しは 1 つのコマンドを受け付けます。
- MongoDB と Redis には `DBCOMMAND` を使います。Json を受け取って返します。例：`{"find":"produto","filter":{}}` または `["SET","chave","valor"]`。
- `DBBEGIN`、`DBCOMMIT`、`DBROLLBACK` は 5 種類すべてに対応します。MongoDB ではレプリカセットが必要です。
- データベースの 10 進数は `DBTEXT` から桁を失わずにテキストで取得できます。バイナリデータは 16 進数で取得します。

**障害。** `DBOPEN` と `DBQUERY` は `NULL`、`DBEXEC` は -1 を返します。`DBERR` は理由を返しますが、接続文字列を繰り返すことはありません。タイムアウト（ミリ秒）は接続と各コマンドに適用されます。

**セキュリティ**

- コードにパスワードを書かないでください。AKSYS の `Fcc_ENV` で読み取ります。
- Oracle の MySQL Community Server 8.4 で検証済みです。`qa/test-mysql.py` が、認証方式 `caching_sha2_password` を使って MariaDB 用テストスイートのケースを実行します。
- MySQL は `sslca` が指定された場合のみ証明書検証付き TLS を使用します。PostgreSQL では `sslmode=verify-full`、MongoDB ではアドレスに `tls=true` を指定してください。
- **Redis 接続は TLS を使用しません。** 信頼できるローカルネットワーク内で使用してください。

**制限。** 結果全体がメモリに保持され、他のオブジェクトと合わせて最大 256 MiB です。1 行ずつの処理、コネクションプール、バイト列としての `BLOB` はベータ版で予定されています。

[実行可能なサンプル](../../../examples/libraries/akdb.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | sqlite、postgresql、mysql、mariadb、mongodb、redis を開く。失敗時は NULL |
| `Fcc_DBCLOSE(Database Banco)` | Void | 接続を閉じ、未確定のトランザクションを取り消す |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | データベースのクライアントが導入済みかどうか |
| `Fcc_DBERR()` | Str | 直前の失敗理由 |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | SQL コマンドを実行し、変更した行数を返す。失敗は -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | SQL 問い合わせを実行する。失敗は NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB はオブジェクト、Redis は配列で渡すコマンド。失敗は NULL |
| `Fcc_DBBEGIN(Database Banco)` | Bool | トランザクションを開始する |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | トランザクションを確定する |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | トランザクションを取り消す |
| `Fcc_DBROWS(DbResult Resultado)` | Int | 行数 |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | 列数 |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | 列の名前 |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | その名前の列の位置、または -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | セルが NULL かどうか |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | セルをテキストとして得る |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | 整数のセル |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | 数値のセル |
| `Fcc_DBJSON(DbResult Resultado)` | Json | 1行につき1オブジェクトの配列 |
<!-- fim -->
