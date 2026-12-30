# AKFILE

[🇺🇸 English](../../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](AKFILE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFILE.md)

Ampliación de AKFILE. Las ocho funciones anteriores no han cambiado.

- Un fallo del sistema devuelve `FALSE`, -1 o `NULL`, y `FILEERR` indica el motivo.
- `FILECOPY` y `FILEMOVE` solo sustituyen el destino después de escribir todo el contenido. `FILEMOVE` también funciona entre discos.
- `RMDIR` solo elimina una carpeta vacía. No hay eliminación recursiva.
- `READBYTES` y `WRITEBYTES` trabajan con `Int[]`, un byte por posición, y admiten NUL.
- `CHMOD` recibe el permiso como Int. El literal octal puede proceder de `Fcc_PARSEINT("644", 8)`.

**Errores.** Modo de apertura no válido, byte fuera de 0 a 255 y posición negativa.

[Ejemplo ejecutable](../../../examples/libraries/akfile.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL si falla; modos r (leer), w (truncar y escribir), a (añadir) |
| `Fcc_CLOSE(File)` | Int | Int 1 si cerró bien, 0 si hubo error al cerrar |
| `Fcc_READ(File)` | Str | Str con el texto restante; conserva los saltos de línea |
| `Fcc_WRITE(File, Str)` | Int | Int número de bytes escritos; no añade salto de línea |
| `Fcc_EOF(File)` | Int | Int 1 al final, 0 en otro caso (lee por adelantado) |
| `Fcc_DELETE(Str)` | Int | Int 1 si borró el archivo, 0 si falló; no borra carpetas |
| `Fcc_EXISTS(Str)` | Int | Int 1 si existe el archivo regular, 0 en otro caso |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 si leyó una línea (aunque vacía), 0 en EOF; actualiza la variable Str; quita LF y CR finales |
| `Fcc_FILEERR()` | Str | Motivo del último fallo de AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Tamaño en bytes, o -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instante del último cambio, o -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permiso, o -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Cambia los permisos |
| `Fcc_CANREAD(Str Caminho)` | Bool | Indica si la ruta se puede leer |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Indica si la ruta se puede modificar |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copia un archivo y reemplaza el destino |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Mueve un archivo, también entre discos |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Cambia el nombre de un archivo o carpeta |
| `Fcc_ISDIR(Str Caminho)` | Bool | Indica si la ruta es una carpeta |
| `Fcc_MKDIR(Str Caminho)` | Bool | Crea una carpeta |
| `Fcc_RMDIR(Str Caminho)` | Bool | Elimina una carpeta vacía |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Nombres de la carpeta en orden, o NULL. El tipo StrList viene de AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Abre con r, w, a, r+, w+ o a+. NULL si falla |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lee hasta llenar el array Int. Devuelve la cantidad, 0 al final o -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Escribe los primeros bytes del array Int, o devuelve -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Va a la posición en bytes |
| `Fcc_TELL(File Arquivo)` | Int | Posición actual en bytes, o -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Entrega al sistema los datos pendientes |
<!-- fim -->
