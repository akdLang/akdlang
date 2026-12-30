# AKNET

[🇺🇸 English](../../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](../../es-ES/libraries/AKNET.md) · [🇫🇷 Français](../../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](AKNET.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKNET.md)

TCP、UDP、DNS、HTTP/HTTPS。

**TCP と UDP**

- `TCPLISTEN` にポート 0 を指定すると空いているポートを選択し、`NETPORT` がそのポートを返します。サーバーは一度に 1 つの接続を処理します。
- 各 `Socket` のタイムアウトはミリ秒単位であり、`NETTIMEOUT` で変更します。
- `NETRECV` は受信した内容を文字の途中で切らずに返します。`NETRECVLINE` は 1 行を読み込みます。`NETRECVBYTES` は NUL を含むバイトを読み込みます。
- 空のテキストは接続の終わりまたは障害を表す場合があります。`NETEOF` と `NETERR` で区別します。

**HTTP と HTTPS**（libcurl を使用）

- `HTTPREQUEST` はメソッド、アドレス、Json のヘッダー、本文、タイムアウトを受け取ります。`HTTPGET` はその短縮形です。
- 404 などのステータスは応答であって障害ではありません。`NULL` は応答がなかったことを示します。
- **証明書は常に検証されます。** TLS 1.2 以降を使用します。検証を無効にする関数はありません。`HTTPCA` で別の認証局を指定できます。たとえば内部サーバーの認証局です。
- `HTTPREDIRECTS` で許可しない限りリダイレクトを追跡せず、許可した場合でも HTTP と HTTPS に限ります。
- 本文は最大 16 MiB で、`HTTPLIMIT` で最大 128 MiB まで変更できます。`HTTPSAVE` はバイナリデータを書き込みます。
- 環境のプロキシ変数（`https_proxy`、`no_proxy`）を尊重します。

**障害。** `NULL`、`FALSE` または -1 を返し、`NETERR` に理由が格納されます。

**制限。** 直接 TCP での TLS、HTTP サーバー、WebSocket、同時接続には対応しません。

**依存関係：** HTTP 関数と `URLENCODE` にのみ `libcurl.so.4` が必要です。

[実行可能なサンプル](../../../examples/libraries/aknet.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_NETERR()` | Str | 直前の失敗理由 |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | IPv4 または IPv6 で接続する。失敗は NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | サーバーを開く。ポート 0 は空きポートを選ぶ |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | クライアントを待つ。失敗は NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | テキスト全体を送る |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | 届いた分を受け取る。終端または失敗時は空のテキスト |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | 改行を除いた1行を受け取る |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Int 配列の先頭バイトを送る |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Int 配列にバイトを受け取る。個数、終端は 0、失敗は -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | 相手側が終了したかどうか |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | 制限時間を変更する |
| `Fcc_NETPORT(Socket Socket)` | Int | ローカルポート |
| `Fcc_NETPEER(Socket Socket)` | Str | 相手側のアドレスとポート |
| `Fcc_NETCLOSE(Socket Socket)` | Void | ソケットを閉じる |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | UDP ソケットを開く。ポート 0 は空きポートを選ぶ |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | データグラムを送る |
| `Fcc_UDPRECV(Socket Socket)` | Str | データグラムを受け取る。失敗がなければ Fcc_NETERR は空、Fcc_NETPEER が送信元 |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | 名前に対応するアドレス、または NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | IPv4 アドレスかどうか |
| `Fcc_ISIPV6(Str Texto)` | Bool | IPv6 アドレスかどうか |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP または HTTPS の要求。失敗は NULL |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | 独自ヘッダーなしの GET |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | 応答のコード |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | 本文のバイト数 |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | 本文をテキストとして得る |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | 本文を Json として得る。無効なら NULL |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | 応答のヘッダー、または空のテキスト |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | 本文を保存する。バイナリも可 |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | 以後の応答の最大サイズ。初期値は 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | 以後の要求で追うリダイレクト数。初期値は 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | 受け入れる認証局の PEM ファイル。空ならシステムのもの |
| `Fcc_URLENCODE(Str Texto)` | Str | URL 用に符号化したテキスト |
<!-- fim -->
