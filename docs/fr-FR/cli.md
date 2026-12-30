# Ligne de commande

[🇺🇸 English](../en/cli.md) · [🇧🇷 Português (Brasil)](../pt-BR/cli.md) · [🇪🇸 Español](../es-ES/cli.md) · [🇫🇷 Français](../fr-FR/cli.md) · [🇩🇪 Deutsch](../de-DE/cli.md) · [🇯🇵 日本語](../ja-JP/cli.md) · [🇨🇳 简体中文](../zh-CN/cli.md)

Utilisez `akdlang` pour les opérations courantes ; `akdlangc` demeure la commande compatible d’accès au compilateur. Après compilation, le dépôt de sources fournit `./akdlang`, et le paquet Debian installe les deux commandes.

| Commande | Fonction |
|---|---|
| `akdlang prog.akdl -o prog` | Compile et écrit l’exécutable `prog` |
| `akdlang prog.akdl` | Idem, avec le nom du fichier source |
| `akdlang exec prog.akdl [arguments]` | Compile et exécute sans laisser de fichiers |
| `akdlang --check prog.akdl` | Recherche la première erreur sans écrire de fichier |
| `akdlang --check-all prog.akdl` | Affiche jusqu’à 20 erreurs |
| `akdlang --debug prog.akdl -o prog` | Compile pour le débogueur de VS Code |
| `akdlang --libs` | Répertorie les bibliothèques |
| `akdlang --version` | Affiche l’édition et la version |
| `akdlang --help` | Affiche l’aide |
| `akdlang config set language pt-BR` | Enregistre la langue des messages |
| `akdlang config get language` | Affiche la langue utilisée |
| `akdlang config reset language` | Rétablit la langue de l’installation |
| `akdlang --lang pt-BR …` | Utilise une langue uniquement pour cette commande |

Pour le paquet candidat alpha.2 ou une nouvelle compilation des sources actuelles, `akdlang --version` affiche :

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

L’ancienne version alpha.1 affiche `SV` / Standard Version. Dans un terminal interactif, le nom et la version apparaissent en violet et l’édition en gris clair. En cas de redirection de la sortie ou avec `NO_COLOR`, le texte reste sans couleurs.

## Codes de sortie

| Code | Signification |
|---|---|
| 0 | Succès |
| 1 | Erreur dans le programme ou dans un fichier |
| 2 | Commande non valide |

Avec `exec`, le code de sortie est celui de votre programme. Si un signal y a mis fin, il vaut 128 plus le numéro du signal.

## Pour les outils

Les erreurs de compilation se présentent également sous forme d’une ligne commençant par `AKD_DIAG`, suivie d’un objet JSON : `line`, `offset`, `length`, `token` et `message`, ce dernier étant un texte technique stable. Dans les sept langues, `id` est l’identifiant du message et `text` sa traduction. Les erreurs d’exécution prennent la forme `AKD_RUNTIME file:line: message`.
