# AKCRYPTO

[🇺🇸 English](../../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](AKCRYPTO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCRYPTO.md)

Resúmenes criptográficos, autenticación, derivación de claves y cifrado, mediante libcrypto de OpenSSL 3. Ninguna primitiva se ha escrito aquí.

- Las claves, las sales y los resultados son texto hexadecimal. El contenido es Str.
- `RANDOMHEX` utiliza el generador de OpenSSL y sirve para claves y sales.
- Para almacenar contraseñas, utilice `SCRYPT` o `PBKDF2` con una sal nueva por contraseña. `SHA256` por sí solo no sirve para ello.
- `AESENCRYPT` utiliza AES-GCM con un nonce aleatorio (valor de uso único) por mensaje. El contexto no se cifra, pero se autentica.
- `AESDECRYPT` solo devuelve texto después de comprobar la autenticación. Contenido manipulado, clave incorrecta o contexto diferente terminan el programa. Utilice antes `AESVERIFY`: devuelve `FALSE`, con el motivo en `CRYPTOERR`.
- `HASHEQUAL` compara en tiempo constante.

**Límites.** `SCRYPT` utiliza hasta 256 MiB. Con la misma clave, cifre como máximo 2³² mensajes. No hay firma ni clave pública.

**Memoria.** Los búferes internos con claves se borran. Los textos Str del programa, incluidas las contraseñas y las claves, permanecen en memoria hasta la recolección.

**Depende de** `libcrypto.so.3`.

[Ejemplo ejecutable](../../../examples/libraries/akcrypto.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 del texto, en hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 del texto, en hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 de bytes en hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 de un archivo, o texto vacío si falla |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Bytes aleatorios seguros, en hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Clave derivada con PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Clave derivada con scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Clave derivada con HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM con nonce aleatorio: nonce, datos y autenticación en hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Indica si clave, datos y contexto coinciden |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texto original. Detiene el programa si falla la autenticación |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compara resúmenes en tiempo constante |
| `Fcc_CRYPTOERR()` | Str | Motivo del último fallo |
<!-- fim -->
