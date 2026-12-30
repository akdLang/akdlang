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

## Rechenbeispiele

Jedes eigenständige Programm verwendet dimensionslose komplexe Zahlen z=x+iy mit i²=−1. Die Komponenten sind endliche Double-Werte; nicht endliche Ergebnisse, Division durch null und der komplexe Logarithmus von null führen zu Fehlern. Winkel werden im Bogenmaß angegeben. Quadratwurzel und Logarithmus verwenden Hauptwerte; die Potenzbeispiele verwenden eine von null verschiedene Basis. Das Argument von null liegt außerhalb des hier verwendeten mathematischen Definitionsbereichs. Komplexe Ergebnisse werden in zwei Zeilen ausgegeben, zuerst der Realteil und danach der Imaginärteil. Sechs Nachkommastellen dienen nur der Ausgabeformatierung und sind keine Genauigkeitsgarantie.

### Fcc_COMPLEX

- **Berechnung:** z = 3 + 4i.
- **Definitionsbereich im Beispiel:** x,y ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_COMPLEX(3.0, 4.0);
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```

### Fcc_REAL

- **Berechnung:** Re(3 + 4i) = 3.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_REAL(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_IMAG

- **Berechnung:** Im(3 + 4i) = 4.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_IMAG(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_CABS

- **Berechnung:** |3 + 4i| = √(3²+4²) = 5.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CABS(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_CARG

- **Berechnung:** arg(3 + 4i) = atan2(4,3) ≈ 0.927295 rad.
- **Definitionsbereich im Beispiel:** z ∈ ℂ; z ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CARG(Fcc_COMPLEX(3.0, 4.0)), 6) \L;
    ret 0;
::EFcc
```
```output
0.927295
```

### Fcc_CONJ

- **Berechnung:** conj(3 + 4i) = 3 − 4i.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CONJ(Fcc_COMPLEX(3.0, 4.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
-4.000000
```

### Fcc_CADD

- **Berechnung:** (3+4i)+(1+2i) = 4+6i.
- **Definitionsbereich im Beispiel:** z,w ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CADD(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
6.000000
```

### Fcc_CSUB

- **Berechnung:** (3+4i)−(1+2i) = 2+2i.
- **Definitionsbereich im Beispiel:** z,w ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSUB(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
2.000000
```

### Fcc_CMUL

- **Berechnung:** (3+4i)(1+2i) = 3+6i+4i−8 = −5+10i.
- **Definitionsbereich im Beispiel:** z,w ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CMUL(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
-5.000000
10.000000
```

### Fcc_CDIV

- **Berechnung:** (3+4i)/(1+2i) = (11−2i)/5 = 2.2−0.4i.
- **Definitionsbereich im Beispiel:** z,w ∈ ℂ; w ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CDIV(Fcc_COMPLEX(3.0, 4.0), Fcc_COMPLEX(1.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.200000
-0.400000
```

### Fcc_CSQRT

- **Berechnung:** √(3+4i) = 2+i; (2+i)²=3+4i.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSQRT(Fcc_COMPLEX(3.0, 4.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
1.000000
```

### Fcc_CEXP

- **Berechnung:** exp(1+i) = e·(cos(1)+i·sin(1)) ≈ 1.468694+2.287355i.
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CEXP(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
1.468694
2.287355
```

### Fcc_CLOG

- **Berechnung:** Log(2i) = ln(2)+i·π/2 ≈ 0.693147+1.570796i.
- **Definitionsbereich im Beispiel:** z ∈ ℂ; z ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CLOG(Fcc_COMPLEX(0.0, 2.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
0.693147
1.570796
```

### Fcc_CSIN

- **Berechnung:** sin(1+i) = sin(1)·cosh(1)+i·cos(1)·sinh(1).
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CSIN(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
1.298458
0.634964
```

### Fcc_CCOS

- **Berechnung:** cos(1+i) = cos(1)·cosh(1)−i·sin(1)·sinh(1).
- **Definitionsbereich im Beispiel:** z ∈ ℂ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CCOS(Fcc_COMPLEX(1.0, 1.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
0.833730
-0.988898
```

### Fcc_CPOW

- **Berechnung:** (2+i)² = 4+4i−1 = 3+4i.
- **Definitionsbereich im Beispiel:** z,w ∈ ℂ; z ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Complex $VR_Z = Fcc_CPOW(Fcc_COMPLEX(2.0, 1.0), Fcc_COMPLEX(2.0, 0.0));
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```
