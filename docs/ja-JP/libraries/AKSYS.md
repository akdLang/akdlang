# AKSYS

[🇺🇸 English](../../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSYS.md) · [🇯🇵 日本語](AKSYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSYS.md)

システムとプロセスの情報。

- 別のプログラムを実行する関数はありません。`SETENV` と `CHDIR` は現在のプロセスにのみ影響します。
- `ARG(0)` は最初の引数です。プログラム名は含まれません。`PROGRAMPATH` を使ってください。
- 存在しない変数に対する `ENV` は空のテキストを返します。`HASENV` で未定義と空を区別できます。
- メモリとディスクはバイト単位、`UPTIME` は秒単位、`CPUTIME` は CPU 時間の秒単位です。
- コンテナ内ではコンテナの制限値ではなくシステムの値が返ります。

**エラー。** 範囲外の引数と不正な変数名。その他の障害は `SYSERR` に格納されます。

[実行可能なサンプル](../../../examples/libraries/aksys.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_OSNAME()` | Str | オペレーティングシステム名 |
| `Fcc_OSVERSION()` | Str | カーネルのバージョン |
| `Fcc_OSARCH()` | Str | マシンのアーキテクチャ |
| `Fcc_HOSTNAME()` | Str | マシン名 |
| `Fcc_CPUCOUNT()` | Int | 有効なプロセッサ数 |
| `Fcc_PAGESIZE()` | Int | メモリページのバイト数 |
| `Fcc_MEMTOTAL()` | Int | マシンのメモリ量(バイト) |
| `Fcc_MEMFREE()` | Int | 利用可能なメモリ量(バイト) |
| `Fcc_MEMUSED()` | Int | プログラムのメモリ量(バイト) |
| `Fcc_DISKFREE(Str Caminho)` | Int | パスのディスクの空き容量(バイト)、または -1 |
| `Fcc_UPTIME()` | Int | マシン起動からの秒数 |
| `Fcc_CPUTIME()` | Double | プログラムが使った CPU 秒数 |
| `Fcc_PID()` | Int | プロセス番号 |
| `Fcc_PARENTPID()` | Int | 親プロセス番号 |
| `Fcc_USERID()` | Int | ユーザー番号 |
| `Fcc_PROGRAMPATH()` | Str | プログラムのパス |
| `Fcc_ARGCOUNT()` | Int | プログラム名を除く引数の数 |
| `Fcc_ARG(Int Indice)` | Str | 指定位置の引数(0 から) |
| `Fcc_HASENV(Str Nome)` | Bool | 環境変数が存在するかどうか |
| `Fcc_ENV(Str Nome)` | Str | 環境変数、または空のテキスト |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | このプログラム内だけで変数を変更する |
| `Fcc_CWD()` | Str | 現在のフォルダー |
| `Fcc_CHDIR(Str Caminho)` | Bool | 現在のフォルダーを変更する |
| `Fcc_SYSERR()` | Str | 直前の失敗理由 |
<!-- fim -->
