# AKRAND

[🇺🇸 English](../../en/libraries/AKRAND.md) · [🇧🇷 Português (Brasil)](../../libraries/AKRAND.md) · [🇪🇸 Español](../../es-ES/libraries/AKRAND.md) · [🇫🇷 Français](../../fr-FR/libraries/AKRAND.md) · [🇩🇪 Deutsch](AKRAND.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKRAND.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKRAND.md)

Reproduzierbare Pseudozufallszahlen aus einem Startwert. Sie eignen sich nicht für Sicherheitszwecke: Verwenden Sie `RANDOMHEX` aus [AKCRYPTO](AKCRYPTO.md).

[Ausführbares Beispiel](../../../examples/montecarlo.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Setzt den Startwert; liefert Int 0 |
| `Fcc_RANDOM()` | Double | Gleichverteilter Double in [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Gleichverteilter Int in [a,b], einschließlich, auch für ganz Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double in [a,b); bei Gleichheit a |
| `Fcc_NORMAL(Double, Double)` | Double | Normalverteilte Stichprobe; Abweichung >=0, bei null der Mittelwert |
| `Fcc_SHUFFLE(Vector)` | Vector | Neuer gemischter Vektor; das Original bleibt unverändert |

## Durchgerechnete Beispiele

Jedes Programm prüft eine deterministische Eigenschaft, statt eine bestimmte Zufallsfolge vorauszusetzen. Es gibt 1 aus, wenn die Eigenschaft erfüllt ist, andernfalls 0. Ein fester Startwert ermöglicht die Reproduktion der Folge mit derselben Implementierung; eine versionsübergreifende Reproduzierbarkeit ist nicht garantiert. Diese Tests weisen weder die Verteilungsqualität noch die kryptografische Sicherheit nach.

### Fcc_SEED

$$
R_1(s)=R_2(s),\quad s=42
$$

- **Berechnung:** R₁ = R₂ (seed = 42).
- **Definitionsbereich im Beispiel:** Ganzzahliger Startwert; die Funktion liefert 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Int $VR_STATUS = Fcc_SEED(42);
    Double $VR_A = Fcc_RANDOM();
    Fcc_SEED(42);
    Double $VR_B = Fcc_RANDOM();
    IF $VR_STATUS == 0 && $VR_A == $VR_B ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDOM

$$
X\in[0,1)
$$

- **Berechnung:** 0 ≤ x < 1.
- **Definitionsbereich im Beispiel:** Gleichverteilter Wert in [0,1).

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_RANDOM();
    IF $VR_X >= 0.0 && $VR_X < 1.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RANDINT

$$
\begin{gathered}
X\in\{a,a+1,\ldots,b\} \\
 3\le X\le7,\quad X\in\mathbb Z 
\end{gathered}
$$

- **Berechnung:** 3 ≤ k ≤ 7; k ∈ ℤ.
- **Definitionsbereich im Beispiel:** Ganzzahlige Grenzen a ≤ b, beide eingeschlossen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Int $VR_X = Fcc_RANDINT(3, 7);
    IF $VR_X >= 3 && $VR_X <= 7 && Fcc_RANDINT(5, 5) == 5 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_UNIFORM

$$
\begin{gathered}
a\le X<b,\quad a<b \\
2\le X<5,\quad U(2,2)=2 
\end{gathered}
$$

- **Berechnung:** 2 ≤ x < 5; U(2,2)=2.
- **Definitionsbereich im Beispiel:** Endliche Grenzen a ≤ b; bei Gleichheit wird a zurückgegeben.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_UNIFORM(2.0, 5.0);
    IF $VR_X >= 2.0 && $VR_X < 5.0 && Fcc_UNIFORM(2.0, 2.0) == 2.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_NORMAL

$$
\begin{gathered}
X=\mu+\sigma Z,\quad Z\sim\mathcal N(0,1) \\
\sigma=0\Rightarrow X=\mu=4 
\end{gathered}
$$

- **Berechnung:** σ=0 ⇒ X=μ=4.
- **Definitionsbereich im Beispiel:** Endlicher Mittelwert und endliche Standardabweichung σ ≥ 0; bei σ=0 wird der Mittelwert zurückgegeben.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Double $VR_X = Fcc_NORMAL(4.0, 0.0);
    IF $VR_X == 4.0 ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```

### Fcc_SHUFFLE

$$
\begin{gathered}
Y=(x_{\pi(1)},\ldots,x_{\pi(n)}),\quad\pi\in S_n \\
 \operatorname{sort}(Y)=(1,2,3) 
\end{gathered}
$$

- **Berechnung:** sort(Y)=[1,2,3]; X=[1,2,3].
- **Definitionsbereich im Beispiel:** Der zurückgegebene Vektor ist eine Permutation; die Eingabe bleibt unverändert.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKRAND;

Int Fcc_MAIN() ::
    Fcc_SEED(42);
    Vector $VT_X[3] = {1, 2, 3};
    Vector $VT_Y = Fcc_SHUFFLE($VT_X);
    IF $VT_X[0] == 1.0 && $VT_X[1] == 2.0 && $VT_X[2] == 3.0 && ($VT_Y[0] == 1.0 || $VT_Y[1] == 1.0 || $VT_Y[2] == 1.0) && ($VT_Y[0] == 2.0 || $VT_Y[1] == 2.0 || $VT_Y[2] == 2.0) && ($VT_Y[0] == 3.0 || $VT_Y[1] == 3.0 || $VT_Y[2] == 3.0) ::
        Psh >> 1 \L;
    ELSE ::
        Psh >> 0 \L;
    ::EIF
    ret 0;
::EFcc
```
```output
1
```
