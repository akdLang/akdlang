# Primeros pasos

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

Escriba esto en `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

Ejecútelo o compílelo para generar un archivo ejecutable:

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

Qué significa cada parte:

- Todo programa comienza en `Int Fcc_MAIN()`. El valor de `ret` es el código de salida; 0 significa éxito.
- `::` abre un bloque y una palabra como `::EFcc` lo cierra.
- `Psh >>` imprime. `\L` termina la línea. `Scn <<` lee un número o un `Char`.
- Los nombres tienen prefijos: `Fcc_` para funciones, `$VR_` para variables y `$VT_` para `Matrix` y `Vector`.
- Cada instrucción termina con `;`.

## Variables, decisiones y bucles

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

## Funciones y bibliotecas

`CALL_LIB` va al principio del archivo e incorpora las funciones de una biblioteca.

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

`Psh` muestra un `Double` con todos los dígitos necesarios para recuperar exactamente su valor original. Utilice `Fcc_FMTFIXED` para elegir las posiciones decimales.

## Vectores y matrices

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

## Cuando algo falla

El compilador indica la línea y lo que encontró. Si `hello.akdl` imprime una variable que no se declaró:

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` busca errores sin escribir un ejecutable. Continúe con la [referencia del lenguaje](language.md) o las [nueve aplicaciones](../../applications/README.md) (documento original).
