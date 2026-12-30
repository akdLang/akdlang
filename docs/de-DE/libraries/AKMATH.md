# AKMATH

[🇺🇸 English](../../en/libraries/AKMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMATH.md) · [🇪🇸 Español](../../es-ES/libraries/AKMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMATH.md) · [🇩🇪 Deutsch](AKMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMATH.md)

Elementare mathematische Funktionen für Int und Double. Winkel werden im Bogenmaß angegeben; `PI` ist eine Konstante der Sprache.

[Ausführbares Beispiel](../../../examples/calculo.akdl) · [Alle Bibliotheken](../libraries.md)

## Runden und Abschneiden

| Ich benötige | Verwenden |
|---|---|
| Zahl mit N Nachkommastellen zum Weiterrechnen | `Fcc_ROUND(Valor, N)` |
| Text mit N Nachkommastellen zur Darstellung | `Fcc_FMTFIXED(Valor, N)` aus AKFORMAT |
| Nächstgelegene Ganzzahl | `Fcc_ROUNDINT(Valor)` aus AKCONVERT |
| Abschneiden des Nachkommaanteils | `Int(Valor)` |
| Abschneiden des Nachkommaanteils unter Beibehaltung von Double, auch außerhalb des Int-Wertebereichs | `Fcc_TRUNC(Valor)` |
| Nur den Nachkommaanteil | `Fcc_FRAC(Valor)` |
| Exakte Geldbeträge | Cent in Int und `Fcc_FMTMONEY` oder BigRat |

`Fcc_ROUND` entscheidet wie `Fcc_FMTFIXED` anhand des exakten Binärwerts. Deshalb wird aus 2.675 der Wert 2.67: Der zu 2.675 nächstgelegene Double-Wert liegt etwas darunter.

Die nach den ersten 14 hinzugefügten Funktionen, ab `ROUND`, reservieren ihren Namen nicht. Ein Programm mit einer bereits vorhandenen eigenen `Fcc_ROUND` verwendet weiterhin diese.

## Definitionsbereiche und Sonderwerte

Eine Funktion, die Double zurückgibt, beendet das Programm nicht aufgrund ihres Wertes: Außerhalb des Definitionsbereichs ist das Ergebnis NaN, und ein zu großes Ergebnis ist unendlich. `Fcc_SIGN` gibt Int zurück, das NaN nicht darstellen kann; erhält die Funktion NaN, beendet sie deshalb das Programm mit einem Fehler. Innerhalb eines Verfahrens von AKSOLVER oder AKFLUX gelten zusätzlich die Regeln des jeweiligen Verfahrens für Unterlauf und endliche Werte.

| Funktion | NaN, wenn | An den Grenzen |
|---|---|---|
| `Fcc_CBRT` | Nie, außer bei NaN als Eingabe | Akzeptiert negative Zahlen: -8 ergibt -2 |
| `Fcc_NROOT` | Ordnung kleiner als 1 oder negativer Wert bei gerader Ordnung | Ungerade Ordnung akzeptiert negative Zahlen: Die fünfte Wurzel aus -32 ist -2 |
| `Fcc_LOG2` | Negativer Wert | Null ergibt wie bei `Fcc_LN` minus unendlich |
| `Fcc_LOGBASE` | Negativer Wert oder Basis kleiner oder gleich 0, gleich 1 oder unendlich | Null ergibt bei Basis größer als 1 minus unendlich, bei kleinerer Basis plus unendlich |
| `Fcc_LOG1P` | Wert kleiner als -1 | -1 ergibt minus unendlich |
| `Fcc_FRAC` | Unendlicher Wert | Erhält das Vorzeichen: -2.75 ergibt -0.75 |
| `Fcc_HYPOT` | Eine Seite ist NaN, die andere nicht unendlich | Eine unendliche Seite ergibt unendlich |
| `Fcc_SINH`, `Fcc_COSH`, `Fcc_EXPM1` | Nie, außer bei NaN als Eingabe | Unendlich, wenn das Ergebnis nicht in Double passt |
| `Fcc_ACOSH` | Wert kleiner als 1 | 1 ergibt 0 |
| `Fcc_ATANH` | Wert außerhalb von -1 bis 1 | -1 und 1 ergeben minus bzw. plus unendlich |
| `Fcc_HARMONIC` | N negativ | 0 ergibt 0 |

**Genauigkeit:** Nahe null sollten Sie `Fcc_LOG1P(X)` anstelle von `Fcc_LN(1+X)` und `Fcc_EXPM1(X)` anstelle von `Fcc_EXP(X)-1` verwenden. Ziehen Sie außerdem die hyperbolischen Funktionen den entsprechenden Formeln mit `Fcc_EXP` vor. Die Formeln verlieren durch Auslöschung Stellen. Die Tests vergleichen die Funktionen mit einer relativen Toleranz von 1e-15 mit Werten, die auf 60 Stellen berechnet wurden.

## Ganze Zahlen

Die zahlentheoretischen Funktionen arbeiten exakt mit Int. Ein Int verfügt über keinen Wert für „außerhalb des Definitionsbereichs“; deshalb beendet ein ungültiges Argument oder ein nicht darstellbares Ergebnis das Programm mit einem Fehler. Funktionen mit Rückgabetyp Bool antworten mit FALSE.

`Fcc_PRIMES`, `Fcc_DIVISORS` und `Fcc_PRIMEFACTORS` füllen ein Int-Array des Programms und geben die Anzahl zurück. Die übrigen Positionen bleiben unverändert. Passen die Ergebnisse nicht hinein, endet das Programm mit einem Fehler, der die Anzahl nennt. Eine Teilliste gibt es nie.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[62];
    Int $VR_N = Fcc_PRIMEFACTORS(360, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

| Funktion | Immer ausreichende Größe |
|---|---|
| `Fcc_PRIMEFACTORS` | 62 |
| `Fcc_DIVISORS` | 103680 für jeden Int; 1344 für Zahlen bis 1 Milliarde |
| `Fcc_PRIMES` | Die Anzahl der Zahlen im Intervall. Zwischen 1 und 1.000.000 liegen 78.498 Primzahlen |

| Funktion | Grenzen |
|---|---|
| `Fcc_ISPRIME` | Miller-Rabin mit Basen, die das Ergebnis für den gesamten Int-Wertebereich beweisen. Nicht probabilistisch |
| `Fcc_PRIMES` | Bis zu 10.000.000 Zahlen pro Aufruf, mit Inicio kleiner oder gleich Fim. Größere Intervalle in Teile aufteilen |
| `Fcc_PRIMEFACTORS`, `Fcc_DIVISORS`, `Fcc_TOTIENT` | Zahl größer als null |
| `Fcc_GCD`, `Fcc_LCM` | Das Ergebnis ist nie negativ. `Fcc_GCD(0, 0)` ist 0 |
| `Fcc_MODPOW` | Exponent ab 0, Modul größer als 0. Akzeptiert negative Basis |
| `Fcc_MODINV` | Modul größer als 1 und teilerfremde Zahlen |

**Sicherheit:** `Fcc_MODPOW` und `Fcc_MODINV` sind nicht für Kryptografie geeignet. Die Laufzeit hängt von den Werten ab und kann einen Schlüssel offenlegen; außerdem sind 63 Bit zu wenig. Verwenden Sie [AKCRYPTO](AKCRYPTO.md).

## Folgen

Die Folgen beginnen bei Index 0. Diejenigen mit Rückgabetyp Int sind exakt. Ein negativer Index oder ein nicht in Int darstellbares Folgenglied beendet das Programm mit einem Fehler.

| Funktion | Erste Folgenglieder | Größter Index |
|---|---|---:|
| `Fcc_FIBONACCI` | 0, 1, 1, 2, 3, 5 | 92 |
| `Fcc_LUCAS` | 2, 1, 3, 4, 7, 11 | 90 |
| `Fcc_TRIBONACCI` | 0, 0, 1, 1, 2, 4 | 74 |
| `Fcc_PELL` | 0, 1, 2, 5, 12, 29 | 50 |
| `Fcc_CATALAN` | 1, 1, 2, 5, 14, 42 | 35 |
| `Fcc_BELL` | 1, 1, 2, 5, 15, 52 | 25 |
| `Fcc_TRIANGULAR` | 0, 1, 3, 6, 10, 15 | 4294967295 |

`Fcc_FIBONACCI_RANGE` wählt die Folgenglieder nach dem **Wert**, `Fcc_FIBONACCI_TERMS` nach dem **Index**. Beide schließen die Grenzen ein, füllen ein Int-Array und geben wie `Fcc_PRIMES` die Anzahl zurück. Ein Array mit 93 Positionen ist immer ausreichend. Ist es zu klein, endet das Programm mit einem Fehler, der die Anzahl der Folgenglieder nennt. Die erste Grenze muss kleiner oder gleich der zweiten sein; ein umgekehrtes Intervall führt ebenfalls zu einem Fehler.

```akdl
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_F[93];
    Int $VR_N = Fcc_FIBONACCI_RANGE(0, 1000, $VR_F);
    FOR Int $VR_I = 0; $VR_I < $VR_N; $VR_I++ ::
        Psh >> $VR_F[$VR_I] >> " ";
    ::EFOR
    ret 0;
::EFcc
```

Das Folgenglied 1 tritt zweimal auf, bei den Indizes 1 und 2; `Fcc_FIBONACCI_RANGE` behält beide bei. Das Werteintervall kann mit einem negativen Wert beginnen und enthält möglicherweise gar kein Folgenglied: In diesem Fall ist die Anzahl 0. `Fcc_ISFIBONACCI` antwortet bei negativen Werten mit FALSE.

`Fcc_HARMONIC` gibt Double zurück und akzeptiert jedes N ab 0 in konstanter Zeit. Bis 64 addiert die Funktion die Folgenglieder. Darüber verwendet sie die Euler-Maclaurin-Reihe.

## Spezielle Funktionen

Sie folgen der Regel für Funktionen mit Rückgabetyp Double: NaN außerhalb des Definitionsbereichs und unendlich, wenn die Funktion gegen unendlich strebt oder das Ergebnis nicht darstellbar ist. NaN als Argument ergibt NaN.

| Funktion | NaN, wenn | An den Grenzen |
|---|---|---|
| `Fcc_GAMMA` | Null, negative Ganzzahl oder minus unendlich | Ab 171,63 unendlich. Verwenden Sie `Fcc_LGAMMA` |
| `Fcc_LGAMMA` | Nie, außer bei NaN als Eingabe | Null, negative Ganzzahl und unendlich ergeben unendlich. Das Vorzeichen von Gamma geht verloren |
| `Fcc_BETA` | Ein Argument negativ oder null zusammen mit unendlich | Null ergibt unendlich und unendlich ergibt 0 |
| `Fcc_ERF`, `Fcc_ERFC` | Nie, außer bei NaN als Eingabe | `Fcc_ERFC` ergibt ab 27,3 den Wert 0 |
| `Fcc_BESSELJ` | Negative Ordnung oder Ordnung größer als 1000000 | Akzeptiert negatives X. Unendlich ergibt 0 |
| `Fcc_BESSELY` | Dieselben Ordnungsgrenzen oder negatives X | Null ergibt minus unendlich. Unendlich ergibt 0 |
| `Fcc_ZETA` | X kleiner als 1 | 1 ergibt unendlich und unendlich ergibt 1 |
| `Fcc_LAMBERTW` | X kleiner als -1/e | -1/e ergibt -1 |

Der zu -1/e nächstgelegene Double-Wert liegt etwas unter dem exakten Wert. `Fcc_LAMBERTW` akzeptiert diesen Double-Wert als -1/e, sodass `Fcc_LAMBERTW(-1.0/Fcc_EXP(1.0))` den Wert -1 ergibt.

**Genauigkeit:** Für große X bevorzugen Sie `Fcc_ERFC(X)` gegenüber `1-Fcc_ERF(X)`, und `Fcc_BETA(X, Y)` gegenüber der Formel mit `Fcc_GAMMA`, deren Ergebnis nicht in Double passt, oder mit `Fcc_LGAMMA`, die Stellen verliert. Die Berechnung verwendet erweiterte Genauigkeit; der Fehler liegt bei etwa einer Einheit der letzten Stelle. Ausnahmen sind `Fcc_BESSELJ` und `Fcc_BESSELY` nahe einer Nullstelle: Dort wächst der relative Fehler, der absolute Fehler bleibt jedoch bei Ergebnissen bis 1 unter 1e-16.

**Zeit:** Bei `Fcc_BESSELJ` und `Fcc_BESSELY` wächst die Laufzeit mit der Ordnung. Bei Ordnung 1000000 dauert ein Aufruf einige Millisekunden.

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_SQRT(Number)` | Double | Quadratwurzel |
| `Fcc_SIN(Number)` | Double | Sinus eines Winkels im Bogenmaß |
| `Fcc_COS(Number)` | Double | Kosinus eines Winkels im Bogenmaß |
| `Fcc_TAN(Number)` | Double | Tangens eines Winkels im Bogenmaß |
| `Fcc_LN(Number)` | Double | Natürlicher Logarithmus |
| `Fcc_LOG(Number)` | Double | Logarithmus zur Basis 10 |
| `Fcc_LOG10(Number)` | Double | Logarithmus zur Basis 10 |
| `Fcc_EXP(Number)` | Double | Natürliche Exponentialfunktion |
| `Fcc_ABS(Number)` | Int/Double | Absolutwert (Int bleibt erhalten; andere Typen liefern Double) |
| `Fcc_POW(Number, Number)` | Double | Potenz als Double |
| `Fcc_FLOOR(Number)` | Double | Rundet ab (Double) |
| `Fcc_CEIL(Number)` | Double | Rundet auf (Double) |
| `Fcc_ISFINITE(Number)` | Int | Gibt an, ob der Wert endlich ist |
| `Fcc_ISNAN(Number)` | Int | Gibt an, ob der Wert NaN ist |
| `Fcc_ROUND(Double Valor, Int Casas)` | Double | Nächstgelegener Double mit den angegebenen Nachkommastellen, wie bei Fcc_FMTFIXED |
| `Fcc_ASIN(Double Valor)` | Double | Arkussinus im Bogenmaß, von -PI/2 bis PI/2 |
| `Fcc_ACOS(Double Valor)` | Double | Arkuskosinus im Bogenmaß, von 0 bis PI |
| `Fcc_ATAN(Double Valor)` | Double | Arkustangens im Bogenmaß, von -PI/2 bis PI/2 |
| `Fcc_ATAN2(Double Y, Double X)` | Double | Winkel des Punktes (X, Y) im Bogenmaß, von -PI bis PI |
| `Fcc_CBRT(Double Valor)` | Double | Reelle Kubikwurzel, auch von negativen Zahlen |
| `Fcc_NROOT(Double Valor, Int Ordem)` | Double | Reelle Wurzel der Ordnung 1 oder höher. Negative Zahlen nur bei ungerader Ordnung |
| `Fcc_LOG2(Double Valor)` | Double | Logarithmus zur Basis 2 |
| `Fcc_LOGBASE(Double Valor, Double Base)` | Double | Logarithmus zu einer positiven Basis ungleich 1 |
| `Fcc_LOG1P(Double Valor)` | Double | Natürlicher Logarithmus von 1 + Valor, genau nahe null |
| `Fcc_EXPM1(Double Valor)` | Double | Natürliche Exponentialfunktion minus 1, genau nahe null |
| `Fcc_SIGN(Double Valor)` | Int | Vorzeichen des Werts: -1, 0 oder 1. NaN beendet das Programm |
| `Fcc_TRUNC(Double Valor)` | Double | Entfernt den Nachkommaanteil, in Richtung null (Double) |
| `Fcc_FRAC(Double Valor)` | Double | Nachkommaanteil, mit dem Vorzeichen des Werts |
| `Fcc_HYPOT(Double A, Double B)` | Double | Hypotenuse, ohne Über- oder Unterlauf im Zwischenschritt |
| `Fcc_ISINF(Double Valor)` | Bool | Gibt an, ob der Wert unendlich ist, positiv oder negativ |
| `Fcc_SINH(Double Valor)` | Double | Sinus hyperbolicus |
| `Fcc_COSH(Double Valor)` | Double | Kosinus hyperbolicus |
| `Fcc_TANH(Double Valor)` | Double | Tangens hyperbolicus |
| `Fcc_ASINH(Double Valor)` | Double | Umkehrfunktion des Sinus hyperbolicus |
| `Fcc_ACOSH(Double Valor)` | Double | Umkehrfunktion des Kosinus hyperbolicus, für Werte ab 1 |
| `Fcc_ATANH(Double Valor)` | Double | Umkehrfunktion des Tangens hyperbolicus, von -1 bis 1 |
| `Fcc_ISPRIME(Int N)` | Bool | Gibt an, ob N eine Primzahl ist, bewiesen für jeden Int |
| `Fcc_PRIMES(Int Inicio, Int Fim, Int[] Primos)` | Int | Füllt das Array mit den Primzahlen von Inicio bis Fim, in Reihenfolge. Gibt die Anzahl zurück |
| `Fcc_NEXTPRIME(Int N)` | Int | Kleinste Primzahl größer als N |
| `Fcc_GCD(Int A, Int B)` | Int | Größter gemeinsamer Teiler |
| `Fcc_LCM(Int A, Int B)` | Int | Kleinstes gemeinsames Vielfaches. Mit null ist das Ergebnis null |
| `Fcc_DIVISORS(Int N, Int[] Divisores)` | Int | Füllt das Array mit den positiven Teilern, in Reihenfolge. Gibt die Anzahl zurück |
| `Fcc_PRIMEFACTORS(Int N, Int[] Fatores)` | Int | Füllt das Array mit den Primfaktoren, in Reihenfolge und mit Wiederholung. Gibt die Anzahl zurück |
| `Fcc_TOTIENT(Int N)` | Int | Anzahl der zu N teilerfremden Zahlen von 1 bis N (Euler) |
| `Fcc_ISEVEN(Int N)` | Bool | Gibt an, ob N gerade ist |
| `Fcc_ISODD(Int N)` | Bool | Gibt an, ob N ungerade ist |
| `Fcc_ISPERFECT(Int N)` | Bool | Gibt an, ob N gleich der Summe seiner echten Teiler ist |
| `Fcc_ISPERFECTSQUARE(Int N)` | Bool | Gibt an, ob N das Quadrat einer ganzen Zahl ist |
| `Fcc_MODPOW(Int Base, Int Expoente, Int Modulo)` | Int | Rest von Base hoch Expoente, ohne Überlauf. Das Ergebnis liegt zwischen 0 und Modulo-1 |
| `Fcc_MODINV(Int N, Int Modulo)` | Int | Inverses von N im Modul, von 1 bis Modulo-1. Erfordert teilerfremde Zahlen |
| `Fcc_ISQRT(Int N)` | Int | Ganzzahlige Quadratwurzel, abgerundet |
| `Fcc_FIBONACCI(Int N)` | Int | Glied N der Fibonacci-Folge, mit N von 0 bis 92 |
| `Fcc_FIBONACCI_RANGE(Int Inicio, Int Fim, Int[] Termos)` | Int | Füllt das Array mit den Fibonacci-Gliedern, deren Wert zwischen Inicio und Fim liegt. Gibt die Anzahl zurück |
| `Fcc_FIBONACCI_TERMS(Int Primeiro, Int Ultimo, Int[] Termos)` | Int | Füllt das Array mit den Fibonacci-Gliedern vom Index Primeiro bis Ultimo. Gibt die Anzahl zurück |
| `Fcc_ISFIBONACCI(Int N)` | Bool | Gibt an, ob N zur Fibonacci-Folge gehört |
| `Fcc_LUCAS(Int N)` | Int | Glied N der Lucas-Folge (2, 1, 3, 4...), mit N von 0 bis 90 |
| `Fcc_TRIBONACCI(Int N)` | Int | Glied N der Tribonacci-Folge (0, 0, 1, 1, 2...), mit N von 0 bis 74 |
| `Fcc_CATALAN(Int N)` | Int | Catalan-Zahl der Ordnung N, von 0 bis 35 |
| `Fcc_BELL(Int N)` | Int | Anzahl der Partitionen einer Menge mit N Elementen, mit N von 0 bis 25 |
| `Fcc_PELL(Int N)` | Int | Glied N der Pell-Folge (0, 1, 2, 5...), mit N von 0 bis 50 |
| `Fcc_TRIANGULAR(Int N)` | Int | Summe der ganzen Zahlen von 1 bis N, mit N von 0 bis 4294967295 |
| `Fcc_HARMONIC(Int N)` | Double | Summe von 1/K für K von 1 bis N. Null ergibt 0, eine negative Zahl NaN |
| `Fcc_GAMMA(Double X)` | Double | Gammafunktion. Für positive ganze Zahlen die Fakultät von X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Natürlicher Logarithmus des Betrags der Gammafunktion |
| `Fcc_BETA(Double X, Double Y)` | Double | Betafunktion positiver Zahlen |
| `Fcc_ERF(Double X)` | Double | Fehlerfunktion |
| `Fcc_ERFC(Double X)` | Double | Komplementäre Fehlerfunktion, 1 - erf(X), auch für große X genau |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Bessel-Funktion erster Art, der Ordnung 0 bis 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Bessel-Funktion zweiter Art, der Ordnung 0 bis 1000000, für positive X |
| `Fcc_ZETA(Double X)` | Double | Riemannsche Zetafunktion, für X ab 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Hauptzweig der Lambertschen W-Funktion: W mit W*exp(W) = X, für X ab -1/e |

## Rechenbeispiele

Die folgenden Beispiele decken alle Funktionen von AKMATH einschließlich der Aliasse ab. Jedes Programm ist eigenständig ausführbar. Angegeben ist der übliche mathematische Definitionsbereich oder der im Beispiel verwendete Teilbereich; der obige Vertrag beschreibt die Implementierungsgrenzen und die Behandlung von Sonderwerten. Argumente trigonometrischer Funktionen und Ergebnisse ihrer Umkehrfunktionen werden im Bogenmaß angegeben. Die übrigen Beispiele sind dimensionslos; bei HYPOT hat das Ergebnis dieselbe Einheit wie beide Eingaben. Double-Ergebnisse werden mit sechs Nachkommastellen ausgegeben. Das ist ein Anzeigeformat und keine Garantie für numerische Genauigkeit. Die erwarteten Ausgaben wurden unabhängig aus den angegebenen mathematischen Ausdrücken hergeleitet und werden durch die Dokumentationstests überprüft.

### Fcc_SQRT

$$
\begin{gathered}
\sqrt{x}=y,\quad y\ge0,\ y^2=x \\
 \sqrt{16}=4 
\end{gathered}
$$

- **Berechnung:** √16 = 4.
- **Definitionsbereich:** x ≥ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(16), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_SIN

$$
\begin{gathered}
\sin\theta=\frac yr,\quad x^2+y^2=r^2 \\
 \sin(\pi/6)=\frac12 
\end{gathered}
$$

- **Berechnung:** sin(π/6) = 1/2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SIN(PI/6.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_COS

$$
\begin{gathered}
\cos\theta=\frac xr,\quad x^2+y^2=r^2 \\
 \cos(\pi/3)=\frac12 
\end{gathered}
$$

- **Berechnung:** cos(π/3) = 1/2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COS(PI/3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.500000
```

### Fcc_TAN

$$
\begin{gathered}
\tan x=\frac{\sin x}{\cos x} \\
 \tan(\pi/4)=1 
\end{gathered}
$$

- **Berechnung:** tan(π/4) = 1.
- **Definitionsbereich:** x ∉ {π/2 + kπ}.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TAN(PI/4.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_LN

$$
\begin{gathered}
\ln x=y\Longleftrightarrow e^y=x \\
 \ln 10\approx2.302585 
\end{gathered}
$$

- **Berechnung:** ln(10).
- **Definitionsbereich:** x > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LN(10), 6) \L;
    ret 0;
::EFcc
```
```output
2.302585
```

### Fcc_LOG

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Berechnung:** log₁₀(1000) = 3.
- **Definitionsbereich:** x > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LOG10

$$
\begin{gathered}
\log_{10}x=y\Longleftrightarrow 10^y=x \\
 \log_{10}1000=3 
\end{gathered}
$$

- **Berechnung:** log₁₀(1000) = 3.
- **Definitionsbereich:** x > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG10(1000), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_EXP

$$
\begin{gathered}
\exp(x)=e^x \\
 \exp(1)=e 
\end{gathered}
$$

- **Berechnung:** e¹ = e.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXP(1), 6) \L;
    ret 0;
::EFcc
```
```output
2.718282
```

### Fcc_ABS

$$
\begin{gathered}
|x|=\begin{cases}x&x\ge0\\-x&x<0\end{cases} \\
 |-7|=7 
\end{gathered}
$$

- **Berechnung:** abs(−7) = 7.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ABS(-7) \L;
    ret 0;
::EFcc
```
```output
7
```

### Fcc_POW

$$
\begin{gathered}
f(x,y)=x^y \\
 2^{10}=1024 
\end{gathered}
$$

- **Berechnung:** 2¹⁰ = 1024.
- **Definitionsbereich:** x > 0; y ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POW(2, 10), 6) \L;
    ret 0;
::EFcc
```
```output
1024.000000
```

### Fcc_FLOOR

$$
\begin{gathered}
\lfloor x\rfloor=\max\{k\in\mathbb Z:k\le x\} \\
 \lfloor-2.25\rfloor=-3 
\end{gathered}
$$

- **Berechnung:** ⌊−2.25⌋ = −3.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FLOOR(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000
```

### Fcc_CEIL

$$
\begin{gathered}
\lceil x\rceil=\min\{k\in\mathbb Z:k\ge x\} \\
 \lceil-2.25\rceil=-2 
\end{gathered}
$$

- **Berechnung:** ⌈−2.25⌉ = −2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CEIL(-2.25), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_ISFINITE

$$
\begin{gathered}
\operatorname{isfinite}(x)=\mathbf1_{\mathbb R}(x) \\
\operatorname{isfinite}(1)=1 
\end{gathered}
$$

- **Berechnung:** 1 ∈ ℝ.
- **Definitionsbereich:** x ∈ Double.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISFINITE(1.0) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_ISNAN

$$
\begin{gathered}
\operatorname{isnan}(x)=\mathbf1_{\{\mathrm{NaN}\}}(x) \\
\operatorname{isnan}(1)=0 
\end{gathered}
$$

- **Berechnung:** 1 ≠ NaN.
- **Definitionsbereich:** x ∈ Double.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISNAN(1.0) \L;
    ret 0;
::EFcc
```
```output
0
```

### Fcc_ROUND

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(2.375)=2.38 
\end{gathered}
$$

- **Berechnung:** 2.375 → 2.38.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ROUND(2.375, 2), 6) \L;
    ret 0;
::EFcc
```
```output
2.380000
```

### Fcc_ASIN

$$
\begin{gathered}
\sin y=x,\quad -\pi/2\le y\le\pi/2 \\
 \arcsin(1/2)=\pi/6 
\end{gathered}
$$

- **Berechnung:** arcsin(1/2) = π/6.
- **Definitionsbereich:** −1 ≤ x ≤ 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASIN(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.523599
```

### Fcc_ACOS

$$
\begin{gathered}
\cos y=x,\quad 0\le y\le\pi \\
 \arccos(1/2)=\pi/3 
\end{gathered}
$$

- **Berechnung:** arccos(1/2) = π/3.
- **Definitionsbereich:** −1 ≤ x ≤ 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOS(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
1.047198
```

### Fcc_ATAN

$$
\begin{gathered}
\tan y=x,\quad -\pi/2<y<\pi/2 \\
 \arctan(1)=\pi/4 
\end{gathered}
$$

- **Berechnung:** arctan(1) = π/4.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.785398
```

### Fcc_ATAN2

$$
\begin{gathered}
\theta=\arg(x+iy) \\
 \operatorname{atan2}(1,-1)=3\pi/4 
\end{gathered}
$$

- **Berechnung:** arg(−1+i) = 3π/4.
- **Definitionsbereich:** (x,y) ≠ (0,0).

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATAN2(1.0, -1.0), 6) \L;
    ret 0;
::EFcc
```
```output
2.356194
```

### Fcc_CBRT

$$
\begin{gathered}
y=\sqrt[3]{x}\Longleftrightarrow y^3=x \\
 \sqrt[3]{-8}=-2 
\end{gathered}
$$

- **Berechnung:** ∛(−8) = −2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CBRT(-8.0), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_NROOT

$$
\begin{gathered}
y=\sqrt[n]{x},\quad y^n=x \\
 \sqrt[5]{-32}=-2 
\end{gathered}
$$

- **Berechnung:** ⁵√(−32) = −2.
- **Definitionsbereich:** n ≥ 1; x ≥ 0 ∨ n ≡ 1 (mod 2).

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NROOT(-32.0, 5), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_LOG2

$$
\begin{gathered}
\log_2x=y\Longleftrightarrow 2^y=x \\
 \log_2 32=5 
\end{gathered}
$$

- **Berechnung:** log₂(32) = 5.
- **Definitionsbereich:** x > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG2(32.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_LOGBASE

$$
\begin{gathered}
\log_b x=\frac{\ln x}{\ln b} \\
 \log_3 81=\frac{\ln81}{\ln3}=4 
\end{gathered}
$$

- **Berechnung:** log₃(81) = 4.
- **Definitionsbereich:** x > 0; b > 0; b ≠ 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOGBASE(81.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_LOG1P

$$
\begin{gathered}
f(x)=\ln(1+x) \\
 f(0.5)=\ln(1.5) 
\end{gathered}
$$

- **Berechnung:** ln(1+1/2) = ln(1.5).
- **Definitionsbereich:** x > −1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LOG1P(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.405465
```

### Fcc_EXPM1

$$
\begin{gathered}
f(x)=e^x-1 \\
 f(1)=e-1 
\end{gathered}
$$

- **Berechnung:** e¹−1.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_EXPM1(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.718282
```

### Fcc_SIGN

$$
\begin{gathered}
\operatorname{sgn}(x)=\begin{cases}-1&x<0\\0&x=0\\1&x>0\end{cases} \\
 \operatorname{sgn}(-3)=-1 
\end{gathered}
$$

- **Berechnung:** sgn(−3) = −1.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_SIGN(-3.0) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_TRUNC

$$
\begin{gathered}
\operatorname{trunc}(x)=\operatorname{sgn}(x)\lfloor|x|\rfloor \\
 \operatorname{trunc}(-2.75)=-2 
\end{gathered}
$$

- **Berechnung:** trunc(−2.75) = −2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRUNC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000
```

### Fcc_FRAC

$$
\begin{gathered}
f(x)=x-\operatorname{trunc}(x) \\
 -2.75-(-2)=-0.75 
\end{gathered}
$$

- **Berechnung:** −2.75 − (−2) = −0.75.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_FRAC(-2.75), 6) \L;
    ret 0;
::EFcc
```
```output
-0.750000
```

### Fcc_HYPOT

$$
\begin{gathered}
h=\sqrt{a^2+b^2} \\
 \sqrt{3^2+4^2}=5 
\end{gathered}
$$

- **Berechnung:** √(3²+4²) = 5.
- **Definitionsbereich:** a,b ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HYPOT(3.0, 4.0), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_ISINF

$$
\begin{gathered}
\operatorname{isinf}(x)=(x=+\infty)\lor(x=-\infty) \\
\operatorname{isinf}(1)=\mathrm{false} 
\end{gathered}
$$

- **Berechnung:** 1 ≠ ±∞.
- **Definitionsbereich:** x ∈ Double.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISINF(1.0) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
FALSE
```

### Fcc_SINH

$$
\begin{gathered}
\sinh x=\frac{e^x-e^{-x}}2 \\
\sinh1=\frac{e-e^{-1}}2 
\end{gathered}
$$

- **Berechnung:** (e−1/e)/2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.175201
```

### Fcc_COSH

$$
\begin{gathered}
\cosh x=\frac{e^x+e^{-x}}2 \\
\cosh1=\frac{e+e^{-1}}2 
\end{gathered}
$$

- **Berechnung:** (e+1/e)/2.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_COSH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.543081
```

### Fcc_TANH

$$
\begin{gathered}
\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}} \\
\tanh1=\frac{e-e^{-1}}{e+e^{-1}} 
\end{gathered}
$$

- **Berechnung:** (e−1/e)/(e+1/e).
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TANH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.761594
```

### Fcc_ASINH

$$
\begin{gathered}
\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1}) \\
\operatorname{arsinh}1=\ln(1+\sqrt2) 
\end{gathered}
$$

- **Berechnung:** ln(1+√2).
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ASINH(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.881374
```

### Fcc_ACOSH

$$
\begin{gathered}
\operatorname{arcosh}x=\ln(x+\sqrt{x^2-1}) \\
\operatorname{arcosh}2=\ln(2+\sqrt3) 
\end{gathered}
$$

- **Berechnung:** ln(2+√3).
- **Definitionsbereich:** x ≥ 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ACOSH(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.316958
```

### Fcc_ATANH

$$
\begin{gathered}
\operatorname{artanh}x=\frac12\ln\frac{1+x}{1-x} \\
\operatorname{artanh}(1/2)=\frac{\ln3}2 
\end{gathered}
$$

- **Berechnung:** ln(3)/2.
- **Definitionsbereich:** −1 &lt; x &lt; 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ATANH(0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.549306
```

### Fcc_ISPRIME

$$
\begin{gathered}
n\in\mathbb P\Longleftrightarrow n>1\land\{d\in\mathbb N:d\mid n\}=\{1,n\} \\
17\in\mathbb P 
\end{gathered}
$$

- **Berechnung:** 17: {1,17}.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPRIME(17) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_PRIMES

$$
\begin{gathered}
P(a,b)=\{p\in\mathbb P:a\le p\le b\} \\
 P(2,10)=\{2,3,5,7\} 
\end{gathered}
$$

- **Berechnung:** {2,3,5,7}.
- **Definitionsbereich:** a ≤ b; b−a+1 ≤ 10⁷.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMES[93];
    Int $VR_COUNT = Fcc_PRIMES(2, 10, $VR_PRIMES);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMES[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
3
5
7
```

### Fcc_NEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(17)=19 
\end{gathered}
$$

- **Berechnung:** 19 > 17; 19 ∈ ℙ; 18 ∉ ℙ.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_NEXTPRIME(17) \L;
    ret 0;
::EFcc
```
```output
19
```

### Fcc_GCD

$$
\begin{gathered}
\gcd(a,b)=\max\{d\in\mathbb N:d\mid a,\ d\mid b\},\ (a,b)\ne(0,0) \\
 \gcd(18,24)=6 
\end{gathered}
$$

- **Berechnung:** gcd(18,24) = 6.
- **Definitionsbereich:** a,b ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_GCD(18, 24) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_LCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(18,24)=72 
\end{gathered}
$$

- **Berechnung:** lcm(18,24) = 72.
- **Definitionsbereich:** a,b ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LCM(18, 24) \L;
    ret 0;
::EFcc
```
```output
72
```

### Fcc_DIVISORS

$$
\begin{gathered}
D(n)=\{d\in\mathbb N_{>0}:d\mid n\} \\
 D(12)=\{1,2,3,4,6,12\} 
\end{gathered}
$$

- **Berechnung:** {1,2,3,4,6,12}.
- **Definitionsbereich:** n > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_DIVISORS[93];
    Int $VR_COUNT = Fcc_DIVISORS(12, $VR_DIVISORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_DIVISORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
6
1
2
3
4
6
12
```

### Fcc_PRIMEFACTORS

$$
\begin{gathered}
n=\prod_{j=1}^{k}p_j,\quad p_j\in\mathbb P \\
60=2^2\cdot3\cdot5 
\end{gathered}
$$

- **Berechnung:** 60 = 2·2·3·5.
- **Definitionsbereich:** n > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_PRIMEFACTORS[93];
    Int $VR_COUNT = Fcc_PRIMEFACTORS(60, $VR_PRIMEFACTORS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_PRIMEFACTORS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
2
2
3
5
```

### Fcc_TOTIENT

$$
\begin{gathered}
\varphi(n)=|\{k:1\le k\le n,\ \gcd(k,n)=1\}| \\
\varphi(12)=4 
\end{gathered}
$$

- **Berechnung:** φ(12) = #{1,5,7,11} = 4.
- **Definitionsbereich:** n > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TOTIENT(12) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISEVEN

$$
\begin{gathered}
n\equiv0\pmod2 \\
8=2\cdot4 
\end{gathered}
$$

- **Berechnung:** 8 = 2·4.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISEVEN(8) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISODD

$$
\begin{gathered}
n\equiv1\pmod2 \\
7=2\cdot3+1 
\end{gathered}
$$

- **Berechnung:** 7 = 2·3+1.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISODD(7) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECT

$$
\begin{gathered}
n=\sum_{\substack{d\mid n\\1\le d<n}}d \\
28=1+2+4+7+14 
\end{gathered}
$$

- **Berechnung:** 28 = 1+2+4+7+14.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECT(28) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_ISPERFECTSQUARE

$$
\begin{gathered}
\exists k\in\mathbb Z:\ n=k^2 \\
49=7^2 
\end{gathered}
$$

- **Berechnung:** 49 = 7².
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISPERFECTSQUARE(49) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_MODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod7=2 
\end{gathered}
$$

- **Berechnung:** 1024 mod 7 = 2.
- **Definitionsbereich:** e ≥ 0; m > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODPOW(2, 10, 7) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_MODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **Berechnung:** 3·4 ≡ 1 (mod 11).
- **Definitionsbereich:** m > 1; gcd(n,m) = 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_MODINV(3, 11) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_ISQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{20}\rfloor=4 
\end{gathered}
$$

- **Berechnung:** ⌊√20⌋ = 4.
- **Definitionsbereich:** n ≥ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_ISQRT(20) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_FIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_7=13 
\end{gathered}
$$

- **Berechnung:** F₇ = 8+5 = 13.
- **Definitionsbereich:** 0 ≤ n ≤ 92.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_FIBONACCI(7) \L;
    ret 0;
::EFcc
```
```output
13
```

### Fcc_FIBONACCI_RANGE

$$
\begin{gathered}
(F_k)_{k\ge0,\ a\le F_k\le b} \\
 (F_1,F_2,F_3,F_4,F_5)=(1,1,2,3,5) 
\end{gathered}
$$

- **Berechnung:** (F₁,F₂,F₃,F₄,F₅) = (1,1,2,3,5).
- **Definitionsbereich:** a ≤ b.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_RANGE[93];
    Int $VR_COUNT = Fcc_FIBONACCI_RANGE(1, 5, $VR_FIBONACCI_RANGE);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_RANGE[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
5
1
1
2
3
5
```

### Fcc_FIBONACCI_TERMS

$$
\begin{gathered}
(F_a,\ldots,F_b) \\
(F_2,F_3,F_4,F_5)=(1,2,3,5) 
\end{gathered}
$$

- **Berechnung:** (F₂,F₃,F₄,F₅) = (1,2,3,5).
- **Definitionsbereich:** 0 ≤ a ≤ b ≤ 92.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Int $VR_FIBONACCI_TERMS[93];
    Int $VR_COUNT = Fcc_FIBONACCI_TERMS(2, 5, $VR_FIBONACCI_TERMS);
    Psh >> $VR_COUNT \L;
    FOR Int $VR_I = 0; $VR_I < $VR_COUNT; $VR_I++ ::
        Psh >> $VR_FIBONACCI_TERMS[$VR_I] \L;
    ::EFOR
    ret 0;
::EFcc
```
```output
4
1
2
3
5
```

### Fcc_ISFIBONACCI

$$
\begin{gathered}
\exists k\ge0:\ n=F_k \\
13=F_7 
\end{gathered}
$$

- **Berechnung:** 13 = F₇.
- **Definitionsbereich:** n ∈ Int.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Str $VR_RESULT = "FALSE";
    IF Fcc_ISFIBONACCI(13) ::
        $VR_RESULT = "TRUE";
    ::EIF
    Psh >> $VR_RESULT \L;
    ret 0;
::EFcc
```
```output
TRUE
```

### Fcc_LUCAS

$$
\begin{gathered}
L_0=2,\ L_1=1,\ L_n=L_{n-1}+L_{n-2} \\
 L_5=11 
\end{gathered}
$$

- **Berechnung:** L₅ = 7+4 = 11.
- **Definitionsbereich:** 0 ≤ n ≤ 90.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_LUCAS(5) \L;
    ret 0;
::EFcc
```
```output
11
```

### Fcc_TRIBONACCI

$$
\begin{gathered}
T_0=T_1=0,\ T_2=1,\ T_n=T_{n-1}+T_{n-2}+T_{n-3} \\
 T_5=4 
\end{gathered}
$$

- **Berechnung:** T₅ = 2+1+1 = 4.
- **Definitionsbereich:** 0 ≤ n ≤ 74.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIBONACCI(5) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_CATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=\frac15\binom84=14 
\end{gathered}
$$

- **Berechnung:** C₄ = (8!/(4!·4!))/5 = 14.
- **Definitionsbereich:** 0 ≤ n ≤ 35.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_CATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```

### Fcc_BELL

$$
\begin{gathered}
B_n=\sum_{k=0}^n\left\{\begin{matrix}n\\k\end{matrix}\right\} \\
 B_3=1+3+1=5 
\end{gathered}
$$

- **Berechnung:** B₃ = 1+3+1 = 5.
- **Definitionsbereich:** 0 ≤ n ≤ 25.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_BELL(3) \L;
    ret 0;
::EFcc
```
```output
5
```

### Fcc_PELL

$$
\begin{gathered}
P_0=0,\ P_1=1,\ P_n=2P_{n-1}+P_{n-2} \\
 P_5=29 
\end{gathered}
$$

- **Berechnung:** P₅ = 2·12+5 = 29.
- **Definitionsbereich:** 0 ≤ n ≤ 50.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_PELL(5) \L;
    ret 0;
::EFcc
```
```output
29
```

### Fcc_TRIANGULAR

$$
\begin{gathered}
S_n=\sum_{k=1}^n k=\frac{n(n+1)}2 \\
 S_6=21 
\end{gathered}
$$

- **Berechnung:** 6·7/2 = 21.
- **Definitionsbereich:** 0 ≤ n ≤ 4294967295.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;

Int Fcc_MAIN() ::
    Psh >> Fcc_TRIANGULAR(6) \L;
    ret 0;
::EFcc
```
```output
21
```

### Fcc_HARMONIC

$$
\begin{gathered}
H_n=\sum_{k=1}^n\frac1k \\
 H_4=\frac{25}{12} 
\end{gathered}
$$

- **Berechnung:** 1+1/2+1/3+1/4 = 25/12.
- **Definitionsbereich:** n ≥ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HARMONIC(4), 6) \L;
    ret 0;
::EFcc
```
```output
2.083333
```

### Fcc_GAMMA

$$
\begin{gathered}
\Gamma(x)=\int_0^\infty t^{x-1}e^{-t}\,dt,\quad x>0 \\
\Gamma(5)=4!=24 
\end{gathered}
$$

- **Berechnung:** Γ(5) = 4! = 24.
- **Definitionsbereich:** x ∉ {0,−1,−2,…}.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_LGAMMA

$$
\begin{gathered}
f(x)=\ln|\Gamma(x)| \\
 f(5)=\ln24 
\end{gathered}
$$

- **Berechnung:** ln(abs(Γ(5))) = ln(24).
- **Definitionsbereich:** x ∉ {0,−1,−2,…}.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LGAMMA(5.0), 6) \L;
    ret 0;
::EFcc
```
```output
3.178054
```

### Fcc_BETA

$$
\begin{gathered}
B(x,y)=\frac{\Gamma(x)\Gamma(y)}{\Gamma(x+y)} \\
 B(2,3)=\frac{1!\,2!}{4!}=\frac1{12} 
\end{gathered}
$$

- **Berechnung:** B(2,3) = 1!·2!/4! = 1/12.
- **Definitionsbereich:** x,y > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BETA(2.0, 3.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.083333
```

### Fcc_ERF

$$
\begin{gathered}
\operatorname{erf}(x)=\frac2{\sqrt\pi}\int_0^x e^{-t^2}\,dt \\
\operatorname{erf}(1)\approx0.842701 
\end{gathered}
$$

- **Berechnung:** (2/√π) ∫₀¹ exp(−t²) dt.
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERF(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.842701
```

### Fcc_ERFC

$$
\begin{gathered}
\operatorname{erfc}(x)=1-\operatorname{erf}(x) \\
\operatorname{erfc}(1)\approx0.157299 
\end{gathered}
$$

- **Berechnung:** 1−erf(1).
- **Definitionsbereich:** x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ERFC(1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.157299
```

### Fcc_BESSELJ

$$
\begin{gathered}
J_n(x)=\sum_{k=0}^{\infty}\frac{(-1)^k}{k!(n+k)!}\left(\frac x2\right)^{2k+n} \\
 J_0(0)=1 
\end{gathered}
$$

- **Berechnung:** J₀(0) = 1.
- **Definitionsbereich:** 0 ≤ n ≤ 10⁶; x ∈ ℝ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELJ(0, 0.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.000000
```

### Fcc_BESSELY

$$
\begin{gathered}
Y_n(x)=\lim_{\nu\to n}\frac{J_\nu(x)\cos(\pi\nu)-J_{-\nu}(x)}{\sin(\pi\nu)} \\
 Y_0(1)\approx0.088256964 
\end{gathered}
$$

- **Berechnung:** Y₀(1) ≈ 0.088256964.
- **Definitionsbereich:** 0 ≤ n ≤ 10⁶; x > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BESSELY(0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.088257
```

### Fcc_ZETA

$$
\begin{gathered}
\zeta(s)=\sum_{n=1}^{\infty}n^{-s},\quad s>1 \\
\zeta(2)=\frac{\pi^2}{6} 
\end{gathered}
$$

- **Berechnung:** ζ(2) = π²/6.
- **Definitionsbereich:** x > 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ZETA(2.0), 6) \L;
    ret 0;
::EFcc
```
```output
1.644934
```

### Fcc_LAMBERTW

$$
\begin{gathered}
W_0(x)e^{W_0(x)}=x,\quad W_0(x)\ge-1 \\
 W_0(0)=0 
\end{gathered}
$$

- **Berechnung:** W₀(0) = 0; 0·exp(0) = 0.
- **Definitionsbereich:** x ≥ −1/e.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LAMBERTW(0.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.000000
```
