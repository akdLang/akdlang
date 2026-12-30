# AKODE

[🇺🇸 English](../../en/libraries/AKODE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKODE.md) · [🇪🇸 Español](../../es-ES/libraries/AKODE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKODE.md) · [🇩🇪 Deutsch](AKODE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKODE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKODE.md)

Anfangswertprobleme, y' = f(t, y).

| Verfahren | Eine Gleichung | System | Ordnung |
|---|---|---|---:|
| Euler | `ODEEULER` | `ODEEULERSYS` | 1 |
| Verbessertes Euler-Verfahren (Heun) | `ODEHEUN` | `ODEHEUNSYS` | 2 |
| Klassisches Runge-Kutta-Verfahren | `ODERK4` | `ODERK4SYS` | 4 |
| Dormand-Prince mit adaptiver Schrittweite | – | `ODEADAPT` | 5 |

- Die Endzeit kann vor der Anfangszeit liegen.
- `ODEPATH` gibt die gesamte Trajektorie mit der Zeit in der ersten Spalte zurück. Eine Matrix besitzt bis zu 8.192 Elemente, daher darf (Schritte + 1) × (Komponenten + 1) diesen Wert nicht überschreiten.
- Bei `ODEADAPT` ist die Toleranz der Fehler pro Schritt, relativ zu max(1, |y|). Der akkumulierte Fehler kann größer sein.
- `ODESTEPS` gibt akzeptierte Schritte an, `ODEREFUSED` die wiederholten.

**Einschränkungen.** Die Verfahren sind explizit. Steife Probleme erfordern sehr kleine Schritte und können am Limit anhalten.

**Fehler.** Lösung außerhalb des Double-Wertebereichs, Schritt kleiner als die Zeitauflösung, erreichtes Schrittlimit und Ableitung mit abweichender Dimension.

[Ausführbares Beispiel](../../../examples/libraries/akode.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_ODEEULER(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Lösung bei T1 nach Euler |
| `Fcc_ODEHEUN(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Lösung bei T1 nach dem verbesserten Euler-Verfahren |
| `Fcc_ODERK4(FBACK Double(Double, Double) Funcao, Double T0, Double Y0, Double T1, Int Passos)` | Double | Lösung bei T1 nach Runge-Kutta vierter Ordnung |
| `Fcc_ODEEULERSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System nach Euler |
| `Fcc_ODEHEUNSYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System nach dem verbesserten Euler-Verfahren |
| `Fcc_ODERK4SYS(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Vector | System nach Runge-Kutta vierter Ordnung |
| `Fcc_ODEPATH(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Int Passos)` | Matrix | Bahn nach Runge-Kutta: t und Zustand je Zeile |
| `Fcc_ODEADAPT(FBACK Vector(Double, Vector) Funcao, Double T0, Vector Y0, Double T1, Double Tolerancia, Int Limite)` | Vector | System mit automatischer Schrittweite (Dormand-Prince 5(4)) |
| `Fcc_ODESTEPS()` | Int | Akzeptierte Schritte der letzten Lösung |
| `Fcc_ODEREFUSED()` | Int | Von der letzten adaptiven Lösung wiederholte Schritte |

## Durchgerechnete Beispiele

Die Verfahren mit fester Schrittweite akzeptieren 1 bis 10.000.000 Schritte; `ODEADAPT` akzeptiert Toleranzen von `1e-14` bis `1`. Die Matrix von `ODEPATH` darf einschließlich der Zeitspalte höchstens 8.192 Elemente enthalten. Die Ableitung muss dieselbe Dimension wie der Zustand haben. Die Beispiele verwenden dimensionslose Größen; sechs Nachkommastellen sind ein Ausgabeformat, keine Genauigkeitsgarantie.

### Fcc_ODEEULER

$$
h=\frac12,\quad y_{n+1}=y_n+h y_n,\quad y_2=(1+h)^2=\frac94
$$

Für das dimensionslose Anfangswertproblem $y'=y,\ y(0)=1$ werden zwei gleich große Schritte von 0 bis 1 ausgeführt. Der exakte Wert ist $e$; die Ergebnisse sind numerische Näherungen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEEULER(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.250000
```

### Fcc_ODEHEUN

$$
h=\frac12,\quad y_{n+1}=y_n\left(1+h+\frac{h^2}{2}\right),\quad y_2=\left(\frac{13}{8}\right)^2=\frac{169}{64}
$$

Für das dimensionslose Anfangswertproblem $y'=y,\ y(0)=1$ werden zwei gleich große Schritte von 0 bis 1 ausgeführt. Der exakte Wert ist $e$; die Ergebnisse sind numerische Näherungen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODEHEUN(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.640625
```

### Fcc_ODERK4

$$
h=\frac12,\quad R(z)=1+z+\frac{z^2}{2}+\frac{z^3}{6}+\frac{z^4}{24},\quad y_2=R(h)^2=\left(\frac{211}{128}\right)^2\approx2.717346
$$

Für das dimensionslose Anfangswertproblem $y'=y,\ y(0)=1$ werden zwei gleich große Schritte von 0 bis 1 ausgeführt. Der exakte Wert ist $e$; die Ergebnisse sind numerische Näherungen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.717346
```

### Fcc_ODEEULERSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=(I+hA)^2\binom10=\binom{3/4}{-1}
$$

Beim dimensionslosen Oszillator $x'=v,\ v'=-x$ beginnt man bei $(1,0)$ und führt zwei gleich große Schritte bis zum Zeitpunkt 1 aus. Der exakte Zustand ist $(\cos 1,-\sin 1)$.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEEULERSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.750000 -1.000000
```

### Fcc_ODEHEUNSYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad y_2=\left(I+hA+\frac{h^2A^2}{2}\right)^2\binom10=\binom{33/64}{-7/8}
$$

Beim dimensionslosen Oszillator $x'=v,\ v'=-x$ beginnt man bei $(1,0)$ und führt zwei gleich große Schritte bis zum Zeitpunkt 1 aus. Der exakte Zustand ist $(\cos 1,-\sin 1)$.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEHEUNSYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.515625 -0.875000
```

### Fcc_ODERK4SYS

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad h=\frac12,\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad y_2=R(hA)^2\binom10\approx\binom{0.540588}{-0.841037}
$$

Beim dimensionslosen Oszillator $x'=v,\ v'=-x$ beginnt man bei $(1,0)$ und führt zwei gleich große Schritte bis zum Zeitpunkt 1 aus. Der exakte Zustand ist $(\cos 1,-\sin 1)$.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODERK4SYS(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540588 -0.841037
```

### Fcc_ODEPATH

$$
A=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad R(Z)=I+Z+\frac{Z^2}{2}+\frac{Z^3}{6}+\frac{Z^4}{24},\quad h=\frac12,\quad P_n=(nh,x_n,v_n),\quad y_{n+1}=R(hA)y_n
$$

Die mit dem klassischen RK4 berechnete Trajektorie enthält drei Zeilen einschließlich des Anfangszustands. Jede Zeile gibt Zeit, Position und Geschwindigkeit auf sechs Nachkommastellen gerundet aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Matrix $VT_R[1][1];
    $VT_R = Fcc_ODEPATH(Fcc_RATE, 0, $VT_Y0, 1, 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[2][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2][2], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 1.000000 0.000000
0.500000 0.877604 -0.479167
1.000000 0.540588 -0.841037
```

### Fcc_ODEADAPT

$$
x'=v,\quad v'=-x,\quad (x(0),v(0))=(1,0),\quad (x(1),v(1))=(\cos 1,-\sin 1)\approx(0.540302,-0.841471)
$$

Das adaptive Dormand–Prince-Verfahren verwendet die lokale Toleranz `1e-10` und eine Schrittgrenze von 1000. Die Toleranz ist keine Schranke für den globalen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;
CALL_LIB AKFORMAT;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[2];
    $VT_D[0] = $VT_Y[1];
    $VT_D[1] = -$VT_Y[0];
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[2] = {1, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-10, 1000);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
0.540302 -0.841471
```

### Fcc_ODESTEPS

$$
h=\frac{1-0}{4}=\frac14,\quad N_{\mathrm{accepted}}=4
$$

Nach einer erfolgreichen RK4-Lösung mit vier festen Schritten wird der Zähler der akzeptierten Schritte abgefragt.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;

Double Fcc_RATE(Double $VR_T, Double $VR_Y) ::
    ret $VR_Y;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_ODERK4(Fcc_RATE, 0, 1, 1, 4);
    Psh >> Fcc_ODESTEPS() \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ODEREFUSED

$$
y'=1,\quad y(0)=0,\quad y(t)=t,\quad N_{\mathrm{retried}}=0
$$

Eine konstante Ableitung verursacht in diesem Beispiel keinen Diskretisierungsfehler; das adaptive Verfahren muss keine Versuchsschritte verwerfen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKODE;

Vector Fcc_RATE(Double $VR_T, Vector $VT_Y) ::
    Vector $VT_D[1] = {1};
    ret $VT_D;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_Y0[1] = {0};
    Vector $VT_R[1];
    $VT_R = Fcc_ODEADAPT(Fcc_RATE, 0, $VT_Y0, 1, 1e-8, 1000);
    Psh >> Fcc_ODEREFUSED() \L;
    ret 0;
::EFcc
```
```output
0
```
