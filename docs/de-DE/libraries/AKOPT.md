# AKOPT

[🇺🇸 English](../../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKOPT.md) · [🇪🇸 Español](../../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](AKOPT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKOPT.md)

Minima und Maxima von Funktionen des Programms.

| Funktion | Verfahren | Einsatz |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Eine Variable in einem Intervall |
| `GOLDEN` | Goldener Schnitt | Eine Variable, vorhersehbare Konvergenz |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Ohne Gradienten, bis zu etwa 10 Variablen |
| `GRADMIN` | BFGS mit numerischem Gradienten | Glatte Funktion |
| `GRADMINWITH` | BFGS mit Gradient des Programms | Glatte Funktion, höhere Genauigkeit |

- Die Funktion wird durch ihren Namen, etwa `Fcc_CUSTO`, oder über einen FBACK-Parameter übergeben.
- Alle Verfahren finden lediglich ein **lokales** Extremum. In einem Intervall mit mehreren Minima kann das Ergebnis jedes davon sein.
- **Prüfen Sie `OPTCONVERGED` nach jeder Suche.** Bei FALSE ist das Ergebnis der beste gefundene Punkt; `OPTSTATUS` nennt den Grund für das Anhalten der Suche.
- Bei `GRADMIN` bezieht sich die Toleranz auf den Gradienten. Der numerische Gradient erlaubt selten weniger als 1e-7.

**Fehler.** Umgekehrtes Intervall, nichtpositive Toleranz, Funktion mit NaN oder unendlich als Rückgabe und Gradient mit abweichender Dimension.

[Ausführbares Beispiel](../../../examples/libraries/akopt.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum im Intervall nach Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Maximum im Intervall nach Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Minimum im Intervall nach dem Goldenen Schnitt |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum ohne Ableitungen nach Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Maximum ohne Ableitungen nach Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum nach BFGS mit numerischem Gradienten |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Minimum nach BFGS mit dem Gradienten des Programms |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Numerischer Gradient |
| `Fcc_OPTCONVERGED()` | Bool | Gibt an, ob die letzte Suche die Toleranz erreicht hat |
| `Fcc_OPTITER()` | Int | Iterationen der letzten Suche |
| `Fcc_OPTVALUE()` | Double | Funktionswert am gefundenen Punkt |
| `Fcc_OPTSTATUS()` | Str | Grund für das Ende der letzten Suche |

## Durchgerechnete Beispiele

Alle Beispiele sind dimensionslos. Die Suche erfordert eine positive, endliche Toleranz und eine Iterationsgrenze von 1 bis 10.000.000. Das skalare Intervall muss aufsteigend sein. Prüfen Sie vor der Verwendung des Ergebnisses die Konvergenz; lokale Verfahren garantieren im Allgemeinen kein globales Optimum.

### Fcc_MINIMIZE1

$$
f(x)=(x-3)^2+5,\quad \underset{0\le x\le6}{\arg\min}\, f(x)=3
$$

Das Brent-Verfahren durchsucht das Intervall [0, 6]. Der positive quadratische Term zeigt, dass das Minimum bei 3 liegt. Geben Sie Konvergenz und Koordinate aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MAXIMIZE1

$$
f(x)=5-(x-3)^2,\quad \underset{0\le x\le6}{\arg\max}\, f(x)=3
$$

Das Brent-Verfahren durchsucht das Intervall [0, 6]. Der negative quadratische Term zeigt, dass das Maximum bei 3 liegt. Geben Sie Konvergenz und Koordinate aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret 5 - ($VR_X - 3)^2;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MAXIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_GOLDEN

$$
\varphi=\frac{1+\sqrt5}{2},\quad f(x)=(x-3)^2+5,\quad x_* =3
$$

Das Goldener-Schnitt-Verfahren verkleinert das Intervall [0, 6] in Richtung des Minimums bei 3. Geben Sie Konvergenz und Koordinate aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_GOLDEN(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MINIMIZE

$$
f(x,y)=(x-3)^2+2(y+1)^2+5,\quad \arg\min f=(3,-1)
$$

Nelder–Mead sucht ab (0, 0) ohne Ableitungen. Beide quadratischen Terme verschwinden bei (3, −1); geben Sie Konvergenz und Koordinaten aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MINIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_MAXIMIZE

$$
f(x,y)=5-(x-3)^2-2(y+1)^2,\quad \arg\max f=(3,-1)
$$

Nelder–Mead maximiert ab (0, 0) eine konkave quadratische Funktion. Beide quadratischen Terme verschwinden bei (3, −1); geben Sie Konvergenz und Koordinaten aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret 5 - ($VT_X[0] - 3)^2 - 2*($VT_X[1] + 1)^2;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MAXIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMIN

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS schätzt den Gradienten numerisch. Die positiv definite Hesse-Matrix zeigt, dass das eindeutige Minimum bei (3, −1) liegt. Geben Sie Konvergenz und Koordinaten aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMIN(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMINWITH

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

Übergeben Sie BFGS den analytischen Gradienten. Die positiv definite Hesse-Matrix zeigt, dass das eindeutige Minimum bei (3, −1) liegt. Geben Sie Konvergenz und Koordinaten aus.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Vector Fcc_GRAD(Vector $VT_X) ::
    Vector $VT_G[2];
    $VT_G[0] = 2*($VT_X[0] - 3);
    $VT_G[1] = 4*($VT_X[1] + 1);
    ret $VT_G;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMINWITH(Fcc_COST, Fcc_GRAD, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADIENT

$$
\nabla f(0,0)=(2(0-3),4(0+1))=(-6,4)
$$

Schätzen Sie den Gradienten der vorherigen quadratischen Funktion bei (0, 0). Die exakten partiellen Ableitungen sind −6 und 4.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADIENT(Fcc_COST, $VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
-6.0000 4.0000
```

### Fcc_OPTCONVERGED

$$
x_*=3,\quad f(x_*)=5,\quad \varepsilon=10^{-8}
$$

Prüfen Sie nach der skalaren Minimierung, ob die geforderte Toleranz erreicht wurde; 1 steht für wahr.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTCONVERGED()) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTITER

$$
1\le n_{\mathrm{iter}}\le1000
$$

Prüfen Sie nach der skalaren Minimierung, ob die Iterationszahl positiv ist und die Obergrenze nicht überschreitet. Die genaue Anzahl hängt von der Implementierung ab.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTITER() > 0 && Fcc_OPTITER() <= 1000) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTVALUE

$$
f(x_*)=f(3)=(3-3)^2+5=5
$$

Lesen Sie nach der skalaren Minimierung den Wert der Zielfunktion aus, nicht die Koordinate des Minimums.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_FMTFIXED(Fcc_OPTVALUE(), 4)) \L;
    ret 0;
::EFcc
```
```output
5.0000
```

### Fcc_OPTSTATUS

$$
x_*=3,\quad f(x_*)=5
$$

Prüfen Sie nach der skalaren Minimierung, ob die Statusmeldung nicht leer ist. Der Wortlaut kann von der eingestellten Sprache abhängen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTSTATUS() != "") \L;
    ret 0;
::EFcc
```
```output
1
```
