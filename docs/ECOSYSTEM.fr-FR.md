# Écosystème akdLang sur GitHub

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## Responsabilités des dépôts

Il s’agit d’un plan d’organisation par étapes, et non d’une affirmation selon laquelle les dépôts proposés existent déjà. Au moment de cet inventaire, le dépôt privé de l’organisation est [akdLang/akdlang](https://github.com/akdLang/akdlang). Les deux dépôts de démonstration existants sont gérés sur le compte personnel du responsable.

| Dépôt | Responsabilité | État |
|---|---|---|
| `akdlang` | Compilateur, environnement d’exécution, implémentations des bibliothèques standard, ABI, spécification du langage, tests de régression et empaquetage des versions | Existant ; conserver le dépôt de référence et son historique |
| `.github` | Profil de l’organisation et navigation entre les projets | Proposé ; ne publier que les informations approuvées |
| `documentation` | Manuel utilisateur versionné et référence des fonctions en sept langues | Proposé ; stabiliser d’abord la documentation dans le dépôt principal |
| `guldin` | Guldin Framework, architecture d’applications natives et composants réutilisables | Prévu ; ne pas présenter les fonctionnalités non implémentées comme disponibles |
| `vscode-akdlang` | Intégration à l’éditeur, grammaire, complétion, diagnostics et débogueur | Extraction proposée après validation de la compatibilité entre compilateur et éditeur |
| `examples` | Petits tutoriels et démonstrations pratiques autonomes | Proposé ; les fichiers de tests de régression du cœur restent dans le dépôt du compilateur |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | Démonstration de CRM | Dépôt personnel existant ; ne transférer qu’après validation des dépôts distants, secrets et workflows |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | Démonstration de commerce de détail et de gestion des stocks | Dépôt personnel existant ; mêmes précautions pour le transfert |

## Bibliothèques

Conservez les bibliothèques standard livrées avec le langage (dont AKMATH, AKMAG, AKTRIX et AKQUALY) dans `akdlang` tant qu’elles partagent le registre du compilateur, le code d’exécution, la distribution et le Quality Gate obligatoire. Séparer les dépôts ne justifie ni l’introduction d’une ABI instable ni la duplication du code source. Les bibliothèques facultatives distribuées indépendamment peuvent avoir leurs propres dépôts une fois leurs contrats d’API, de dépendances, d’empaquetage et de compatibilité validés. Reliez les projets au moyen d’artefacts de versions publiées et non d’une branche évolutive.

## Critères de migration

1. Préparez une présentation de l’organisation et une carte des dépôts. Gardez le dépôt actuel privé ; aucune nouvelle divulgation publique sans l’accord du mainteneur.
2. Introduisez la [norme de documentation (en anglais)](DOCUMENTATION-STANDARD.md) et lancez un projet pilote pour les sept langues. Inventoriez tous les symboles publics de l’API à partir du registre versionné du compilateur et des bibliothèques.
3. Préparez les nouveaux dépôts en privé lorsque cela est approprié, avec une responsabilité définie, les licences, la CI, les instructions de contribution, la compatibilité des versions et des liens vérifiés. Préservez l’historique et les références aux issues et aux PR. Demandez confirmation avant de déplacer des dépôts existants ou de modifier leur visibilité.
4. Extrayez la documentation, l’éditeur ou les exemples uniquement après avoir reproduit une installation propre, l’intégralité du Quality Gate existant et la compatibilité entre dépôts. Préservez les points d’entrée et liens existants pendant la transition ; cette proposition ne supprime aucun fichier du cœur ni aucune branche.
5. Publiez les versions au moyen de PR examinées ; aucune fusion sans autorisation du mainteneur. Ne mettez pas un dépôt en avant simplement parce qu’il possède un README.

La migration ne doit pas bloquer le développement en cours du compilateur ou des bibliothèques. Chaque modification est isolée et peut être examinée indépendamment.
