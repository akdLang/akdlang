# 语言参考

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang 是支持过程式编程的编译型静态类型语言，区分大小写。源文件采用 UTF-8 编码，并且只允许 `.akdl` 后缀。重新构建前，请重命名使用旧后缀的源文件并更新导入语句。

## 文件结构

按以下顺序编写：`CALL_LIB`、`IMPORT` 和 `IMPORT_LIB`；随后是 `DEFINITION`、`ENUM`、`STRUCT`、`CLASS` 和 `FBACK`；然后编写函数。`Int Fcc_MAIN()` 不接受参数，是程序的入口。

注释可以使用 `// to the end of the line` 表示单行注释，或者使用 `/* in a block */` 表示块注释。块注释不能嵌套。

## 类型

| 类型 | 内容 |
|---|---|
| `Int` | 64 位有符号整数。溢出时程序停止 |
| `Double`、`Float` | IEEE 754，分别使用 64 位和 32 位 |
| `Bool` | `TRUE` 或 `FALSE`。`Psh` 显示 1 或 0 |
| `Byte` | 0 至 255 |
| `Char` | 一个 Unicode 字符，例如 `'ç'` |
| `Str`、`String` | UTF-8 文本。两种写法表示同一类型，且支持同样的转换 |
| `List<类型>` | 可增长的列表，元素类型相同。参见[列表](#列表) |
| `Map<键, 值>` | 映射：每个键对应一个值。参见[映射](#映射) |
| `Vector`、`Matrix` | `Double` 元素，最多 8192 个 |
| `File`、`Complex`、`BigInt`、`BigRat` 等 | 由库创建 |

字面量：`42`、`0xFF`、`0b1010`、`3.14`、`1.2e-3`、`"text"`、`'c'`、`TRUE`、`FALSE`、`NULL`、`PI` 和 `E`。文本内使用 `\n`、`\t`、`\"` 和 `\\`；`Psh` 之后的 `\L` 用于换行。

使用类型名称进行类型转换：`Int(3.0)`、`Double("2.5")`、`Str(7)`、`Byte(255)`。无法容纳目标值的转换会停止程序。**将 `Double` 存入 `Int` 会直接丢弃小数部分，不发出警告**：`Int $VR_X = 2.7;` 存储 2。

`CONST` 在函数内部为字面量指定名称。`DEFINITION` 为类型提供另一个名称。

## 局部声明

函数内部的局部标量声明可以引入同一类型的多个名称。每个名称都可具有独立的初始化表达式；名称从左到右依次声明并初始化。省略初始化表达式时，其默认值与单独声明的默认值相同。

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

局部标量声明的语法为 `Type Name [= expression] {, Name [= expression]} ;`。
类型只书写一次。引用后面尚未单独声明的名称会被拒绝；名称重复或末尾多余的逗号都是错误。函数调用、字符串或其他表达式中的逗号不充当声明分隔符。

这种形式支持 `Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`Complex`、`BigInt`、`BigRat`、枚举及这些类型的别名。数组、`Vector`、`Matrix`、`CONST`、`STRUCT` 和 `LIVE STRUCT` 字段与实例、文件或库资源句柄及 `FOR` 循环头部仍使用各自的声明语法。函数参数保持不变。

## 命名

| 前缀 | 适用对象 |
|---|---|
| `Fcc_` | 函数 |
| `$VR_` | 变量、数组和字段 |
| `$VT_` | `Matrix` 和 `Vector`，使用大写 |

## 运算符

按从高到低的优先级排列：

| 运算符 | 含义 |
|---|---|
| `!` `-` | 逻辑非、取负 |
| `*` `/` `%` | 乘积、除法、余数 |
| `+` `-` | 加法、减法；`+` 也可连接两个 `Str` |
| `<` `<=` `>` `>=` | 大小比较 |
| `==` `!=` | 相等性比较 |
| `&&` | 逻辑与 |
| <code>&#124;&#124;</code> | 逻辑或 |

`=`、`+=`、`-=`、`*=`、`/=`、`%=`、`++` 和 `--` 是语句，而不是表达式。**两个 `Int` 相除的结果是 `Int`**：`7/2` 为 3，`7/2.0` 为 3.5。`Int` 除数为零时，程序停止。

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

## 分支与循环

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

`SWITCH` 接受 `Int`、`Char` 及 `ENUM`。一个 case 不会直接贯穿执行到下一个 case。

## 函数

**不兼容的变更。** 在函数、方法、接口及 `FBACK` 签名中，请将旧的返回类型关键字 `VOID` 替换为 `Void`。现有字符串字面量和注释不需要修改。

函数通过 `ret` 返回值。`Void` 用于不返回值的函数。参数通常按值复制；在声明和调用处同时使用 `REF`，允许函数修改变量。整个数组总是共享传递。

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

`FBACK` 声明作为另一个函数参数的函数签名形式：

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

## 数组

`Int $VR_A[10];` 和 `Double $VR_T[3][4];` 分别保存一维和二维数值，索引从 0 开始。大小可为 `Int` 表达式。索引越界会停止程序。

## 列表

`List<类型>` 保存同一类型的元素，并按需增长。类型可以是 `Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`ENUM`、`CLASS`、接口或 `LIVE STRUCT`。不带值的声明会创建空列表。

| 用法 | 作用 |
|---|---|
| `$VR_L[i]` | 元素，从 0 开始。索引超出列表时程序停止 |
| `$VR_L.Fcc_ADD(x)` | 添加到末尾 |
| `$VR_L.Fcc_INSERT(i, x)` | 插入到位置 `i` 之前。`i` 可以等于列表长度 |
| `$VR_L.Fcc_REMOVE(i)` | 移除元素并返回它 |
| `$VR_L.Fcc_CLEAR()` | 清空列表 |
| `$VR_L.Fcc_LEN()` | 元素数量 |
| `$VR_L.Fcc_FIND(x)` | 第一个等于 `x` 的元素的位置，没有则为 -1 |
| `$VR_L.Fcc_SORT()` | 将数字、`Byte`、`Char` 和 `Str` 按升序排序 |
| `$VR_L.Fcc_SORT(Fcc_F)` | 使用函数 `Int(类型, 类型)` 排序：第一个参数在前时为负，顺序无所谓时为 0 |
| `$VR_L.Fcc_COPY()` | 包含相同元素的另一个列表 |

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

赋值会共享列表，与对象相同。`Fcc_COPY` 创建另一个列表；其中的对象仍然共享。

排序是稳定的：相等的元素保持原来的顺序。`Str` 按 Unicode 码位而非某种语言的字母表排序，`NaN` 排在最后。`Fcc_SORT` 执行期间，比较函数不能使用同一个列表。

列表可以是变量、参数、返回值、`CLASS` 的属性和 `STRUCT` 的字段。列表不能比较，不能整体输出，也不能包含其他列表、`STRUCT`、`Matrix` 或库对象。`REF` 接受列表，但不接受元素。

`List` 仅在 `<` 之前才是语言的单词。已经有同名类型的程序仍可编译。

## 映射

`Map<键, 值>` 为每个键保存一个值。键可以是 `Str`、`Int`、`Char`、`Byte`、`Bool` 或 `ENUM`。值可使用与[列表](#列表)元素相同的类型。不带值的声明会创建空映射。

| 用法 | 作用 |
|---|---|
| `$VR_M[k]` | 键对应的值。键不存在时程序停止，`+=` 和 `++` 也是如此 |
| `$VR_M[k] = x` | 替换值；如果键不存在，则添加该键 |
| `$VR_M.Fcc_HAS(k)` | 键是否存在 |
| `$VR_M.Fcc_REMOVE(k)` | 移除键并返回其值。键不存在时程序停止 |
| `$VR_M.Fcc_CLEAR()` | 清空映射 |
| `$VR_M.Fcc_LEN()` | 键的数量 |
| `$VR_M.Fcc_KEYS()` | 包含所有键的 `List` |
| `$VR_M.Fcc_COPY()` | 具有相同键和值的另一个映射 |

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

键按插入顺序排列。替换值不会改变顺序；移除键后再次插入，该键会移到末尾。

与列表一样，赋值会共享映射；`REF` 接受映射，但不接受元素；映射可以是变量、参数、返回值、`CLASS` 属性和 `STRUCT` 字段。映射不能比较，不能整体输出，也不能包含列表或其他映射。

## 使用 FOREACH 遍历

`FOREACH 类型 $VR_X IN 集合 :: ... ::EFOREACH` 按顺序遍历 `List` 的每个元素或 `Map` 的每个键。集合只计算一次。`BREAK` 和 `CONTINUE` 的行为与其他循环相同。

变量接收元素的副本，并进行与赋值相同的转换，在整个函数内有效。类型相同的另一个 `FOREACH` 只要不在第一个的内部，就可以重用该名称。

循环期间向集合添加或移除元素会使程序在下一次迭代时停止。允许替换值。要在遍历时移除键，请使用 `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()`。

`FOREACH` 不接受数组。`Map`、`FOREACH` 和 `IN` 不是保留字：已经使用这些名称的程序仍可编译。

## 结构

`STRUCT` 变量具有值语义：赋值对其进行复制。`LIVE STRUCT` 变量具有引用语义：赋值会共享同一个对象。声明变量时创建对象；若要初始值为空，请写 `= NULL`。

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

## 类

面向对象功能支持类、属性、方法、构造函数、单继承、方法重写、通过 `NEW` 创建对象以及接口。使用 `PUBLIC`、`PROTECTED` 或 `PRIVATE` 显式声明成员的访问权限；构造函数必须为 `PUBLIC`。接口使用 `INTF` 和 `::EINTF` 声明，类使用 `IMPL` 声明所实现的接口。普通方法和构造函数的重载按参数个数区分，不支持参数个数相同而仅类型不同的重载。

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

- **创建。** 只有 `NEW Person()` 创建对象。`Person $VR_P;` 的初始值为 `NULL`，这与 `LIVE STRUCT` 不同。属性初始化为其对应类型的默认值，保存引用的属性初始值为 `NULL`。
- **引用。** 赋值、参数传递以及 `ret` 都共享对象。`==` 和 `!=` 比较对象标识，而非属性值。
- **`NULL`。** 读写 `NULL` 对象的属性会使程序停止，并报告退出码 2 及行号。
- **内存。** 程序已无法访问的对象将被回收，包括形成环的对象。对象与 `LIVE STRUCT` 实例共享 1 GiB 的限制。

类还可以具有方法（即在类内部编写的函数）以及构造函数；构造函数与类同名且没有返回类型：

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

- **`this`** 表示此次调用的对象，仅能在方法或构造函数内部使用。属性写作 `this.$VR_X`，其他方法写作 `this.Fcc_X()`。不能对 `this` 本身赋值。
- **调用。** 可从变量、`this` 和临时对象发起调用，也可进行方法链式调用（例如 `NEW Account("Ana", 0).Fcc_X()`、`$VR_A.Fcc_X().Fcc_Y()`）。访问临时对象的字段时须先将其赋给变量。调用 `NULL` 对象的方法会使程序停止，并报告退出码 2 及行号。
- **构造函数。** `NEW` 使用默认值创建对象，然后运行构造函数。没有构造函数的类不接受参数。

`EXTENDS` 指定类的基类。派生类具有基类的属性和方法，并添加自身的属性和方法：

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

- **基类。** 一个类有一个基类；基类须先声明，位于同一文件或已导入的文件中。基类也可以有自己的基类。
- **名称。** 派生类不能重复声明继承的属性，也不能重复声明未标记 `VIRT` 或 `ABSTRACT` 的方法名称。
- **兼容性。** 需要祖先类对象时可接受派生类对象，且不进行复制。反向不允许，`REF` 要求相同的类。
- **`SUPER(...)`** 运行基类的构造函数，且须作为派生类构造函数中的第一条语句。基类构造函数不需要参数时可以省略。

`VIRT` 标记派生类可以用 `OVRD` 重写的方法。实际运行哪个方法由对象决定，而不是由变量的声明类型决定：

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

- **`OVRD`** 为重写所必需，且参数及返回类型相同。该方法可以再次被更深层的派生类重写，除非标记为 `OVRD FINAL`。
- **`ABSTRACT`。** 抽象方法不具有方法体，只存在于 `ABSTRACT CLASS` 中；`NEW` 拒绝该类。非抽象类须实现每个抽象方法。
- **`FINAL CLASS`** 不能成为基类。
- **`SUPER.Fcc_NAME()`** 在派生类的任意方法或构造函数中调用基类的实现。
- **构造函数。** 在基类构造函数中调用虚方法时，会运行对象的实际方法版本。此时派生类的属性仍保留默认值。

使用大写书写 `CLASS`、`EXTENDS`、`PUBLIC`、`NEW`、`SUPER` 和 `::ECLASS`。属性和方法声明显式使用 `PUBLIC`、`PROTECTED` 或 `PRIVATE`，构造函数使用 `PUBLIC`。属性以 `STRUCT` 字段支持的类型为基础：`Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`ENUM`、`STRUCT`、`LIVE STRUCT` 或类（包括稍后声明的类），也支持科学类型 `Vector`、`Matrix`、`Complex`、`BigInt` 和 `BigRat`。局部变量和参数支持一维、二维的类或接口对象数组，但不支持将此类数组声明为对象字段。`CLASS`、`ECLASS`、`PUBLIC` 和 `NEW` 为保留关键字。葡萄牙语的原始技术合同位于 [POO-01](../POO-01.md)、[POO-02](../POO-02.md)、[POO-03](../POO-03.md)、[POO-05](../POO-05.md) 和 [POO-06](../POO-06.md)。进一步查阅[类与实例方法回调](objects.md)、[POO-04](../POO-04.md)、[POO-07](../POO-07.md)、[POO-08](../POO-08.md)、[POO-09](../POO-09.md)、[POO-10](../POO-10.md)、[POO-11](../POO-11.md)、[POO-12](../POO-12.md)、[POO-13](../POO-13.md)及[POO-15-18](../POO-15-18.md)，了解扩展后的面向对象功能。

## 错误处理

`TRY` 执行一个代码块。如果发生错误，代码块的其余部分不再执行，程序转到 `CATCH` 继续。没有错误时跳过 `CATCH`。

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

| 字段 | 内容 |
|---|---|
| `$VR_E.$VR_MESSAGE` | 消息，使用运行中程序的语言 |
| `$VR_E.$VR_LINE` | 发生错误的源代码行 |
| `$VR_E.$VR_CODE` | [消息](errors.md)的标识符，七种语言相同。`THROW` 时为空 |

`THROW` 用程序中的文本创建错误。在 `TRY` 之外，错误或 `THROW` 会以退出码 2 结束程序。

`TRY` 捕获语言本身的错误：`Int` 除以零、`Int` 溢出、数组、`List`、`Matrix` 或 `Vector` 的索引越界、`Map` 中不存在的键、`FOREACH` 期间更改集合、无效的转换或 `Scn` 输入、使用 `NULL` 以及无效的数组大小。错误也可以来自代码块中调用的函数，即使经由 AKSOLVER、AKFLUX、AKOPT、AKODE、AKSIGNAL、AKQUALY 或 `Fcc_SORT` 调用。

**以下情况即使在 `TRY` 中仍会结束程序：** 库的错误（如 AKMATH、AKTRIX、AKFILE 和 AKDB）、内存不足、内存限制、`ASSERT`，以及受 AKSOLVER 保护的函数中的下溢。

代码块已做的更改会保留，已打开的文件保持打开。`ret`、`BREAK` 和 `CONTINUE` 可以离开 `TRY` 和 `CATCH`。`TRY` 可以嵌套，`CATCH` 中的错误会传给外层的 `TRY`。

`Error` 只有在 `CATCH` 之后才是类型。同一函数的两个 `CATCH` 可以使用相同的变量名，只要其中一个不在另一个之内。已将 `TRY`、`CATCH`、`THROW` 或 `Error` 用作名称的程序仍可编译。

## 断言检查

当条件为假时，`ASSERT condition, "message";` 会停止程序，退出码为 2。消息为文本字面量。

## 多文件程序

`IMPORT "file.akdl";` 引入另一个文件中的函数与类型。`IMPORT_LIB "file.akdl";` 引入库，库文件中的函数位于 `LIB NAME :: … ::ELIB` 中。路径相对于执行导入的文件。每个文件直接导入其使用的内容，不允许循环导入。[applications/custom-library](../../applications/custom-library/boletim.akdl) 提供了完整的库示例。

`IMPORT_LIB` 也能够声明已编译 `.so` 库的函数；参阅 [examples/nativa.akdl](../../examples/nativa.akdl)。

## 内存

文本、矩阵及其他对象的内存会自动释放。请使用 `Fcc_CLOSE` 关闭文件，使用 `Fcc_DBCLOSE` 或 `Fcc_NETCLOSE` 关闭连接。

## 程序退出码

| 代码 | 含义 |
|---|---|
| `Fcc_MAIN` 中 `ret` 的值 | 正常结束 |
| 2 | 运行时错误：消息及源代码行号写入标准错误流 |
