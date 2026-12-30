# Installation

[🇺🇸 English](../en/install.md) · [🇧🇷 Português (Brasil)](../pt-BR/install.md) · [🇪🇸 Español](../es-ES/install.md) · [🇫🇷 Français](../fr-FR/install.md) · [🇩🇪 Deutsch](../de-DE/install.md) · [🇯🇵 日本語](../ja-JP/install.md) · [🇨🇳 简体中文](../zh-CN/install.md)

akdLang Standard Edition est un compilateur natif pour Linux x86-64. Le paquet Debian est testé sur Ubuntu 24.04 LTS (amd64). Vous n’avez pas besoin d’un compilateur C/C++ ni d’une copie du dépôt de développement pour utiliser le paquet.

## Choisir votre version

- **Candidat SE 1.0.0-alpha.2 :** utilisez l’artefact `release-candidate` d’une exécution réussie de [GitHub Actions](https://github.com/akdLang/akdlang/actions) pour la PR correspondante, ou construisez le paquet à partir des sources comme indiqué ci-dessous. Il s’agit d’une version candidate préliminaire, et non d’une version officiellement publiée.
- **Ancienne version publiée :** [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (SV). Son paquet et son extension ont des numéros de version différents. Ne mélangez pas les deux versions.

Le dépôt est privé : vous devez y avoir accès pour télécharger les fichiers. Aucun PPA n’a été publié.

## Installer le candidat alpha.2

Extrayez l’archive candidate ou placez les fichiers équivalents de la version dans un même dossier :

- `akdlang_1.0.0-alpha.2_amd64.deb`
- `akdlang-0.9.102.vsix` (extension VS Code facultative)
- `SHA256SUMS` (sommes de contrôle des deux fichiers)

Conservez les deux fichiers dans le dossier lors de la vérification du manifeste. Ouvrez-y un terminal :

```bash
uname -m
sha256sum -c SHA256SUMS
sudo apt update
sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb
```

L’architecture doit être `x86_64` et les deux sommes de contrôle doivent être signalées comme correctes avant l’installation. Si vous avez construit le paquet localement, utilisez le nom de fichier sous `dist/` (avec `~alpha.2` au lieu de `-alpha.2`) et vérifiez le manifeste généré.

L’installateur demande la langue des diagnostics en anglais ; l’anglais est sélectionné par défaut. Une installation sans interaction utilise également l’anglais :

```bash
sudo DEBIAN_FRONTEND=noninteractive apt install -y ./akdlang_1.0.0-alpha.2_amd64.deb
```

Les sept choix conservent leurs noms dans la langue correspondante. La langue choisie contrôle les diagnostics d’akdLang, pas le système d’exploitation. L’interface du gestionnaire de paquets suit les paramètres régionaux du système.

## Vérifier l’installation

```bash
command -v akdlang
command -v akdlangc
akdlang --version
akdlang config get language
dpkg-query -W akdlang
```

Les deux commandes doivent être trouvées dans `/usr/bin/`. La version alpha.2 est :

```text
akdLang SE 1.0.0-alpha.2
Standard Edition
Academic Knowledge Development Language
Target: x86_64-linux
```

Enregistrez sous `hello.akdl` :

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A = 20, $VR_B = 22, $VR_TOTAL = $VR_A + $VR_B;
    Psh >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
42
```

```bash
akdlang exec hello.akdl
akdlang hello.akdl -o hello
./hello
```

Les deux exécutions doivent afficher `42`. Seuls les fichiers sources `.akdl` sont pris en charge. Vérifiez que l’ancienne extension est refusée :

```bash
cp hello.akdl legado.akd
akdlang --lang pt-BR exec legado.akd
echo $?
```

Diagnostic attendu : `o arquivo fonte deve usar a extensão .akdl` et code de sortie `2`. Pour vérifier SQLite sans exécuter de serveur de base de données :

```bash
akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl
```

Résultat attendu : deux lignes de produits (`café` et `d'água`). Pour modifier ultérieurement la langue des messages :

```bash
akdlang config set language pt-BR
akdlang config get language
```

Pour VS Code (s’il est installé), utilisez l’extension correspondante :

```bash
code --install-extension akdlang-0.9.102.vsix
```

Consultez la page [débogage et configuration de l’éditeur](debugging.md).

## Dépendances

SQLite est fourni avec le paquet. Les bibliothèques pour HTTP, les images, la cryptographie et les expressions régulières sont des paquets recommandés qu’`apt` installe par défaut. Les clients des autres bases de données ne sont que suggérés : installez celui que vous utilisez. **Aucun serveur de base de données n’est installé.**

| Bibliothèque | Dépendances |
|---|---|
| AKDB avec SQLite | `libsqlite3-0`, toujours installé |
| AKDB avec les autres bases de données | `libpq5`, `libmariadb3`, `libmongoc-1.0-0t64` ou `libhiredis1.1.0` |
| AKNET, pour HTTP | `libcurl4t64` |
| AKREGEX | `libpcre2-8-0` |
| AKCRYPTO | `libssl3t64` |
| AKPIXEL, pour PNG et JPEG | `libpng16-16t64`, `libturbojpeg` |

## Construire à partir des sources

Sur Ubuntu 24.04, authentifiez-vous auprès de GitHub pour accéder au dépôt privé si nécessaire.

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Cela écrit `akdlangc` dans le même dossier. Exécutez les programmes avec `./akdlang exec program.akdl`. Recompilez après avoir récupéré des modifications ; un compilateur déjà présent dans votre `PATH` ou votre dépôt local peut être plus ancien que les sources.

Pour construire puis installer le véritable paquet Debian :

```bash
sudo apt install debhelper po-debconf fakeroot
./empacotar.sh
(cd dist && sha256sum -c SHA256SUMS)
sudo apt install ./dist/akdlang_1.0.0~alpha.2_amd64.deb
```

Pour un test automatisé sur un environnement Ubuntu vierge avec Docker disponible, exécutez `sh qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb`. Consultez la [procédure de publication](../PUBLICACAO.md) (document original).

## Mise à jour et suppression

Installez le nouveau paquet local avec `sudo apt install ./akdlang_1.0.0-alpha.2_amd64.deb` pour mettre à niveau une version alpha précédente. Une mise à jour conserve la langue choisie.

```bash
sudo apt remove akdlang
```

Cette opération supprime le compilateur et les fichiers installés du paquet, mais conserve la configuration système. Pour supprimer également la configuration système :

```bash
sudo apt purge akdlang
```

La purge supprime `/etc/akdlang`, mais laisse intacts les projets, les programmes compilés, l’extension VS Code et la configuration de l’utilisateur dans `~/.config/akdlang`. Pour obtenir une préférence linguistique entièrement neuve à la réinstallation, utilisez un nouveau compte utilisateur (ou sauvegardez séparément l’ancienne configuration utilisateur).
