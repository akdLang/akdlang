# Erste Schritte

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

Schreiben Sie Folgendes in `hello.akdl`:

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

Führen Sie das Programm aus oder kompilieren Sie es zu einer ausführbaren Datei:

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

Bedeutung der einzelnen Bestandteile:

- Jedes Programm beginnt bei `Int Fcc_MAIN()`. Der Wert von `ret` ist der Exitcode; 0 bedeutet Erfolg.
- `::` eröffnet einen Block, ein Schlüsselwort wie `::EFcc` schließt ihn.
- `Psh >>` gibt Werte aus. `\L` beendet die Zeile. `Scn <<` liest eine Zahl oder ein `Char` ein.
- Namen besitzen Präfixe: `Fcc_` für Funktionen, `$VR_` für Variablen und `$VT_` für `Matrix` und `Vector`.
- Jede Anweisung endet mit `;`.

## Variablen, Verzweigungen und Schleifen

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

## Funktionen und Bibliotheken

`CALL_LIB` steht am Anfang der Datei und bindet die Funktionen einer Bibliothek ein.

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

`Psh` zeigt einen `Double`-Wert mit so vielen Ziffern an, dass ein erneutes Einlesen exakt denselben Wert ergibt. Verwenden Sie `Fcc_FMTFIXED`, um die Anzahl der Nachkommastellen festzulegen.

## Vektoren und Matrizen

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

## Wenn etwas nicht funktioniert

Der Compiler nennt die Zeile und den gefundenen Fehler. Wenn `hello.akdl` eine nicht deklarierte Variable ausgibt:

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` sucht Fehler, ohne eine ausführbare Datei zu schreiben. Fahren Sie mit der [Sprachreferenz](language.md) oder den [neun Anwendungen (Original)](../../applications/README.md) fort.
