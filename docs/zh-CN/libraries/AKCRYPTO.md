# AKCRYPTO

[🇺🇸 English](../../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](../../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](AKCRYPTO.md)

通过 OpenSSL 3 的 libcrypto 提供摘要、认证、密钥派生及加密。本库未自行编写任何密码学原语。

- 密钥、盐值和结果为十六进制文本。内容为 Str。
- `RANDOMHEX` 使用 OpenSSL 生成器，适用于生成密钥及盐值。
- 保存密码时，请使用 `SCRYPT` 或 `PBKDF2`，为每个密码使用新的盐值。单独使用 `SHA256` 不适用于此目的。
- `AESENCRYPT` 使用 AES-GCM，为每条消息使用一个随机唯一数。上下文不加密，但会进行认证。
- `AESDECRYPT` 仅在认证验证通过后返回文本。内容被篡改、密钥错误或上下文不同都会停止程序。可先使用 `AESVERIFY`：它会返回 `FALSE`，并在 `CRYPTOERR` 中给出原因。
- `HASHEQUAL` 以恒定时间进行比较。

**限制。** `SCRYPT` 最多使用 256 MiB。使用同一密钥时，至多加密 2³² 条消息。不支持签名或公钥。

**内存。** 包含密钥的内部缓冲区会被清除。程序中的 Str 文本（包括密码和密钥）在垃圾回收之前仍保留在内存中。

**依赖** `libcrypto.so.3`。

[可执行示例](../../../examples/libraries/akcrypto.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | 文本的 SHA-256(十六进制) |
| `Fcc_SHA512(Str Texto)` | Str | 文本的 SHA-512(十六进制) |
| `Fcc_SHA256HEX(Str Hex)` | Str | 十六进制字节的 SHA-256 |
| `Fcc_SHA256FILE(Str Caminho)` | Str | 文件的 SHA-256,失败为空文本 |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | 安全随机字节(十六进制) |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | 用 PBKDF2-HMAC-SHA-256 派生的密钥 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | 用 scrypt 派生的密钥 |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | 用 HKDF-SHA-256 派生的密钥 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | 使用随机 nonce 的 AES-GCM:nonce、数据和认证标签的十六进制 |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | 判断密钥、数据和上下文是否匹配 |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | 原始文本;认证失败时终止程序 |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | 以恒定时间比较摘要 |
| `Fcc_CRYPTOERR()` | Str | 最近一次失败的原因 |
<!-- fim -->
