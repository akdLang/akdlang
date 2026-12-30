# Premiers pas

[🇺🇸 English](../en/first-steps.md) · [🇧🇷 Português (Brasil)](../pt-BR/first-steps.md) · [🇪🇸 Español](../es-ES/first-steps.md) · [🇫🇷 Français](../fr-FR/first-steps.md) · [🇩🇪 Deutsch](../de-DE/first-steps.md) · [🇯🇵 日本語](../ja-JP/first-steps.md) · [🇨🇳 简体中文](../zh-CN/first-steps.md)

Écrivez ceci dans `hello.akdl` :

```akdlang
Int Fcc_MAIN() ::
    Psh >> "Hello, world!" \L;
    ret 0;
::EFcc
```
```output
Hello, world!
```

Exécutez le programme ou compilez-le en un exécutable :

```bash
akdlang exec hello.akdl
```
```bash
akdlang hello.akdl -o hello
```

Rôle de chaque partie :

- Tout programme commence à `Int Fcc_MAIN()`. La valeur de `ret` constitue le code de sortie ; 0 signifie que l’exécution a réussi.
- `::` ouvre un bloc et un mot comme `::EFcc` le ferme.
- `Psh >>` affiche. `\L` termine la ligne. `Scn <<` lit un nombre ou un `Char`.
- Les noms ont des préfixes : `Fcc_` pour les fonctions, `$VR_` pour les variables et `$VT_` pour `Matrix` et `Vector`.
- Chaque instruction se termine par `;`.

## Variables, décisions et boucles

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

## Fonctions et bibliothèques

`CALL_LIB` se place au début du fichier et rend disponibles les fonctions d’une bibliothèque.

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

`Psh` affiche un `Double` avec tous les chiffres nécessaires pour le relire exactement. Utilisez `Fcc_FMTFIXED` pour choisir le nombre de décimales.

## Vecteurs et matrices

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

## En cas de problème

Le compilateur indique la ligne et ce qu’il y a trouvé. Si `hello.akdl` affiche une variable qui n’a pas été déclarée :

```text
akdLang: error: line 2: undeclared variable: $VR_X (found: $VR_X)
```

`akdlang --check hello.akdl` recherche les erreurs sans écrire d’exécutable. Poursuivez avec la [référence du langage](language.md) ou les [neuf applications](../../applications/README.md) (document original).
