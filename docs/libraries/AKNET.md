# AKNET

TCP, UDP, DNS and HTTP/HTTPS.

- TCPLISTEN on port 0 picks an available port; NETPORT reports it. One connection at a time. NETTIMEOUT sets socket timeout in milliseconds. NETRECV receives available text without splitting characters; NETRECVLINE reads a line; NETRECVBYTES handles binary NUL. Empty text can mean EOF or failure: NETEOF/NETERR distinguish them.
- HTTPREQUEST uses method, URL, JSON headers, body and timeout; HTTPGET is shorthand. HTTP status codes are responses; NULL means no response.
- HTTPS always verifies certificates and uses TLS 1.2 or newer. HTTPCA sets a custom CA. Redirects are disabled unless HTTPREDIRECTS permits them; only HTTP/HTTPS. Default body limit 16 MiB, adjustable up to 128 MiB by HTTPLIMIT. HTTPSAVE writes binary content. Environment proxy settings are honored.
- Failures return NULL, FALSE or -1 with NETERR. No raw TCP TLS, HTTP server, WebSocket or concurrent connections. HTTP/URLENCODE depend on libcurl.so.4.

[Runnable example](../../examples/libraries/aknet.akdl) · [All libraries](README.md)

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
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | VOID | Changes the time limit |
| `Fcc_NETPORT(Socket Socket)` | Int | Local port |
| `Fcc_NETPEER(Socket Socket)` | Str | Address and port of the other side |
| `Fcc_NETCLOSE(Socket Socket)` | VOID | Closes the socket |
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
| `Fcc_HTTPLIMIT(Int Bytes)` | VOID | Maximum size of the next responses. It starts at 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | VOID | Redirects followed in the next requests. It starts at 0 |
| `Fcc_HTTPCA(Str Caminho)` | VOID | PEM file with the accepted authorities, or empty for those of the system |
| `Fcc_URLENCODE(Str Texto)` | Str | Text encoded for a URL |
<!-- fim -->
