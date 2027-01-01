# Licence

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang est distribué sous [licence Apache 2.0 avec exception LLVM](../../LICENSE), y compris la documentation et les exemples. Vous pouvez l’utiliser, le modifier et le distribuer, y compris dans des produits commerciaux. Cette page est un résumé, pas un avis juridique.

## Vos programmes

Le code que vous écrivez vous appartient, sous la licence de votre choix. L’exécutable contient également d’autres éléments, assortis de conditions **lorsque vous fournissez le programme à quelqu’un** :

| Élément inclus dans l’exécutable | Licence | Obligations |
|---|---|---|
| Environnement d’exécution d’akdLang | Apache 2.0 avec exception LLVM | Aucune. L’exception couvre les éléments que le compilateur place dans votre programme |
| GNU C Library | LGPL 2.1 ou ultérieure | Inclure les notices et la licence ; fournir le code source correspondant et un moyen de refaire l’édition de liens avec une bibliothèque modifiée, conformément à la LGPL |
| Bibliothèque GNU MP | LGPL 3 ou ultérieure, ou GPL 2 ou ultérieure | Les mêmes exigences s’appliquent selon les termes de la LGPL choisie |
| Environnement d’exécution GCC | GPL 3 avec exception d’exécution | Aucune |

Un programme dont vous êtes le seul utilisateur n’est soumis à aucune de ces obligations. Les textes sont disponibles dans [licenses](../../licenses).

Les bibliothèques pour les bases de données, HTTP, les images, la cryptographie et les expressions régulières ne sont pas incluses dans l’exécutable. Celui-ci les charge depuis le système.

Pour l’édition de liens statique, consultez le [guide des sources et de la réédition de liens des dépendances](../../licenses/GMP-BUILD.txt). L’exception LLVM s’applique au code incorporé d’akdLang, pas aux bibliothèques tierces. Les distributeurs d’applications compilées doivent évaluer les conditions de licence applicables à leur propre distribution.
