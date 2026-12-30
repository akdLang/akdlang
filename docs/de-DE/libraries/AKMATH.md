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
