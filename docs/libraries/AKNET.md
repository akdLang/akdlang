# AKNET

[🇺🇸 English](../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](AKNET.md) · [🇪🇸 Español](../es-ES/libraries/AKNET.md) · [🇫🇷 Français](../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKNET.md)

TCP, UDP, DNS e HTTP/HTTPS.

**TCP e UDP**

- `TCPLISTEN` com porta 0 escolhe uma porta livre, que `NETPORT` informa. O servidor atende uma conexão por vez.
- Cada `Socket` tem um tempo limite em milissegundos, que `NETTIMEOUT` altera.
- `NETRECV` devolve o que chegou, sem cortar caracteres. `NETRECVLINE` lê uma linha. `NETRECVBYTES` lê bytes, inclusive NUL.
- Texto vazio pode ser fim da conexão ou falha: `NETEOF` e `NETERR` distinguem.

**HTTP e HTTPS**, pela libcurl

- `HTTPREQUEST` recebe método, endereço, cabeçalhos em Json, corpo e tempo limite. `HTTPGET` é a forma curta.
- Um status como 404 é uma resposta, não uma falha. `NULL` indica que não houve resposta.
- **O certificado é sempre verificado**, com TLS 1.2 ou mais novo. Não há função que desligue isso. `HTTPCA` indica outra autoridade certificadora, por exemplo a de um servidor interno.
- Redirecionamentos não são seguidos, a menos que `HTTPREDIRECTS` permita, e só para HTTP e HTTPS.
- O corpo tem limite de 16 MiB, que `HTTPLIMIT` altera até 128 MiB. `HTTPSAVE` grava conteúdo binário.
- As variáveis de proxy do ambiente (`https_proxy`, `no_proxy`) são respeitadas.

**Falhas.** `NULL`, `FALSE` ou -1, com o motivo em `NETERR`.

**Limites.** Sem TLS em TCP direto, sem servidor HTTP, sem WebSocket e sem conexões simultâneas.

**Depende de** `libcurl.so.4`, só nas funções HTTP e em `URLENCODE`.

[Exemplo executável](../../examples/libraries/aknet.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_NETERR()` | Str | Motivo da última falha |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Conecta por IPv4 ou IPv6, ou devolve NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre um servidor. A porta 0 escolhe uma livre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Espera um cliente, ou devolve NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envia o texto inteiro |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Recebe o que chegou. Texto vazio no fim ou em caso de falha |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Recebe uma linha sem o fim de linha |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envia os primeiros bytes do array Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Recebe bytes no array Int. Devolve a quantidade, 0 no fim ou -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Informa se o outro lado encerrou |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Altera o tempo limite |
| `Fcc_NETPORT(Socket Socket)` | Int | Porta local |
| `Fcc_NETPEER(Socket Socket)` | Str | Endereço e porta do outro lado |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Fecha o socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Abre um socket UDP. A porta 0 escolhe uma livre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envia um datagrama |
| `Fcc_UDPRECV(Socket Socket)` | Str | Recebe um datagrama. Fcc_NETERR fica vazio se não houve falha e Fcc_NETPEER tem o remetente |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Endereços do nome, ou NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Informa se é um endereço IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Informa se é um endereço IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Requisição HTTP ou HTTPS, ou NULL em caso de falha |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sem cabeçalhos próprios |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Código da resposta |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes do corpo |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Corpo como texto |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Corpo como Json, ou NULL se for inválido |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Cabeçalho da resposta, ou texto vazio |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Grava o corpo, também binário |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Tamanho máximo das próximas respostas. O inicial é 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirecionamentos seguidos nas próximas requisições. O inicial é 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Arquivo PEM com as autoridades aceitas, ou vazio para as do sistema |
| `Fcc_URLENCODE(Str Texto)` | Str | Texto codificado para uma URL |
<!-- fim -->
