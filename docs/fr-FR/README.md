# Documentation de l’édition standard d’akdLang

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

L’anglais est la langue de référence. Le manuel d’utilisation, les références de l’API et des diagnostics ainsi que les contrats détaillés des bibliothèques sont disponibles dans les sept langues. Les traductions ont été relues à l’aide de l’IA, sans validation par des réviseurs humains de langue maternelle. Toutes les fonctions ne disposent pas encore d’exemples détaillés ; les archives du développement sont distinctes.

**Academic Knowledge Development Language (SE)** pour Linux x86-64. La version actuelle des sources est `1.0.0-beta.1`. Les fonctionnalités sont gelées pour les tests d’acceptation de la bêta ; seules les corrections, les tests, la documentation et l’empaquetage sont prévus. Utilisez la commande `akdlang` et les fichiers sources `.akdl` pour cette révision. Les [documents techniques](../README.md) sont principalement en portugais.

## Commencer à programmer

[Classes et rappels de méthode d’instance](objects.md)

- [Installation](install.md) : paquet candidat testé, compilation des sources et vérification sur une machine vierge
- [Notes de version du candidat bêta.1](../RELEASE-1.0.0-beta.1.fr-FR.md)
- [Notes de version du candidat alpha.2](../RELEASE-1.0.0-alpha.2.fr-FR.md)
- [Premiers pas](first-steps.md) : votre premier programme, fonctions, vecteurs et matrices
- [Référence du langage](language.md) : types, opérateurs, flux de contrôle, modules, structures et mémoire
- [Exemples](../../examples/README.fr-FR.md) et [neuf applications](../../applications/README.fr-FR.md)

## Référence et outils

- [Ligne de commande](cli.md)
- [API de la bibliothèque standard](libraries.md) : 31 bibliothèques, 700 fonctions ; [contrats détaillés](libraries/README.md)
- [AKMATH : logarithmes (exemples détaillés)](akmath-logarithms.md)
- [Norme de documentation (en anglais)](../DOCUMENTATION-STANDARD.md) et [feuille de route de l’écosystème](../ECOSYSTEM.fr-FR.md)
- [Débogage et VS Code](debugging.md) · [Guide de l’extension VS Code](../../extension/README.fr-FR.md)
- [Erreurs et messages](errors.md) et [langues des messages](languages.md)
- [Qualité et tests](../../QA.md) (document original), dont [AKQUALY](libraries/AKQUALY.md)

## Distribution et limites

- [Limites connues](limitations.md)
- [Licence](licensing.md)
- [Contribuer](../../CONTRIBUTING.md) (document original)

Les exemples de code de ce manuel sont compilés et exécutés par `qa/test-docs.py` ; les liens relatifs et les pages de référence générées sont également vérifiés.
