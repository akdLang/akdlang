# akdLang SE 1.0.0-alpha.2 — version candidate

[🇺🇸 English](RELEASE-1.0.0-alpha.2.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-alpha.2.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-alpha.2.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-alpha.2.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-alpha.2.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-alpha.2.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-alpha.2.zh-CN.md)

**État :** version préliminaire candidate, en cours de tests d’acceptation. Dernière version publiée : alpha.1.  
**Cible :** Linux x86-64 / Ubuntu 24.04 LTS (amd64).

## Modifications depuis alpha.1

- **Standard Edition (SE)** remplace Standard Version (SV) ; `--version` indique la cible.
- Interface en ligne de commande officielle : `akdlang` ; `akdlangc` reste compatible. Seuls les fichiers sources et modules `.akdl` sont acceptés.
- Déclarations multiples de variables scalaires locales avec initialisations facultatives évaluées de gauche à droite ; voir la [grammaire et les exemples (original en portugais)](DECLARACOES-MULTIPLAS.md).
- AKQUALY : suites de tests natives, assertions et rapports JSON/JUnit.
- L’extension VS Code 0.9.102 reconnaît la grammaire et le catalogue de bibliothèques mis à jour.
- Le programme d’installation affiche la version SE et une invite de sélection de langue en anglais, même dans un terminal de 80×24.
- Dépôt de référence : [akdLang/akdlang](https://github.com/akdLang/akdlang).

## Liste de contrôle d’acceptation

Effectuez ces vérifications sur une installation propre d’Ubuntu 24.04 amd64, avec un utilisateur ordinaire, en utilisant les artefacts de l’exécution CI réussie.

| Vérification | Résultat attendu |
|---|---|
| Vérifier `SHA256SUMS` | Les deux artefacts sont valides |
| Installer avec `apt install ./akdlang_1.0.0-alpha.2_amd64.deb` | Aucune erreur ; sélection de langue en anglais |
| `akdlang --version` | SE 1.0.0-alpha.2, Target: x86_64-linux |
| `dpkg-query -W akdlang` | 1.0.0~alpha.2 |
| Exécuter et compiler l’exemple hello du [guide d’installation](fr-FR/install.md) | Les deux exécutions affichent 42 |
| Renommer une copie de hello avec l’extension .akd et tenter de l’exécuter | Code de sortie 2, diagnostic relatif à l’extension du fichier |
| `akdlang config set language pt-BR` | Les diagnostics suivants sont en portugais |
| `akdlang exec /usr/share/doc/akdlang/examples/libraries/akdb.akdl` | SQLite fonctionne sans serveur distinct |
| Installer le VSIX correspondant dans VS Code | Extension .akdl, AKQUALY et déclarations multiples reconnus |
| Désinstaller, réinstaller et purger | Paquet supprimé ; la purge supprime la configuration système et préserve la configuration et les projets de l’utilisateur |

Consignez la version d’Ubuntu, l’architecture, la révision exacte des sources et les résultats d’exécution. Joignez des captures d’écran du programme d’installation et de VS Code, ainsi que la sortie des commandes en cas d’échec.

## Publication

Le responsable approuve la version uniquement après validation du Quality Gate du PR et des tests d’acceptation sur une machine propre. Compilez depuis la révision finale de main et suivez la [procédure de publication (original en portugais)](PUBLICACAO.md). Ne réutilisez pas les binaires d’alpha.1 et ne renommez pas un ancien paquet pour lui attribuer une nouvelle version. Aucun PPA ni version signée n’est revendiqué.
