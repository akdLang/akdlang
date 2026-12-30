# AKNET

[🇺🇸 English](AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](../../es-ES/libraries/AKNET.md) · [🇫🇷 Français](../../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKNET.md)

TCP, UDP, DNS and HTTP/HTTPS.

**TCP and UDP**

- `TCPLISTEN` with port 0 selects an available port, which `NETPORT` reports. The server handles one connection at a time.
- Each `Socket` has a timeout in milliseconds, which `NETTIMEOUT` changes.
- `NETRECV` returns what arrived, without splitting characters. `NETRECVLINE` reads a line. `NETRECVBYTES` reads bytes, including NUL.
- Empty text can mean the end of the connection or a failure: `NETEOF` and `NETERR` distinguish them.

**HTTP and HTTPS**, using libcurl

- `HTTPREQUEST` receives the method, address, headers in Json, body and timeout. `HTTPGET` is the shorthand.
- A status such as 404 is a response, not a failure. `NULL` indicates that there was no response.
- **The certificate is always verified**, with TLS 1.2 or later. No function disables this. `HTTPCA` specifies another certificate authority, for example one for an internal server.
- Redirects are not followed unless `HTTPREDIRECTS` allows them, and only for HTTP and HTTPS.
- The body has a 16 MiB limit, which `HTTPLIMIT` can change up to 128 MiB. `HTTPSAVE` writes binary content.
- The proxy environment variables (`https_proxy`, `no_proxy`) are respected.

**Failures.** `NULL`, `FALSE` or -1, with the reason in `NETERR`.

**Limits.** No TLS in direct TCP, no HTTP server, no WebSocket and no simultaneous connections.

**Depends on** `libcurl.so.4`, only in HTTP functions and `URLENCODE`.

[Executable example](../../../examples/libraries/aknet.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_NETERR()` | Str | Reason of the last failure |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Connects by IPv4 or IPv6, or returns NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Opens a server. Port 0 picks a free one |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Waits for a client, or returns NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Sends the whole text |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Receives what has arrived. Empty text at the end or on failure |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Receives a line without its line break |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Sends the first bytes of the Int array |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Receives bytes into the Int array. Returns the count, 0 at the end or -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Tells whether the other side finished |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Changes the time limit |
| `Fcc_NETPORT(Socket Socket)` | Int | Local port |
| `Fcc_NETPEER(Socket Socket)` | Str | Address and port of the other side |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Closes the socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Opens a UDP socket. Port 0 picks a free one |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Sends a datagram |
| `Fcc_UDPRECV(Socket Socket)` | Str | Receives a datagram. Fcc_NETERR is empty if there was no failure and Fcc_NETPEER has the sender |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Addresses of the name, or NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Tells whether it is an IPv4 address |
| `Fcc_ISIPV6(Str Texto)` | Bool | Tells whether it is an IPv6 address |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP or HTTPS request, or NULL on failure |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET without headers of its own |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code of the response |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes of the body |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Body as text |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Body as Json, or NULL if it is invalid |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Header of the response, or empty text |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Writes the body, binary included |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Maximum size of the next responses. It starts at 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirects followed in the next requests. It starts at 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | PEM file with the accepted authorities, or empty for those of the system |
| `Fcc_URLENCODE(Str Texto)` | Str | Text encoded for a URL |
