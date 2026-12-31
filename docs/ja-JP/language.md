# 言語リファレンス

[🇺🇸 English](../en/language.md) · [🇧🇷 Português (Brasil)](../pt-BR/language.md) · [🇪🇸 Español](../es-ES/language.md) · [🇫🇷 Français](../fr-FR/language.md) · [🇩🇪 Deutsch](../de-DE/language.md) · [🇯🇵 日本語](../ja-JP/language.md) · [🇨🇳 简体中文](../zh-CN/language.md)

akdLang は手続き型の、コンパイルされる静的型付け言語です。大文字と小文字を区別します。ソースファイルの文字コードは UTF-8 で、拡張子は `.akdl` のみです。旧形式のソースファイルの名前を変更し、インポートを更新してから再ビルドしてください。

## ファイルの構成

`CALL_LIB`、`IMPORT`、`IMPORT_LIB`、次に `DEFINITION`、`ENUM`、`STRUCT`、`CLASS`、`FBACK`、最後に関数、という順序です。プログラムは引数を取らない `Int Fcc_MAIN()` から開始します。

コメントは `// to the end of the line`（行末まで）と `/* in a block */`（ブロック）です。ブロックコメントはネストできません。

## 型

| 型 | 内容 |
|---|---|
| `Int` | 64 ビット符号付き整数。オーバーフローするとプログラムは停止する |
| `Double`、`Float` | IEEE 754 の 64 ビットと 32 ビット |
| `Bool` | `TRUE` または `FALSE`。`Psh` は 1 または 0 を出力する |
| `Byte` | 0 から 255 |
| `Char` | `'ç'` など、1 つの Unicode 文字 |
| `Str`、`String` | UTF-8 テキスト。両方の表記が同じ型を表し、同じ型変換をサポートする |
| `List<型>` | 同じ型の要素を持ち、必要に応じて伸びるリスト。[リスト](#リスト)を参照 |
| `Map<キー, 値>` | キーごとに 1 つの値を持つマップ。[マップ](#マップ)を参照 |
| `Vector`、`Matrix` | `Double` 型の要素を最大 8192 個保持する |
| `File`、`Complex`、`BigInt`、`BigRat` など | ライブラリによって生成される |

リテラル：`42`、`0xFF`、`0b1010`、`3.14`、`1.2e-3`、`"text"`、`'c'`、`TRUE`、`FALSE`、`NULL`、`PI`、`E`。テキストでは `\n`、`\t`、`\"`、`\\` を使用します。`Psh` に続ける `\L` は改行です。

型の名前で変換します。例：`Int(3.0)`、`Double("2.5")`、`Str(7)`、`Byte(255)`。表現可能範囲外の変換を行うとプログラムが停止します。**`Double` を `Int` に格納すると、警告なしに小数部分が切り捨てられます。** `Int $VR_X = 2.7;` は 2 を格納します。

`CONST` は関数の内部でリテラルに名前を付けます。`DEFINITION` は型に別の名前を付けます。

## ローカル変数の宣言

関数内のローカルスカラー変数を宣言する際は、同じ型の複数の名前を指定できます。名前ごとに初期化式を記述でき、左から右へ順に宣言と初期化が行われます。初期化式を省略した場合は、個別に宣言した場合とまったく同じ既定値になります。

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

ローカルスカラー変数の宣言の文法は `Type Name [= expression] {, Name [= expression]} ;` です。
型は 1 回だけ記述します。後続の名前への参照は、その名前が別の宣言によって事前に宣言されていない限り拒否されます。名前の重複や末尾に余分なカンマがある場合はエラーです。関数呼び出し、文字列、その他の式内にあるカンマは、宣言を区切るものではありません。

この形式では `Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`Complex`、`BigInt`、`BigRat`、列挙型、およびそれらの型の別名を使用できます。
配列、`Vector`、`Matrix`、`CONST`、`STRUCT` と `LIVE STRUCT` のフィールドとインスタンス、ファイルまたはライブラリリソースのハンドル、`FOR` のヘッダーでは引き続き個別宣言の構文を使用します。関数パラメータは変更されません。

## 名前

| 接頭辞 | 用途 |
|---|---|
| `Fcc_` | 関数 |
| `$VR_` | 変数、配列、フィールド |
| `$VT_` | `Matrix` と `Vector`（大文字） |

## 演算子

適用される順序（優先度の高いものから低いもの）：

| 演算子 | 意味 |
|---|---|
| `!` `-` | 論理否定、符号反転 |
| `*` `/` `%` | 乗算、除算、剰余 |
| `+` `-` | 加算、減算。`+` は 2 つの `Str` の連結にも使う |
| `<` `<=` `>` `>=` | 大小比較 |
| `==` `!=` | 等値比較 |
| `&&` | 論理積 |
| <code>&#124;&#124;</code> | 論理和 |

`=`、`+=`、`-=`、`*=`、`/=`、`%=`、`++`、`--` は式ではなく文です。**2 つの `Int` の除算の結果は `Int` です。** `7/2` は 3、`7/2.0` は 3.5 です。`Int` をゼロで除算するとプログラムは停止します。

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

## 条件分岐とループ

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

`SWITCH` は `Int`、`Char`、`ENUM` を受け付けます。あるケースから次のケースへ自動的に処理が移ることはありません。

## 関数

**互換性を損なう変更。** 関数、メソッド、インターフェース、`FBACK` のシグネチャーで旧形式の戻り値キーワード `VOID` を `Void` に置き換えてください。既存の文字列リテラルやコメントの変更は不要です。

関数は `ret` で値を返します。値を返さない関数には `Void` を指定します。引数はコピーされますが、宣言と呼び出しの両方で `REF` を使用すると関数から変数を変更できます。配列全体は常に共有されます。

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

`FBACK` は、別の関数が受け取る関数の形式を宣言します。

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

## 配列

`Int $VR_A[10];` と `Double $VR_T[3][4];` は、添字 0 から始まる 1 次元または 2 次元の数値配列です。サイズには `Int` の式を使用できます。配列の範囲外の添字を指定すると、プログラムは停止します。

## リスト

`List<型>` は 1 つの型の要素を保持し、必要に応じて伸びます。型には `Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`ENUM`、`CLASS`、インターフェース、`LIVE STRUCT` を指定できます。値のない宣言は空のリストを作成します。

| 書き方 | 動作 |
|---|---|
| `$VR_L[i]` | 0 から始まる要素。範囲外のインデックスではプログラムが停止する |
| `$VR_L.Fcc_ADD(x)` | 末尾に追加する |
| `$VR_L.Fcc_INSERT(i, x)` | 位置 `i` の前に挿入する。`i` にはリストの長さも指定できる |
| `$VR_L.Fcc_REMOVE(i)` | 要素を取り除いて返す |
| `$VR_L.Fcc_CLEAR()` | リストを空にする |
| `$VR_L.Fcc_LEN()` | 要素数 |
| `$VR_L.Fcc_FIND(x)` | `x` と等しい最初の要素の位置。なければ -1 |
| `$VR_L.Fcc_SORT()` | 数値、`Byte`、`Char`、`Str` を昇順に並べ替える |
| `$VR_L.Fcc_SORT(Fcc_F)` | 関数 `Int(型, 型)` で並べ替える。最初の引数が先なら負、どちらでもよければ 0 |
| `$VR_L.Fcc_COPY()` | 同じ要素を持つ別のリスト |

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

代入ではオブジェクトと同様にリストが共有されます。`Fcc_COPY` は別のリストを作成しますが、中のオブジェクトは共有されたままです。

並べ替えは安定です。等しい要素は元の順序を保ちます。`Str` は言語のアルファベットではなく Unicode のコード順に従い、`NaN` は最後になります。`Fcc_SORT` の実行中、比較関数は同じリストを使用できません。

リストは変数、引数、戻り値、`CLASS` の属性、`STRUCT` のフィールドにできます。リスト同士の比較、リスト全体の出力はできず、別のリスト、`STRUCT`、`Matrix`、ライブラリのオブジェクトを要素にすることもできません。`REF` はリストを受け付けますが、要素は受け付けません。

`List` は `<` の前でのみ言語の単語になります。すでにこの名前の型を持つプログラムも引き続きコンパイルできます。

## マップ

`Map<キー, 値>` はキーごとに 1 つの値を保持します。キーには `Str`、`Int`、`Char`、`Byte`、`Bool`、`ENUM` を使用できます。値には[リスト](#リスト)の要素と同じ型を使用できます。値なしで宣言すると空のマップが作成されます。

| 使い方 | 効果 |
|---|---|
| `$VR_M[k]` | キーの値。キーがない場合はプログラムが停止します。`+=` と `++` も同様です |
| `$VR_M[k] = x` | 値を置き換えます。キーがなければ追加します |
| `$VR_M.Fcc_HAS(k)` | キーが存在するかどうか |
| `$VR_M.Fcc_REMOVE(k)` | キーを取り除き、その値を返します。キーがない場合はプログラムが停止します |
| `$VR_M.Fcc_CLEAR()` | マップを空にします |
| `$VR_M.Fcc_LEN()` | キーの数 |
| `$VR_M.Fcc_KEYS()` | キーの `List` |
| `$VR_M.Fcc_COPY()` | 同じキーと値を持つ別のマップ |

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

キーは挿入した順に並びます。値を置き換えても順序は変わりません。取り除いたキーを再び挿入すると末尾に移ります。

リストと同じく、代入ではマップが共有されます。`REF` はマップを受け付けますが、要素は受け付けません。マップは変数、パラメータ、戻り値、`CLASS` の属性、`STRUCT` のフィールドに使用できます。マップの比較と全体の出力はできず、リストや他のマップを値にすることもできません。

## FOREACH による反復

`FOREACH 型 $VR_X IN コレクション :: ... ::EFOREACH` は、`List` の各要素または `Map` の各キーを順に処理します。コレクションは 1 回だけ評価されます。`BREAK` と `CONTINUE` は他のループと同じように動作します。

変数には要素のコピーが代入と同じ変換を経て入り、関数全体で有効です。同じ型の別の `FOREACH` は、最初の `FOREACH` の内側でなければ同じ名前を再利用できます。

ループ中にコレクションの要素を追加または削除すると、次の反復でプログラムが停止します。値の置き換えは可能です。反復しながらキーを取り除くには `FOREACH Str $VR_K IN $VR_M.Fcc_KEYS()` を使用してください。

`FOREACH` は配列を受け付けません。`Map`、`FOREACH`、`IN` は予約語ではないため、これらの名前をすでに使っているプログラムも引き続きコンパイルできます。

## 構造体

`STRUCT` の変数は値です。代入するとコピーされます。`LIVE STRUCT` の変数は参照です。代入すると同じオブジェクトを共有します。変数の宣言によってオブジェクトが生成されます。参照先がない状態で開始するには `= NULL` と記述します。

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

## クラス

この版はクラス、属性、メソッド、コンストラクター、単一継承、派生クラスでオーバーライドできるメソッド、`NEW` によるオブジェクト生成、アクセス制御をサポートします。クラスの属性とメソッドには `PUBLIC`、`PROTECTED`、`PRIVATE` のいずれかを明示し、コンストラクターには `PUBLIC` を指定します。インターフェースは `INTF` と `::EINTF` で宣言し、クラスは `IMPL` でインターフェースを実装します。詳細は [クラスとインスタンスコールバック](objects.md) を参照してください。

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

- **生成。** オブジェクトは `NEW Person()` でのみ生成されます。`LIVE STRUCT` とは異なり、`Person $VR_P;` は `NULL` から開始します。属性にはその型の既定値が設定され、参照を保持する属性は `NULL` で初期化されます。
- **参照。** 代入、引数、`ret` はオブジェクトを共有します。`==` と `!=` は属性ではなくオブジェクトの同一性を比較します。
- **`NULL`。** `NULL` の属性の読み書きを行うと、プログラムは終了コード 2 と該当行を示して停止します。
- **メモリ。** プログラムから到達できなくなったオブジェクトは、循環参照を含めて回収されます。オブジェクトと `LIVE STRUCT` のインスタンスは 1 GiB の上限を共有します。

クラスにはメソッド（クラス内部に記述する関数）と、クラスと同じ名前で戻り値の型を持たないコンストラクターも記述できます。通常のメソッドとコンストラクターのオーバーロードは引数の個数で区別します。同じ個数で引数の型だけが異なるオーバーロードはできません。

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

- **`this`** は呼び出し対象のオブジェクトを表し、メソッドまたはコンストラクター内でのみ使用できます。属性は必ず `this.$VR_X`、他のメソッドは `this.Fcc_X()` と記述します。`this` に代入することはできません。
- **呼び出し。** 変数、`this`、一時オブジェクトからメソッドを呼び出すことができます。`NEW Account("Ana", 0).Fcc_X()` や `$VR_A.Fcc_X().Fcc_Y()` のような呼び出し形式にも対応しています（該当するメソッドが存在する場合）。一時オブジェクトのフィールドにアクセスするには変数への代入が必要です。`NULL` のメソッドを呼び出すと、プログラムは終了コード 2 と該当行を示して停止します。
- **コンストラクター。** `NEW` はオブジェクトを既定値で生成してから、引数の数に対応するコンストラクターを実行します。コンストラクターを持たないクラスは引数を取りません。

`EXTENDS` はクラスの基底クラスを指定します。派生クラスは基底クラスの属性とメソッドを持ち、独自のものを追加します。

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

- **基底クラス。** クラスは、同じファイル内で自身より前に宣言された、またはインポートしたファイル内の 1 つの基底クラスを持ちます。基底クラスはさらに自身の基底クラスを持つことができます。
- **名前。** 派生クラスでは継承した属性の名前を重複して宣言できません。`VIRT` または `ABSTRACT` ではない継承メソッドの名前も同様です。
- **互換性。** 派生クラスのオブジェクトは先祖クラスのオブジェクトが必要な場所でコピーせずに受け付けられます。逆方向は拒否されます。`REF` では同じクラスが必要です。
- **`SUPER(...)`** はコンストラクターの最初の文として基底クラスのコンストラクターを実行します。基底クラスが引数を必要としない場合は省略可能です。

`VIRT` は、派生クラスで `OVRD` によって置き換え可能なメソッドを表します。実行されるバージョンは変数の型ではなく、実際のオブジェクトによって決まります。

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

- **`OVRD`** が必要であり、同じパラメータと戻り値の型を指定します。`OVRD FINAL` でない限り、後続の派生クラスでメソッドをさらに置き換えることができます。
- **`ABSTRACT`。** 抽象メソッドには本体がなく、`NEW` が拒否する `ABSTRACT CLASS` 内にのみ存在します。抽象クラスでないクラスは、各抽象メソッドの実装を用意する必要があります。
- **`FINAL CLASS`** は基底クラスになることができません。
- **`SUPER.Fcc_NAME()`** は派生クラスの任意のメソッドまたはコンストラクターで、基底クラスのメソッドの実装を呼び出します。
- **コンストラクター。** 基底クラスのコンストラクターから仮想メソッドを呼び出すと、実際のオブジェクトの実装が実行されます。この時点では派生クラスの属性にはまだ既定値が入っています。

`CLASS`、`EXTENDS`、`PUBLIC`、`PROTECTED`、`PRIVATE`、`NEW`、`SUPER`、`::ECLASS` は大文字で記述します。属性には `Int`、`Float`、`Double`、`Bool`、`Byte`、`Char`、`Str`、`ENUM`、`STRUCT`、`LIVE STRUCT`、クラス（後に宣言されるクラスを含む）に加え、`Vector`、`Matrix`、`Complex`、`BigInt`、`BigRat` などの科学計算用の型も使用できます。クラス型とインターフェース型の配列は 1 次元または 2 次元のローカル変数とパラメータで使用できますが、フィールドには使用できません。`CLASS`、`ECLASS`、`PUBLIC`、`NEW` は予約語です。仕様の詳細（原文）は [POO-01](../POO-01.md)、[POO-02](../POO-02.md)、[POO-03](../POO-03.md)、[POO-04](../POO-04.md)、[POO-05](../POO-05.md)、[POO-06](../POO-06.md)、[POO-07](../POO-07.md)、[POO-08](../POO-08.md)、[POO-09](../POO-09.md)、[POO-10](../POO-10.md)、[POO-11](../POO-11.md)、[POO-12](../POO-12.md)、[POO-13](../POO-13.md)、[POO-15-18](../POO-15-18.md) にあります。

## エラー処理

`TRY` はブロックを実行します。エラーが発生すると、ブロックの残りは実行されず、プログラムは `CATCH` に進みます。エラーがなければ `CATCH` は実行されません。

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

| フィールド | 内容 |
|---|---|
| `$VR_E.$VR_MESSAGE` | 実行中のプログラムの言語で書かれたメッセージ |
| `$VR_E.$VR_LINE` | エラーが発生したソースの行 |
| `$VR_E.$VR_CODE` | [メッセージ](errors.md)の識別子。7 言語で共通。`THROW` では空 |

`THROW` はプログラムのテキストからエラーを作成します。`TRY` の外でエラーまたは `THROW` が発生すると、プログラムは終了コード 2 で終了します。

`TRY` は言語のエラーを捕捉します。対象は、`Int` のゼロ除算、`Int` のオーバーフロー、配列・`List`・`Matrix`・`Vector` の範囲外の添字、`Map` にないキー、`FOREACH` 中のコレクションの変更、無効な変換または `Scn` 入力、`NULL` の使用、無効な配列サイズです。ブロック内で呼び出した関数のエラーも対象で、AKSOLVER、AKFLUX、AKOPT、AKODE、AKSIGNAL、AKQUALY、`Fcc_SORT` を経由した場合も同様です。

**次のものは `TRY` の中でもプログラムを終了させます：** ライブラリのエラー（AKMATH、AKTRIX、AKFILE、AKDB など）、メモリ不足、メモリの上限、`ASSERT`、AKSOLVER が保護する関数でのアンダーフロー。

ブロックがすでに変更した内容はそのまま残り、開いたファイルは開いたままです。`ret`、`BREAK`、`CONTINUE` で `TRY` と `CATCH` から抜けられます。`TRY` は入れ子にでき、`CATCH` の中のエラーは外側の `TRY` に渡されます。

`Error` が型になるのは `CATCH` の後だけです。同じ関数の 2 つの `CATCH` は、一方が他方の中になければ同じ変数名を使えます。`TRY`、`CATCH`、`THROW`、`Error` をすでに名前として使っているプログラムも、そのままコンパイルできます。

## チェック

`ASSERT condition, "message";` は、条件が偽の場合に終了コード 2 でプログラムを停止します。メッセージは文字列リテラルです。

## 複数のファイル

`IMPORT "file.akdl";` は別のファイルの関数と型を読み込みます。`IMPORT_LIB "file.akdl";` はライブラリ、すなわち `LIB NAME :: … ::ELIB` 内に関数を記述したファイルを読み込みます。パスはインポートする側のファイルを基準とした相対パスです。各ファイルは利用するものを直接インポートし、循環参照は許されません。[applications/biblioteca-propria](../../applications/custom-library/boletim.akdl) に完全なライブラリの例があります。

`IMPORT_LIB` はコンパイル済み `.so` ライブラリの関数も宣言します。[examples/nativa.akdl](../../examples/nativa.akdl) を参照してください。

## メモリ

テキスト、行列、その他のオブジェクトは自動的に解放されます。ファイルは `Fcc_CLOSE` で、接続は `Fcc_DBCLOSE` または `Fcc_NETCLOSE` で閉じてください。

## プログラムの終了コード

| コード | 意味 |
|---|---|
| `Fcc_MAIN` 内の `ret` の値 | 正常終了 |
| 2 | 実行時エラー：メッセージとソースの行が標準エラー出力に表示される |
