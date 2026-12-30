# AKCRYPTO

[🇺🇸 English](AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](../../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCRYPTO.md)

Hashing, authentication, key derivation and encryption using libcrypto from OpenSSL 3. These cryptographic primitives are not reimplemented in akdLang.

- Keys, salts and results are hexadecimal text. Message content uses Str.
- `RANDOMHEX` uses the OpenSSL generator and is suitable for keys and salts.
- For storing passwords, use `SCRYPT` or `PBKDF2` with a fresh salt for each password. Plain `SHA256` is not suitable for this purpose.
- `AESENCRYPT` uses AES-GCM with a random nonce per message. The context is not encrypted, but is authenticated.
- `AESDECRYPT` returns text only after checking authentication. Modified content, a wrong key or a different context stops the program. Use `AESVERIFY` first: it returns `FALSE`, with the reason in `CRYPTOERR`.
- `HASHEQUAL` compares in constant time.

**Limits.** `SCRYPT` uses up to 256 MiB. Encrypt at most 2³² messages with the same key. There are no signatures or public-key operations.

**Memory.** Internal buffers containing keys are wiped. Str texts of the program, including passwords and keys, remain in memory until collection.

**Depends on** `libcrypto.so.3`.

[Executable example](../../../examples/libraries/akcrypto.akdl) · [All libraries](README.md)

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
