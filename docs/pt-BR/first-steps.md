# Primeiros passos

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

Escreva isto em `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

Execute-o diretamente ou compile-o para gerar um executável:

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

Veja o significado de cada parte:

- Todo programa começa em `Int Fcc_MAIN()`. O valor de `ret` é o código de saída; 0 significa sucesso.
- `::` abre um bloco e uma palavra como `::EFcc` o encerra.
- `Psh >>` imprime. `\L` encerra a linha. `Scn <<` lê um número ou um `Char`.
- Os nomes têm prefixos: `Fcc_` para funções, `$VR_` para variáveis e `$VT_` para `Matrix` e `Vector`.
- Cada instrução termina com `;`.

## Variáveis, decisões e repetições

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

## Funções e bibliotecas

`CALL_LIB` fica no início do arquivo e disponibiliza as funções de uma biblioteca.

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

`Psh` exibe um `Double` com os dígitos necessários para recuperar o mesmo valor binário ao ler o texto novamente. Use `Fcc_FMTFIXED` para escolher o número de casas decimais.

## Vetores e matrizes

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

## Quando algo está errado

O compilador indica a linha e o que encontrou. Se `hello.akdl` imprimir uma variável que não foi declarada:

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` procura erros sem gerar um executável. Continue com a [referência da linguagem](language.md) ou as [nove aplicações](../../applications/README.md).
