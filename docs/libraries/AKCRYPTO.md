# AKCRYPTO

[🇺🇸 English](../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](AKCRYPTO.md) · [🇪🇸 Español](../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](../ja-JP/libraries/AKCRYPTO.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKCRYPTO.md)

Resumos, autenticação, derivação de chaves e cifra, pela libcrypto do OpenSSL 3. Nenhuma primitiva foi escrita aqui.

- Chaves, sais e resultados são texto hexadecimal. O conteúdo é Str.
- `RANDOMHEX` usa o gerador do OpenSSL e serve para chaves e sais.
- Para guardar senhas, use `SCRYPT` ou `PBKDF2` com um sal novo por senha. `SHA256` puro não serve para isso.
- `AESENCRYPT` usa AES-GCM com um número único aleatório por mensagem. O contexto não é cifrado, mas é autenticado.
- `AESDECRYPT` só devolve texto depois de conferir a autenticação. Conteúdo adulterado, chave errada ou contexto diferente terminam o programa. Use `AESVERIFY` antes: ela devolve `FALSE`, com o motivo em `CRYPTOERR`.
- `HASHEQUAL` compara em tempo constante.

**Limites.** `SCRYPT` usa até 256 MiB. Com a mesma chave, cifre no máximo 2³² mensagens. Não há assinatura nem chave pública.

**Memória.** Os buffers internos com chaves são apagados. Os textos Str do programa, inclusive senhas e chaves, continuam na memória até a coleta.

**Depende de** `libcrypto.so.3`.

[Exemplo executável](../../examples/libraries/akcrypto.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 do texto, em hexadecimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 do texto, em hexadecimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 de bytes em hexadecimal |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 de um arquivo, ou texto vazio em caso de falha |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Bytes aleatórios seguros, em hexadecimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Chave derivada com PBKDF2-HMAC-SHA-256 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Chave derivada com scrypt |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Chave derivada com HKDF-SHA-256 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM com nonce aleatório: nonce, dados e autenticação em hexadecimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Informa se chave, dados e contexto conferem |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Texto original. Para o programa se a autenticação falhar |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Compara resumos em tempo constante |
| `Fcc_CRYPTOERR()` | Str | Motivo da última falha |
<!-- fim -->
