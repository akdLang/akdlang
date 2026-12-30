# AKFILE

[🇺🇸 English](../../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](../../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](AKFILE.md)

AKFILE 的扩展。此前的八个函数保持不变。

- 系统出错时返回 `FALSE`、-1 或 `NULL`，`FILEERR` 说明原因。
- `FILECOPY` 和 `FILEMOVE` 仅在全部内容写入后才替换目标文件。`FILEMOVE` 也可跨磁盘运行。
- `RMDIR` 仅能删除空目录，不支持递归删除。
- `READBYTES` 和 `WRITEBYTES` 使用 `Int[]`，每个位置代表一个字节，且接受 NUL。
- `CHMOD` 接受 Int 形式的权限值。八进制权限值可用 `Fcc_PARSEINT("644", 8)` 得到。

**错误。** 无效的打开模式、字节超出 0 至 255 范围以及负数位置。

[可执行示例](../../../examples/libraries/akfile.akdl) · [所有库](../libraries.md)

## 函数

<!-- funcoes -->
| 函数 | 返回类型 | 说明 |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | 返回 File;失败时为 NULL;模式 r(读)、w(清空并写)、a(追加) |
| `Fcc_CLOSE(File)` | Int | 成功关闭返回 Int 1,出错返回 0 |
| `Fcc_READ(File)` | Str | 以 Str 返回剩余文本,保留换行 |
| `Fcc_WRITE(File, Str)` | Int | 写入的字节数(Int),不自动换行 |
| `Fcc_EOF(File)` | Int | 到末尾返回 Int 1,否则 0(通过预读判断) |
| `Fcc_DELETE(Str)` | Int | 删除文件成功返回 Int 1,失败返回 0;不删除文件夹 |
| `Fcc_EXISTS(Str)` | Int | 普通文件存在返回 Int 1,否则 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | 读到一行(含空行)返回 Int 1,EOF 返回 0;更新 Str 变量;去掉末尾 LF 和 CR |
| `Fcc_FILEERR()` | Str | AKFILE 最近一次失败的原因 |
| `Fcc_FILESIZE(Str Caminho)` | Int | 字节大小,或 -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | 最后修改时间,或 -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | 权限位,或 -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | 修改权限 |
| `Fcc_CANREAD(Str Caminho)` | Bool | 判断路径是否可读 |
| `Fcc_CANWRITE(Str Caminho)` | Bool | 判断路径是否可写 |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | 复制文件并替换目标 |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | 移动文件,也可跨磁盘 |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | 重命名文件或文件夹 |
| `Fcc_ISDIR(Str Caminho)` | Bool | 判断路径是否为文件夹 |
| `Fcc_MKDIR(Str Caminho)` | Bool | 创建文件夹 |
| `Fcc_RMDIR(Str Caminho)` | Bool | 删除空文件夹 |
| `Fcc_DIRLIST(Str Caminho)` | StrList | 文件夹中的名称(已排序),或 NULL。StrList 类型来自 AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | 以 r、w、a、r+、w+ 或 a+ 打开;失败返回 NULL |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | 读取直到填满 Int 数组;返回数量,末尾返回 0,失败返回 -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | 写入 Int 数组的前若干字节,或返回 -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | 移动到字节位置 |
| `Fcc_TELL(File Arquivo)` | Int | 当前字节位置,或 -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | 将待写数据交给系统 |
<!-- fim -->
