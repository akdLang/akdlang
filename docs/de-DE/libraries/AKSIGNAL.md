# AKSIGNAL

[🇺🇸 English](../../en/libraries/AKSIGNAL.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSIGNAL.md) · [🇪🇸 Español](../../es-ES/libraries/AKSIGNAL.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSIGNAL.md) · [🇩🇪 Deutsch](AKSIGNAL.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSIGNAL.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSIGNAL.md)

Digitale Signale als Vector mit bis zu 8.192 Abtastwerten. Die Raten werden in Abtastwerten pro Sekunde angegeben.

- `CONVOLVE` und `CORRELATE` geben das vollständige Ergebnis mit N + M - 1 Abtastwerten zurück.
- `FIRLOW`, `FIRHIGH` und `FIRBAND` berechnen die Koeffizienten mit Hamming-Fenster; `FILTERFIR` wendet sie an. Die Anzahl der Koeffizienten ist ungerade. Das gefilterte Signal ist um (N - 1)/2 Abtastwerte verzögert.
- `BIQUADLOW` und `BIQUADHIGH` geben eine Sektion zweiter Ordnung zurück, die `FILTERBIQUAD` anwendet. Q = 0,7071 ergibt die Butterworth-Charakteristik.
- `FILTERIIR` akzeptiert beliebige Koeffizienten. Ein instabiles Filter beendet das Programm mit einem Fehler, wenn der Double-Wertebereich überschritten wird.
- `RESAMPLE` interpoliert linear und filtert nicht. Verwenden Sie vor einer Verringerung der Abtastrate mit `RESAMPLE` oder `DECIMATE` einen Tiefpass.
- `SAMPLE` tastet eine Funktion des Programms ab.

**Einschränkungen.** Audio und lange Signale müssen blockweise verarbeitet werden.

[Ausführbares Beispiel](../../../examples/libraries/aksignal.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_SINEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sinuswelle |
| `Fcc_SQUAREWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Rechteckwelle |
| `Fcc_SAWWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Sägezahnwelle |
| `Fcc_TRIANGLEWAVE(Int Amostras, Double Frequencia, Double Taxa, Double Amplitude)` | Vector | Dreieckwelle |
| `Fcc_CHIRP(Int Amostras, Double F0, Double F1, Double Taxa)` | Vector | Sinuswelle mit von F0 bis F1 steigender Frequenz |
| `Fcc_SAMPLE(FBACK Double(Double) Funcao, Double T0, Double Taxa, Int Amostras)` | Vector | Abtastwerte einer Funktion des Programms |
| `Fcc_PEAK(Vector Sinal)` | Double | Größter Absolutwert |
| `Fcc_NORMALIZE(Vector Sinal)` | Vector | Signal mit Spitzenwert 1 |
| `Fcc_REMOVEMEAN(Vector Sinal)` | Vector | Signal mit Mittelwert null |
| `Fcc_ENERGY(Vector Sinal)` | Double | Summe der Quadrate |
| `Fcc_RMS(Vector Sinal)` | Double | Wurzel aus dem Mittel der Quadrate |
| `Fcc_CONVOLVE(Vector X, Vector Y)` | Vector | Vollständige Faltung |
| `Fcc_CORRELATE(Vector X, Vector Y)` | Vector | Vollständige Kreuzkorrelation. Verschiebung 0 liegt an der Position N von Y minus 1 |
| `Fcc_WINDOW(Str Nome, Int Amostras)` | Vector | Fenster rect, hann, hamming oder blackman |
| `Fcc_FIRLOW(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR-Tiefpassfilter |
| `Fcc_FIRHIGH(Int Coeficientes, Double Corte, Double Taxa)` | Vector | FIR-Hochpassfilter |
| `Fcc_FIRBAND(Int Coeficientes, Double Inicio, Double Fim, Double Taxa)` | Vector | FIR-Bandpassfilter |
| `Fcc_FILTERFIR(Vector B, Vector Sinal)` | Vector | Wendet den FIR-Filter an |
| `Fcc_FILTERIIR(Vector B, Vector A, Vector Sinal)` | Vector | Wendet den IIR-Filter an |
| `Fcc_BIQUADLOW(Double Corte, Double Taxa, Double Q)` | Matrix | Tiefpasskoeffizienten zweiter Ordnung |
| `Fcc_BIQUADHIGH(Double Corte, Double Taxa, Double Q)` | Matrix | Hochpasskoeffizienten zweiter Ordnung |
| `Fcc_FILTERBIQUAD(Matrix Coeficientes, Vector Sinal)` | Vector | Wendet den Filter zweiter Ordnung an |
| `Fcc_MOVINGAVG(Vector Sinal, Int Janela)` | Vector | Zentrierter gleitender Mittelwert |
| `Fcc_MEDIANFILTER(Vector Sinal, Int Janela)` | Vector | Zentrierter gleitender Median |
| `Fcc_RESAMPLE(Vector Sinal, Int Amostras)` | Vector | Neue Anzahl von Abtastwerten durch lineare Interpolation |
| `Fcc_DECIMATE(Vector Sinal, Int Fator)` | Vector | Behält jeden Fator-ten Abtastwert |

## Durchgerechnete Beispiele

### Fcc_SINEWAVE

$$
x_n=A\sin(2\pi fn/f_s),\quad A=2,\ f=1,\ f_s=4,\ n=0,1,2,3,\quad x=(0,2,0,-2)
$$

Erzeugen Sie vier Abtastwerte einer Sinusschwingung mit 1 Hz bei 4 Abtastwerten/s und Amplitude 2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SINEWAVE(4, 1, 4, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 2.000000 0.000000 -2.000000
```

### Fcc_SAMPLE

$$
g(t)=t^2,\quad t_n=1+n/2,\quad (g(1),g(1.5),g(2))=(1,2.25,4)
$$

Tasten Sie die Funktion bei 1, 1,5 und 2 Sekunden mit 2 Abtastwerten/s ab.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Double Fcc_VALUE(Double $VR_T) ::
    ret $VR_T * $VR_T;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SAMPLE(Fcc_VALUE, 1, 2, 3);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.250000 4.000000
```

### Fcc_PEAK

$$
x=(-2,1,4),\quad \max_i|x_i|=\max(2,1,4)=4
$$

Der Spitzenwert ist der größte Absolutwert der Abtastwerte, nicht dessen Index.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_PEAK($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_NORMALIZE

$$
x=(-2,1,4),\quad y_i=x_i/\max_j|x_j|,\quad y=(-0.5,0.25,1)
$$

Teilen Sie dieses von null verschiedene Signal durch seinen Spitzenwert, sodass der Spitzenwert 1 beträgt.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_NORMALIZE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-0.500000 0.250000 1.000000
```

### Fcc_REMOVEMEAN

$$
x=(1,2,6),\quad \bar{x}=(1+2+6)/3=3,\quad y=x-\bar{x}=(-2,-1,3)
$$

Ziehen Sie den arithmetischen Mittelwert von jedem Abtastwert ab; der neue Mittelwert ist null.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {1, 2, 6};
    Vector $VT_R[1];
    $VT_R = Fcc_REMOVEMEAN($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 -1.000000 3.000000
```

### Fcc_ENERGY

$$
x=(-2,1,4),\quad E=\sum_i x_i^2=4+1+16=21
$$

Berechnen Sie die diskrete Signalenergie als Quadratsumme, ohne Multiplikation mit dem Abtastintervall.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_ENERGY($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
21.000000
```

### Fcc_RMS

$$
x=(-2,1,4),\quad x_{\rm RMS}=\sqrt{\frac{4+1+16}{3}}=\sqrt7\approx2.645751
$$

Der Effektivwert ist die Quadratwurzel des Mittelwerts der quadrierten Abtastwerte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[3] = {-2, 1, 4};
    Psh >> Fcc_FMTFIXED(Fcc_RMS($VT_X), 6) \L;
    ret 0;
::EFcc
```
```output
2.645751
```

### Fcc_CONVOLVE

$$
x=(1,2),\ h=(3,4),\quad y_k=\sum_i x_i h_{k-i},\quad y=(3,4+6,8)=(3,10,8)
$$

Die vollständige Faltung setzt Werte außerhalb der Indexbereiche auf null und liefert 2+2−1 = 3 Abtastwerte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKSIGNAL;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {1, 2};
    Vector $VT_H[2] = {3, 4};
    Vector $VT_R[1];
    $VT_R = Fcc_CONVOLVE($VT_X, $VT_H);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 10.000000 8.000000
```
