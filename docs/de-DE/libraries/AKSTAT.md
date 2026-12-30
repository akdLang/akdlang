# AKSTAT

[🇺🇸 English](../../en/libraries/AKSTAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSTAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKSTAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSTAT.md) · [🇩🇪 Deutsch](AKSTAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSTAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSTAT.md)

Statistische Kenngrößen von Stichproben in Vector.

[Ausführbares Beispiel](../../../examples/estatistica.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_MEAN(Vector)` | Double | Arithmetisches Mittel: Double |
| `Fcc_MEDIAN(Vector)` | Double | Median: Double |
| `Fcc_MODE(Vector)` | Double | Modus: Double; bei Gleichstand der kleinste Wert (auch wenn alle verschieden sind) |
| `Fcc_VARIANCE(Vector)` | Double | Varianz der Grundgesamtheit (Divisor n): Double |
| `Fcc_STDDEV(Vector)` | Double | Standardabweichung der Grundgesamtheit: Double |
| `Fcc_MIN(Vector)` | Double | Kleinster Wert: Double |
| `Fcc_MAX(Vector)` | Double | Größter Wert: Double |
| `Fcc_SUM(Vector)` | Double | Kompensierte Summe: Double |
| `Fcc_PERCENTILE(Vector, Double)` | Double | Perzentil p zwischen 0 und 100; lineare Interpolation h=(n-1)p/100 |
| `Fcc_COVARIANCE(Vector, Vector)` | Double | Kovarianz der Grundgesamtheit: Double |
| `Fcc_CORRELATION(Vector, Vector)` | Double | Pearson-Korrelation: Double; keiner darf konstant sein |
| `Fcc_REGRESSION(Vector, Vector)` | Vector | Lineare Regression y=a*x+b; liefert Vector [a,b]; x nicht konstant |
| `Fcc_GEOMEAN(Vector)` | Double | Geometrisches Mittel; streng positive Werte |
| `Fcc_HARMEAN(Vector)` | Double | Harmonisches Mittel; streng positive Werte |
| `Fcc_QUARTILE(Vector, Int)` | Double | Quartil 0 bis 4, entspricht dem Perzentil 25q |
| `Fcc_SAMPLEVAR(Vector)` | Double | Stichprobenvarianz (n-1): Double; n>=2 |
| `Fcc_SAMPLESTD(Vector)` | Double | Stichproben-Standardabweichung: Double; n>=2 |

## Durchgerechnete Beispiele

Alle Beispiele verwenden endliche, dimensionslose Daten. Populationsvarianz und Populationskovarianz verwenden den Divisor n; die Stichprobenvarianz verwendet n−1. Haben die Daten Einheiten, behalten Mittelwert und Standardabweichung diese Einheiten bei, die Varianz hat die quadrierte Einheit, die Kovarianz das Produkt der beiden Einheiten und die Pearson-Korrelation ist dimensionslos. Die Regression liefert [Steigung, Achsenabschnitt]. Bei gleich häufigen Werten wählt der Modus den kleinsten Wert. Sechs Nachkommastellen dienen der Darstellung und garantieren keine Genauigkeit.

### Fcc_MEAN

- **Berechnung:** (1+2+3+4)/4 = 2.5.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 3, 4};
    Psh >> Fcc_FMTFIXED(Fcc_MEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.500000
```

### Fcc_MEDIAN

- **Berechnung:** (2+4)/2 = 3.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1, 2, 4, 8};
    Psh >> Fcc_FMTFIXED(Fcc_MEDIAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_MODE

- **Berechnung:** freq(2)=freq(3)=2; min{2,3}=2.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {3, 2, 3, 2};
    Psh >> Fcc_FMTFIXED(Fcc_MODE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
```

### Fcc_VARIANCE

- **Berechnung:** μ=2; σ²=((1−2)²+(2−2)²+(3−2)²)/3=2/3.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_VARIANCE($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.666667
```

### Fcc_STDDEV

- **Berechnung:** σ=√(2/3)≈0.816497.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_STDDEV($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
0.816497
```

### Fcc_MIN

- **Berechnung:** min{4,−2,7}=−2.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MIN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_MAX

- **Berechnung:** max{4,−2,7}=7.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {4, -2, 7};
    Psh >> Fcc_FMTFIXED(Fcc_MAX($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
7.000000
```

### Fcc_SUM

- **Berechnung:** 1.5+2.25−0.5=3.25.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor endlicher reeller Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1.5, 2.25, -0.5};
    Psh >> Fcc_FMTFIXED(Fcc_SUM($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
3.250000
```

### Fcc_PERCENTILE

- **Berechnung:** h=(4−1)·25/100=0.75; 10+0.75(20−10)=17.5.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor; 0 ≤ p ≤ 100.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_PERCENTILE($VT_X, 25.0), 6) \L;
    ret 0;
::EFcc
```
```output
17.500000
```

### Fcc_COVARIANCE

- **Berechnung:** μₓ=2; μᵧ=4; cov(X,Y)=((−1)(−2)+0+1·2)/3=4/3.
- **Definitionsbereich im Beispiel:** Zwei nichtleere Vektoren gleicher Länge.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {2, 4, 6};
    Psh >> Fcc_FMTFIXED(Fcc_COVARIANCE($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
1.333333
```

### Fcc_CORRELATION

- **Berechnung:** cov(X,Y)=−2/3; σₓ=σᵧ=√(2/3); r=−1.
- **Definitionsbereich im Beispiel:** Zwei Vektoren gleicher Länge; keiner ist konstant.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 2, 1};
    Psh >> Fcc_FMTFIXED(Fcc_CORRELATION($VT_X, $VT_Y), 6) \L;
    ret 0;
::EFcc
```
```output
-1.000000
```

### Fcc_REGRESSION

- **Berechnung:** Y=2X+1; a=2; b=1.
- **Definitionsbereich im Beispiel:** Zwei Vektoren gleicher Länge; X ist nicht konstant.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y[3] = {3, 5, 7};
    Vector $VT_MODEL = Fcc_REGRESSION($VT_X, $VT_Y);
    Psh >> Fcc_FMTFIXED($VT_MODEL[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_MODEL[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
1.000000
```

### Fcc_GEOMEAN

- **Berechnung:** (1·4·16)^(1/3)=4.
- **Definitionsbereich im Beispiel:** Alle Werte sind strikt positiv.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 4, 16};
    Psh >> Fcc_FMTFIXED(Fcc_GEOMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_HARMEAN

- **Berechnung:** 2/(1/2+1/4)=8/3.
- **Definitionsbereich im Beispiel:** Alle Werte sind strikt positiv.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {2, 4};
    Psh >> Fcc_FMTFIXED(Fcc_HARMEAN($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.666667
```

### Fcc_QUARTILE

- **Berechnung:** p=25·3=75; h=2.25; 30+0.25(40−30)=32.5.
- **Definitionsbereich im Beispiel:** Nichtleerer Vektor; q ∈ ℤ, 0 ≤ q ≤ 4.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {10, 20, 30, 40};
    Psh >> Fcc_FMTFIXED(Fcc_QUARTILE($VT_X, 3), 6) \L;
    ret 0;
::EFcc
```
```output
32.500000
```

### Fcc_SAMPLEVAR

- **Berechnung:** s²=(1+0+1)/(3−1)=1.
- **Definitionsbereich im Beispiel:** n ≥ 2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLEVAR($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_SAMPLESTD

- **Berechnung:** s=√((1+0+1)/(3−1))=1.
- **Definitionsbereich im Beispiel:** n ≥ 2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSTAT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 3};
    Psh >> Fcc_FMTFIXED(Fcc_SAMPLESTD($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```
