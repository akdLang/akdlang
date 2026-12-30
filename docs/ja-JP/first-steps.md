# はじめの一歩

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

`hello.akdl` に次のコードを記述します。

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

実行するか、実行ファイルにコンパイルします。

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

各部分の意味は次のとおりです。

- すべてのプログラムは `Int Fcc_MAIN()` から始まります。`ret` の値が終了コードとなり、0 は正常終了を表します。
- `::` でブロックを開始し、`::EFcc` などのキーワードで閉じます。
- `Psh >>` は出力します。`\L` は改行します。`Scn <<` は数値または `Char` を読み取ります。
- 名前には接頭辞があります。関数は `Fcc_`、変数は `$VR_`、`Matrix` と `Vector` は `$VT_` です。
- 各文は `;` で終わります。

## 変数、条件分岐、ループ

```akdlang
Int Fcc_MAIN() ::
    Int $VR_TOTAL = 0;
    Int $VR_I;
    FOR $VR_I = 1; $VR_I <= 5; $VR_I++ ::
        IF $VR_I % 2 == 1 ::
            $VR_TOTAL += $VR_I;
        ELSE ::
            Psh >> $VR_I >> " is even" \L;
        ::EIF
    ::EFOR
    Psh >> "Sum of the odd numbers: " >> $VR_TOTAL \L;
    ret 0;
::EFcc
```
```output
2 is even
4 is even
Sum of the odd numbers: 9
```

## 関数とライブラリ

`CALL_LIB` をファイルの先頭に記述すると、ライブラリの関数を利用できます。

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Double Fcc_HYPOTENUSE(Double $VR_A, Double $VR_B) ::
    ret Fcc_SQRT($VR_A*$VR_A + $VR_B*$VR_B);
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOTENUSE(3, 4), 2) \L;
    ret 0;
::EFcc
```
```output
5.00
```

`Psh` は `Double` を読み戻す際に元の値を正確に復元するために必要な桁数で表示します。小数点以下の桁数を指定するには `Fcc_FMTFIXED` を使用します。

## ベクトルと行列

```akdlang
CALL_LIB AKTRIX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{2, 1}, {1, 3}};
    Vector $VT_B[2] = {3, 5};
    Vector $VT_X[2];
    $VT_X = Fcc_SOLVE($VT_A, $VT_B);
    Psh >> "Determinant: " >> Fcc_DET($VT_A) \L;
    Psh >> "x + y: " >> Fcc_FMTFIXED($VT_X[0] + $VT_X[1], 3) \L;
    ret 0;
::EFcc
```
```output
Determinant: 5
x + y: 2.200
```

## エラーが発生したら

コンパイラは問題のある行と検出した内容を表示します。たとえば、`hello.akdl` で宣言していない変数を出力しようとした場合は次のとおりです。

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` は実行ファイルを生成せずにエラーを検出します。次に [言語リファレンス](language.md) または [9 種類のアプリケーション（原文）](../../applications/README.md) を参照してください。
