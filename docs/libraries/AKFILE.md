# AKFILE

File and directory operations. System failure returns FALSE, -1 or NULL, with FILEERR. FILECOPY/FILEMOVE replace the destination only after writing the complete content; FILEMOVE works across filesystems. RMDIR removes only empty directories. READBYTES/WRITEBYTES use Int[] with one byte per element and support NUL. CHMOD takes an integer mode (e.g. Fcc_PARSEINT("644", 8)). Invalid open modes, bytes outside 0–255 and negative positions are fatal errors.

[Runnable example](../../examples/libraries/akfile.akdl) · [All libraries](README.md)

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
<!-- fim -->
