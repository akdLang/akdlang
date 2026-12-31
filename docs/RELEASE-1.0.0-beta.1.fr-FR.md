# akdLang SE 1.0.0-beta.1 — candidate aux tests d’acceptation bêta

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**État:** Candidate bêta non publiée, destinée aux tests. Dernière version publiée : alpha.1. La plateforme de paquet prise en charge reste Ubuntu 24.04 LTS sous Linux x86-64 ; les autres distributions restent expérimentales tant qu’elles ne sont pas vérifiées.

## Gel des fonctionnalités

Les fonctionnalités du langage sont gelées sur la base de développement existante : classes et interfaces, espaces de noms, exceptions, List et Map, ainsi que les 31 bibliothèques standard. Avant la version stable, seules les corrections de bogues et de sécurité, la documentation, les tests et la distribution sont prévus. Aucune nouvelle fonctionnalité du langage ni API de bibliothèque n’est prévue.

## Critères d’acceptation

Le Quality Gate complet doit être validé sans régression, notamment les tests de mémoire et de charge du GC, les outils de détection d’erreurs, l’éditeur, la documentation, les applications et l’installation du paquet dans un environnement vierge. Le paquet et l’extension de l’éditeur doivent provenir de la révision exacte des sources testées. Vérifiez indépendamment l’installation, la mise à jour, la suppression, le choix de la langue et des applications pratiques représentatives. Consignez les distributions non prises en charge et les limites connues. La bêta n’est pas prête pour la production.

## Artefacts et publication

Les artefacts candidats attendus sont `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS` et `SOURCE_COMMIT`. Vérifiez le manifeste, la version et la révision des sources. Le responsable doit approuver la révision finale de main avant de créer une étiquette ou de publier ; aucun PPA, aucune signature et aucune version publique ne sont annoncés.

[Guide d’installation](fr-FR/install.md) · [Limites connues](fr-FR/limitations.md)
