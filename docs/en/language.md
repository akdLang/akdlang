# Language reference

akdLang supports procedural and object-oriented programming, is compiled and statically typed. It is case-sensitive. Source files are UTF-8, with the extension `.akdl` only. Rename legacy source files and update imports before rebuilding.

## Structure of a file

In this order: `CALL_LIB`, `IMPORT` and `IMPORT_LIB`; then `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` and `FBACK`; then functions and namespace blocks. `Int Fcc_MAIN()` takes no parameters and is where the program starts.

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

A function returns a value with `ret`. `VOID` is for a function that returns none. Arguments are copies; `REF`, in the declaration and in the call, lets the function change the variable. A whole array is always shared.

```akdlang
VOID Fcc_SWAP(REF Int $VR_A, REF Int $VR_B) ::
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

Classes combine state and behavior. This version supports public, protected and private members, constructors, single inheritance, polymorphism, interfaces and objects created with `NEW`. See the [object-oriented reference](objects.md) for the complete feature set.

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
- **Memory.** An object that the program can no longer reach is collected, cycles included. Objects and `LIVE STRUCT` instances share a limit of 64 MiB.

A class can also have methods, which are functions written inside it, and constructors, which have the name of the class and no return type:

```akdl
CLASS Account ::
    PUBLIC Str $VR_OWNER;
    PUBLIC Double $VR_BALANCE;

    PUBLIC Account(Str $VR_NAME, Double $VR_START) ::
        this.$VR_OWNER = $VR_NAME;
        this.$VR_BALANCE = $VR_START;
    ::EFcc

    PUBLIC VOID Fcc_DEPOSIT(Double $VR_VALUE) ::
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
- **Calls** start from variables, `this`, new objects or chained methods returning references. Calling a method of `NULL` stops the program with exit code 2 and the line.
- **Constructor.** `NEW` creates the object with the default values and then runs it. A class without a constructor takes no arguments. Overloaded constructors are selected by argument count.

`EXTENDS` names the base of a class. The derived class has the attributes and methods of the base, and adds its own:

```akdlang
CLASS Person ::
    PUBLIC Str $VR_NAME;

    PUBLIC Person(Str $VR_N) ::
        this.$VR_NAME = $VR_N;
    ::EFcc

    PUBLIC VOID Fcc_GREET() ::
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

VOID Fcc_WELCOME(Person $VR_P) ::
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

    PUBLIC VOID Fcc_SHOW() ::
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

Write `CLASS`, `EXTENDS`, `PUBLIC`, `NEW`, `SUPER` and `::ECLASS` in capital letters. Methods and fields require an explicit access modifier; constructors are PUBLIC. Instance fields are not arrays, and scientific fields and interface references are supported. See [object-oriented programming](objects.md).

## Checks

`ASSERT condition, "message";` stops the program with exit code 2 when the condition is false. The message is a literal text.

## More than one file

`IMPORT "file.akdl";` brings the functions and types of another file. `IMPORT_LIB "file.akdl";` brings a library, which is a file whose functions are inside `LIB NAME :: … ::ELIB`. The path is relative to the file that imports. Each file imports directly what it uses, without cycles. There is a complete library in [applications/custom-library](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` also declares functions of a compiled `.so` library: see [examples/nativa.akdl](../../examples/nativa.akdl).

## Namespaces

Namespaces isolate function names at module scope without changing calling conventions.

```akdlang
NAMESPACE STOCK ::
    Int Fcc_VALIDATE(Int $VR_QTY) ::
        ret $VR_QTY + 10;
    ::EFcc
::ENSPACE

NAMESPACE POS ::
    Int Fcc_VALIDATE(Int $VR_QTY) ::
        ret $VR_QTY * 10;
    ::EFcc
::ENSPACE

Int Fcc_MAIN() ::
    Psh >> STOCK::Fcc_VALIDATE(5) \L;
    Psh >> POS::Fcc_VALIDATE(5) \L;
    ret 0;
::EFcc
```
```output
15
50
```

Nested and reopened namespaces, direct source imports, recursion, REF and FBACK are supported. A qualified name resolves an absolute namespace path. An unqualified call within a namespace searches its innermost scope, parent scopes, then global and native functions. Global calls cannot implicitly find namespaced functions. Fcc_MAIN stays global. Namespaces are not access or security boundaries. Classes, aliases, structures, enums, constants and compiled-library exports remain outside namespaces. See the [NS-01 contract](../NAMESPACE-01.md).

## Memory

Texts, matrices and other objects are released automatically. Close files with `Fcc_CLOSE` and connections with `Fcc_DBCLOSE` or `Fcc_NETCLOSE`.

## Exit codes of a program

| Code | Meaning |
|---|---|
| The value of `ret` in `Fcc_MAIN` | Normal end |
| 2 | A runtime error: the message and the source line go to standard error |
