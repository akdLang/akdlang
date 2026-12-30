# akdLang のライブラリ

[🇺🇸 English](../../en/libraries/README.md) · [🇧🇷 Português (Brasil)](../../libraries/README.md) · [🇪🇸 Español](../../es-ES/libraries/README.md) · [🇫🇷 Français](../../fr-FR/libraries/README.md) · [🇩🇪 Deutsch](../../de-DE/libraries/README.md) · [🇯🇵 日本語](README.md) · [🇨🇳 简体中文](../../zh-CN/libraries/README.md)

31 種類のライブラリがあります。各ライブラリはファイルの先頭に `CALL_LIB NOME;` と記述してインポートします。● は Sprint 09 で追加されたもので、AKFILE も同じスプリントで拡張されました。

| 分野 | ライブラリ |
|---|---|
| テキストとデータ | [AKSTR](AKSTR.md) ● · [AKCONVERT](AKCONVERT.md) ● · [AKFORMAT](AKFORMAT.md) ● · [AKJSON](AKJSON.md) ● · [AKCSV](AKCSV.md) ● · [AKREGEX](AKREGEX.md) ● |
| システムと通信 | [AKFILE](AKFILE.md) · [AKTIME](AKTIME.md) ● · [AKSYS](AKSYS.md) ● · [AKDB](AKDB.md) ● · [AKNET](AKNET.md) ● · [AKCRYPTO](AKCRYPTO.md) ● |
| 品質 | [AKQUALY](AKQUALY.md) |
| 数学 | [AKMATH](AKMATH.md) · [AKTRIX](AKTRIX.md) · [AKSOLVER](AKSOLVER.md) · [AKFLUX](AKFLUX.md) · [AKMAG](AKMAG.md) · [AKCOMPLEX](AKCOMPLEX.md) · [AKSTAT](AKSTAT.md) · [AKPROB](AKPROB.md) · [AKRAND](AKRAND.md) · [AKOPT](AKOPT.md) ● · [AKODE](AKODE.md) ● |
| 科学 | [AKGEOMATH](AKGEOMATH.md) ● · [AKUNIT](AKUNIT.md) ● · [AKPHYS](AKPHYS.md) ● · [AKASTRO](AKASTRO.md) ● |
| 信号と画像 | [AKFFT](AKFFT.md) ● · [AKSIGNAL](AKSIGNAL.md) ● · [AKPIXEL](AKPIXEL.md) ● |

## 新しいライブラリの規約

- **プログラミング上のエラー**（範囲外の添字、意味のない引数）は他の言語機能と同様にメッセージと行番号を出力してプログラムを停止させます。
- **環境やデータに依存する障害**（存在しないファイル、不正な JSON、データベースの停止）は `NULL`、`FALSE`、-1、または空のテキストを返します。末尾が `ERR` の関数が理由を返します。
- 角度はラジアンです。
- `Csv`、`Database`、`DbResult`、`HttpResponse`、`Image`、`Json`、`Socket`、`StrList` はライブラリの型です。対応ライブラリをインポートするファイルでのみ名前が有効になります。
- これらのオブジェクトはガベージコレクターで解放されます。合計 256 MiB が上限です。回収に依存しないよう、接続は `DBCLOSE` と `NETCLOSE` で閉じてください。
- コールバックはプログラムの関数の名前、または FBACK パラメータです。
- Matrix と Vector は最大 8,192 要素です。既存のこの制限は AKFFT、AKSIGNAL、AKODE、`CSVVECTOR`、`IMGMATRIX` にも適用されます。

## 実行時の依存関係

下の表にあるライブラリを使わないプログラムは静的で独立したままです。それ以外のプログラムはシステムの glibc にリンクされ、最初の使用時にコンポーネントを読み込みます。コンポーネントが存在しない場合は、ファイルとそのインストール用パッケージをプログラムが示します。

| ライブラリ | コンポーネント | Ubuntu 24.04 のパッケージ | ライセンス |
|---|---|---|---|
| AKREGEX | PCRE2 10 | `libpcre2-8-0` | 3 条項 BSD |
| AKCRYPTO | OpenSSL 3 | `libssl3t64` | Apache 2.0 |
| AKNET（HTTP と `URLENCODE` のみ） | libcurl 7.85 以降 | `libcurl4t64` | curl（MIT に類似） |
| AKDB、SQLite | SQLite 3 | `libsqlite3-0` | パブリックドメイン |
| AKDB、PostgreSQL | libpq | `libpq5` | PostgreSQL |
| AKDB、MySQL と MariaDB | MariaDB Connector/C 3 | `libmariadb3` | LGPL 2.1 |
| AKDB、MongoDB | libmongoc と libbson 1 | `libmongoc-1.0-0t64` | Apache 2.0 |
| AKDB、Redis | hiredis 1 | `libhiredis1.1.0` | 3 条項 BSD |
| AKPIXEL、PNG | libpng 1.6 | `libpng16-16t64` | libpng |
| AKPIXEL、JPEG | libjpeg-turbo | `libturbojpeg` | 3 条項 BSD と IJG |

これらのコンポーネントは akdLang と一緒に配布されず、プログラムに組み込まれません。テストに使用されたバージョンと評価は [Sprint 09（原文）](../../SPRINT-09.md#dependências) にあります。
