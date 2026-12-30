# AKJSON

[🇺🇸 English](../../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](../../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](AKJSON.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKJSON.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKJSON.md)

JSON conforme à la RFC 8259.

- `JSONPARSE` et `JSONREAD` renvoient `NULL` en cas d’erreur et `JSONERR` indique la ligne et la raison.
- Un `Json` est propriétaire de tout ce qu’il contient. Lire une partie ou insérer une valeur produit une copie : modifier la copie ne modifie pas le document.
- Un entier représentable en Int demeure exact. Un entier plus grand devient Double.
- L’ordre des propriétés est préservé. Un nom répété conserve la dernière valeur.
- `JSONFIND` utilise les chemins de la RFC 6901, tels que `/itens/0/nome`.

**Limites.** 256 niveaux de profondeur et 256 Mio cumulés pour tous les objets des bibliothèques.

**Erreurs.** Lire une valeur avec la fonction d’un autre type. `JSONTYPE` indique le type au préalable.

[Exemple exécutable](../../../examples/libraries/akjson.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Document du texte, ou NULL s'il est invalide |
| `Fcc_JSONVALID(Str Texto)` | Bool | Indique si le texte est du JSON valide |
| `Fcc_JSONERR()` | Str | Ligne, colonne et motif du dernier échec |
| `Fcc_JSONSTR(Json Documento)` | Str | Texte JSON compact |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Texte JSON indenté |
| `Fcc_JSONOBJECT()` | Json | Objet vide |
| `Fcc_JSONARRAY()` | Json | Tableau vide |
| `Fcc_JSONNULL()` | Json | Valeur null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Valeur de texte |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Valeur entière |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Valeur réelle finie |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Valeur booléenne |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array ou object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Indique si c'est null ou absent |
| `Fcc_JSONTEXT(Json Valor)` | Str | Contenu d'un texte |
| `Fcc_JSONINT(Json Valor)` | Int | Contenu d'un entier |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Contenu d'un nombre |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Contenu d'un booléen |
| `Fcc_JSONLEN(Json Valor)` | Int | Nombre d'éléments ou de propriétés |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Indique si la propriété existe |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Copie de la propriété, ou NULL si elle n'existe pas |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Copie de l'élément |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Nom de la propriété à la position |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Copie de la partie désignée par un chemin /nom/0 (RFC 6901), ou NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Crée ou modifie une propriété |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Supprime une propriété |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Ajoute un élément à la fin |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Remplace un élément |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Supprime un élément |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Compare les valeurs. L'ordre des propriétés n'importe pas |
| `Fcc_JSONREAD(Str Caminho)` | Json | Lit un document, ou NULL en cas d'échec |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Écrit le document avec indentation |
<!-- fim -->
