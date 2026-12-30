# AKCRYPTO

[🇺🇸 English](../../en/libraries/AKCRYPTO.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCRYPTO.md) · [🇪🇸 Español](../../es-ES/libraries/AKCRYPTO.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCRYPTO.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCRYPTO.md) · [🇯🇵 日本語](AKCRYPTO.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCRYPTO.md)

OpenSSL 3 の libcrypto によるダイジェスト、認証、鍵導出、暗号化。このライブラリで暗号プリミティブを独自実装していません。

- 鍵、ソルト、結果は 16 進数のテキストです。内容は Str です。
- `RANDOMHEX` は OpenSSL の乱数生成器を使用し、鍵やソルトに利用できます。
- パスワードを保存するには、パスワードごとに新しいソルトを用いて `SCRYPT` または `PBKDF2` を使用します。単独の `SHA256` では不十分です。
- `AESENCRYPT` は AES-GCM とメッセージごとのランダムな一意値を使用します。コンテキストは暗号化されませんが、認証されます。
- `AESDECRYPT` は認証を検証した後にのみテキストを返します。内容が改ざんされている、鍵が違う、コンテキストが異なる場合はプログラムが停止します。事前に `AESVERIFY` を使用してください。`FALSE` を返し、`CRYPTOERR` に理由を格納します。
- `HASHEQUAL` は定数時間で比較を行います。

**制限。** `SCRYPT` は最大 256 MiB を使用します。同じ鍵で暗号化するメッセージは最大 2³² 個です。署名と公開鍵暗号はありません。

**メモリ。** 鍵を含む内部バッファーは消去されます。プログラムの Str テキストはパスワードや鍵を含め、回収までメモリ内に残ります。

**依存関係：** `libcrypto.so.3`。

[実行可能なサンプル](../../../examples/libraries/akcrypto.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | テキストの SHA-256(16進) |
| `Fcc_SHA512(Str Texto)` | Str | テキストの SHA-512(16進) |
| `Fcc_SHA256HEX(Str Hex)` | Str | 16進で表したバイト列の SHA-256 |
| `Fcc_SHA256FILE(Str Caminho)` | Str | ファイルの SHA-256。失敗時は空のテキスト |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | 安全な乱数バイト列(16進) |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | PBKDF2-HMAC-SHA-256 で導出した鍵 |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | scrypt で導出した鍵 |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | HKDF-SHA-256 で導出した鍵 |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | ランダムな nonce による AES-GCM。nonce、データ、認証タグを16進で返す |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | 鍵、データ、コンテキストが合うかどうか |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | 元のテキスト。認証に失敗するとプログラムを停止する |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | ダイジェストを一定時間で比較する |
| `Fcc_CRYPTOERR()` | Str | 直前の失敗理由 |
<!-- fim -->
