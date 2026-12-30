# AKCRYPTO

[🇺🇸 English](../../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](../../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](AKCRYPTO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCRYPTO.md)

Empreintes cryptographiques, authentification, dérivation de clés et chiffrement via libcrypto d’OpenSSL 3. Aucune primitive n’a été réimplémentée ici.

- Les clés, les sels et les résultats sont des textes hexadécimaux. Le contenu est Str.
- `RANDOMHEX` utilise le générateur d’OpenSSL et convient aux clés et sels.
- Pour stocker des mots de passe, utilisez `SCRYPT` ou `PBKDF2` avec un nouveau sel par mot de passe. `SHA256` seul ne convient pas à cet usage.
- `AESENCRYPT` utilise AES-GCM avec un nombre aléatoire unique par message. Le contexte n’est pas chiffré, mais il est authentifié.
- `AESDECRYPT` ne renvoie le texte qu’après vérification de l’authentification. Un contenu altéré, une mauvaise clé ou un contexte différent met fin au programme. Utilisez `AESVERIFY` au préalable : elle renvoie `FALSE` et `CRYPTOERR` indique la raison.
- `HASHEQUAL` compare en temps constant.

**Limites.** `SCRYPT` utilise jusqu’à 256 Mio. Avec la même clé, chiffrez au maximum 2³² messages. Pas de signature ni de clé publique.

**Mémoire.** Les tampons internes contenant les clés sont effacés. Les textes Str du programme, y compris les mots de passe et les clés, restent en mémoire jusqu’à la récupération automatique.

**Dépendance :** `libcrypto.so.3`.

[Exemple exécutable](../../../examples/libraries/akcrypto.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 du texte, en hexadécimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 du texte, en hexadécimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 d'octets en hexadécimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 d'un fichier, ou texte vide en cas d'échec |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Octets aléatoires sûrs, en hexadécimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Clé dérivée avec PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Clé dérivée avec scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Clé dérivée avec HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM avec nonce aléatoire : nonce, données et authentification en hexadécimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Indique si la clé, les données et le contexte concordent |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texte original. Arrête le programme si l'authentification échoue |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compare des empreintes en temps constant |
| `Fcc_CRYPTOERR()` | Str | Motif du dernier échec |
<!-- fim -->
