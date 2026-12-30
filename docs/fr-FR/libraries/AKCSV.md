# AKCSV

[🇺🇸 English](../../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](../../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](AKCSV.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKCSV.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCSV.md)

CSV conforme à la RFC 4180, avec tout séparateur constitué d’un caractère ASCII.

- Toutes les lignes comportent le même nombre de colonnes. Une différence constitue une erreur avec indication du numéro de ligne.
- L’en-tête est facultatif et n’appartient pas aux lignes. `CSVCOLUMN` renvoie la position d’après le nom, ou -1.
- `CSVSTR` et `CSVWRITE` ajoutent des guillemets uniquement là où c’est nécessaire.
- `CSVVECTOR` fournit une colonne numérique à AKSTAT et aux autres bibliothèques. Un Vector comporte jusqu’à 8 192 éléments.
- Le texte est lu tel quel. Il doit être en UTF-8 pour une utilisation avec AKSTR.

**Erreurs.** Cellule hors du tableau ou cellule non numérique dans `CSVINT`, `CSVDOUBLE` et `CSVVECTOR`.

[Exemple exécutable](../../../examples/libraries/akcsv.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Table du texte, ou NULL s'il est invalide |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Lit une table, ou NULL en cas d'échec |
| `Fcc_CSVERR()` | Str | Ligne et motif du dernier échec |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Table vide |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | Texte CSV, avec guillemets si nécessaire |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Écrit la table |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Nombre de lignes, sans l'en-tête |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Nombre de colonnes |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Ajoute une ligne vide |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Texte de la cellule |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Modifie la cellule |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Nom de la colonne |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Modifie le nom de la colonne |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position de la colonne portant ce nom, ou -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Cellule en Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Cellule en Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Colonne numérique en Vector, pour AKSTAT |
<!-- fim -->
