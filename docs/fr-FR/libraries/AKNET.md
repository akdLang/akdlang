# AKNET

[🇺🇸 English](../../en/libraries/AKNET.md) · [🇧🇷 Português (Brasil)](../../libraries/AKNET.md) · [🇪🇸 Español](../../es-ES/libraries/AKNET.md) · [🇫🇷 Français](AKNET.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKNET.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKNET.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKNET.md)

TCP, UDP, DNS et HTTP/HTTPS.

**TCP et UDP**

- `TCPLISTEN` avec le port 0 sélectionne un port libre, indiqué par `NETPORT`. Le serveur traite une connexion à la fois.
- Chaque `Socket` possède un délai maximal en millisecondes, modifiable par `NETTIMEOUT`.
- `NETRECV` renvoie ce qui est arrivé sans couper les caractères. `NETRECVLINE` lit une ligne. `NETRECVBYTES` lit les octets, y compris NUL.
- Un texte vide peut indiquer la fin d’une connexion ou un échec : `NETEOF` et `NETERR` permettent de les distinguer.

**HTTP et HTTPS**, via libcurl

- `HTTPREQUEST` reçoit la méthode, l’adresse, les en-têtes sous forme de Json, le corps et le délai maximal. `HTTPGET` est la forme abrégée.
- Un statut tel que 404 est une réponse, et non un échec. `NULL` indique qu’il n’y a pas eu de réponse.
- **Le certificat est toujours vérifié**, avec TLS 1.2 ou ultérieur. Aucune fonction ne permet de désactiver cette vérification. `HTTPCA` désigne une autre autorité de certification, par exemple celle d’un serveur interne.
- Les redirections ne sont pas suivies, sauf si `HTTPREDIRECTS` les autorise, et seulement pour HTTP et HTTPS.
- Le corps est limité à 16 Mio, limite que `HTTPLIMIT` peut modifier jusqu’à 128 Mio. `HTTPSAVE` écrit un contenu binaire.
- Les variables d’environnement de proxy (`https_proxy`, `no_proxy`) sont respectées.

**Échecs.** `NULL`, `FALSE` ou -1, avec la raison dans `NETERR`.

**Limites.** Pas de TLS en TCP direct, pas de serveur HTTP, pas de WebSocket ni de connexions simultanées.

**Dépendance :** `libcurl.so.4`, uniquement pour les fonctions HTTP et `URLENCODE`.

[Exemple exécutable](../../../examples/libraries/aknet.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_NETERR()` | Str | Motif du dernier échec |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Se connecte en IPv4 ou IPv6, ou renvoie NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Ouvre un serveur. Le port 0 en choisit un libre |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Attend un client, ou renvoie NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Envoie tout le texte |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Reçoit ce qui est arrivé. Texte vide à la fin ou en cas d'échec |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Reçoit une ligne sans sa fin de ligne |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Envoie les premiers octets du tableau Int |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Reçoit des octets dans le tableau Int. Renvoie le nombre, 0 à la fin ou -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Indique si l'autre côté a terminé |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Modifie le délai limite |
| `Fcc_NETPORT(Socket Socket)` | Int | Port local |
| `Fcc_NETPEER(Socket Socket)` | Str | Adresse et port de l'autre côté |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Ferme le socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Ouvre un socket UDP. Le port 0 en choisit un libre |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Envoie un datagramme |
| `Fcc_UDPRECV(Socket Socket)` | Str | Reçoit un datagramme. Fcc_NETERR est vide sans échec et Fcc_NETPEER contient l'expéditeur |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Adresses du nom, ou NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Indique si c'est une adresse IPv4 |
| `Fcc_ISIPV6(Str Texto)` | Bool | Indique si c'est une adresse IPv6 |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | Requête HTTP ou HTTPS, ou NULL en cas d'échec |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET sans en-têtes propres |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code de la réponse |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Octets du corps |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Corps en texte |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Corps en Json, ou NULL s'il est invalide |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | En-tête de la réponse, ou texte vide |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Écrit le corps, même binaire |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Taille maximale des prochaines réponses. La valeur initiale est 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Redirections suivies dans les prochaines requêtes. La valeur initiale est 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | Fichier PEM des autorités acceptées, ou vide pour celles du système |
| `Fcc_URLENCODE(Str Texto)` | Str | Texte encodé pour une URL |
<!-- fim -->
