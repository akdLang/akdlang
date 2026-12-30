# AKNET

[🇺🇸 English](../../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](../../es-ES/libraries/AKNET.md) · [🇫🇷 Français](../../fr-FR/libraries/AKNET.md) · [🇩🇪 Deutsch](AKNET.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKNET.md)

TCP, UDP, DNS und HTTP/HTTPS.

**TCP und UDP**

- `TCPLISTEN` mit Port 0 wählt einen freien Port, den `NETPORT` zurückgibt. Der Server bedient jeweils eine Verbindung.
- Jeder `Socket` besitzt ein Zeitlimit in Millisekunden, das `NETTIMEOUT` ändert.
- `NETRECV` gibt die angekommenen Daten zurück, ohne Zeichen abzuschneiden. `NETRECVLINE` liest eine Zeile. `NETRECVBYTES` liest Bytes einschließlich NUL.
- Leerer Text kann Verbindungsende oder Fehler bedeuten: `NETEOF` und `NETERR` unterscheiden diese Fälle.

**HTTP und HTTPS**, über libcurl

- `HTTPREQUEST` erhält Methode, Adresse, Header als Json, Body und Zeitlimit. `HTTPGET` ist die Kurzform.
- Ein Status wie 404 ist eine Antwort, kein Fehler. `NULL` zeigt an, dass es keine Antwort gab.
- **Das Zertifikat wird stets geprüft**, mit TLS 1.2 oder neuer. Es gibt keine Funktion zum Abschalten der Prüfung. `HTTPCA` gibt eine andere Zertifizierungsstelle an, etwa die eines internen Servers.
- Weiterleitungen werden nicht verfolgt, außer wenn `HTTPREDIRECTS` dies zulässt, und dann nur zu HTTP und HTTPS.
- Das Body-Limit beträgt 16 MiB und kann mit `HTTPLIMIT` auf bis zu 128 MiB geändert werden. `HTTPSAVE` schreibt Binärdaten.
- Die Proxy-Umgebungsvariablen (`https_proxy`, `no_proxy`) werden berücksichtigt.

**Fehler.** `NULL`, `FALSE` oder -1, mit der Fehlerursache in `NETERR`.

**Grenzen.** Kein TLS bei direktem TCP, kein HTTP-Server, kein WebSocket und keine gleichzeitigen Verbindungen.

**Abhängigkeit:** `libcurl.so.4`, nur für HTTP-Funktionen und `URLENCODE`.

[Ausführbares Beispiel](../../../examples/libraries/aknet.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_NETERR()` | Str | Grund des letzten Fehlers |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Verbindet über IPv4 oder IPv6 oder liefert NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Öffnet einen Server. Port 0 wählt einen freien |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Wartet auf einen Client oder liefert NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Sendet den gesamten Text |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Empfängt, was angekommen ist. Leerer Text am Ende oder bei Fehler |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Empfängt eine Zeile ohne Zeilenende |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Sendet die ersten Bytes des Int-Arrays |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Empfängt Bytes in das Int-Array. Liefert die Anzahl, 0 am Ende oder -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Gibt an, ob die Gegenseite beendet hat |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Ändert das Zeitlimit |
| `Fcc_NETPORT(Socket Socket)` | Int | Lokaler Port |
| `Fcc_NETPEER(Socket Socket)` | Str | Adresse und Port der Gegenseite |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Schließt den Socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Öffnet einen UDP-Socket. Port 0 wählt einen freien |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Sendet ein Datagramm |
| `Fcc_UDPRECV(Socket Socket)` | Str | Empfängt ein Datagramm. Fcc_NETERR ist ohne Fehler leer und Fcc_NETPEER enthält den Absender |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Adressen des Namens oder NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Gibt an, ob es eine IPv4-Adresse ist |
| `Fcc_ISIPV6(Str Texto)` | Bool | Gibt an, ob es eine IPv6-Adresse ist |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP- oder HTTPS-Anfrage oder NULL bei Fehler |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET ohne eigene Kopfzeilen |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code der Antwort |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes des Inhalts |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Inhalt als Text |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Inhalt als Json oder NULL, wenn ungültig |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Kopfzeile der Antwort oder leerer Text |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Speichert den Inhalt, auch binär |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Maximale Größe der nächsten Antworten. Anfangswert 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Befolgte Weiterleitungen bei den nächsten Anfragen. Anfangswert 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | PEM-Datei mit den akzeptierten Zertifizierungsstellen oder leer für die des Systems |
| `Fcc_URLENCODE(Str Texto)` | Str | Für eine URL kodierter Text |
