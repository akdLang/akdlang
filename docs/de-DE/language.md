# Sprachreferenz

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang ist eine kompilierte, statisch typisierte Sprache, die prozedurale und objektorientierte Programmierung unterstützt. Groß- und Kleinschreibung werden unterschieden. Quelldateien sind UTF-8-kodiert und besitzen ausschließlich die Erweiterung `.akdl`. Benennen Sie alte Quelldateien um und aktualisieren Sie die Importe, bevor Sie erneut kompilieren.

## Aufbau einer Datei

In dieser Reihenfolge: `CALL_LIB`, `IMPORT` und `IMPORT_LIB`; anschließend `DEFINITION`, `ENUM`, `STRUCT`, `CLASS` und `FBACK`; dann die Funktionen. `Int Fcc_MAIN()` hat keine Parameter und ist der Startpunkt des Programms.

Kommentare werden als `// to the end of the line` (bis zum Zeilenende) oder `/* in a block */` (in einem Block) geschrieben. Blockkommentare lassen sich nicht verschachteln.

## Typen

| Typ | Inhalt |
|---|---|
| `Int` | Vorzeichenbehaftete 64-Bit-Ganzzahl. Ein Überlauf beendet das Programm |
| `Double`, `Float` | IEEE 754 mit 64 bzw. 32 Bit |
| `Bool` | `TRUE` oder `FALSE`. `Psh` zeigt 1 oder 0 an |
| `Byte` | 0 bis 255 |
| `Char` | Ein Unicode-Zeichen, z. B. `'ç'` |
| `Str`, `String` | UTF-8-Text. Beide Schreibweisen bezeichnen denselben Typ und unterstützen dieselben Konvertierungen. |
| `List<Typ>` | Wachsende Liste mit Elementen eines Typs. Siehe [Listen](#listen) |
| `Map<Schlüssel, Wert>` | Ein Wert für jeden Schlüssel. Siehe [Maps](#maps) |
| `Vector`, `Matrix` | `Double`-Elemente, bis zu 8192 |
| `File`, `Complex`, `BigInt`, `BigRat` und andere | Werden von den Bibliotheken erzeugt |

Literale: `42`, `0xFF`, `0b1010`, `3.14`, `1.2e-3`, `"text"`, `'c'`, `TRUE`, `FALSE`, `NULL`, `PI` und `E`. Verwenden Sie in Texten `\n`, `\t`, `\"` und `\\`; `\L` nach `Psh` beendet die Zeile.

Konvertierungen erfolgen mit dem Typnamen: `Int(3.0)`, `Double("2.5")`, `Str(7)`, `Byte(255)`. Eine Konvertierung, deren Ergebnis nicht in den Zieltyp passt, beendet das Programm. **Das Speichern eines `Double` in einem `Int` schneidet den Nachkommaanteil ohne Warnung ab**: `Int $VR_X = 2.7;` speichert 2.

`CONST` weist einem Literal innerhalb einer Funktion einen Namen zu. `DEFINITION` gibt einem Typ einen weiteren Namen.

## Lokale Deklarationen

Eine lokale skalare Deklaration innerhalb einer Funktion kann mehrere Namen desselben Typs einführen. Jeder Name kann einen eigenen Initialisierungsausdruck haben; die Namen werden von links nach rechts deklariert und initialisiert. Wenn eine Initialisierung fehlt, gilt genau derselbe Standardwert wie bei einer Einzeldeklaration.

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

Die Grammatik für eine lokale skalare Deklaration lautet
`Type Name [= expression] {, Name [= expression]} ;`.
Der Typ wird einmal angegeben. Ein Verweis auf einen weiter rechts stehenden Namen wird abgewiesen, sofern dieser Name nicht bereits unabhängig deklariert wurde. Ein doppelter Name oder ein abschließendes Komma ist ein Fehler. Kommas in einem Funktionsaufruf, einer Zeichenkette oder einem anderen Ausdruck trennen keine Deklarationen.

Diese Form akzeptiert `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`,
`Str`, `Complex`, `BigInt`, `BigRat`, Aufzählungstypen und Aliasnamen für diese Typen.
Arrays, `Vector`, `Matrix`, `CONST`, Felder und Instanzen von `STRUCT` und `LIVE STRUCT`, Handles für Datei- und Bibliotheksressourcen sowie `FOR`-Köpfe behalten ihre einzelne Deklarationssyntax. Funktionsparameter bleiben unverändert.

## Namen

| Präfix | Verwendung |
|---|---|
| `Fcc_` | Funktionen |
| `$VR_` | Variablen, Arrays und Felder |
| `$VT_` | `Matrix` und `Vector`, in Großbuchstaben |

## Operatoren

In absteigender Priorität:

| Operatoren | Bedeutung |
|---|---|
| `!` `-` | Negation, negatives Vorzeichen |
| `*` `/` `%` | Produkt, Division, Rest |
| `+` `-` | Summe, Differenz. `+` verbindet auch zwei `Str` |
| `<` `<=` `>` `>=` | Ordnung |
| `==` `!=` | Gleichheit |
| `&&` | Und |
| <code>&#124;&#124;</code> | Oder |

`=`, `+=`, `-=`, `*=`, `/=`, `%=`, `++` und `--` sind Anweisungen, keine Ausdrücke. **Die Division zweier `Int` ergibt einen `Int`**: `7/2` ergibt 3 und `7/2.0` ergibt 3.5. Eine Division von `Int` durch null beendet das Programm.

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

## Verzweigungen und Schleifen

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

`SWITCH` akzeptiert `Int`, `Char` und `ENUM`. Ein Fall geht nie unmittelbar in den nächsten über.

## Funktionen

**Inkompatible Änderung.** Ersetzen Sie das alte Rückgabeschlüsselwort `VOID` durch `Void` in Funktionen, Methoden, Schnittstellen und `FBACK`-Signaturen. Vorhandene Zeichenkettenliterale und Kommentare müssen nicht geändert werden.

Eine Funktion gibt mit `ret` einen Wert zurück. `Void` kennzeichnet eine Funktion ohne Rückgabewert. Argumente sind Kopien; `REF` in der Deklaration und beim Aufruf erlaubt es der Funktion, die Variable zu ändern. Ein vollständiges Array wird immer gemeinsam genutzt.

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

`FBACK` deklariert die Signatur einer Funktion, die von einer anderen Funktion entgegengenommen wird:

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

`Int $VR_A[10];` und `Double $VR_T[3][4];` enthalten Zahlen in einer bzw. zwei Dimensionen, beginnend bei Index 0. Die Größe kann ein `Int`-Ausdruck sein. Ein Index außerhalb des Arrays beendet das Programm. Klassen- und Schnittstellenarrays sind als lokale Variablen und Parameter ebenfalls ein- oder zweidimensional, jedoch nicht als Felder zulässig.

## Listen

`List<Typ>` enthält Elemente eines einzigen Typs und wächst nach Bedarf. Der Typ kann `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, ein `ENUM`, eine `CLASS`, eine Schnittstelle oder eine `LIVE STRUCT` sein. Eine Deklaration ohne Wert erzeugt eine leere Liste.

| Verwendung | Wirkung |
|---|---|
| `$VR_L[i]` | Das Element, ab 0. Ein Index außerhalb der Liste beendet das Programm |
| `$VR_L.Fcc_ADD(x)` | Fügt am Ende an |
| `$VR_L.Fcc_INSERT(i, x)` | Fügt vor Position `i` ein. `i` darf die Länge der Liste sein |
| `$VR_L.Fcc_REMOVE(i)` | Entfernt das Element und gibt es zurück |
| `$VR_L.Fcc_CLEAR()` | Leert die Liste |
| `$VR_L.Fcc_LEN()` | Anzahl der Elemente |
| `$VR_L.Fcc_FIND(x)` | Position des ersten Elements, das gleich `x` ist, oder -1 |
| `$VR_L.Fcc_SORT()` | Sortiert Zahlen, `Byte`, `Char` und `Str` aufsteigend |
| `$VR_L.Fcc_SORT(Fcc_F)` | Sortiert mit einer Funktion `Int(Typ, Typ)`: negativ, wenn das erste Argument zuerst kommt, 0, wenn die Reihenfolge egal ist |
| `$VR_L.Fcc_COPY()` | Eine andere Liste mit denselben Elementen |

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

Eine Zuweisung teilt die Liste, wie bei Objekten. `Fcc_COPY` erzeugt eine neue; die Objekte darin bleiben geteilt.

Die Sortierung ist stabil: Gleiche Elemente behalten ihre Reihenfolge. `Str` folgt den Unicode-Codepunkten, nicht dem Alphabet einer Sprache, und `NaN` steht am Ende. Während `Fcc_SORT` darf die Vergleichsfunktion dieselbe Liste nicht verwenden.

Eine Liste kann Variable, Parameter, Rückgabewert, Attribut einer `CLASS` und Feld einer `STRUCT` sein. Listen können nicht verglichen oder als Ganzes ausgegeben werden und keine anderen Listen, `STRUCT`, `Matrix` oder Bibliotheksobjekte enthalten. `REF` akzeptiert die Liste, aber kein Element.

`List` ist nur vor `<` ein Wort der Sprache. Ein Programm, das bereits einen Typ mit diesem Namen hat, lässt sich weiterhin kompilieren.

## Maps

`Map<Schlüssel, Wert>` speichert einen Wert für jeden Schlüssel. Der Schlüssel kann `Str`, `Int`, `Char`, `Byte`, `Bool` oder ein `ENUM` sein. Für den Wert gelten dieselben Typen wie für die Elemente einer [Liste](#listen). Eine Deklaration ohne Wert erzeugt eine leere Map.

| Verwendung | Wirkung |
|---|---|
| `$VR_M[k]` | Der Wert des Schlüssels. Ein fehlender Schlüssel beendet das Programm, auch bei `+=` und `++` |
| `$VR_M[k] = x` | Ersetzt den Wert oder fügt den Schlüssel hinzu, wenn er fehlt |
| `$VR_M.Fcc_HAS(k)` | Ob der Schlüssel vorhanden ist |
| `$VR_M.Fcc_REMOVE(k)` | Entfernt den Schlüssel und gibt seinen Wert zurück. Ein fehlender Schlüssel beendet das Programm |
| `$VR_M.Fcc_CLEAR()` | Leert die Map |
| `$VR_M.Fcc_LEN()` | Anzahl der Schlüssel |
| `$VR_M.Fcc_KEYS()` | `List` mit den Schlüsseln |
| `$VR_M.Fcc_COPY()` | Eine weitere Map mit denselben Schlüsseln und Werten |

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

Die Schlüssel behalten die Reihenfolge, in der sie eingefügt wurden. Das Ersetzen eines Werts ändert sie nicht; ein entfernter und erneut eingefügter Schlüssel steht am Ende.

Wie bei Listen teilt eine Zuweisung die Map, `REF` akzeptiert die Map, aber kein Element, und eine Map kann Variable, Parameter, Rückgabewert, Attribut einer `CLASS` und Feld eines `STRUCT` sein. Maps lassen sich nicht vergleichen oder als Ganzes ausgeben und können keine Listen oder anderen Maps enthalten.

## Durchlaufen mit FOREACH

`FOREACH Typ $VR_X IN sammlung :: ... ::EFOREACH` durchläuft der Reihe nach jedes Element einer `List` oder jeden Schlüssel einer `Map`. Die Sammlung wird einmal ausgewertet. `BREAK` und `CONTINUE` wirken wie in den anderen Schleifen.

Die Variable erhält eine Kopie des Elements, mit den Umwandlungen einer Zuweisung, und gilt in der ganzen Funktion. Ein weiteres `FOREACH` mit demselben Typ darf den Namen wiederverwenden, wenn es nicht innerhalb des ersten steht.

Werden der Sammlung während der Schleife Elemente hinzugefügt oder entnommen, endet das Programm beim nächsten Durchgang. Werte zu ersetzen ist erlaubt. Um beim Durchlaufen Schlüssel zu entfernen, verwenden Sie `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`.

`FOREACH` akzeptiert keine Arrays. `Map`, `FOREACH` und `IN` sind nicht reserviert: Ein Programm, das diese Namen bereits verwendet, lässt sich weiterhin kompilieren.

## Strukturen

Eine Variable eines `STRUCT` ist ein Wert: Eine Zuweisung kopiert ihn. Eine Variable eines `LIVE STRUCT` ist eine Referenz: Eine Zuweisung teilt dasselbe Objekt. Bei der Deklaration der Variablen wird das Objekt erzeugt; um ohne Objekt zu beginnen, schreiben Sie `= NULL`.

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

## Klassen

Diese Version unterstützt Klassen mit Attributen, Methoden und Konstruktoren, Einfachvererbung, dynamische Methodenbindung, Schnittstellen und mit `NEW` erzeugte Objekte. Attribute und Methoden werden explizit mit `PUBLIC`, `PROTECTED` oder `PRIVATE` deklariert; Konstruktoren müssen `PUBLIC` sein. Schnittstellen werden mit `INTF` und `::EINTF` deklariert; Klassen implementieren Schnittstellen mit `IMPL`. Gewöhnliche Methoden und Konstruktoren können nach Anzahl der Argumente überladen werden, nicht allein nach Parametertyp bei gleicher Argumentzahl. Siehe [Klassen und Instanz-Callbacks](objects.md) und die nachfolgenden Klassenbeispiele.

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

- **Erzeugung.** Nur `NEW Person()` erstellt ein Objekt. `Person $VR_P;` beginnt, anders als ein `LIVE STRUCT`, als `NULL`. Die Attribute beginnen mit dem Standardwert ihres Typs; Attribute, die Referenzen enthalten, beginnen mit `NULL`.
- **Referenzen.** Eine Zuweisung, ein Argument und `ret` teilen das Objekt. `==` und `!=` vergleichen die Identität, nicht die Attribute.
- **`NULL`.** Das Lesen oder Schreiben eines Attributs von `NULL` beendet das Programm mit Exitcode 2 und Zeilenangabe.
- **Speicher.** Nicht mehr erreichbare Objekte werden einschließlich zyklischer Referenzen freigegeben. Objekte und `LIVE STRUCT`-Instanzen teilen ein Limit von 1 GiB.

Eine Klasse kann auch Methoden (in der Klasse geschriebene Funktionen) und öffentliche Konstruktoren besitzen, die denselben Namen wie die Klasse und keinen Rückgabetyp haben:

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

- **`this`** ist das Objekt des Aufrufs, ausschließlich innerhalb einer Methode oder eines Konstruktors. Ein Attribut wird immer als `this.$VR_X` geschrieben, eine andere Methode als `this.Fcc_X()`. `this` kann nicht zugewiesen werden.
- **Aufrufe.** Methoden können auch bei temporären Objekten und in Aufrufketten verwendet werden; für den Zugriff auf Felder temporärer Objekte muss das Objekt zuvor einer Variablen zugewiesen werden. Der Aufruf einer Methode von `NULL` beendet das Programm mit Exitcode 2 und Zeilenangabe.
- **Konstruktor.** `NEW` erzeugt das Objekt mit den Standardwerten und führt dann den Konstruktor aus. Eine Klasse ohne Konstruktor akzeptiert keine Argumente.

`EXTENDS` bezeichnet die Basisklasse einer Klasse. Die abgeleitete Klasse übernimmt Attribute und Methoden der Basisklasse und fügt eigene hinzu:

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

- **Basis.** Eine Klasse besitzt höchstens eine Basisklasse, die vor ihr in derselben Datei oder in einer importierten Datei deklariert ist. Die Basisklasse kann ihrerseits eine Basis besitzen.
- **Namen.** Eine abgeleitete Klasse kann weder den Namen eines geerbten Attributs noch den einer Methode ohne `VIRT` oder `ABSTRACT` wiederholen.
- **Kompatibilität.** Ein Objekt der abgeleiteten Klasse wird ohne Kopie akzeptiert, wenn ein Objekt einer ihrer Vorgängerklassen erwartet wird. Die umgekehrte Richtung wird abgelehnt, und `REF` verlangt dieselbe Klasse.
- **`SUPER(...)`** führt den Konstruktor der Basisklasse als erste Anweisung des Konstruktors aus. Er kann entfallen, wenn die Basisklasse keine Argumente benötigt.

`VIRT` kennzeichnet eine Methode, die eine abgeleitete Klasse mit `OVRD` überschreiben kann. Das Objekt bestimmt, welche Version ausgeführt wird, nicht der Variablentyp:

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

- **`OVRD`** ist obligatorisch, mit identischen Parametern und identischem Rückgabetyp. Die Methode kann in weiteren Ableitungen erneut überschrieben werden, es sei denn, sie ist `OVRD FINAL`.
- **`ABSTRACT`.** Eine abstrakte Methode besitzt keinen Rumpf und existiert nur in einer `ABSTRACT CLASS`, die `NEW` nicht instanziieren kann. Eine nicht abstrakte Klasse benötigt eine Implementierung jeder abstrakten Methode.
- **`FINAL CLASS`** kann keine Basisklasse sein.
- **`SUPER.Fcc_NAME()`** ruft die Version der Basisklasse in jeder Methode oder jedem Konstruktor der abgeleiteten Klasse auf.
- **Konstruktoren.** Eine virtuelle Methode, die im Konstruktor der Basisklasse aufgerufen wird, führt bereits die Version des tatsächlichen Objekts aus. Die Attribute der abgeleiteten Klasse haben zu diesem Zeitpunkt noch ihre Standardwerte.

Schreiben Sie `CLASS`, `EXTENDS`, `PUBLIC`, `PROTECTED`, `PRIVATE`, `NEW`, `SUPER` und `::ECLASS` in Großbuchstaben. Jedes Attribut und jede Methode benötigt einen expliziten Zugriffsmodifikator; Konstruktoren erfordern `PUBLIC`. Attribute können die Typen `Int`, `Float`, `Double`, `Bool`, `Byte`, `Char`, `Str`, `ENUM`, `STRUCT`, `LIVE STRUCT`, Klassen oder die wissenschaftlichen Typen `Vector`, `Matrix`, `Complex`, `BigInt` und `BigRat` besitzen. Klassen- und Schnittstellenarrays mit einer oder zwei Dimensionen werden als lokale Variablen und Parameter unterstützt, nicht als Felder. `CLASS`, `ECLASS`, `PUBLIC` und `NEW` sind reservierte Wörter. Siehe [Klassen und Instanz-Callbacks](objects.md); die ursprünglichen Verträge stehen in [POO-01](../POO-01.md), [POO-02](../POO-02.md), [POO-03](../POO-03.md), [POO-04](../POO-04.md), [POO-05](../POO-05.md), [POO-06](../POO-06.md), [POO-07](../POO-07.md), [POO-08](../POO-08.md), [POO-09](../POO-09.md), [POO-10](../POO-10.md), [POO-11](../POO-11.md), [POO-12](../POO-12.md), [POO-13](../POO-13.md) und [POO-15–18](../POO-15-18.md) zur Verfügung.

## Fehlerbehandlung

`TRY` führt einen Block aus. Tritt ein Fehler auf, wird der Rest des Blocks nicht ausgeführt und das Programm fährt in `CATCH` fort. Ohne Fehler wird `CATCH` übersprungen.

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

| Feld | Inhalt |
|---|---|
| `$VR_E.$VR_MESSAGE` | Die Meldung in der Sprache des laufenden Programms |
| `$VR_E.$VR_LINE` | Die Quellzeile, in der der Fehler auftrat |
| `$VR_E.$VR_CODE` | Die Kennung der [Meldung](errors.md), in allen sieben Sprachen gleich. Bei `THROW` leer |

`THROW` erzeugt einen Fehler mit einem Text des Programms. Außerhalb von `TRY` beendet ein Fehler oder ein `THROW` das Programm mit Exitcode 2.

`TRY` fängt die Fehler der Sprache ab: `Int`-Division durch null, `Int`-Überlauf, Index außerhalb von Array, `List`, `Matrix` oder `Vector`, fehlender Schlüssel in einer `Map`, während `FOREACH` geänderte Sammlung, ungültige Umwandlung oder `Scn`-Eingabe, Verwendung von `NULL` und ungültige Arraygröße. Der Fehler kann auch aus einer im Block aufgerufenen Funktion kommen, selbst über AKSOLVER, AKFLUX, AKOPT, AKODE, AKSIGNAL, AKQUALY oder `Fcc_SORT`.

**Diese beenden das Programm weiterhin, auch innerhalb von `TRY`:** Fehler der Bibliotheken (etwa AKMATH, AKTRIX, AKFILE und AKDB), Speichermangel, Speichergrenzen, `ASSERT` und Unterlauf in einer durch AKSOLVER geschützten Funktion.

Was der Block bereits geändert hat, bleibt geändert, und offene Dateien bleiben offen. `ret`, `BREAK` und `CONTINUE` können `TRY` und `CATCH` verlassen. Ein `TRY` kann in einem anderen stehen, und ein Fehler in `CATCH` geht an das äußere `TRY`.

`Error` ist nur nach `CATCH` ein Typ. Zwei `CATCH`-Blöcke einer Funktion können denselben Variablennamen verwenden, wenn keiner im anderen steht. Ein Programm, das `TRY`, `CATCH`, `THROW` oder `Error` bereits als Namen verwendet, lässt sich weiterhin kompilieren.

## Prüfungen

`ASSERT condition, "message";` beendet das Programm mit Exitcode 2, wenn die Bedingung falsch ist. Die Meldung ist ein Textliteral.

## Mehrere Dateien

`IMPORT "file.akdl";` bindet die Funktionen und Typen einer anderen Datei ein. `IMPORT_LIB "file.akdl";` bindet eine Bibliothek ein, d. h. eine Datei, deren Funktionen innerhalb von `LIB NAME :: … ::ELIB` stehen. Der Pfad ist relativ zur importierenden Datei. Jede Datei importiert direkt, was sie benötigt, ohne Zyklen. Eine vollständige Bibliothek steht in [applications/custom-library](../../applications/custom-library/boletim.akdl).

`IMPORT_LIB` deklariert auch Funktionen einer kompilierten `.so`-Bibliothek: siehe [examples/nativa.akdl](../../examples/nativa.akdl).

## Speicher

Texte, Matrizen und andere Objekte werden automatisch freigegeben. Schließen Sie Dateien mit `Fcc_CLOSE` und Verbindungen mit `Fcc_DBCLOSE` oder `Fcc_NETCLOSE`.

## Exitcodes eines Programms

| Code | Bedeutung |
|---|---|
| Der Wert von `ret` in `Fcc_MAIN` | Normales Ende |
| 2 | Ein Laufzeitfehler: Die Meldung und die Quellzeile gehen an die Standardfehlerausgabe |
