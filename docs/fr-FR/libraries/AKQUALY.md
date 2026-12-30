# AKQUALY

[🇺🇸 English](../../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](../../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](AKQUALY.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKQUALY.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKQUALY.md)

Tests et preuves de qualité écrits en akdLang. Importez avec `CALL_LIB AKQUALY;`.

- `Qualy` est un objet de bibliothèque à sémantique de référence, géré par le récupérateur de mémoire. Chaque `Fcc_SUITE` crée une suite indépendante ; affecter une variable à une autre partage la même suite.
- `CHECK` enregistre la condition, qui a déjà été évaluée par le programme. Les fonctions `ASSERT...` renvoient Bool sans interrompre le processus ; pour les enregistrer, utilisez `CHECK` ou renvoyez le Bool d’un rappel de `TEST`. L’instruction `ASSERT` du langage conserve son comportement d’origine : un échec fatal se termine avec le code 2 et n’est pas intercepté par AKQUALY.
- `TEST` reçoit le nom d’une fonction Bool() sans parenthèses (FBACK) ; elle s’exécute immédiatement et son temps monotone est mesuré. `TESTWITH` reçoit trois fonctions de rappel Bool() et exécute la préparation, le cas de test, puis le nettoyage. Si la préparation échoue, le cas ne s’exécute pas ; le nettoyage est tout de même appelé. Tout retour faux fait échouer le cas. Une erreur d’exécution fatale interrompt tous les rappels.
- `CHECK` et `SKIP` enregistrent une durée de 0, car ils n’exécutent pas de code de test. `TESTDURATION` mesure uniquement la somme des durées des rappels en nanosecondes. Les rapports JUnit utilisent les secondes avec neuf décimales.
- `TESTEXIT` renvoie 0 si au moins un cas a réussi et qu’aucun n’a échoué ; elle renvoie 1 en cas d’échec, de suite vide ou de suite contenant exclusivement des cas ignorés. Renvoyez ce code dans `Fcc_MAIN`. Pour interdire tout cas ignoré dans l’intégration continue, vérifiez aussi `TESTSKIPPED`.
- Les comparaisons d’Int sont exactes (64 bits) ; Str compare des octets UTF-8, sans normalisation. `ASSERTNEAR` utilise la différence absolue en précision étendue, accepte une tolérance finie non négative et refuse NaN, l’infini ainsi qu’une tolérance non valide. Pour comparer des références nulles, utilisez `ASSERTTRUE(Objeto==NULL)`.
- Limites : 1024 cas par suite, noms uniques et non vides jusqu’à 256 octets, raisons jusqu’à 1024 octets. `SKIP` exige une raison non vide. Les noms et raisons doivent être en UTF-8 représentable en XML 1.0, sans caractères de contrôle interdits. Les violations constituent des erreurs d’exécution ; un `Qualy` nul est aussi une erreur.
- `REPORTJSON` et `REPORTJUNIT` écrivent des instantanés atomiques au chemin indiqué et renvoient Bool. Après un échec, `QUALYERR` indique la raison ; toute écriture réussie efface cette erreur. Le JSON comprend les cas, leur état, leur raison et leur durée en nanosecondes. Le XML échappe le contenu non fiable ; les rapports ne sont pas produits automatiquement et le programme doit vérifier les erreurs d’écriture.
- Cette première API n’implémente pas la découverte de fichiers, l’exécution parallèle, les objets simulés (mocks) automatiques, l’interception d’erreurs fatales, l’isolation des processus ou les délais maximaux. Pour les tests de processus avec erreur fatale, utilisez un exécuteur externe. Pour le paramétrage, parcourez les valeurs avec FOR en attribuant des noms différents aux cas.

[Exemple exécutable](../../../examples/quality/akqualy.akdl) · [Toutes les bibliothèques](README.md)

## Fonctions

<!-- funcoes -->
| Fonction | Renvoie | Description |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Crée une suite indépendante |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Enregistre un cas et renvoie la condition |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Exécute un callback Bool et enregistre le résultat |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Exécute la préparation, le test et le nettoyage |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Enregistre un cas ignoré avec sa raison |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Nombre de cas enregistrés |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Nombre de cas réussis |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Nombre de cas échoués |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Nombre de cas ignorés |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Zéro si au moins un cas a réussi et qu’aucun n’a échoué ; un sinon |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Durée totale en nanosecondes |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Compare exactement des entiers |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Vérifie l’inégalité des entiers |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Compare exactement des textes |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Vérifie l’inégalité des textes |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Vérifie une condition vraie |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Vérifie une condition fausse |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Compare des valeurs finies avec une tolérance absolue |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Vérifie si un texte contient une sous-chaîne |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Écrit le rapport JSON de manière atomique |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Écrit le rapport JUnit XML de manière atomique |
| `Fcc_QUALYERR()` | Str | Motif du dernier échec d’écriture |
<!-- fim -->
