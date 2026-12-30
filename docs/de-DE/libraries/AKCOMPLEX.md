# AKCOMPLEX

[🇺🇸 English](../../en/libraries/AKCOMPLEX.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCOMPLEX.md) · [🇪🇸 Español](../../es-ES/libraries/AKCOMPLEX.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCOMPLEX.md) · [🇩🇪 Deutsch](AKCOMPLEX.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCOMPLEX.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCOMPLEX.md)

Komplexe Zahlen in Double-Genauigkeit. Siehe auch das [API-Übersicht](../libraries.md#akcomplex). AKFFT tauscht Werte mit dieser Bibliothek über `FFTBIN` und `FFTSETBIN` aus.

[Ausführbares Beispiel](../../../examples/complexos.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Erzeugt eine komplexe Zahl |
| `Fcc_REAL(Complex)` | Double | Realteil |
| `Fcc_IMAG(Complex)` | Double | Imaginärteil |
| `Fcc_CABS(Complex)` | Double | Betrag einer komplexen Zahl |
| `Fcc_CARG(Complex)` | Double | Argument im Bogenmaß |
| `Fcc_CONJ(Complex)` | Complex | Konjugierte |
| `Fcc_CADD(Complex, Complex)` | Complex | Komplexe Summe |
| `Fcc_CSUB(Complex, Complex)` | Complex | Komplexe Differenz |
| `Fcc_CMUL(Complex, Complex)` | Complex | Komplexes Produkt |
| `Fcc_CDIV(Complex, Complex)` | Complex | Komplexe Division |
| `Fcc_CSQRT(Complex)` | Complex | Komplexe Hauptwurzel |
| `Fcc_CEXP(Complex)` | Complex | Komplexe Exponentialfunktion |
| `Fcc_CLOG(Complex)` | Complex | Komplexer Hauptlogarithmus |
| `Fcc_CSIN(Complex)` | Complex | Komplexer Sinus |
| `Fcc_CCOS(Complex)` | Complex | Komplexer Kosinus |
| `Fcc_CPOW(Complex, Complex)` | Complex | Komplexe Potenz |
