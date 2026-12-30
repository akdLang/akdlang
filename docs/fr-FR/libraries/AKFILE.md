# AKFILE

[🇺🇸 English](../../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](../../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](AKFILE.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKFILE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFILE.md)

Extension d’AKFILE. Les huit fonctions antérieures sont inchangées.

- Une défaillance du système renvoie `FALSE`, -1 ou `NULL`, et `FILEERR` indique la raison.
- `FILECOPY` et `FILEMOVE` ne remplacent la destination qu’une fois tout le contenu écrit. `FILEMOVE` fonctionne également entre disques.
- `RMDIR` ne supprime que les dossiers vides. Il n’y a pas de suppression récursive.
- `READBYTES` et `WRITEBYTES` utilisent `Int[]`, un octet par position, et acceptent NUL.
- `CHMOD` reçoit la permission sous forme d’Int. Le littéral octal peut être obtenu par `Fcc_PARSEINT("644", 8)`.

**Erreurs.** Mode d’ouverture non valide, octet hors de l’intervalle de 0 à 255 ou position négative.

[Exemple exécutable](../../../examples/libraries/akfile.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File ; NULL en cas d'échec ; modes r (lire), w (tronquer et écrire), a (ajouter) |
| `Fcc_CLOSE(File)` | Int | Int 1 si la fermeture a réussi, 0 en cas d'erreur |
| `Fcc_READ(File)` | Str | Str avec le texte restant, sauts de ligne conservés |
| `Fcc_WRITE(File, Str)` | Int | Int nombre d'octets écrits ; n'ajoute pas de saut de ligne |
| `Fcc_EOF(File)` | Int | Int 1 à la fin, 0 sinon (lecture anticipée) |
| `Fcc_DELETE(Str)` | Int | Int 1 si le fichier a été supprimé, 0 sinon ; ne supprime pas les dossiers |
| `Fcc_EXISTS(Str)` | Int | Int 1 si le fichier ordinaire existe, 0 sinon |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1 si une ligne (même vide) a été lue, 0 à EOF ; met à jour la variable Str ; retire LF et CR finaux |
| `Fcc_FILEERR()` | Str | Motif du dernier échec d'AKFILE |
| `Fcc_FILESIZE(Str Caminho)` | Int | Taille en octets, ou -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Instant de la dernière modification, ou -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Bits de permission, ou -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Modifie les permissions |
| `Fcc_CANREAD(Str Caminho)` | Bool | Indique si le chemin peut être lu |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Indique si le chemin peut être modifié |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Copie un fichier en remplaçant la destination |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Déplace un fichier, même entre disques |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Renomme un fichier ou un dossier |
| `Fcc_ISDIR(Str Caminho)` | Bool | Indique si le chemin est un dossier |
| `Fcc_MKDIR(Str Caminho)` | Bool | Crée un dossier |
| `Fcc_RMDIR(Str Caminho)` | Bool | Supprime un dossier vide |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Noms du dossier, triés, ou NULL. Le type StrList vient d'AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Ouvre avec r, w, a, r+, w+ ou a+. NULL en cas d'échec |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Lit jusqu'à remplir le tableau Int. Renvoie le nombre, 0 à la fin ou -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Écrit les premiers octets du tableau Int, ou renvoie -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Va à la position en octets |
| `Fcc_TELL(File Arquivo)` | Int | Position actuelle en octets, ou -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Remet au système les données en attente |
<!-- fim -->
