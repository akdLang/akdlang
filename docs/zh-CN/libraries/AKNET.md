# AKNET

[🇺🇸 English](../../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](../../es-ES/libraries/AKNET.md) · [🇫🇷 Français](../../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](AKNET.md)

TCP、UDP、DNS 和 HTTP/HTTPS。

**TCP 和 UDP**

- `TCPLISTEN` 指定端口 0 时选择一个可用端口，可通过 `NETPORT` 查询。服务器一次处理一个连接。
- 每个 `Socket` 都有以毫秒为单位的超时值，可通过 `NETTIMEOUT` 修改。
- `NETRECV` 返回已收到的内容，不截断字符。`NETRECVLINE` 读取一行。`NETRECVBYTES` 读取字节，包括 NUL。
- 空文本可能代表连接结束或者发生故障；`NETEOF` 和 `NETERR` 用于区分。

**HTTP 和 HTTPS**，通过 libcurl 实现

- `HTTPREQUEST` 接收方法、地址、Json 形式的报头、请求体和超时时间。`HTTPGET` 是简化形式。
- 404 等状态码代表已收到响应，并非通信故障。`NULL` 表示未收到响应。
- **始终对证书进行验证**，并使用 TLS 1.2 或更新版本。没有禁用验证的函数。`HTTPCA` 可指定其他证书颁发机构，例如内部服务器的证书颁发机构。
- 默认不跟随重定向，除非 `HTTPREDIRECTS` 允许，且仅限 HTTP 和 HTTPS。
- 响应体的默认大小限制为 16 MiB，`HTTPLIMIT` 可将其更改至最多 128 MiB。`HTTPSAVE` 写入二进制内容。
- 遵循环境中的代理变量（`https_proxy`、`no_proxy`）。

**失败。** 返回 `NULL`、`FALSE` 或 -1，原因由 `NETERR` 给出。

**限制。** 直接 TCP 不支持 TLS；不支持 HTTP 服务器、WebSocket 及并发连接。

**依赖** `libcurl.so.4`，仅 HTTP 函数和 `URLENCODE` 需要。

[可执行示例](../../../examples/libraries/aknet.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_NETERR()` | Str | 最近一次失败的原因 |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | 通过 IPv4 或 IPv6 连接,失败返回 NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | 打开服务器;端口 0 自动选择空闲端口 |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | 等待客户端,失败返回 NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | 发送整个文本 |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | 接收已到达的内容;结束或失败时为空文本 |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | 接收一行,不含换行符 |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | 发送 Int 数组的前若干字节 |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | 将字节接收到 Int 数组;返回数量,结束为 0,失败为 -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | 判断对方是否已结束 |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | 修改时间限制 |
| `Fcc_NETPORT(Socket Socket)` | Int | 本地端口 |
| `Fcc_NETPEER(Socket Socket)` | Str | 对方的地址和端口 |
| `Fcc_NETCLOSE(Socket Socket)` | Void | 关闭套接字 |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | 打开 UDP 套接字;端口 0 自动选择空闲端口 |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | 发送数据报 |
| `Fcc_UDPRECV(Socket Socket)` | Str | 接收数据报;无失败时 Fcc_NETERR 为空,Fcc_NETPEER 为发送方 |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | 名称对应的地址,或 NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | 判断是否为 IPv4 地址 |
| `Fcc_ISIPV6(Str Texto)` | Bool | 判断是否为 IPv6 地址 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP 或 HTTPS 请求,失败为 NULL |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | 不带自定义头的 GET |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | 响应状态码 |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | 响应体字节数 |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | 以文本返回响应体 |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | 以 Json 返回响应体,无效则为 NULL |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | 响应头,或空文本 |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | 保存响应体,支持二进制 |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | 后续响应的最大大小,初始为 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | 后续请求跟随的重定向次数,初始为 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | 受信任机构的 PEM 文件;为空则使用系统的 |
| `Fcc_URLENCODE(Str Texto)` | Str | 为 URL 编码的文本 |
<!-- fim -->
