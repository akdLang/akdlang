# Referencia del lenguaje

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang es procedimental, compilado y de tipado estático. Distingue mayúsculas de minúsculas. Los archivos fuente están en UTF-8 y tienen exclusivamente la extensión `.akdl`. Cambie el nombre de los archivos fuente antiguos y actualice las importaciones antes de volver a compilar.

## Estructura de un archivo

En este orden: `CALL_LIB`, `IMPORT` e `IMPORT_LIB`; después `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` y `FBACK`; después las funciones. `Int Fcc_MAIN()` no recibe parámetros y es donde comienza el programa.

Los comentarios son `// to the end of the line` y `/* in a block */`. Los bloques de comentarios no se anidan.

## Tipos

| Tipo | Contenido |
|---|---|
| `Int` | Entero con signo de 64 bits. El desbordamiento detiene el programa |
| `Double`, `Float` | IEEE 754, con 64 y 32 bits |
| `Bool` | `TRUE` o `FALSE`. `Psh` muestra 1 o 0 |
| `Byte` | De 0 a 255 |
| `Char` | Un carácter Unicode, como `'ç'` |
| `Str`, `String` | Texto UTF-8. Ambas grafías designan el mismo tipo y admiten las mismas conversiones. |
| `List<Tipo>` | Lista que crece, con elementos del mismo tipo. Véase [Listas](#listas) |
| `Map<Clave, Valor>` | Mapa: un valor para cada clave. Véase [Mapas](#mapas) |
| `Vector`, `Matrix` | Elementos `Double`, hasta 8192 |
| `File`, `Complex`, `BigInt`, `BigRat` y otros | Creados por las bibliotecas |

Literales: `42`, `0xFF`, `0b1010`, `3.14`, `1.2e-3`, `"text"`, `'c'`, `TRUE`, `FALSE`, `NULL`, `PI` y `E`. En los textos, utilice `\n`, `\t`, `\"` y `\\`; `\L` después de `Psh` termina la línea.

Convierta utilizando el nombre del tipo: `Int(3.0)`, `Double("2.5")`, `Str(7)`, `Byte(255)`. Una conversión cuyo resultado queda fuera de rango detiene el programa. **Al almacenar un `Double` en un `Int`, se descarta la parte decimal sin advertencia**: `Int $VR_X = 2.7;` almacena 2.

`CONST` da un nombre a un literal, dentro de una función. `DEFINITION` da otro nombre a un tipo.

## Declaraciones locales

Una declaración local escalar dentro de una función puede introducir varios nombres del mismo tipo. Cada nombre puede tener su propio inicializador; los nombres se declaran e inicializan de izquierda a derecha. Un inicializador omitido tiene exactamente el mismo valor predeterminado que una declaración individual.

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

La gramática de una declaración local escalar es
`Type Name [= expression] {, Name [= expression]} ;`.
El tipo se escribe una vez. Se rechaza una referencia a un nombre posterior, salvo que se haya declarado antes de forma independiente; un nombre duplicado o una coma final constituyen un error. Las comas dentro de una llamada de función, una cadena u otra expresión no son separadores de declaraciones.

Esta forma admite `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`,
`Str`, `Complex`, `BigInt`, `BigRat`, enumeraciones y alias de esos tipos.
Los arrays, `Vector`, `Matrix`, `CONST`, los campos e instancias de `STRUCT` y `LIVE STRUCT`, los identificadores de recursos de archivos y bibliotecas y las cabeceras `FOR` conservan su sintaxis de declaración individual. Los parámetros de las funciones no cambian.

## Nombres

| Prefijo | Para |
|---|---|
| `Fcc_` | Funciones |
| `$VR_` | Variables, arrays y campos |
| `$VT_` | `Matrix` y `Vector`, en mayúsculas |

## Operadores

Del primero que se aplica al último:

| Operadores | Significado |
|---|---|
| `!` `-` | Negación lógica, signo negativo |
| `*` `/` `%` | Producto, división, resto |
| `+` `-` | Suma, diferencia. `+` también concatena dos `Str` |
| `<` `<=` `>` `>=` | Orden |
| `==` `!=` | Igualdad |
| `&&` | Y lógico |
| <code>&#124;&#124;</code> | O lógico |

`=`, `+=`, `-=`, `*=`, `/=`, `%=`, `++` y `--` son instrucciones, no expresiones. **La división de dos `Int` es un `Int`**: `7/2` es 3 y `7/2.0` es 3.5. Una división de `Int` por cero detiene el programa.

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

## Decisiones y bucles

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

`SWITCH` admite `Int`, `Char` y `ENUM`. Un caso nunca continúa en el siguiente.

## Funciones

**Cambio incompatible.** Sustituya la antigua palabra clave de retorno `VOID` por `Void` en funciones, métodos, interfaces y firmas `FBACK`. No es necesario modificar los literales de cadena ni los comentarios existentes.

Una función devuelve un valor con `ret`. `Void` corresponde a una función que no devuelve ningún valor. Los argumentos son copias; `REF`, en la declaración y en la llamada, permite a la función modificar la variable. Un array completo siempre se comparte.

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

`FBACK` declara la forma de una función que otra recibe:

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

`Int $VR_A[10];` y `Double $VR_T[3][4];` almacenan números en una o dos dimensiones, comenzando en 0. El tamaño puede ser una expresión `Int`. Un índice fuera del array detiene el programa.

## Listas

`List<Tipo>` guarda elementos de un mismo tipo y crece según el uso. El tipo puede ser `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, un `ENUM`, una `CLASS`, una interfaz o una `LIVE STRUCT`. La declaración sin valor crea una lista vacía.

| Uso | Efecto |
|---|---|
| `$VR_L[i]` | El elemento, desde 0. Un índice fuera de la lista detiene el programa |
| `$VR_L.Fcc_ADD(x)` | Añade al final |
| `$VR_L.Fcc_INSERT(i, x)` | Inserta antes de la posición `i`. `i` puede ser el tamaño de la lista |
| `$VR_L.Fcc_REMOVE(i)` | Quita el elemento y lo devuelve |
| `$VR_L.Fcc_CLEAR()` | Vacía la lista |
| `$VR_L.Fcc_LEN()` | Cantidad de elementos |
| `$VR_L.Fcc_FIND(x)` | Posición del primer elemento igual a `x`, o -1 |
| `$VR_L.Fcc_SORT()` | Ordena números, `Byte`, `Char` y `Str` en orden ascendente |
| `$VR_L.Fcc_SORT(Fcc_F)` | Ordena con una función `Int(Tipo, Tipo)`: negativo si el primer argumento va antes, 0 si da igual |
| `$VR_L.Fcc_COPY()` | Otra lista con los mismos elementos |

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

Una asignación comparte la lista, como en los objetos. `Fcc_COPY` crea otra; los objetos que contiene siguen compartidos.

La ordenación es estable: los elementos iguales conservan su orden anterior. `Str` sigue los códigos Unicode, no el alfabeto del idioma, y `NaN` queda al final. Durante `Fcc_SORT`, la función de comparación no puede usar la misma lista.

Una lista puede ser variable, parámetro, valor de retorno, atributo de `CLASS` y campo de `STRUCT`. Las listas no se pueden comparar, imprimir enteras ni contener otras listas, `STRUCT`, `Matrix` u objetos de las bibliotecas. `REF` acepta la lista, pero no un elemento.

`List` solo es una palabra del lenguaje antes de `<`. Un programa que ya tiene un tipo con ese nombre sigue compilando.

## Mapas

`Map<Clave, Valor>` guarda un valor para cada clave. La clave puede ser `Str`, `Int`, `Char`, `Byte`, `Bool` o un `ENUM`. El valor acepta los mismos tipos que los elementos de una [lista](#listas). La declaración sin valor crea un mapa vacío.

| Uso | Efecto |
|---|---|
| `$VR_M[k]` | El valor de la clave. Una clave ausente detiene el programa, también en `+=` y `++` |
| `$VR_M[k] = x` | Cambia el valor o, si la clave no existe, la añade |
| `$VR_M.Fcc_HAS(k)` | Si la clave existe |
| `$VR_M.Fcc_REMOVE(k)` | Quita la clave y devuelve su valor. Una clave ausente detiene el programa |
| `$VR_M.Fcc_CLEAR()` | Vacía el mapa |
| `$VR_M.Fcc_LEN()` | Cantidad de claves |
| `$VR_M.Fcc_KEYS()` | `List` con las claves |
| `$VR_M.Fcc_COPY()` | Otro mapa con las mismas claves y valores |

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

Las claves quedan en el orden en que se insertaron. Cambiar un valor no altera el orden; quitar una clave e insertarla de nuevo la lleva al final.

Como en las listas, una asignación comparte el mapa, `REF` acepta el mapa, pero no un elemento, y un mapa puede ser variable, parámetro, retorno, atributo de `CLASS` y campo de `STRUCT`. Los mapas no se pueden comparar, imprimir enteros ni contener listas u otros mapas.

## Recorrer con FOREACH

`FOREACH Tipo $VR_X IN coleccion :: ... ::EFOREACH` pasa por cada elemento de una `List` o por cada clave de un `Map`, en orden. La colección se calcula una vez. `BREAK` y `CONTINUE` funcionan como en los demás bucles.

La variable recibe una copia del elemento, con las conversiones de una asignación, y vale en toda la función. Otro `FOREACH` con el mismo tipo puede reutilizar el nombre, si no está dentro del primero.

Añadir o quitar elementos de la colección durante el bucle detiene el programa en la vuelta siguiente. Cambiar valores está permitido. Para quitar claves mientras se recorren, use `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`.

`FOREACH` no acepta arrays. `Map`, `FOREACH` e `IN` no son palabras reservadas: un programa que ya usa esos nombres sigue compilando.

## Estructuras

Una variable de un `STRUCT` es un valor: una asignación lo copia. Una variable de un `LIVE STRUCT` es una referencia: una asignación comparte el mismo objeto. Al declarar la variable se crea el objeto; para empezar sin ninguno, escriba `= NULL`.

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

## Clases

Esta versión admite clases, atributos y métodos con acceso explícito `PUBLIC`, `PROTECTED` o `PRIVATE`, constructores públicos, herencia simple, interfaces (`INTF` y `IMPL`), métodos virtuales sobrescritos y objetos creados con `NEW`. También admite arrays locales y parámetros de clase o interfaz, de una o dos dimensiones (no campos de array). Consulte [clases y callbacks de instancia](objects.md).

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

- **Creación.** Solo `NEW Person()` crea un objeto. `Person $VR_P;` empieza como `NULL`, a diferencia de un `LIVE STRUCT`. Los atributos empiezan con el valor predeterminado de su tipo, y los que contienen referencias comienzan como `NULL`.
- **Referencias.** Una asignación, un argumento y `ret` comparten el objeto. `==` y `!=` comparan la identidad, no los atributos.
- **`NULL`.** Leer o escribir un atributo de `NULL` detiene el programa con el código de salida 2 y la línea.
- **Memoria.** Se recolecta un objeto al que el programa ya no puede acceder, incluidos los ciclos. Los objetos y las instancias de `LIVE STRUCT` comparten un límite de 1 GiB.

Una clase también puede tener métodos, que son funciones escritas dentro de ella, y constructores, que tienen el nombre de la clase y ningún tipo de retorno:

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

- **`this`** es el objeto de la llamada, solo dentro de un método o constructor. Un atributo se escribe siempre como `this.$VR_X` y otro método como `this.Fcc_X()`. No se puede asignar a `this`.
- **Llamadas.** Se admiten llamadas encadenadas y sobre objetos temporales. Para acceder a los campos de un objeto temporal, almacénelo primero en una variable. Llamar a un método de `NULL` detiene el programa con el código de salida 2 y la línea.
- **Constructor.** `NEW` crea el objeto con los valores predeterminados y después ejecuta el constructor. Una clase sin constructor no recibe argumentos.

`EXTENDS` nombra la base de una clase. La clase derivada tiene los atributos y métodos de la base y añade los suyos:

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

- **Base.** Una clase tiene una base, declarada antes que ella, en el mismo archivo o en uno que importe. La base puede tener su propia base.
- **Nombres.** Una clase derivada no puede volver a declarar un atributo heredado ni sobrescribir un método que no esté marcado como `VIRT` o `ABSTRACT`.
- **Compatibilidad.** Se admite un objeto de la clase derivada donde se espera uno de una clase antecesora, sin copia. Se rechaza lo contrario, y `REF` requiere la misma clase.
- **`SUPER(...)`** ejecuta el constructor de la base, como primera instrucción del constructor. Puede omitirse cuando la base no necesita argumentos.

`VIRT` marca un método que una clase derivada puede sobrescribir con `OVRD`. El objeto decide qué versión se ejecuta, no el tipo de la variable:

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

- **`OVRD`** es obligatorio, con los mismos parámetros y tipo de retorno. El método se puede sobrescribir de nuevo en clases derivadas, salvo si es `OVRD FINAL`.
- **`ABSTRACT`.** Un método abstracto no tiene cuerpo y solo existe en una `ABSTRACT CLASS`, que `NEW` rechaza. Una clase que no es abstracta necesita una versión de cada método abstracto.
- **`FINAL CLASS`** no puede ser una base.
- **`SUPER.Fcc_NAME()`** llama a la versión de la base en cualquier método o constructor de la clase derivada.
- **Constructores.** Un método virtual llamado en el constructor de la base ya ejecuta la versión del objeto. Los atributos de la clase derivada conservan allí sus valores predeterminados.

Escriba `CLASS`, `EXTENDS`, `PUBLIC`, `NEW`, `SUPER` y `::ECLASS` en mayúsculas. Los atributos y métodos requieren un modificador explícito (`PUBLIC`, `PROTECTED` o `PRIVATE`); los constructores requieren `PUBLIC`. Un atributo admite los tipos de los campos de `STRUCT`: `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `ENUM`, `STRUCT`, `LIVE STRUCT` o una clase, incluso una declarada más adelante; también admite `Vector`, `Matrix`, `Complex`, `BigInt` y `BigRat`. Un atributo no tiene un valor inicial y no es un array. Se permite la sobrecarga de métodos comunes y constructores por número de argumentos, no por tipo con el mismo número. `CLASS`, `ECLASS`, `PUBLIC` y `NEW` son palabras reservadas. Consulte los contratos originales de [POO-01](../POO-01.md), [POO-02](../POO-02.md), [POO-03](../POO-03.md), [POO-04](../POO-04.md), [POO-05](../POO-05.md), [POO-06](../POO-06.md), [POO-07](../POO-07.md), [POO-08](../POO-08.md), [POO-09](../POO-09.md), [POO-10](../POO-10.md), [POO-11](../POO-11.md), [POO-12](../POO-12.md), [POO-13](../POO-13.md) y [POO-15–18](../POO-15-18.md).

## Tratamiento de errores

`TRY` ejecuta un bloque. Si ocurre un error, el resto del bloque no se ejecuta y el programa continúa en `CATCH`. Sin error, `CATCH` se omite.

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

| Campo | Contenido |
|---|---|
| `$VR_E.$VR_MESSAGE` | El mensaje, en el idioma del programa en ejecución |
| `$VR_E.$VR_LINE` | La línea del código fuente donde ocurrió el error |
| `$VR_E.$VR_CODE` | El identificador del [mensaje](errors.md), igual en los siete idiomas. Vacío en `THROW` |

`THROW` crea un error con un texto del programa. Fuera de `TRY`, un error o un `THROW` termina el programa con el código de salida 2.

`TRY` captura los errores del lenguaje: división de `Int` por cero, desbordamiento de `Int`, índice fuera de un array, `List`, `Matrix` o `Vector`, clave ausente en `Map`, colección modificada durante `FOREACH`, conversión o entrada de `Scn` no válida, uso de `NULL` y tamaño de array no válido. El error también puede venir de una función llamada en el bloque, incluso a través de AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY o `Fcc_SORT`.

**Todavía terminan el programa, incluso dentro de `TRY`:** los errores de las bibliotecas (como AKMATH, AKTRIX, AKFILE y AKDB), la falta de memoria, los límites de memoria, `ASSERT` y el underflow en una función protegida por AKSOLVER.

Lo que el bloque ya cambió permanece cambiado, y los archivos abiertos siguen abiertos. `ret`, `BREAK` y `CONTINUE` pueden salir de `TRY` y de `CATCH`. Un `TRY` puede estar dentro de otro, y un error dentro de `CATCH` pasa al `TRY` exterior.

`Error` solo es un tipo después de `CATCH`. Dos `CATCH` de la misma función pueden usar el mismo nombre de variable, si uno no está dentro del otro. Un programa que ya usa `TRY`, `CATCH`, `THROW` o `Error` como nombre sigue compilando.

## Comprobaciones

`ASSERT condition, "message";` detiene el programa con el código de salida 2 cuando la condición es falsa. El mensaje es un texto literal.

## Más de un archivo

`IMPORT "file.akdl";` incorpora las funciones y los tipos de otro archivo. `IMPORT_LIB "file.akdl";` incorpora una biblioteca, que es un archivo cuyas funciones están dentro de `LIB NAME :: … ::ELIB`. La ruta es relativa al archivo que importa. Cada archivo importa directamente lo que utiliza, sin ciclos. Hay una biblioteca completa en [applications/custom-library](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` también declara funciones de una biblioteca `.so` compilada: consulte [examples/nativa.akdl](../../examples/nativa.akdl).

## Memoria

Los textos, las matrices y otros objetos se liberan automáticamente. Cierre los archivos con `Fcc_CLOSE` y las conexiones con `Fcc_DBCLOSE` o `Fcc_NETCLOSE`.

## Códigos de salida de un programa

| Código | Significado |
|---|---|
| El valor de `ret` en `Fcc_MAIN` | Fin normal |
| 2 | Error de ejecución: el mensaje y la línea del código fuente se escriben en la salida de error estándar |
