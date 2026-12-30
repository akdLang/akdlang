# AKSTR

[🇺🇸 English](../../en/libraries/AKSTR.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTR.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTR.md) · [🇫🇷 Français](AKSTR.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKSTR.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTR.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTR.md)

Texte représenté comme une séquence de caractères Unicode en UTF-8, et listes de textes (`StrList`).

- Les positions commencent à 0 et comptent les caractères, pas les octets. `STRBYTES` donne la taille en octets.
- `STRFIND` et `STRRFIND` renvoient -1 en l’absence de correspondance.
- `UPPER`, `LOWER` et `STRICMP` couvrent les alphabets latin, grec et cyrillique, avec correspondance d’un caractère à un caractère. `ß` ne devient pas `SS` et la langue du système n’intervient pas.
- Un caractère correspond à un point de code Unicode. Un emoji composé ou une lettre portant un accent combinatoire compte comme plusieurs caractères.
- Une `StrList` est partagée : l’affecter à une autre variable ne copie pas les éléments.

**Erreurs.** Un UTF-8 non valide, une position hors du texte et un indice hors de la liste mettent fin au programme. `STRVALID` vérifie le texte au préalable.

[Exemple exécutable](../../../examples/libraries/akstr.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Nombre de caractères Unicode |
| `Fcc_STRBYTES(Str Texto)` | Int | Nombre d'octets en UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Indique si le texte est de l'UTF-8 valide |
| `Fcc_STRCAT(Str A, Str B)` | Str | Concatène deux textes |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Partie du texte, limitée à la fin |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Caractère à la position, à partir de 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position de la première occurrence à partir de Inicio, ou -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position de la dernière occurrence, ou -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Nombre d'occurrences sans chevauchement |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Remplace toutes les occurrences |
| `Fcc_UPPER(Str Texto)` | Str | Majuscules, accents compris |
| `Fcc_LOWER(Str Texto)` | Str | Minuscules, accents compris |
| `Fcc_TRIM(Str Texto)` | Str | Retire les espaces des deux côtés |
| `Fcc_LTRIM(Str Texto)` | Str | Retire les espaces du début |
| `Fcc_RTRIM(Str Texto)` | Str | Retire les espaces de la fin |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Découpe le texte. Un séparateur vide découpe par caractère |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Assemble les éléments de la liste |
| `Fcc_LISTNEW()` | StrList | Liste de textes vide |
| `Fcc_LISTLEN(StrList Lista)` | Int | Nombre d'éléments |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Élément de la liste, à partir de 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Remplace un élément de la liste |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Ajoute un élément à la fin |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 ou 1 selon l'ordre des codes Unicode |
| `Fcc_STRICMP(Str A, Str B)` | Int | Comparaison sans tenir compte de la casse |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Indique si le texte commence par Prefixo |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Indique si le texte se termine par Sufixo |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Répète le texte |
| `Fcc_STRREVERSE(Str Texto)` | Str | Inverse l'ordre des caractères |
<!-- fim -->
