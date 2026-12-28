# AKCRYPTO

Digests, authentication, key derivation and encryption are provided by OpenSSL 3 (libcrypto.so.3), not custom cryptographic primitives.

- Keys, salts and results are hexadecimal text. RANDOMHEX uses OpenSSL’s random generator.
- Use SCRYPT or PBKDF2 with a fresh salt per password, not plain SHA256. SCRYPT uses up to 256 MiB.
- AESENCRYPT uses AES-GCM with a random nonce per message; associated context is authenticated, not encrypted. Use at most 2³² messages per key. AESDECRYPT returns plaintext only after authentication; tampering, wrong key or context is fatal. AESVERIFY returns FALSE and CRYPTOERR instead.
- HASHEQUAL compares in constant time. No signatures or public-key cryptography.
- Internal key buffers are wiped; program strings (including passwords and keys) remain in memory until collection.

[Runnable example](../../examples/libraries/akcrypto.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 of the text, in hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 of the text, in hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 of bytes in hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 of a file, or empty text on failure |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Secure random bytes, in hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Key derived with PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Key derived with scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Key derived with HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM with a random nonce: nonce, data and authentication in hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Tells whether key, data and context match |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Original text. Stops the program if the authentication fails |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compares digests in constant time |
| `Fcc_CRYPTOERR()` | Str | Reason of the last failure |
<!-- fim -->
