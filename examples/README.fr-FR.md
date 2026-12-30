# Exemples

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Exécutez ces commandes depuis la racine du dépôt avec un compilateur fraîchement construit (`./build.sh`), ou remplacez `./akdlang` par la commande installée.

| Sujet | Exemple |
|---|---|
| Instructions de base et arithmétique | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Contrôle de flux et tableaux | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Types et structures | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Classes à attributs publics | [oop/pessoa.akdl](oop/pessoa.akdl) |
| Objets : `NEW`, références partagées et `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| Méthodes, `this` et constructeurs | [oop/metodos.akdl](oop/metodos.akdl) |
| Héritage : `EXTENDS` et `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| Polymorphisme : `VIRT`, `OVRD`, `ABSTRACT` et `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| Références et fonctions de rappel | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Méthodes numériques | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Exemples des bibliothèques standard | [libraries/](libraries/) |
| Modules et bibliothèques personnalisées | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [fichiers de modules](modules/) |
| Qualité et tests | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

L’exemple AKQUALY génère des rapports JSON et JUnit. Pour des projets plus importants, consultez le [contrat AKQUALY](../docs/fr-FR/libraries/AKQUALY.md) et les [applications complètes](../applications/README.fr-FR.md).
