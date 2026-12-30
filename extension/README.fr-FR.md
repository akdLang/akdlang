# akdLang pour Visual Studio Code

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Coloration syntaxique, extraits de code, complétion, aide à la signature, documentation au survol, accès aux définitions, diagnostics en temps réel avec corrections rapides et débogage avec points d’arrêt, exécution pas à pas et variables locales pour les fichiers `.akdl`.

Installez le VSIX correspondant à la version du compilateur (alpha.2 utilise l’extension 0.9.102). Consultez la [documentation officielle d’installation](../docs/fr-FR/install.md).

Le compilateur akdLang `akdlangc` est nécessaire sous Linux x86-64. Installez le paquet `akdlang` ou indiquez son chemin dans le paramètre `akdlang.compilerPath`.

- **Run File** et **Debug File** se trouvent dans la barre de titre de l’éditeur.
- Pour `Scn`, saisissez `input 42` dans Debug Console pendant l’exécution, ou utilisez **Send Input to Scn**.
- **Select Message Language** propose 🇺🇸 English · 🇧🇷 Português (Brasil) · 🇪🇸 Español · 🇫🇷 Français · 🇩🇪 Deutsch · 🇯🇵 日本語 · 🇨🇳 简体中文. Par défaut, la langue est celle du compilateur (`akdlang config get language`). Les noms des commandes suivent la langue de VS Code.

## Créer un nouveau fichier source

Créez un fichier `.akdl` vide et appuyez sur **Ctrl+Space** pour sélectionner un squelette complet de `main` ou un programme Hello World. Vous pouvez aussi saisir `main` ou `hello` et accepter l’extrait avec Entrée ou Tab. La saisie de `Int Fcc_M` propose également la structure de la fonction principale. Le curseur se place dans le corps modifiable ; Tab permet de parcourir les champs de l’extrait. Rien n’est inséré sans votre sélection.

Les extraits de démarrage incluent également `void`, `namespace`, `var` et `readint`. Utilisez les extraits existants `if`, `for`, `while`, `class` et `ref` pour construire le reste du programme. `Void` utilise la même catégorie de coloration des types que `Int`, `Float`, `Double` et `Str` ; le thème sélectionné dans VS Code détermine la couleur effective.

## Diagnostics et corrections rapides

Cliquez sur le drapeau dans la barre d’état (ou exécutez **akdLang: Select Message Language**) pour modifier les diagnostics, la documentation au survol et les intitulés des corrections. Choisissez **Same as the compiler** pour suivre la langue enregistrée dans le compilateur ; l’extension l’actualise lorsque VS Code retrouve le focus. La langue de secours est l’anglais. Ce paramètre ne traduit pas les mots-clés du code source.

Sur un diagnostic souligné, appuyez sur **Ctrl+.** et sélectionnez une action akdLang. Par exemple, l’extension peut corriger un point-virgule manquant, un opérateur Psh/Scn incorrect ou un import de bibliothèque absent. Elle peut également suggérer d’insérer REF dans un appel lorsque le compilateur confirme que l’argument devient valide. Pour AKD302 (fonction dupliquée ou réservée), le soulignement couvre le nom de la fonction, non la parenthèse ouvrante. L’action explicite de renommage modifie uniquement cette déclaration avec un nom libre dans le fichier et les modules importés ; examinez vous-même les sites d’appel. Si deux fonctions ressemblant à MAIN existent sans véritable point d’entrée, une action explicite de point d’entrée peut être proposée. Ces actions sémantiques ne sont pas appliquées automatiquement. L’action **Fix** de VS Code ou Copilot est distincte de Quick Fix d’akdLang.

Le compilateur ne s’exécute que dans un espace de travail approuvé. Tant que vous ne lui faites pas confiance, la langue automatique est l’anglais et l’exécution, la compilation ainsi que le débogage sont refusés.

## Licence

Copyright 2026 Thiago Alan. Licence Apache 2.0 avec l’exception LLVM.
