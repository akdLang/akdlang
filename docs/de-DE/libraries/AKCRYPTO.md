# AKCRYPTO

[🇺🇸 English](../../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](../../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](AKCRYPTO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCRYPTO.md)

Hashwerte, Authentifizierung, Schlüsselableitung und Verschlüsselung über libcrypto von OpenSSL 3. Es wurden hier keine kryptografischen Primitive selbst implementiert.

- Schlüssel, Salze und Ergebnisse sind hexadezimale Texte. Der Inhalt ist Str.
- `RANDOMHEX` verwendet den Zufallszahlengenerator von OpenSSL und eignet sich für Schlüssel und Salze.
- Verwenden Sie zum Speichern von Passwörtern `SCRYPT` oder `PBKDF2` mit einem neuen Salt pro Passwort. `SHA256` allein ist dafür nicht geeignet.
- `AESENCRYPT` verwendet AES-GCM mit einer einmalig zufällig erzeugten Nummer pro Nachricht. Der Kontext wird nicht verschlüsselt, jedoch authentifiziert.
- `AESDECRYPT` gibt Text erst nach Prüfung der Authentifizierung zurück. Manipulierte Inhalte, falsche Schlüssel oder abweichende Kontexte beenden das Programm. Verwenden Sie zuerst `AESVERIFY`: Es gibt `FALSE` zurück, mit der Begründung in `CRYPTOERR`.
- `HASHEQUAL` vergleicht in konstanter Zeit.

**Grenzen.** `SCRYPT` nutzt bis zu 256 MiB. Verschlüsseln Sie mit demselben Schlüssel höchstens 2³² Nachrichten. Keine Signaturen oder öffentlichen Schlüssel.

**Speicher.** Interne Puffer mit Schlüsseln werden gelöscht. Str-Texte des Programms, einschließlich Passwörter und Schlüssel, bleiben bis zur Speicherbereinigung erhalten.

**Abhängigkeit:** `libcrypto.so.3`.

[Ausführbares Beispiel](../../../examples/libraries/akcrypto.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 des Textes, hexadezimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 des Textes, hexadezimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 hexadezimal angegebener Bytes |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 einer Datei oder leerer Text bei Fehler |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Sichere Zufallsbytes, hexadezimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Mit PBKDF2-HMAC-SHA-256 abgeleiteter Schlüssel |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Mit scrypt abgeleiteter Schlüssel |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Mit HKDF-SHA-256 abgeleiteter Schlüssel |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM mit zufälliger Nonce: Nonce, Daten und Authentifizierung hexadezimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Gibt an, ob Schlüssel, Daten und Kontext zusammenpassen |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Ursprünglicher Text. Beendet das Programm, wenn die Authentifizierung fehlschlägt |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Vergleicht Hashwerte in konstanter Zeit |
| `Fcc_CRYPTOERR()` | Str | Grund des letzten Fehlers |
