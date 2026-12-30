# Classes et rappels de méthode d’instance

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

Utilisez [l’exemple](../../examples/oop/callback.akdl) pour appeler une méthode d’instance via un paramètre de fonction typé. Il affiche 42.

Déclarez une classe avec `CLASS` et `::ECLASS`, créez une instance avec `NEW` et accédez à ses champs par `this` à l’intérieur des méthodes. Utilisez `PRIVATE` pour les champs internes et `PUBLIC` pour les opérations disponibles aux appelants. Une classe dérivée utilise `EXTENDS` et peut redéfinir une méthode `VIRT` avec `OVRD`. Une interface utilise `INTF` et `::EINTF`. Les classes déclarent leurs contrats avec `IMPL`.

Passez `$VR_A.Fcc_APLICAR` à un paramètre `FBACK` compatible. Le récepteur doit être accessible et non nul. La liaison dynamique sélectionne son implémentation réelle. L’appel ou la transmission du paramètre maintient cet objet en vie jusqu’au retour de l’appel englobant. Le paramètre ne peut pas être conservé dans un champ ni renvoyé comme valeur de retour. Les méthodes statiques et les fonctions indépendantes restent valides. Les surcharges se distinguent par le nombre d’arguments.

Consultez [l’application SQLite](../../examples/oop/cadastro.akdl) et les [mesures de performances et de gestion automatique de la mémoire (GC)](../POO-15-18.md) (document original).
