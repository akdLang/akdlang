# Langues des messages

[🇺🇸 English](../en/languages.md) · [🇧🇷 Português (Brasil)](../pt-BR/languages.md) · [🇪🇸 Español](../es-ES/languages.md) · [🇫🇷 Français](../fr-FR/languages.md) · [🇩🇪 Deutsch](../de-DE/languages.md) · [🇯🇵 日本語](../ja-JP/languages.md) · [🇨🇳 简体中文](../zh-CN/languages.md)

Les erreurs et messages du compilateur, des programmes compilés et de l’extension existent en sept langues : `en-US`, `pt-BR`, `es-ES`, `fr-FR`, `de-DE`, `ja-JP` et `zh-CN`.

**Le langage dans lequel vous programmez ne change pas.** Les mots-clés, les types, les fonctions, les bibliothèques et les textes figurant dans votre propre code sont partout identiques. Un même fichier source génère le même exécutable et les mêmes résultats dans toutes les langues.

## Quelle langue est utilisée

La première disponible, dans l’ordre suivant :

1. `--lang`, pour une seule commande. L’extension utilise également ce niveau.
2. Le choix de l’utilisateur : `akdlang config set language de-DE`.
3. Le choix réalisé lors de l’installation.
4. L’anglais.

La langue du système n’est jamais utilisée. `pt_BR` est accepté comme `pt-BR`.

Un programme compilé contient les sept langues et suit le même ordre sur la machine où il s’exécute, de sorte qu’il peut répondre dans la langue de la personne qui l’exécute.

## Dans vos programmes

Les fonctions telles que `Fcc_DBERR()` renvoient un texte dans la langue choisie. Présentez ce texte aux utilisateurs, mais ne le comparez pas dans le code : testez plutôt la valeur renvoyée par la fonction, comme `NULL`, `-1` ou `FALSE`.

Les textes provenant du système d’exploitation, des bases de données et d’autres bibliothèques sont affichés tels quels, sans traduction.

## État des traductions

Elles ont été rédigées à l’aide de l’intelligence artificielle et vérifiées automatiquement : tous les messages existent dans les sept langues et contiennent les mêmes paramètres. **Elles n’ont pas encore été révisées par des locuteurs natifs** ; cette révision est prévue pour la bêta. Les corrections sont les bienvenues dans `locales/` : chaque langue possède un fichier et `python3 locales/gerar.py --check` le vérifie.
