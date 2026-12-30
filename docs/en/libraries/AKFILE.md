# AKFILE

[🇺🇸 English](AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](../../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFILE.md)

This expanded AKFILE preserves the previous eight functions unchanged.

- A system failure returns `FALSE`, -1 or `NULL`, and `FILEERR` reports the reason.
- `FILECOPY` and `FILEMOVE` only replace the destination after all content has been written. `FILEMOVE` also works across filesystems.
- `RMDIR` only removes an empty directory. There is no recursive deletion.
- `READBYTES` and `WRITEBYTES` use `Int[]`, one byte per position, and accept NUL.
- `CHMOD` receives the permission bits as Int. The octal literal can come from `Fcc_PARSEINT("644", 8)`.

**Errors.** Invalid opening mode, byte outside 0 to 255, and negative position.

[Executable example](../../../examples/libraries/akfile.akdl) · [All libraries](README.md)

## Functions

<!-- funcoes -->
| Function | Returns | Description |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL on failure; modes r (read), w (truncate and write), a (append) |
| `Fcc_CLOSE(File)` | Int | Int 1 if it closed successfully, 0 on a closing error |
| `Fcc_READ(File)` | Str | Str with the remaining text, keeping line breaks |
| `Fcc_WRITE(File, Str)` | Int | Int number of bytes written; adds no line break |
| `Fcc_EOF(File)` | Int | Int 1 at the end, 0 otherwise (looks ahead) |
| `Fcc_DELETE(Str)` | Int | Int 1 if it removed the file, 0 on failure; does not remove folders |
| `Fcc_EXISTS(Str)` | Int | Int 1 if the regular file exists, 0 otherwise |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 if it read a line (even empty), 0 at EOF; updates the Str variable; removes the final LF and CR |
| `Fcc_FILEERR()` | Str | Reason of the last AKFILE failure |
| `Fcc_FILESIZE(Str Caminho)` | Int | Size in bytes, or -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Time of the last change, or -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Permission bits, or -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Changes the permissions |
| `Fcc_CANREAD(Str Caminho)` | Bool | Tells whether the path can be read |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Tells whether the path can be changed |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copies a file, replacing the destination |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Moves a file, also between disks |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renames a file or a folder |
| `Fcc_ISDIR(Str Caminho)` | Bool | Tells whether the path is a folder |
| `Fcc_MKDIR(Str Caminho)` | Bool | Creates a folder |
| `Fcc_RMDIR(Str Caminho)` | Bool | Removes an empty folder |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Names in the folder, sorted, or NULL. The type StrList comes from AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Opens with r, w, a, r+, w+ or a+. NULL on failure |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Reads until the Int array is full. Returns the count, 0 at the end or -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Writes the first bytes of the Int array, or returns -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Goes to the position in bytes |
| `Fcc_TELL(File Arquivo)` | Int | Current position in bytes, or -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Hands the pending data to the system |
