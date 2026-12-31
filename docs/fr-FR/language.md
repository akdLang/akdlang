# Référence du langage

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang est un langage procédural, compilé et à typage statique. Il est sensible à la casse. Les fichiers sources sont encodés en UTF-8 et portent exclusivement l’extension `.akdl`. Renommez les anciens fichiers sources et mettez à jour les importations avant de recompiler.

## Structure d’un fichier

Dans cet ordre : `CALL_LIB`, `IMPORT` et `IMPORT_LIB` ; puis `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` et `FBACK` ; puis les fonctions. `Int Fcc_MAIN()` ne prend aucun paramètre et constitue le point d’entrée du programme.

Les commentaires sont `// to the end of the line` pour commenter jusqu’à la fin de la ligne et `/* in a block */` pour un bloc. Les blocs de commentaires ne s’imbriquent pas.

## Types

| Type | Contenu |
|---|---|
| `Int` | Entier signé de 64 bits. Un dépassement arrête le programme |
| `Double`, `Float` | IEEE 754, sur 64 et 32 bits |
| `Bool` | `TRUE` ou `FALSE`. `Psh` affiche 1 ou 0 |
| `Byte` | 0 à 255 |
| `Char` | Un caractère Unicode, par exemple `'ç'` |
| `Str`, `String` | Texte UTF-8. Les deux graphies désignent le même type et prennent en charge les mêmes conversions. |
| `List<Type>` | Liste extensible dont les éléments ont le même type. Voir [Listes](#listes) |
| `Map<Clé, Valeur>` | Une valeur pour chaque clé. Voir [Maps](#maps) |
| `Vector`, `Matrix` | Éléments `Double`, jusqu’à 8192 |
| `File`, `Complex`, `BigInt`, `BigRat` et autres | Créés par les bibliothèques |

Littéraux : `42`, `0xFF`, `0b1010`, `3.14`, `1.2e-3`, `"text"`, `'c'`, `TRUE`, `FALSE`, `NULL`, `PI` et `E`. Dans les textes, utilisez `\n`, `\t`, `\"` et `\\` ; `\L` après `Psh` termine la ligne.

Convertissez une valeur avec le nom du type : `Int(3.0)`, `Double("2.5")`, `Str(7)`, `Byte(255)`. Une conversion produisant une valeur non représentable dans le type cible arrête le programme. **Stocker un `Double` dans un `Int` supprime la partie décimale sans avertissement** : `Int $VR_X = 2.7;` stocke 2.

`CONST` donne un nom à un littéral au sein d’une fonction. `DEFINITION` attribue un autre nom à un type.

## Déclarations locales

Une déclaration locale de scalaires dans une fonction peut introduire plusieurs noms du même type. Chaque nom peut avoir son propre initialiseur ; les noms sont déclarés et initialisés de gauche à droite. L’absence d’initialiseur donne exactement la même valeur par défaut que dans une déclaration individuelle.

```akdlang
Int Fcc_MAIN() ::
    Int $VR_A, $VR_B, $VR_C;
    Int $VR_X = 1, $VR_Y, $VR_Z = $VR_X + 1;
    Psh >> $VR_X >> "," >> $VR_Y >> "," >> $VR_Z \L;
    ret 0;
::EFcc
```
```output
1,0,2
```

La grammaire d’une déclaration locale de scalaires est
`Type Name [= expression] {, Name [= expression]} ;`.
Le type n’est écrit qu’une fois. Une référence à un nom déclaré plus loin est refusée, sauf si celui-ci a déjà été déclaré indépendamment ; un nom répété ou une virgule finale constitue une erreur. Les virgules à l’intérieur d’un appel de fonction, d’une chaîne ou d’une autre expression ne séparent pas les déclarations.

Cette forme accepte `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `Complex`, `BigInt`, `BigRat`, les énumérations et les alias de ces types. Les tableaux, `Vector`, `Matrix`, `CONST`, les champs et instances de `STRUCT` et `LIVE STRUCT`, les descripteurs de ressources fichiers ou bibliothèques et les en-têtes `FOR` conservent leur syntaxe de déclaration individuelle. Les paramètres de fonction sont inchangés.

## Noms

| Préfixe | Utilisation |
|---|---|
| `Fcc_` | Fonctions |
| `$VR_` | Variables, tableaux et champs |
| `$VT_` | `Matrix` et `Vector`, en majuscules |

## Opérateurs

Du premier appliqué au dernier :

| Opérateurs | Signification |
|---|---|
| `!` `-` | Négation logique, opposé |
| `*` `/` `%` | Produit, division, reste |
| `+` `-` | Somme, différence. `+` concatène aussi deux `Str` |
| `<` `<=` `>` `>=` | Ordre |
| `==` `!=` | Égalité |
| `&&` | Et |
| <code>&#124;&#124;</code> | Ou |

`=`, `+=`, `-=`, `*=`, `/=`, `%=`, `++` et `--` sont des instructions, et non des expressions. **La division de deux `Int` produit un `Int`** : `7/2` vaut 3 et `7/2.0` vaut 3.5. La division d’un `Int` par zéro arrête le programme.

```akdlang
Int Fcc_MAIN() ::
    CONST Int $VR_LIMIT = 10;
    Int $VR_A = 0x0F;
    $VR_A -= $VR_LIMIT;
    Psh >> 7/2 >> " " >> 7/2.0 >> " " >> 7 % 2 >> " " >> $VR_A >> " " >> "ab" + "cd" >> " " >> Int(3.0) \L;
    ret 0;
::EFcc
```
```output
3 3.5 1 5 abcd 3
```

## Décisions et boucles

```akdlang
ENUM Color ::
    RED,
    GREEN,
    BLUE
::EENUM

Int Fcc_MAIN() ::
    Color $VR_C = GREEN;
    SWITCH $VR_C ::
        CASE RED, GREEN ::
            Psh >> "warm or green" \L;
        ::ECASE
        DEFAULT ::
            Psh >> "other" \L;
        ::ECASE
    ::ESWITCH

    Int $VR_N = 3;
    WHILE TRUE ::
        $VR_N--;
        IF $VR_N == 1 ::
            CONTINUE;
        ::EIF
        IF $VR_N < 0 ::
            BREAK;
        ::EIF
        Psh >> $VR_N >> " ";
    ::EWHILE

    DO ::
        $VR_N++;
    ::EDO WHILE $VR_N < 5;
    Psh >> $VR_N \L;
    ret 0;
::EFcc
```
```output
warm or green
2 0 5
```

`SWITCH` accepte `Int`, `Char` et `ENUM`. Un cas ne passe jamais automatiquement au suivant.

## Fonctions

**Modification incompatible.** Remplacez l’ancien mot-clé de retour `VOID` par `Void` dans les fonctions, méthodes, interfaces et signatures `FBACK`. Il n’est pas nécessaire de modifier les littéraux de chaîne existants ou les commentaires.

Une fonction renvoie une valeur avec `ret`. `Void` sert pour une fonction qui ne renvoie rien. Les arguments sont des copies ; `REF`, dans la déclaration et dans l’appel, permet à la fonction de modifier la variable. Un tableau entier est toujours partagé.

```akdlang
Void Fcc_SWAP(REF Int $VR_A, REF Int $VR_B) ::
    Int $VR_T = $VR_A;
    $VR_A = $VR_B;
    $VR_B = $VR_T;
::EFcc

Int Fcc_TOTAL(Int $VR_LIST[]) ::
    Int $VR_S = 0;
    Int $VR_I;
    FOR $VR_I = 0; $VR_I < Fcc_LEN($VR_LIST); $VR_I++ ::
        $VR_S += $VR_LIST[$VR_I];
    ::EFOR
    ret $VR_S;
::EFcc

Int Fcc_MAIN() ::
    Int $VR_X = 1;
    Int $VR_Y = 2;
    Fcc_SWAP(REF $VR_X, REF $VR_Y);
    Int $VR_L[3] = {10, 20, 30};
    Psh >> $VR_X >> $VR_Y >> " " >> Fcc_TOTAL($VR_L) \L;
    ret 0;
::EFcc
```
```output
21 60
```

`FBACK` déclare la signature d’une fonction qu’une autre reçoit :

```akdlang
FBACK Double Rule(Double $VR_X);

Double Fcc_HALF(Double $VR_X) ::
    ret $VR_X/2;
::EFcc

Double Fcc_TWICE(Rule $VR_F, Double $VR_X) ::
    ret $VR_F($VR_F($VR_X));
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_TWICE(Fcc_HALF, 10) \L;
    ret 0;
::EFcc
```
```output
2.5
```

## Tableaux

`Int $VR_A[10];` et `Double $VR_T[3][4];` contiennent des nombres en une ou deux dimensions, avec des indices commençant à 0. La taille peut être une expression `Int`. Un indice hors du tableau arrête le programme.

## Listes

`List<Type>` contient des éléments d’un même type et s’agrandit selon les besoins. Le type peut être `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, un `ENUM`, une `CLASS`, une interface ou une `LIVE STRUCT`. Une déclaration sans valeur crée une liste vide.

| Usage | Effet |
|---|---|
| `$VR_L[i]` | L’élément, à partir de 0. Un indice hors de la liste arrête le programme |
| `$VR_L.Fcc_ADD(x)` | Ajoute à la fin |
| `$VR_L.Fcc_INSERT(i, x)` | Insère avant la position `i`. `i` peut être la taille de la liste |
| `$VR_L.Fcc_REMOVE(i)` | Retire l’élément et le renvoie |
| `$VR_L.Fcc_CLEAR()` | Vide la liste |
| `$VR_L.Fcc_LEN()` | Nombre d’éléments |
| `$VR_L.Fcc_FIND(x)` | Position du premier élément égal à `x`, ou -1 |
| `$VR_L.Fcc_SORT()` | Trie les nombres, `Byte`, `Char` et `Str` par ordre croissant |
| `$VR_L.Fcc_SORT(Fcc_F)` | Trie avec une fonction `Int(Type, Type)` : négatif si le premier argument vient avant, 0 si l’ordre est indifférent |
| `$VR_L.Fcc_COPY()` | Une autre liste avec les mêmes éléments |

```akdlang
CLASS Aluno ::
    PUBLIC Str $VR_NOME;
    PUBLIC Double $VR_NOTA;
    PUBLIC Aluno(Str $VR_N, Double $VR_X) ::
        this.$VR_NOME = $VR_N;
        this.$VR_NOTA = $VR_X;
    ::EFcc
::ECLASS

Int Fcc_NOTA(Aluno $VR_A, Aluno $VR_B) ::
    IF $VR_A.$VR_NOTA > $VR_B.$VR_NOTA :: ret -1; ::EIF
    IF $VR_A.$VR_NOTA < $VR_B.$VR_NOTA :: ret 1; ::EIF
    ret 0;
::EFcc

Int Fcc_MAIN() ::
    List<Str> $VR_L;
    $VR_L.Fcc_ADD("Caio");
    $VR_L.Fcc_ADD("Ana");
    $VR_L.Fcc_INSERT(0, "Bia");
    $VR_L.Fcc_SORT();
    $VR_L[2] = $VR_L[2] + "!";
    Psh >> $VR_L[0] >> " " >> $VR_L[2] >> " " >> $VR_L.Fcc_FIND("Bia") \L;

    List<Aluno> $VR_T;
    $VR_T.Fcc_ADD(NEW Aluno("Ana", 7.5));
    $VR_T.Fcc_ADD(NEW Aluno("Bia", 9.0));
    $VR_T.Fcc_SORT(Fcc_NOTA);
    Psh >> $VR_T[0].$VR_NOME >> " " >> $VR_T.Fcc_LEN() \L;
    ret 0;
::EFcc
```
```output
Ana Caio! 1
Bia 2
```

Une affectation partage la liste, comme pour les objets. `Fcc_COPY` en crée une autre ; les objets qu’elle contient restent partagés.

Le tri est stable : les éléments égaux gardent leur ordre précédent. `Str` suit les codes Unicode, et non l’alphabet d’une langue, et `NaN` est placé à la fin. Pendant `Fcc_SORT`, la fonction de comparaison ne peut pas utiliser la même liste.

Une liste peut être une variable, un paramètre, une valeur de retour, un attribut de `CLASS` et un champ de `STRUCT`. Les listes ne peuvent pas être comparées, affichées en entier, ni contenir d’autres listes, une `STRUCT`, une `Matrix` ou des objets des bibliothèques. `REF` accepte la liste, mais pas un élément.

`List` n’est un mot du langage qu’avant `<`. Un programme qui a déjà un type de ce nom compile toujours.

## Maps

`Map<Clé, Valeur>` conserve une valeur pour chaque clé. La clé peut être `Str`, `Int`, `Char`, `Byte`, `Bool` ou un `ENUM`. La valeur accepte les mêmes types que les éléments d’une [liste](#listes). Une déclaration sans valeur crée une map vide.

| Utilisation | Effet |
|---|---|
| `$VR_M[k]` | La valeur de la clé. Une clé absente arrête le programme, aussi dans `+=` et `++` |
| `$VR_M[k] = x` | Remplace la valeur ou, si la clé n’existe pas, l’ajoute |
| `$VR_M.Fcc_HAS(k)` | Indique si la clé existe |
| `$VR_M.Fcc_REMOVE(k)` | Retire la clé et renvoie sa valeur. Une clé absente arrête le programme |
| `$VR_M.Fcc_CLEAR()` | Vide la map |
| `$VR_M.Fcc_LEN()` | Nombre de clés |
| `$VR_M.Fcc_KEYS()` | `List` contenant les clés |
| `$VR_M.Fcc_COPY()` | Une autre map avec les mêmes clés et valeurs |

```akdlang
Int Fcc_MAIN() ::
    Map<Str, Int> $VR_M;
    $VR_M["caneta"] = 10;
    $VR_M["lapis"] = 4;
    $VR_M["caneta"] -= 1;
    IF $VR_M.Fcc_HAS("lapis") :: $VR_M["lapis"]++; ::EIF

    FOREACH Str $VR_K IN $VR_M ::
        Psh >> $VR_K >> ": " >> $VR_M[$VR_K] \L;
    ::EFOREACH

    List<Str> $VR_L = $VR_M.Fcc_KEYS();
    $VR_L.Fcc_ADD("borracha");
    $VR_L.Fcc_SORT();
    FOREACH Str $VR_N IN $VR_L ::
        Psh >> $VR_N >> " ";
    ::EFOREACH
    Psh >> $VR_L.Fcc_LEN() \L;
    ret 0;
::EFcc
```
```output
caneta: 9
lapis: 5
borracha caneta lapis 3
```

Les clés restent dans l’ordre d’insertion. Remplacer une valeur ne change pas l’ordre ; retirer une clé puis l’insérer de nouveau la place à la fin.

Comme pour les listes, une affectation partage la map, `REF` accepte la map, mais pas un élément, et une map peut être une variable, un paramètre, une valeur de retour, un attribut de `CLASS` et un champ de `STRUCT`. Les maps ne peuvent être ni comparées, ni affichées en entier, ni contenir des listes ou d’autres maps.

## Parcourir avec FOREACH

`FOREACH Type $VR_X IN collection :: ... ::EFOREACH` parcourt dans l’ordre chaque élément d’une `List` ou chaque clé d’une `Map`. La collection est évaluée une seule fois. `BREAK` et `CONTINUE` fonctionnent comme dans les autres boucles.

La variable reçoit une copie de l’élément, avec les conversions d’une affectation, et reste valable dans toute la fonction. Un autre `FOREACH` du même type peut réutiliser le nom s’il n’est pas à l’intérieur du premier.

Ajouter ou retirer des éléments de la collection pendant la boucle arrête le programme au tour suivant. Remplacer des valeurs est permis. Pour retirer des clés pendant le parcours, utilisez `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`.

`FOREACH` n’accepte pas les tableaux. `Map`, `FOREACH` et `IN` ne sont pas réservés : un programme qui utilise déjà ces noms compile toujours.

## Structures

Une variable de type `STRUCT` est une valeur : une affectation la copie. Une variable de type `LIVE STRUCT` est une référence : une affectation partage le même objet. Déclarer la variable crée l’objet ; pour commencer sans objet, écrivez `= NULL`.

```akdlang
STRUCT Point ::
    Int $VR_X;
::ESTRUCT

LIVE STRUCT Node ::
    Int $VR_VALUE;
    Node $VR_NEXT;
::ESTRUCT

Int Fcc_MAIN() ::
    Point $VR_P;
    $VR_P.$VR_X = 1;
    Point $VR_Q = $VR_P;
    $VR_Q.$VR_X = 9;

    Node $VR_FIRST;
    $VR_FIRST.$VR_VALUE = 1;
    Node $VR_SAME = $VR_FIRST;
    $VR_SAME.$VR_VALUE = 9;
    Psh >> $VR_P.$VR_X >> $VR_FIRST.$VR_VALUE >> " " >> ($VR_FIRST.$VR_NEXT == NULL) \L;
    ret 0;
::EFcc
```
```output
19 1
```

## Classes

Cette version prend en charge les classes avec des attributs et méthodes dont l’accès est explicitement déclaré, l’héritage simple, les constructeurs, les méthodes redéfinissables par une classe dérivée et les objets créés par `NEW`. Les interfaces sont déclarées avec `INTF` et `::EINTF`, et les classes déclarent leurs contrats avec `IMPL`. Voir [Classes et rappels de méthode d’instance](objects.md) pour les rappels d’instance et les contrats détaillés ci-dessous.

```akdlang
CLASS Person ::
    PUBLIC Str $VR_NAME;
    PUBLIC Int $VR_AGE;
    PUBLIC Person $VR_FRIEND;
::ECLASS

Int Fcc_MAIN() ::
    Person $VR_A = NEW Person();
    Person $VR_B = $VR_A;
    $VR_B.$VR_AGE = 30;
    $VR_A.$VR_FRIEND = NEW Person();
    $VR_A.$VR_FRIEND.$VR_NAME = "Bia";

    Person $VR_NONE;
    Psh >> $VR_A.$VR_AGE >> " " >> ($VR_A == $VR_B) >> " " >> ($VR_NONE == NULL) \L;
    Psh >> $VR_B.$VR_FRIEND.$VR_NAME \L;
    ret 0;
::EFcc
```
```output
30 1 1
Bia
```

- **Création.** Seul `NEW Person()` crée un objet. `Person $VR_P;` commence avec `NULL`, contrairement à un `LIVE STRUCT`. Les attributs prennent la valeur par défaut de leur type ; ceux qui contiennent des références commencent à `NULL`.
- **Références.** Une affectation, un argument et `ret` partagent l’objet. `==` et `!=` comparent l’identité, et non les attributs.
- **`NULL`.** Lire ou écrire un attribut de `NULL` arrête le programme avec le code de sortie 2 et la ligne.
- **Mémoire.** Un objet que le programme ne peut plus atteindre est récupéré automatiquement, cycles inclus. Les objets et les instances de `LIVE STRUCT` partagent une limite de 1 Gio.

Une classe peut aussi avoir des méthodes, qui sont des fonctions écrites dans celle-ci, ainsi que des constructeurs qui portent le nom de la classe et n’ont pas de type de retour. Les constructeurs doivent être `PUBLIC`. Les méthodes ordinaires et les constructeurs peuvent être surchargés selon le nombre d’arguments, mais pas selon des types différents pour un même nombre d’arguments :

```akdl
CLASS Account ::
    PUBLIC Str $VR_OWNER;
    PUBLIC Double $VR_BALANCE;

    PUBLIC Account(Str $VR_NAME, Double $VR_START) ::
        this.$VR_OWNER = $VR_NAME;
        this.$VR_BALANCE = $VR_START;
    ::EFcc

    PUBLIC Void Fcc_DEPOSIT(Double $VR_VALUE) ::
        this.$VR_BALANCE += $VR_VALUE;
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Account $VR_A = NEW Account("Ana", 100);
    $VR_A.Fcc_DEPOSIT(50);
    Psh >> $VR_A.$VR_OWNER >> " " >> $VR_A.$VR_BALANCE \L;
    ret 0;
::EFcc
```
```output
Ana 150
```

- **`this`** est l’objet sur lequel porte l’appel, uniquement dans une méthode ou un constructeur. L’accès à un attribut de l’objet courant s’écrit `this.$VR_X`, et une autre méthode `this.Fcc_X()`. Il est impossible d’affecter `this`.
- **Appels.** Ils peuvent partir d’une variable, de `this` ou d’un objet temporaire. Les appels de méthodes chaînés sont pris en charge lorsque leurs types le permettent. Pour accéder à un champ d’un objet temporaire, affectez d’abord cet objet à une variable. Appeler une méthode sur `NULL` arrête le programme avec le code de sortie 2 et la ligne.
- **Constructeur.** `NEW` crée l’objet avec les valeurs par défaut, puis exécute le constructeur. Une classe sans constructeur ne prend aucun argument.

`EXTENDS` désigne la classe de base. La classe dérivée possède les attributs et méthodes de la classe de base et y ajoute les siens :

```akdlang
CLASS Person ::
    PUBLIC Str $VR_NAME;

    PUBLIC Person(Str $VR_N) ::
        this.$VR_NAME = $VR_N;
    ::EFcc

    PUBLIC Void Fcc_GREET() ::
        Psh >> "Hi, " >> this.$VR_NAME \L;
    ::EFcc
::ECLASS

CLASS Student EXTENDS Person ::
    PUBLIC Str $VR_COURSE;

    PUBLIC Student(Str $VR_N, Str $VR_C) ::
        SUPER($VR_N);
        this.$VR_COURSE = $VR_C;
    ::EFcc
::ECLASS

Void Fcc_WELCOME(Person $VR_P) ::
    $VR_P.Fcc_GREET();
::EFcc

Int Fcc_MAIN() ::
    Student $VR_A = NEW Student("Ana", "Physics");
    Fcc_WELCOME($VR_A);
    Psh >> $VR_A.$VR_NAME >> " " >> $VR_A.$VR_COURSE \L;
    ret 0;
::EFcc
```
```output
Hi, Ana
Ana Physics
```

- **Base.** Une classe a une seule base, déclarée avant elle, dans le même fichier ou dans un fichier qu’elle importe. La base peut avoir sa propre base.
- **Noms.** Une classe dérivée ne peut pas reprendre le nom d’un attribut hérité, ni celui d’une méthode dépourvue de `VIRT` ou `ABSTRACT`.
- **Compatibilité.** Un objet de la classe dérivée est accepté lorsqu’un objet d’une classe ancêtre est attendu, sans copie. L’inverse est refusé, et `REF` exige la même classe.
- **`SUPER(...)`** exécute le constructeur de la base en tant que première instruction du constructeur. Il peut être omis lorsque la base n’a besoin d’aucun argument.

`VIRT` marque une méthode qu’une classe dérivée peut redéfinir avec `OVRD`. C’est l’objet qui détermine quelle version s’exécute, et non le type de la variable :

```akdlang
ABSTRACT CLASS Shape ::
    PUBLIC ABSTRACT Int Fcc_AREA();

    PUBLIC VIRT Str Fcc_NAME() ::
        ret "shape";
    ::EFcc

    PUBLIC Void Fcc_SHOW() ::
        Psh >> this.Fcc_NAME() >> ": " >> this.Fcc_AREA() \L;
    ::EFcc
::ECLASS

FINAL CLASS Square EXTENDS Shape ::
    PUBLIC Int $VR_SIDE;

    PUBLIC Square(Int $VR_S) ::
        this.$VR_SIDE = $VR_S;
    ::EFcc

    PUBLIC OVRD Int Fcc_AREA() ::
        ret this.$VR_SIDE * this.$VR_SIDE;
    ::EFcc

    PUBLIC OVRD Str Fcc_NAME() ::
        ret "square, a " + SUPER.Fcc_NAME();
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Shape $VR_X = NEW Square(4);
    $VR_X.Fcc_SHOW();
    ret 0;
::EFcc
```
```output
square, a shape: 16
```

- **`OVRD`** est obligatoire, avec les mêmes paramètres et le même type de retour. La méthode peut de nouveau être redéfinie plus bas, sauf si elle est `OVRD FINAL`.
- **`ABSTRACT`.** Une méthode abstraite n’a pas de corps et n’existe que dans une `ABSTRACT CLASS`, que `NEW` refuse. Une classe qui n’est pas abstraite doit fournir une version de chaque méthode abstraite.
- **`FINAL CLASS`** ne peut pas servir de base.
- **`SUPER.Fcc_NAME()`** appelle la version de la base dans toute méthode ou tout constructeur de la classe dérivée.
- **Constructeurs.** Une méthode virtuelle appelée dans le constructeur de la base exécute déjà la version de l’objet. À ce stade, les attributs de la classe dérivée ont encore leur valeur par défaut.

Écrivez `CLASS`, `EXTENDS`, `PUBLIC`, `NEW`, `SUPER` et `::ECLASS` en majuscules. Chaque attribut et chaque méthode doit comporter explicitement un modificateur d’accès : `PUBLIC`, `PROTECTED` ou `PRIVATE`. Les constructeurs doivent être `PUBLIC`. Un attribut peut avoir l’un des types acceptés dans un champ `STRUCT` (`Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `ENUM`, `STRUCT`, `LIVE STRUCT` ou une classe, même déclarée plus loin), ou un type scientifique `Vector`, `Matrix`, `Complex`, `BigInt` ou `BigRat`. Les tableaux de classes ou d’interfaces sont autorisés en tant que variables locales ou paramètres à une ou deux dimensions, mais pas comme champs d’une classe. `CLASS`, `ECLASS`, `PUBLIC` et `NEW` sont des mots réservés. Les contrats détaillés originaux, en portugais, sont [POO-01](../POO-01.md), [POO-02](../POO-02.md), [POO-03](../POO-03.md), [POO-05](../POO-05.md) [POO-06](../POO-06.md), [POO-04](../POO-04.md), [POO-07](../POO-07.md), [POO-08](../POO-08.md), [POO-09](../POO-09.md), [POO-10](../POO-10.md), [POO-11](../POO-11.md), [POO-12](../POO-12.md), [POO-13](../POO-13.md) et [POO-15-18](../POO-15-18.md).

## Gestion des erreurs

`TRY` exécute un bloc. Si une erreur survient, le reste du bloc n’est pas exécuté et le programme continue dans `CATCH`. Sans erreur, `CATCH` est ignoré.

```akdlang
Int Fcc_SACAR(Int $VR_SALDO, Int $VR_VALOR) ::
    IF $VR_VALOR > $VR_SALDO :: THROW "saldo insuficiente"; ::EIF
    ret $VR_SALDO - $VR_VALOR;
::EFcc

Int Fcc_MAIN() ::
    Str $VR_TEXTO = "12x";
    TRY ::
        Int $VR_N = Int($VR_TEXTO);
        Psh >> 100 / $VR_N \L;
    ::ETRY
    CATCH Error $VR_E ::
        Psh >> $VR_E.$VR_LINE >> " " >> $VR_E.$VR_CODE \L;
    ::ECATCH

    TRY ::
        Psh >> Fcc_SACAR(50, 80) \L;
    ::ETRY
    CATCH Error $VR_E ::
        Psh >> $VR_E.$VR_MESSAGE \L;
    ::ECATCH
    ret 0;
::EFcc
```
```output
9 R039
saldo insuficiente
```

| Champ | Contenu |
|---|---|
| `$VR_E.$VR_MESSAGE` | Le message, dans la langue du programme en cours d’exécution |
| `$VR_E.$VR_LINE` | La ligne source où l’erreur est survenue |
| `$VR_E.$VR_CODE` | L’identifiant du [message](errors.md), identique dans les sept langues. Vide pour `THROW` |

`THROW` crée une erreur avec un texte du programme. En dehors de `TRY`, une erreur ou un `THROW` termine le programme avec le code de sortie 2.

`TRY` intercepte les erreurs du langage : division de `Int` par zéro, dépassement de `Int`, indice hors d’un tableau, d’une `List`, d’une `Matrix` ou d’un `Vector`, clé absente d’une `Map`, collection modifiée pendant `FOREACH`, conversion ou entrée `Scn` invalide, utilisation de `NULL` et taille de tableau invalide. L’erreur peut aussi venir d’une fonction appelée dans le bloc, même à travers AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY ou `Fcc_SORT`.

**Terminent encore le programme, même dans `TRY` :** les erreurs des bibliothèques (comme AKMATH, AKTRIX, AKFILE et AKDB), le manque de mémoire, les limites de mémoire, `ASSERT` et l’underflow dans une fonction protégée par AKSOLVER.

Ce que le bloc a déjà modifié reste modifié, et les fichiers ouverts restent ouverts. `ret`, `BREAK` et `CONTINUE` peuvent sortir de `TRY` et de `CATCH`. Un `TRY` peut se trouver dans un autre, et une erreur dans `CATCH` va au `TRY` extérieur.

`Error` n’est un type qu’après `CATCH`. Deux `CATCH` d’une même fonction peuvent utiliser le même nom de variable, si l’un n’est pas dans l’autre. Un programme qui utilise déjà `TRY`, `CATCH`, `THROW` ou `Error` comme nom compile toujours.

## Vérifications

`ASSERT condition, "message";` arrête le programme avec le code de sortie 2 lorsque la condition est fausse. Le message est un texte littéral.

## Plusieurs fichiers

`IMPORT "file.akdl";` rend disponibles les fonctions et types d’un autre fichier. `IMPORT_LIB "file.akdl";` importe une bibliothèque, c’est-à-dire un fichier dont les fonctions sont écrites entre `LIB NAME :: … ::ELIB`. Le chemin est relatif au fichier qui importe. Chaque fichier importe directement ce qu’il utilise, sans cycles. Une bibliothèque complète se trouve dans [applications/biblioteca-propria](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` déclare également les fonctions d’une bibliothèque compilée `.so` : voir [examples/nativa.akdl](../../examples/nativa.akdl).

## Mémoire

Les textes, les matrices et les autres objets sont libérés automatiquement. Fermez les fichiers avec `Fcc_CLOSE` et les connexions avec `Fcc_DBCLOSE` ou `Fcc_NETCLOSE`.

## Codes de sortie d’un programme

| Code | Signification |
|---|---|
| La valeur de `ret` dans `Fcc_MAIN` | Fin normale |
| 2 | Erreur d’exécution : le message et la ligne source sont envoyés vers la sortie d’erreur standard |
