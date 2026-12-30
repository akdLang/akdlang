# 入门

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

将以下内容写入 `hello.akdl`：

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

直接运行程序，或者编译生成可执行文件：

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

各部分的含义：

- 每个程序从 `Int Fcc_MAIN()` 开始。 `ret` 的值是退出码；0 表示成功。
- `::` 开始一个代码块，`::EFcc` 这样的标志用于结束代码块。
- `Psh >>` 输出内容。`\L` 结束当前行。`Scn <<` 读取数字或 `Char`。
- 名称带有前缀：函数用 `Fcc_`，变量用 `$VR_`，`Matrix` 和 `Vector` 用 `$VT_`。
- 每条语句以 `;` 结尾。

## 变量、分支与循环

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

## 函数与库

`CALL_LIB` 放在文件开头，用于引入库的函数。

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

`Psh` 输出 `Double` 时会保留足够的有效数字，以便读回时精确还原该浮点值。使用 `Fcc_FMTFIXED` 指定小数位数。

## 向量与矩阵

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

## 排查错误

编译器指出发生错误的行及所发现的内容。如果 `hello.akdl` 输出一个未声明的变量：

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` 查找错误而不写入可执行文件。接下来阅读[语言参考](language.md)或[九个应用程序](../../applications/README.md)。
