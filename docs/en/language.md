# Language reference

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang is procedural, compiled and statically typed. It is case-sensitive. Source files are UTF-8, with the extension `.akdl` only. Rename legacy source files and update imports before rebuilding.

## Structure of a file

In this order: `CALL_LIB`, `IMPORT` and `IMPORT_LIB`; then `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` and `FBACK`; then the functions. `Int Fcc_MAIN()` takes no parameters and is where the program starts.

Comments are `// to the end of the line` and `/* in a block */`. Blocks of comments do not nest.

## Types

| Type | Content |
|---|---|
| `Int` | 64-bit signed integer. Overflow stops the program |
| `Double`, `Float` | IEEE 754, with 64 and 32 bits |
| `Bool` | `TRUE` or `FALSE`. `Psh` shows 1 or 0 |
| `Byte` | 0 to 255 |
| `Char` | One Unicode character, such as `'ç'` |
| `Str`, `String` | UTF-8 text. Both spellings denote the same type and support the same conversions. |
| `List<Type>` | A list that grows, with items of one type. See [Lists](#lists) |
| `Map<Key, Value>` | A map: one value for each key. See [Maps](#maps) |
| `Vector`, `Matrix` | `Double` elements, up to 8192 |
| `File`, `Complex`, `BigInt`, `BigRat` and others | Created by the libraries |

Literals: `42`, `0xFF`, `0b1010`, `3.14`, `1.2e-3`, `"text"`, `'c'`, `TRUE`, `FALSE`, `NULL`, `PI` and `E`. In texts, use `\n`, `\t`, `\"` and `\\`; `\L` after `Psh` ends the line.

Convert with the name of the type: `Int(3.0)`, `Double("2.5")`, `Str(7)`, `Byte(255)`. A conversion that does not fit stops the program. **Storing a `Double` in an `Int` drops the decimal part without a warning**: `Int $VR_X = 2.7;` stores 2.

`CONST` gives a name to a literal, inside a function. `DEFINITION` gives another name to a type.

## Local declarations

A scalar local declaration inside a function can introduce several names of the
same type. Each name can have its own initializer; names are declared and
initialized from left to right. An omitted initializer has exactly the same
default as an individual declaration.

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

The grammar for a scalar local declaration is
`Type Name [= expression] {, Name [= expression]} ;`.
The type is written once. A reference to a later name is rejected unless it
was already declared independently; a duplicate name or trailing comma is
an error. Commas inside a function call, string or other expression are not
declaration separators.

This form accepts `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`,
`Str`, `Complex`, `BigInt`, `BigRat`, enums and aliases of those types.
Arrays, `Vector`, `Matrix`, `CONST`, `STRUCT` and `LIVE STRUCT`
fields and instances, file/library resource handles and `FOR` headers retain
their individual declaration syntax. Function parameters are unchanged.

## Names

| Prefix | For |
|---|---|
| `Fcc_` | Functions |
| `$VR_` | Variables, arrays and fields |
| `$VT_` | `Matrix` and `Vector`, in upper case |

## Operators

From the first applied to the last:

| Operators | Meaning |
|---|---|
| `!` `-` | Not, negative |
| `*` `/` `%` | Product, division, remainder |
| `+` `-` | Sum, difference. `+` also joins two `Str` |
| `<` `<=` `>` `>=` | Order |
| `==` `!=` | Equality |
| `&&` | And |
| <code>&#124;&#124;</code> | Or |

`=`, `+=`, `-=`, `*=`, `/=`, `%=`, `++` and `--` are statements, not expressions. **The division of two `Int` is an `Int`**: `7/2` is 3 and `7/2.0` is 3.5. A division of `Int` by zero stops the program.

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

## Decisions and loops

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

`SWITCH` accepts `Int`, `Char` and `ENUM`. A case never falls into the next one.

## Functions

**Breaking change.** Replace the old return keyword `VOID` with `Void` in functions, methods, interfaces and `FBACK` signatures. Existing string literals and comments need no changes.

A function returns a value with `ret`. `Void` is for a function that returns none. Arguments are copies; `REF`, in the declaration and in the call, lets the function change the variable. A whole array is always shared.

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

`FBACK` declares the form of a function that another one receives:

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

## Arrays

`Int $VR_A[10];` and `Double $VR_T[3][4];` hold numbers in one or two dimensions, starting at 0. The size can be an `Int` expression. An index outside the array stops the program.

## Lists

`List<Type>` holds items of one type and grows as needed. The type can be `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, an `ENUM`, a `CLASS`, an interface or a `LIVE STRUCT`. A declaration without a value creates an empty list.

| Use | Effect |
|---|---|
| `$VR_L[i]` | The item, starting at 0. An index outside the list stops the program |
| `$VR_L.Fcc_ADD(x)` | Appends at the end |
| `$VR_L.Fcc_INSERT(i, x)` | Inserts before position `i`. `i` can be the length of the list |
| `$VR_L.Fcc_REMOVE(i)` | Removes the item and returns it |
| `$VR_L.Fcc_CLEAR()` | Empties the list |
| `$VR_L.Fcc_LEN()` | Number of items |
| `$VR_L.Fcc_FIND(x)` | Position of the first item equal to `x`, or -1 |
| `$VR_L.Fcc_SORT()` | Sorts numbers, `Byte`, `Char` and `Str` in ascending order |
| `$VR_L.Fcc_SORT(Fcc_F)` | Sorts with an `Int(Type, Type)` function: negative if the first argument comes first, 0 if either order will do |
| `$VR_L.Fcc_COPY()` | Another list with the same items |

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

An assignment shares the list, as with objects. `Fcc_COPY` creates another one; the objects inside it are still shared.

Sorting is stable: equal items keep their previous order. `Str` follows Unicode code points, not the alphabet of a language, and `NaN` goes last. During `Fcc_SORT`, the comparison function cannot use the same list.

A list can be a variable, a parameter, a return value, a `CLASS` attribute and a `STRUCT` field. Lists cannot be compared, printed whole, or hold other lists, a `STRUCT`, a `Matrix` or library objects. `REF` accepts the list, but not an item.

`List` is a word of the language only before `<`. A program that already has a type with this name still compiles.

## Maps

`Map<Key, Value>` holds one value for each key. The key can be `Str`, `Int`, `Char`, `Byte`, `Bool` or an `ENUM`. The value takes the same types as the items of a [list](#lists). A declaration without a value creates an empty map.

| Use | Effect |
|---|---|
| `$VR_M[k]` | The value of the key. A missing key stops the program, also in `+=` and `++` |
| `$VR_M[k] = x` | Replaces the value or, if the key does not exist, adds the key |
| `$VR_M.Fcc_HAS(k)` | Whether the key exists |
| `$VR_M.Fcc_REMOVE(k)` | Removes the key and returns its value. A missing key stops the program |
| `$VR_M.Fcc_CLEAR()` | Empties the map |
| `$VR_M.Fcc_LEN()` | Number of keys |
| `$VR_M.Fcc_KEYS()` | A `List` with the keys |
| `$VR_M.Fcc_COPY()` | Another map with the same keys and values |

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

The keys stay in the order of insertion. Replacing a value does not change the order; removing a key and inserting it again moves it to the end.

As with lists, an assignment shares the map, `REF` accepts the map but not an item, and a map can be a variable, a parameter, a return value, a `CLASS` attribute and a `STRUCT` field. Maps cannot be compared, printed whole, or hold lists or other maps.

## Going through items with FOREACH

`FOREACH Type $VR_X IN collection :: ... ::EFOREACH` goes through each item of a `List`, or each key of a `Map`, in order. The collection is evaluated once. `BREAK` and `CONTINUE` work as in the other loops.

The variable receives a copy of the item, with the conversions of an assignment, and is valid in the whole function. Another `FOREACH` with the same type can reuse the name, if it is not inside the first one.

Adding or removing items of the collection during the loop stops the program at the next step. Replacing values is allowed. To remove keys while going through them, use `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`.

`FOREACH` does not accept arrays. `Map`, `FOREACH` and `IN` are not reserved: a program that already uses these names still compiles.

## Structures

A variable of a `STRUCT` is a value: an assignment copies it. A variable of a `LIVE STRUCT` is a reference: an assignment shares the same object. Declaring the variable creates the object; to start with none, write `= NULL`.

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

Classes support explicit `PUBLIC`, `PROTECTED` and `PRIVATE` access, public constructors, single class inheritance, polymorphism and objects created with `NEW`. Interfaces use `INTF` and `IMPL`. See [classes and callbacks](objects.md) for additional features.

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

- **Creation.** Only `NEW Person()` creates an object. `Person $VR_P;` starts as `NULL`, unlike a `LIVE STRUCT`. The attributes start with the default value of their type, and those that hold references start as `NULL`.
- **References.** An assignment, an argument and `ret` share the object. `==` and `!=` compare identity, not the attributes.
- **`NULL`.** Reading or writing an attribute of `NULL` stops the program with exit code 2 and the line.
- **Memory.** An object that the program can no longer reach is collected, cycles included. Objects and `LIVE STRUCT` instances share a limit of 1 GiB.

A class can also have methods, which are functions written inside it, and constructors, which have the name of the class and no return type. Ordinary methods and constructors can be overloaded by argument count:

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

- **`this`** is the object of the call, only inside a method or constructor. An attribute is always written `this.$VR_X`, and another method `this.Fcc_X()`. `this` cannot be assigned.
- **Calls** may start from a variable, `this`, or a temporary object. Chained method calls are supported; direct field access on temporaries still requires a variable. Calling a method of `NULL` stops the program with exit code 2 and the line.
- **Constructor.** `NEW` creates the object with the default values and then runs it. A class without a constructor takes no arguments.

`EXTENDS` names the base of a class. The derived class has the attributes and methods of the base, and adds its own:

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

- **Base.** A class has one base, declared before it, in the same file or in one that it imports. The base can have its own base.
- **Names.** A derived class cannot repeat the name of an inherited attribute, nor of a method without `VIRT` or `ABSTRACT`.
- **Compatibility.** An object of the derived class is accepted where one of an ancestor is expected, without a copy. The opposite is rejected, and `REF` requires the same class.
- **`SUPER(...)`** runs the constructor of the base, as the first statement of the constructor. It can be left out when the base needs no arguments.

`VIRT` marks a method that a derived class can replace with `OVRD`. The object decides the version that runs, not the type of the variable:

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

- **`OVRD`** is required, with the same parameters and return type. The method can be replaced again below, unless it is `OVRD FINAL`.
- **`ABSTRACT`.** An abstract method has no body and exists only in an `ABSTRACT CLASS`, which `NEW` refuses. A class that is not abstract needs a version of each abstract method.
- **`FINAL CLASS`** cannot be a base.
- **`SUPER.Fcc_NAME()`** calls the version of the base, in any method or constructor of the derived class.
- **Constructors.** A virtual method called in the constructor of the base already runs the version of the object. The attributes of the derived class still have their default values there.

Class keywords are uppercase. Each attribute and method needs an explicit access modifier; constructors are public. Scientific fields can also use `Vector`, `Matrix`, `Complex`, `BigInt` and `BigRat`. Local arrays and parameters may contain class or interface references in one or two dimensions; arrays as fields are not supported. Ordinary methods and constructors are overloaded by argument count, not by different types at the same count. See [encapsulation](../POO-04.md), [interfaces](../POO-07.md), [arrays](../POO-08.md), [scientific fields](../POO-09.md), [static members](../POO-10.md), [type tests and casts](../POO-11.md), [method calls](../POO-12.md) and [metadata](../POO-13.md) for the detailed contracts (Portuguese).

## Error handling

`TRY` runs a block. If an error happens, the rest of the block does not run and the program continues in `CATCH`. Without an error, `CATCH` is skipped.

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

| Field | Content |
|---|---|
| `$VR_E.$VR_MESSAGE` | The message, in the language of the running program |
| `$VR_E.$VR_LINE` | The source line where the error happened |
| `$VR_E.$VR_CODE` | The identifier of the [message](errors.md), the same in the seven languages. Empty for `THROW` |

`THROW` creates an error with a text of the program. Outside `TRY`, an error or a `THROW` ends the program with exit code 2.

`TRY` catches the errors of the language: `Int` division by zero, `Int` overflow, an index out of an array, `List`, `Matrix` or `Vector`, a key missing from a `Map`, a collection changed during `FOREACH`, an invalid conversion or `Scn` input, use of `NULL` and an invalid array size. The error can also come from a function called in the block, even through AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY or `Fcc_SORT`.

**These still end the program, even inside `TRY`:** errors of the libraries (such as AKMATH, AKTRIX, AKFILE and AKDB), lack of memory, memory limits, `ASSERT` and underflow in a function protected by AKSOLVER.

What the block has already changed stays changed, and open files stay open. `ret`, `BREAK` and `CONTINUE` can leave `TRY` and `CATCH`. A `TRY` can be inside another one, and an error inside `CATCH` goes to the outer `TRY`.

`Error` is a type only after `CATCH`. Two `CATCH` blocks of a function can use the same variable name, if one is not inside the other. A program that already uses `TRY`, `CATCH`, `THROW` or `Error` as a name still compiles.

## Checks

`ASSERT condition, "message";` stops the program with exit code 2 when the condition is false. The message is a literal text.

## More than one file

`IMPORT "file.akdl";` brings the functions and types of another file. `IMPORT_LIB "file.akdl";` brings a library, which is a file whose functions are inside `LIB NAME :: … ::ELIB`. The path is relative to the file that imports. Each file imports directly what it uses, without cycles. There is a complete library in [applications/biblioteca-propria](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` also declares functions of a compiled `.so` library: see [examples/nativa.akdl](../../examples/nativa.akdl).

## Memory

Texts, matrices and other objects are released automatically. Close files with `Fcc_CLOSE` and connections with `Fcc_DBCLOSE` or `Fcc_NETCLOSE`.

## Exit codes of a program

| Code | Meaning |
|---|---|
| The value of `ret` in `Fcc_MAIN` | Normal end |
| 2 | A runtime error: the message and the source line go to standard error |
