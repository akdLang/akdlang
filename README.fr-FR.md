<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · Compilateur natif · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[Documentation](docs/fr-FR/README.md) · [Démarrage rapide](#démarrage-rapide) · [Bibliothèques](docs/fr-FR/libraries.md) · [Applications](applications/README.fr-FR.md) · [Qualité (original)](QA.md)

[Feuille de route de l’écosystème](docs/ECOSYSTEM.fr-FR.md)

## À propos

akdLang est un langage à typage statique qui prend en charge la programmation procédurale et orientée objet, conçu pour le calcul scientifique, l’ingénierie et l’enseignement. Son compilateur génère directement des exécutables natifs x86-64, sans faire passer le programme de l’utilisateur par C, un assembleur ou un éditeur de liens. Le compilateur est écrit en C++, tandis que l’environnement d’exécution et les implémentations des bibliothèques natives sont écrits en C.

- **31 bibliothèques standard, 700 fonctions :** méthodes numériques, arithmétique exacte, matrices, statistiques, physique, signaux, images, fichiers, bases de données, réseaux et tests logiciels.
- **Fonctionnalités du langage :** fonctions, modules, fonctions de rappel, `REF`, `STRUCT`, `LIVE STRUCT` et gestion automatique de la mémoire.
- **Outils de développement :** [extension et débogueur VS Code](extension/README.fr-FR.md), diagnostics en ligne de commande et [AKQUALY](docs/fr-FR/libraries/AKQUALY.md) pour les tests natifs et les rapports JSON/JUnit.
- **Diagnostics en sept langues :** English, Português, Español, Français, Deutsch, 日本語 et 简体中文. La syntaxe du langage est identique dans les sept langues.

## État de la version

| Élément | État |
|---|---|
| Édition | Standard Edition (SE) |
| Version actuelle du code source | `1.0.0-alpha.2` |
| Phase de développement | Alpha : les fonctionnalités approuvées du langage arrivent encore avant la bêta |
| Dernier paquet publié | [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (préversion) |
| Version candidate | `1.0.0-alpha.2` (pas encore publiée ; voir l’[installation](docs/fr-FR/install.md)) |
| Plateforme cible | Linux x86-64 ; paquet pour Ubuntu 24.04 |

La phase de tests bêta ne signifie pas qu’un paquet bêta a été publié. La séquence des versions reste `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`. **Pas encore prêt pour la production.** Consultez les [limites connues](docs/fr-FR/limitations.md).

## Démarrage rapide

La commande officielle est `akdlang`. Le binaire du compilateur `akdlangc` reste disponible pour les intégrations de compilation existantes. Seuls les fichiers sources `.akdl` sont pris en charge.

Sur une machine vierge, suivez le [guide d’installation](docs/fr-FR/install.md) pour installer le paquet Debian testé, vérifier sa somme de contrôle et sélectionner la langue des messages. Après une exécution réussie de l’intégration continue de la version candidate, téléchargez le paquet depuis l’artefact correspondant ; alpha.2 n’est pas encore une version publiée.

Pour compiler le compilateur à partir des sources (accès au dépôt nécessaire) :

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Enregistrez le fichier sous `root.akdl` :

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

Sortie attendue : `1.414214`. Pour une installation à partir d’un paquet Debian, consultez le [guide d’installation](docs/fr-FR/install.md).

## Explorer le projet

| Domaine | Par où commencer |
|---|---|
| Premiers pas | [Premiers pas](docs/fr-FR/first-steps.md) · [Référence du langage](docs/fr-FR/language.md) |
| Bibliothèques standard | [Référence de l’API](docs/fr-FR/libraries.md) · [Contrats détaillés des bibliothèques](docs/fr-FR/libraries/README.md) |
| Projets pratiques | [Exemples](examples/README.fr-FR.md) · [Neuf applications complètes](applications/README.fr-FR.md) |
| Outils de développement | [Ligne de commande](docs/fr-FR/cli.md) · [Débogage](docs/fr-FR/debugging.md) · [Diagnostics](docs/fr-FR/errors.md) |
| Qualité | [Guide de test et rapports historiques (original)](QA.md) · [Contribuer (original)](CONTRIBUTING.md) |
| Structure interne du projet | [Plan du dépôt et documents techniques (original)](docs/README.md) |

## Licence

Copyright 2026 Thiago Alan. [Apache 2.0 avec l’exception LLVM](LICENSE). Les programmes compilés contiennent également des composants soumis à leurs propres licences ; consultez les [informations sur les licences](docs/fr-FR/licensing.md) avant de les distribuer.
