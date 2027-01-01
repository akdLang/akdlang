# Limites connues

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

La dernière préversion publiée est [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1). Ne l’utilisez pas en production.

**Fichiers sources**

- `.akdl` est la seule extension prise en charge. Les anciens fichiers `.akd` doivent être renommés et les importations mises à jour.

**Langage**

- Les classes et les interfaces prennent en charge les [modificateurs d’accès, les surcharges et les tableaux d’objets](language.md#classes), dans les limites documentées. Les constructeurs sont `PUBLIC`. La surcharge de méthodes ordinaires et de constructeurs se fait par nombre d’arguments, et non par type à arité identique. Les tableaux de classe ou d’interface peuvent être des variables locales ou des paramètres à une ou deux dimensions, mais pas des champs. Consultez aussi [Classes et rappels de méthode d’instance](objects.md).
- Les blocs, les parenthèses, les signes, les appels et les méthodes chaînées peuvent être imbriqués jusqu’à 256 niveaux au total. Une longue chaîne `ELSE IF` ou une longue somme n’est pas une imbrication. Les blocs `NAMESPACE` sont comptés séparément, également jusqu’à 256 niveaux.

**Plateforme**

- Linux x86-64 uniquement. Le paquet a été testé sur Ubuntu 24.04.
- Un seul fil d’exécution. Aucune garantie de temps réel.
- Les programmes compilés sont statiques, mais les bibliothèques qui utilisent SQLite, HTTP, les images, la cryptographie ou les expressions régulières nécessitent les paquets du système.
- `TRY` n’intercepte ni les erreurs des bibliothèques, ni le manque de mémoire, ni `ASSERT` : le programme se termine avec le code 2. `FINALLY` n’existe pas.

**Tailles**

- `Matrix`, `Vector` et tableaux dont la taille est un littéral : 8192 éléments. Un spectre contient jusqu’à 4096 échantillons.
- Textes : 1 Gio utilisés simultanément. Même limite pour les matrices et vecteurs.
- `AKDLANG_MEMORY`, une variable d’environnement du programme compilé, modifie ces limites, en Mio : `AKDLANG_MEMORY=4096 ./programme` donne 4 Gio à chaque groupe. Les objets des bibliothèques disposent de quatre fois plus. Un texte occupe au plus 1 Gio. Près de la limite, un texte ou un objet très grand peut être refusé même s’il reste de la mémoire que le programme n’utilise plus et qui n’est pas encore libérée.
- `List` : 1 Gio d’éléments, avec les tableaux de taille calculée. `AKDLANG_MEMORY` change aussi cette limite. `Fcc_SORT` utilise 16 octets de plus par élément pendant le tri, hors de cette limite.
- `Map` : partage la limite de `List`, avec 40 octets par emplacement. Les emplacements doublent quand ils manquent ; la limite par défaut permet donc 16 777 216 clés. Près de la limite, la map réutilise encore les emplacements des clés retirées.
- `BigInt`, `BigRat` et `Complex` : 262144 objets simultanément. `BigInt` : 16384 bits.

**Nombres**

- `Double` est sujet à l’arrondi, comme dans tout langage utilisant IEEE 754. Pour des calculs monétaires exacts, utilisez des centimes représentés par `Int` ou `BigRat`.
- `Psh` affiche un `Double` avec jusqu’à 17 chiffres : 33.21 apparaît sous la forme 33.210000000000001. Utilisez `Fcc_FMTFIXED` ou `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` arrondit les valeurs à mi-chemin vers le chiffre pair.

**Bibliothèques**

- AKODE ne comporte pas de méthode pour les problèmes raides.
- AKASTRO ne prend en charge que deux corps et des orbites elliptiques. Il est destiné à l’étude, pas à la navigation.
- AKNET sert une connexion à la fois. IPv6 n’a pas été testé sur un réseau réel.
- AKDB charge l’intégralité du résultat en mémoire et Redis ne dispose pas de TLS.

**Outils**

- Consultez les [limites du débogueur](debugging.md#limites).
- Les traductions n’ont [pas été révisées par des locuteurs natifs](languages.md#état-des-traductions).
- Si le dépôt est privé, son accès est nécessaire pour télécharger les paquets. Aucun PPA n’est encore disponible et les fichiers ne sont pas signés numériquement.
