# AKFILE

[🇺🇸 English](../../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](../../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](AKFILE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFILE.md)

AKFILE の拡張です。以前の 8 関数に変更はありません。

- システムエラーで `FALSE`、-1、または `NULL` を返します。`FILEERR` が理由を返します。
- `FILECOPY` と `FILEMOVE` は内容全体の書き込みが済んだ後にのみコピー先・移動先を置き換えます。`FILEMOVE` はディスク間でも動作します。
- `RMDIR` は空のフォルダーだけを削除します。再帰的な削除はありません。
- `READBYTES` と `WRITEBYTES` は要素ごとに 1 バイトを扱う `Int[]` を使用し、NUL を受け付けます。
- `CHMOD` はパーミッションを Int で受け取ります。8 進数のリテラルは `Fcc_PARSEINT("644", 8)` から取得できます。

**エラー。** 不正なオープンモード、0 から 255 の範囲外のバイト値、負の位置。

[実行可能なサンプル](../../../examples/libraries/akfile.akdl) · [ライブラリ一覧](README.md)

## 関数

<!-- funcoes -->
| 関数 | 戻り値 | 説明 |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File を返す。失敗時は NULL。モード r(読む)、w(空にして書く)、a(追記) |
| `Fcc_CLOSE(File)` | Int | 正常に閉じれば Int 1、エラーなら 0 |
| `Fcc_READ(File)` | Str | 残りのテキストを Str で返す。改行は保持 |
| `Fcc_WRITE(File, Str)` | Int | 書き込んだバイト数(Int)。改行は付けない |
| `Fcc_EOF(File)` | Int | 終端なら Int 1、それ以外は 0(先読みで判定) |
| `Fcc_DELETE(Str)` | Int | ファイルを削除できれば Int 1、失敗は 0。フォルダーは削除しない |
| `Fcc_EXISTS(Str)` | Int | 通常ファイルが存在すれば Int 1、なければ 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | 1行(空行も)読めば Int 1、EOF なら 0。Str 変数を更新し、末尾の LF と CR を除く |
| `Fcc_FILEERR()` | Str | AKFILE の直前の失敗理由 |
| `Fcc_FILESIZE(Str Caminho)` | Int | バイト数、または -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | 最終更新時刻、または -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | アクセス権ビット、または -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | アクセス権を変更する |
| `Fcc_CANREAD(Str Caminho)` | Bool | パスを読めるかどうか |
| `Fcc_CANWRITE(Str Caminho)` | Bool | パスを変更できるかどうか |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | ファイルをコピーし、コピー先を置き換える |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | ファイルを移動する。ディスク間でも可 |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | ファイルまたはフォルダーの名前を変える |
| `Fcc_ISDIR(Str Caminho)` | Bool | パスがフォルダーかどうか |
| `Fcc_MKDIR(Str Caminho)` | Bool | フォルダーを作る |
| `Fcc_RMDIR(Str Caminho)` | Bool | 空のフォルダーを削除する |
| `Fcc_DIRLIST(Str Caminho)` | StrList | フォルダー内の名前(整列済み)、または NULL。StrList 型は AKSTR のもの |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | r、w、a、r+、w+、a+ で開く。失敗時は NULL |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Int 配列が埋まるまで読む。個数、終端は 0、失敗は -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Int 配列の先頭バイトを書く。失敗は -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | バイト位置へ移動する |
| `Fcc_TELL(File Arquivo)` | Int | 現在のバイト位置、または -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | 未書き込みのデータをシステムに渡す |
<!-- fim -->
