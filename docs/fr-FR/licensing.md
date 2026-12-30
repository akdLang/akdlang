# Licence

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang est distribué sous [licence Apache 2.0 avec exception LLVM](../../LICENSE), y compris la documentation et les exemples. Vous pouvez l’utiliser, le modifier et le distribuer, y compris dans des produits commerciaux. Cette page est un résumé, pas un avis juridique.

## Vos programmes

Le code que vous écrivez vous appartient, sous la licence de votre choix. L’exécutable contient également d’autres éléments, assortis de conditions **lorsque vous fournissez le programme à quelqu’un** :

| Élément inclus dans l’exécutable | Licence | Obligations |
|---|---|---|
| Environnement d’exécution d’akdLang | Apache 2.0 avec exception LLVM | Aucune. L’exception couvre les éléments que le compilateur place dans votre programme |
| GNU C Library | LGPL 2.1 ou ultérieure | Inclure la notice et la licence, et permettre à la personne d’utiliser une autre version de la bibliothèque |
| Bibliothèque GNU MP | LGPL 3 ou ultérieure, ou GPL 2 ou ultérieure | Idem |
| Environnement d’exécution GCC | GPL 3 avec exception d’exécution | Aucune |

Un programme dont vous êtes le seul utilisateur n’est soumis à aucune de ces obligations. Les textes sont disponibles dans [licenses](../../licenses).

Les bibliothèques pour les bases de données, HTTP, les images, la cryptographie et les expressions régulières ne sont pas incluses dans l’exécutable. Celui-ci les charge depuis le système.
