# AKNET

[🇺🇸 English](../../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](AKNET.md) · [🇫🇷 Français](../../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKNET.md)

TCP, UDP, DNS y HTTP/HTTPS.

**TCP y UDP**

- `TCPLISTEN` con puerto 0 elige un puerto libre, que `NETPORT` indica. El servidor atiende una conexión cada vez.
- Cada `Socket` tiene un tiempo límite en milisegundos, que `NETTIMEOUT` modifica.
- `NETRECV` devuelve lo recibido, sin cortar caracteres. `NETRECVLINE` lee una línea. `NETRECVBYTES` lee bytes, incluido NUL.
- Un texto vacío puede ser el fin de la conexión o un fallo: `NETEOF` y `NETERR` los distinguen.

**HTTP y HTTPS**, mediante libcurl

- `HTTPREQUEST` recibe método, dirección, cabeceras en Json, cuerpo y tiempo límite. `HTTPGET` es la forma abreviada.
- Un estado como 404 es una respuesta, no un fallo. `NULL` indica que no hubo respuesta.
- **El certificado siempre se verifica**, con TLS 1.2 o posterior. No hay una función que lo desactive. `HTTPCA` indica otra autoridad certificadora, por ejemplo la de un servidor interno.
- No se siguen redirecciones salvo que `HTTPREDIRECTS` las permita, y solo para HTTP y HTTPS.
- El cuerpo tiene un límite de 16 MiB, que `HTTPLIMIT` puede cambiar hasta 128 MiB. `HTTPSAVE` escribe contenido binario.
- Se respetan las variables proxy del entorno (`https_proxy`, `no_proxy`).

**Fallos.** `NULL`, `FALSE` o -1, con el motivo en `NETERR`.

**Límites.** Sin TLS en TCP directo, sin servidor HTTP, sin WebSocket y sin conexiones simultáneas.

**Depende de** `libcurl.so.4`, solo en las funciones HTTP y en `URLENCODE`.

[Ejemplo ejecutable](../../../examples/libraries/aknet.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_NETERR()` | Str | Motivo del último fallo |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Conecta por IPv4 o IPv6, o devuelve NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre un servidor. El puerto 0 elige uno libre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Espera un cliente, o devuelve NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envía el texto completo |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Recibe lo que llegó. Texto vacío al final o si falla |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Recibe una línea sin el fin de línea |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envía los primeros bytes del array Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Recibe bytes en el array Int. Devuelve la cantidad, 0 al final o -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Indica si el otro lado terminó |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Cambia el tiempo límite |
| `Fcc_NETPORT(Socket Socket)` | Int | Puerto local |
| `Fcc_NETPEER(Socket Socket)` | Str | Dirección y puerto del otro lado |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Cierra el socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre un socket UDP. El puerto 0 elige uno libre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envía un datagrama |
| `Fcc_UDPRECV(Socket Socket)` | Str | Recibe un datagrama. Fcc_NETERR queda vacío si no hubo fallo y Fcc_NETPEER tiene el remitente |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Direcciones del nombre, o NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Indica si es una dirección IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Indica si es una dirección IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Petición HTTP o HTTPS, o NULL si falla |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sin encabezados propios |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Código de la respuesta |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes del cuerpo |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Cuerpo como texto |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Cuerpo como Json, o NULL si no es válido |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Encabezado de la respuesta, o texto vacío |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Guarda el cuerpo, también binario |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Tamaño máximo de las próximas respuestas. El inicial es 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirecciones seguidas en las próximas peticiones. El inicial es 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Archivo PEM con las autoridades aceptadas, o vacío para las del sistema |
| `Fcc_URLENCODE(Str Texto)` | Str | Texto codificado para una URL |
<!-- fim -->
