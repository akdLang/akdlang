# AKSTR

[🇺🇸 English](../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](AKSTR.md) · [🇪🇸 Español](../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](../fr-FR/libraries/AKSTR.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSTR.md)

Texto como sequência de caracteres Unicode em UTF-8, e listas de textos (`StrList`).

- Posições começam em 0 e contam caracteres, não bytes. `STRBYTES` dá o tamanho em bytes.
- `STRFIND` e `STRRFIND` devolvem -1 quando não encontram.
- `UPPER`, `LOWER` e `STRICMP` cobrem os alfabetos latino, grego e cirílico, um caractere para um caractere. `ß` não vira `SS`, e o idioma do sistema não interfere.
- Um caractere é um código Unicode. Um emoji composto ou uma letra com acento combinante conta como mais de um.
- Uma `StrList` é compartilhada: atribuí-la a outra variável não copia os itens.

**Erros.** UTF-8 inválido, posição fora do texto e índice fora da lista terminam o programa. `STRVALID` confere o texto antes.

[Exemplo executável](../../examples/libraries/akstr.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Quantidade de caracteres Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Quantidade de bytes em UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Informa se o texto é UTF-8 válido |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatena dois textos |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Parte do texto, limitada ao fim |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Caractere na posição, a partir de 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Posição da primeira ocorrência a partir de Inicio, ou -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Posição da última ocorrência, ou -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Quantidade de ocorrências sem sobreposição |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Substitui todas as ocorrências |
| `Fcc_UPPER(Str Texto)` | Str | Maiúsculas, inclusive com acentos |
| `Fcc_LOWER(Str Texto)` | Str | Minúsculas, inclusive com acentos |
| `Fcc_TRIM(Str Texto)` | Str | Remove espaços das duas pontas |
| `Fcc_LTRIM(Str Texto)` | Str | Remove espaços do início |
| `Fcc_RTRIM(Str Texto)` | Str | Remove espaços do fim |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Divide o texto. Separador vazio divide por caractere |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Junta os itens da lista |
| `Fcc_LISTNEW()` | StrList | Lista de textos vazia |
| `Fcc_LISTLEN(StrList Lista)` | Int | Quantidade de itens |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Item da lista, a partir de 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Troca um item da lista |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Acrescenta um item ao fim |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 ou 1 pela ordem dos códigos Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparação sem diferenciar maiúsculas |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Informa se o texto começa com Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Informa se o texto termina com Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Repete o texto |
| `Fcc_STRREVERSE(Str Texto)` | Str | Inverte a ordem dos caracteres |
<!-- fim -->
