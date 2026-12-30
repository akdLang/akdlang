# AKCONVERT

[🇺🇸 English](../../en/libraries/AKCONVERT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCONVERT.md) · [🇪🇸 Español](../../es-ES/libraries/AKCONVERT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCONVERT.md) · [🇩🇪 Deutsch](AKCONVERT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCONVERT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCONVERT.md)

Explizite Konvertierungen zwischen Text, Zahlen und Bool.

- Jede potenziell fehlschlagende Konvertierung hat eine vorher prüfende Funktion: `CANINT`, `CANDOUBLE`, `CANBOOL`, `FITSINT`, `FITSBYTE`, `FITSCHAR` und `ISEXACT`.
- `PARSEINT` akzeptiert Basen von 2 bis 36, Vorzeichen und die der Basis entsprechenden Präfixe `0x`, `0b` oder `0o`.
- `ROUNDINT` rundet bei genau halbem Abstand von null weg.
- `DOUBLESTR` mit 0 Stellen schreibt die kürzeste Zeichenkette, die beim Einlesen denselben Wert ergibt.
- `DOUBLEBITS` und `BITSDOUBLE` machen die 64 Bit gemäß IEEE 754 zugänglich.

**Fehler.** Ungültiger Text oder ein Wert außerhalb des Wertebereichs beenden das Programm.

[Ausführbares Beispiel](../../../examples/libraries/akconvert.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Gibt an, ob der Text in der Basis ein gültiger Int ist |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Text in Int zur Basis 2 bis 36, optional mit Präfix 0x, 0b oder 0o |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Gibt an, ob Double(Text) zulässig ist |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int mit Vorzeichen zur Basis 2 bis 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadezimal der 64 Bits, mit Nullen bis Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binär der 64 Bits, mit Nullen bis Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Oktal der 64 Bits, mit Nullen bis Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Gibt an, ob der Text TRUE, FALSE, true, false, 1 oder 0 ist |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Text in Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE oder FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Gibt an, ob der Double ganzzahlig ist und in Int passt |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Gibt an, ob der Int in Byte passt |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Gibt an, ob der Int ein Unicode-Zeichen ist |
| `Fcc_ISEXACT(Int Valor)` | Bool | Gibt an, ob der Int verlustfrei in Double passt |
| `Fcc_ROUNDINT(Double Valor)` | Int | Nächster Int. Hälften werden von null weg gerundet |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Begrenzt den Wert auf den Bereich |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Text mit Digitos signifikanten Stellen. Bei 0 der kürzeste, der den Wert wiederherstellt |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Die 64 IEEE-754-Bits des Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double mit den angegebenen 64 Bits |
