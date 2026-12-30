# AKFFT

[🇺🇸 English](../../en/libraries/AKFFT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFFT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFFT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFFT.md) · [🇩🇪 Deutsch](AKFFT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFFT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFFT.md)

Diskrete Fourier-Transformation.

- **Bis zu 4.096 Abtastwerte**, beliebiger Anzahl, nicht nur Zweierpotenzen. Die Grenze ergibt sich aus Matrix mit bis zu 8.192 Elementen.
- Ein Spektrum ist eine Matrix mit einer Zeile pro Frequenz und zwei Spalten, Real- und Imaginärteil. `FFTBIN` und `FFTSETBIN` tauschen eine Zeile gegen einen Complex-Wert aus AKCOMPLEX aus.
- Die Vorwärtstransformation teilt nicht durch N, die Rücktransformation schon. `IFFTREAL(FFT(x))` gibt x zurück.
- `FFTFREQ` gibt die Frequenz jeder Zeile an. Die der zweiten Hälfte sind negativ.
- `IFFTREAL` lehnt ein Spektrum ab, das keinem reellen Signal entspricht.
- `DFT` berechnet nach der Definition und dient zur Kontrolle.

**Genauigkeit.** Der relative Fehler liegt bei etwa 1e-15 für Zweierpotenzen und 1e-14 bei anderen Größen.

[Ausführbares Beispiel](../../../examples/libraries/akfft.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_FFT(Vector Sinal)` | Matrix | Spektrum eines reellen Signals mit bis zu 4096 Abtastwerten |
| `Fcc_FFTCOMPLEX(Matrix Sinal)` | Matrix | Spektrum eines komplexen Signals mit zwei Spalten |
| `Fcc_IFFT(Matrix Espectro)` | Matrix | Inverse Transformation mit zwei Spalten |
| `Fcc_IFFTREAL(Matrix Espectro)` | Vector | Reelles Signal des Spektrums |
| `Fcc_DFT(Vector Sinal)` | Matrix | Spektrum nach der Definition |
| `Fcc_MAGNITUDE(Matrix Espectro)` | Vector | Betrag jeder Frequenz |
| `Fcc_PHASE(Matrix Espectro)` | Vector | Phase jeder Frequenz im Bogenmaß |
| `Fcc_POWERSPECTRUM(Matrix Espectro)` | Vector | Quadrat des Betrags geteilt durch N |
| `Fcc_FFTFREQ(Int Amostras, Double Taxa)` | Vector | Frequenz jeder Zeile des Spektrums |
| `Fcc_FFTSHIFT(Matrix Espectro)` | Matrix | Setzt die Frequenz null in die Mitte |
| `Fcc_FFTBIN(Matrix Espectro, Int Indice)` | Complex | Complex-Wert der Frequenz |
| `Fcc_FFTSETBIN(Matrix Espectro, Int Indice, Complex Valor)` | Void | Ändert den Wert der Frequenz |

## Durchgerechnete Beispiele

Die Indizierung beginnt bei null. N ist die Anzahl der Abtastwerte (1–4096); x ist ein reelles Signal, z ein komplexes Signal, X das Spektrum, a und b dessen Real- und Imaginärteil. Spektren haben N Zeilen und zwei Spalten. Die Transformationen und Spektralberechnungen verlangen endliche Eingaben; nicht endliche Ergebnisse werden abgelehnt. Die Amplituden der Beispiele sind dimensionslos; die Abtastrate wird in Hz und die Phase im Bogenmaß angegeben. Sechs Nachkommastellen sind ein Ausgabeformat, keine Genauigkeitsgarantie.

### Fcc_FFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Vorwärtstransformation; der Real- und anschließend der Imaginärteil der zweiten Zeile werden ausgegeben.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_FFTCOMPLEX

$$
X_k=\sum_{n=0}^{N-1}z_n e^{-2\pi i kn/N},\quad z=(1+i,2-i)\Longrightarrow X_0=3,\ X_1=-1+2i
$$

Komplexe Vorwärtstransformation; beide Zeilen werden ausgegeben, jeweils Real- und dann Imaginärteil.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,1},{2,-1}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTCOMPLEX($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[0][1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
0.000000
-1.000000
2.000000
```

### Fcc_IFFT

$$
z_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X=(3,-1+2i)\Longrightarrow z_1=2-i
$$

Mit N normierte Rücktransformation; der zweite Abtastwert wird ausgegeben.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,2}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_IFFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
-1.000000
```

### Fcc_IFFTREAL

$$
x_n=\frac1N\sum_{k=0}^{N-1}X_k e^{2\pi i kn/N},\quad X_{(-k)\bmod N}=\overline{X_k},\quad X=(3,-1)\Longrightarrow x=(1,2)
$$

Die Rücktransformation reeller Signale erfordert konjugierte Symmetrie, geprüft mit einer Toleranz vom 10⁻⁹-Fachen des maximalen Betrags.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,0},{-1,0}};
    Vector $VT_R = Fcc_IFFTREAL($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
2.000000
```

### Fcc_DFT

$$
X_k=\sum_{n=0}^{N-1}x_n e^{-2\pi i kn/N},\quad x=(1,2,3,4)\Longrightarrow X_1=-2+2i
$$

Direkte Berechnung derselben Transformation; als Referenz für kurze Signale geeignet.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_X[4] = {1,2,3,4};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_DFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
2.000000
```

### Fcc_MAGNITUDE

$$
M_k=|X_k|=\sqrt{a_k^2+b_k^2},\quad X_0=3+4i\Longrightarrow M_0=5
$$

Betrag der ersten Spektralkomponente.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{3,4}};
    Vector $VT_R = Fcc_MAGNITUDE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_PHASE

$$
\phi_k=\operatorname{atan2}(b_k,a_k),\quad X_0=i\Longrightarrow\phi_0=\frac{\pi}{2}\approx1.570796
$$

Phase der ersten Spektralkomponente; bei einem Betrag von null ist die Phase mathematisch nicht definiert.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[1][2] = {{0,1}};
    Vector $VT_R = Fcc_PHASE($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
1.570796
```

### Fcc_POWERSPECTRUM

$$
P_k=\frac{|X_k|^2}{N},\quad N=2,\ X_0=3+4i\Longrightarrow P_0=\frac{9+16}{2}=12.5
$$

Leistung der ersten Spektralkomponente; diese Normierung ist keine Berechnung der spektralen Leistungsdichte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{3,4},{0,1}};
    Vector $VT_R = Fcc_POWERSPECTRUM($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    ret 0;
::EFcc
```
```output
12.500000
```

### Fcc_FFTFREQ

$$
f_k=\frac{f_s}{N}\begin{cases}k&k<\lceil N/2\rceil\\{}k-N&k\ge\lceil N/2\rceil\end{cases},\quad N=4,\ f_s=8\Longrightarrow f=(0,2,-4,-2)
$$

Die Abtastrate muss endlich und positiv sein; bei geradem N ist die Nyquist-Frequenz negativ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Vector $VT_R = Fcc_FFTFREQ(4,8.0);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
2.000000
-4.000000
-2.000000
```

### Fcc_FFTSHIFT

$$
Y_{(k+\lfloor N/2\rfloor)\bmod N}=X_k,\quad X=(10,20,30,40)\Longrightarrow Y=(30,40,10,20)
$$

Zyklische Verschiebung der Zeilen um floor(N/2); dadurch liegt der Gleichanteil in der Mitte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[4][2] = {{10,0},{20,0},{30,0},{40,0}};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_FFTSHIFT($VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[3][0], 6) \L;
    ret 0;
::EFcc
```
```output
30.000000
40.000000
10.000000
20.000000
```

### Fcc_FFTBIN

$$
X_k=a_k+ib_k,\quad (a_1,b_1)=(3,4)\Longrightarrow X_1=3+4i
$$

Liest die zweite Spektralkomponente; ihre Teile werden getrennt ausgegeben. Ein ungültiger Index wird abgelehnt.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Complex $VR_Z = Fcc_FFTBIN($VT_X,1);
    Psh >> Fcc_FMTFIXED(Fcc_REAL($VR_Z), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_IMAG($VR_Z), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
4.000000
```

### Fcc_FFTSETBIN

$$
X'_j=\begin{cases}z&j=k\\X_j&j\ne k\end{cases},\quad X=(1,3+4i),\ k=1,\ z=5-2i\Longrightarrow X'=(1,5-2i)
$$

Ändert die zweite Spektralkomponente direkt im Spektrum; die erste bleibt unverändert. Ein ungültiger Index wird abgelehnt.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKFFT;
CALL_LIB AKCOMPLEX;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_X[2][2] = {{1,0},{3,4}};
    Fcc_FFTSETBIN($VT_X,1,Fcc_COMPLEX(5.0,-2.0));
    Psh >> Fcc_FMTFIXED($VT_X[0][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][0], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_X[1][1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
5.000000
-2.000000
```
