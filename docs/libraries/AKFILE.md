# AKFILE

[🇺🇸 English](../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](AKFILE.md) · [🇪🇸 Español](../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKFILE.md)

Expansão da AKFILE. As oito funções anteriores não mudaram.

- Falha do sistema devolve `FALSE`, -1 ou `NULL`, e `FILEERR` diz o motivo.
- `FILECOPY` e `FILEMOVE` só trocam o destino depois que todo o conteúdo foi gravado. `FILEMOVE` também funciona entre discos.
- `RMDIR` só remove pasta vazia. Não há remoção recursiva.
- `READBYTES` e `WRITEBYTES` trabalham com `Int[]`, um byte por posição, e aceitam NUL.
- `CHMOD` recebe a permissão em Int. O literal octal pode vir de `Fcc_PARSEINT("644", 8)`.

**Erros.** Modo de abertura inválido, byte fora de 0 a 255 e posição negativa.

[Exemplo executável](../../examples/libraries/akfile.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL se falhar; modos r (ler), w (truncar/escrever), a (acrescentar) |
| `Fcc_CLOSE(File)` | Int | Int 1 se fechou com sucesso, 0 se erro de fechamento |
| `Fcc_READ(File)` | Str | Str com texto restante, preserva quebras de linha |
| `Fcc_WRITE(File, Str)` | Int | Int número de bytes escritos, não acrescenta nova linha automaticamente |
| `Fcc_EOF(File)` | Int | Int 1 no fim, 0 caso contrário (consulta por leitura antecipada) |
| `Fcc_DELETE(Str)` | Int | Int 1 se removeu arquivo, 0 se falhou; não remove diretórios |
| `Fcc_EXISTS(Str)` | Int | Int 1 se arquivo regular existe, 0 caso contrário |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 se leu uma linha (inclusive vazia), 0 no EOF; atualiza a variável Str; remove LF e CR final |
| `Fcc_FILEERR()` | Str | Motivo da última falha da AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Tamanho em bytes, ou -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instante da última alteração, ou -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permissão, ou -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Altera as permissões |
| `Fcc_CANREAD(Str Caminho)` | Bool | Informa se o caminho pode ser lido |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Informa se o caminho pode ser alterado |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copia um arquivo, substituindo o destino |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Move um arquivo, também entre discos |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renomeia um arquivo ou uma pasta |
| `Fcc_ISDIR(Str Caminho)` | Bool | Informa se o caminho é uma pasta |
| `Fcc_MKDIR(Str Caminho)` | Bool | Cria uma pasta |
| `Fcc_RMDIR(Str Caminho)` | Bool | Remove uma pasta vazia |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Nomes da pasta em ordem, ou NULL. O tipo StrList vem da AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Abre com r, w, a, r+, w+ ou a+. NULL em caso de falha |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lê até encher o array Int. Devolve a quantidade, 0 no fim ou -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Escreve os primeiros bytes do array Int, ou devolve -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Vai para a posição em bytes |
| `Fcc_TELL(File Arquivo)` | Int | Posição atual em bytes, ou -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Entrega ao sistema os dados pendentes |
<!-- fim -->
