# Débogage et extension VS Code

[🇺🇸 English](../en/debugging.md) · [🇧🇷 Português (Brasil)](../pt-BR/debugging.md) · [🇪🇸 Español](../es-ES/debugging.md) · [🇫🇷 Français](../fr-FR/debugging.md) · [🇩🇪 Deutsch](../de-DE/debugging.md) · [🇯🇵 日本語](../ja-JP/debugging.md) · [🇨🇳 简体中文](../zh-CN/debugging.md)

Installez le fichier VSIX correspondant à votre compilateur. Pour le candidat alpha.2, récupérez-le avec le paquet Debian selon le [guide d’installation](install.md). Il peut également être construit avec `extension/empacotar.sh` :

```bash
code --install-extension akdlang-0.9.102.vsix
```

L’extension de la version alpha.1 (`0.9.101`) est plus ancienne. Réinstallez le VSIX correspondant après la mise à jour du compilateur et exécutez ensuite **Developer: Reload Window** dans VS Code.

L’extension recherche le binaire compatible `akdlangc` dans le `PATH`. Pour utiliser le compilateur que vous venez de construire à la racine du dépôt, définissez `akdlang.compilerPath` dans le fichier `.vscode/settings.json` de l’espace de travail :

```json
{
  "akdlang.compilerPath": "./akdlangc"
}
```

Si le paramètre ne fonctionne pas dans votre espace de travail, utilisez le chemin absolu du compilateur que vous venez de construire. Rechargez la fenêtre VS Code après la modification. Reconstruisez et réinstallez l’extension lorsque son catalogue change.

## Pendant la saisie

- Coloration syntaxique, extraits de code, autocomplétion et paramètres de chaque fonction.
- Les erreurs sont soulignées pendant la saisie, avec une explication. **Ctrl+.** propose une correction pour les plus courantes.
- Survolez un nom avec la souris pour obtenir des informations. **F12** accède à sa définition, y compris dans un fichier importé.

## Exécuter et déboguer

Les commandes **Run File** et **Debug File** se trouvent en haut à droite de l’éditeur. Pour déboguer :

1. Cliquez à gauche d’un numéro de ligne ou appuyez sur **F9** pour placer un point d’arrêt.
2. Choisissez **akdLang: Debug File**. Le programme s’arrête à la première instruction.
3. **F5** continue, **F10** exécute une ligne, **F11** entre dans la fonction appelée et **Shift+F11** en sort.
4. Les variables locales se trouvent dans **Variables**.

Si le programme lit avec `Scn`, saisissez `input 42` dans la console de débogage pendant son exécution ou utilisez **akdLang: Send Input to Scn**.

## Langue des messages

Cliquez sur le drapeau dans la barre d’état ou utilisez **akdLang: Select Message Language**. Les noms des commandes suivent la langue de VS Code lui-même.

## Limites

- Linux x86-64, dans un espace de travail approuvé.
- La pile affiche uniquement la fonction actuelle ; les variables ne peuvent pas être modifiées pendant que le programme est arrêté.
- Pour s’arrêter dans un fichier importé, la configuration de lancement doit contenir `"modules": true`, valeur par défaut.
