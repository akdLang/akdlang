# AKMAG

[🇺🇸 English](../../en/libraries/AKMAG.md) · [🇧🇷 Português (Brasil)](../../libraries/AKMAG.md) · [🇪🇸 Español](../../es-ES/libraries/AKMAG.md) · [🇫🇷 Français](../../fr-FR/libraries/AKMAG.md) · [🇩🇪 Deutsch](AKMAG.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKMAG.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKMAG.md)

Exakte ganze Zahlen und Brüche mit bis zu 16384 Bit unter Verwendung von GMP. Siehe auch die [API-Übersicht](../libraries.md#akmag).

[Ausführbares Beispiel](../../../examples/precisao.akdl) · [Alle Bibliotheken](../libraries.md)

## Größenlimit

Ein BigInt umfasst bis zu 16384 Bit, höchstens 4933 Dezimalziffern. Ein größeres Ergebnis beendet das Programm mit `limite de precisao AKMAG excedido`. Zahlentheoretische und kombinatorische Funktionen prüfen die Größe vor der Berechnung oder, wenn das Ergebnis ein Produkt vieler Faktoren ist, bei jedem einzelnen Faktor. So verbraucht ein riesiges Argument nicht unkontrolliert Speicher: `Fcc_BIGPERMUTATION(9223372036854775807, 9223372036854775807)` stoppt in etwa einer Millisekunde.

Die zehn Funktionen ab `BIGFIBONACCI` reservieren den Namen nicht. Ein Programm, das bereits eine eigene `Fcc_BIGSQRT` besitzt, verwendet weiterhin diese.

## Zahlentheorie und Kombinatorik

Ein Argument außerhalb des Definitionsbereichs beendet das Programm mit einem Fehler.

| Funktion | Definitionsbereich | An den Grenzen |
|---|---|---|
| `Fcc_BIGFIBONACCI` | N von 0 bis 23601 | Folgenglied 23602 ist nicht darstellbar |
| `Fcc_BIGCATALAN` | N von 0 bis 8202 | Catalan-Zahl mit Index 8203 ist nicht darstellbar |
| `Fcc_BIGCOMBINATION`, `Fcc_BIGPERMUTATION` | 0 <= K <= N | Bei K = 0 ergibt sich 1. Das größte Ergebnis hängt von N und K ab |
| `Fcc_BIGLCM` | Alle | Vorzeichen wird ignoriert. Mit null ergibt sich 0 |
| `Fcc_BIGSQRT` | N ab 0 | Rundet ab: Die Wurzel aus 10 ist 3 |
| `Fcc_BIGMODPOW` | Exponent ab 0 und Modul größer als null | Negative Basis wird akzeptiert. Modul 1 ergibt 0. Basis 0 mit Exponent 0 ergibt 1 |
| `Fcc_BIGMODINV` | Modul größer als 1 und teilerfremd zu N | Negatives N wird akzeptiert |
| `Fcc_BIGISPRIME` | Alle | Negative Werte, 0 und 1 ergeben 0 |
| `Fcc_BIGNEXTPRIME` | Alle | N kleiner als 2 ergibt 2 |

```akdl
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(100) \L;                                               // 354224848179261915075
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L; // 24
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("7")) \L;                                    // 11
    ret 0;
::EFcc
```

## Primzahlen

`Fcc_BIGISPRIME` gibt einen Int zurück, der den Gewissheitsgrad angibt:

| Ergebnis | Bedeutung |
|---|---|
| 0 | Zusammengesetzt oder kleiner als 2. Immer sicher |
| 1 | Wahrscheinlich prim. Kein Beweis |
| 2 | Prim, mit Beweis. Gilt für alle N kleiner als 2^64 |

Ab 2^64 wird der Baillie-PSW-Test verwendet, gefolgt von einer Runde Miller-Rabin mit einer pseudozufälligen Basis, die sich für dasselbe N wiederholt. Es ist keine zusammengesetzte Zahl bekannt, die Baillie-PSW besteht; es gibt jedoch auch keinen Beweis, dass eine solche Zahl nicht existiert. Daher lautet das Ergebnis 1. Wenn Ihnen sowohl ein wahrscheinlicher als auch ein bewiesener Primzahlstatus genügt, vergleichen Sie mit `> 0` und nicht mit `== 1`.

`Fcc_BIGNEXTPRIME` verwendet denselben Testtyp: Ein Ergebnis kleiner als 2^64 ist sicher prim, ein größeres Ergebnis wahrscheinlich prim. Jede übersprungene Zahl ist zusammengesetzt.

Die Zeit steigt mit der Größe stark an. `Fcc_BIGNEXTPRIME` testet mehrere Kandidaten: bei einer früheren Messung dauerte dies bei 2048 Bit Sekundenbruchteile, eine Suche ab einer 16384-Bit-Zahl dagegen fast 15 Minuten. Die Laufzeit hängt von Eingabe und Umgebung ab. Die Suche kann dort auch mit einem Größenfehler enden, wenn keine weitere darstellbare Primzahl existiert.

## Kryptografie

**Verwenden Sie `Fcc_BIGMODPOW` nicht mit geheimen Schlüsseln.** Die Berechnungszeit hängt vom Exponenten und den übrigen Zahlen ab; wer sie misst, kann unter Umständen den Schlüssel ermitteln. Dieselbe Vorsicht gilt für `Fcc_BIGMODINV` und die übrigen Funktionen von AKMAG, die ebenfalls keine konstante Laufzeit besitzen. Außerdem bleiben die Werte bis zur Speicherbereinigung im Speicher und werden nicht überschrieben.

Die Funktionen sind für Studienzwecke, öffentliche Daten und Berechnungen geeignet, bei denen die Laufzeit nichts preisgibt. Verwenden Sie zum Datenschutz die [AKCRYPTO](AKCRYPTO.md).

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_BIGINT(Str)` | BigInt | Exakte Ganzzahl aus einem Text |
| `Fcc_BIGADD(BigInt, BigInt)` | BigInt | Exakte Ganzzahlsumme |
| `Fcc_BIGSUB(BigInt, BigInt)` | BigInt | Exakte Ganzzahldifferenz |
| `Fcc_BIGMUL(BigInt, BigInt)` | BigInt | Exaktes Ganzzahlprodukt |
| `Fcc_BIGQUOT(BigInt, BigInt)` | BigInt | Abgeschnittener Ganzzahlquotient |
| `Fcc_BIGMOD(BigInt, BigInt)` | BigInt | Ganzzahliger Rest |
| `Fcc_BIGPOW(BigInt, Int)` | BigInt | Nichtnegative Ganzzahlpotenz |
| `Fcc_BIGGCD(BigInt, BigInt)` | BigInt | Größter gemeinsamer Teiler |
| `Fcc_BIGCMP(BigInt, BigInt)` | Int | Ganzzahlvergleich -1, 0, 1 |
| `Fcc_BIGFACT(Int)` | BigInt | Exakte Fakultät |
| `Fcc_BIGRAT(Str)` | BigRat | Exakte rationale Zahl aus einem Dezimal- oder Bruchtext |
| `Fcc_RATFROM(BigInt, BigInt)` | BigRat | Rationale Zahl aus zwei BigInt |
| `Fcc_RATADD(BigRat, BigRat)` | BigRat | Exakte rationale Summe |
| `Fcc_RATSUB(BigRat, BigRat)` | BigRat | Exakte rationale Differenz |
| `Fcc_RATMUL(BigRat, BigRat)` | BigRat | Exaktes rationales Produkt |
| `Fcc_RATDIV(BigRat, BigRat)` | BigRat | Exakte rationale Division |
| `Fcc_RATCMP(BigRat, BigRat)` | Int | Rationaler Vergleich -1, 0, 1 |
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Dezimalzahl mit expliziter Anzahl an Nachkommastellen; Rundung bei Gleichstand zur geraden Ziffer |
| `Fcc_RATNUM(BigRat)` | BigInt | Gekürzter Zähler |
| `Fcc_RATDEN(BigRat)` | BigInt | Gekürzter positiver Nenner |
| `Fcc_BIGFIBONACCI(Int N)` | BigInt | Exaktes Glied N der Fibonacci-Folge, mit N von 0 bis 23601 |
| `Fcc_BIGLCM(BigInt A, BigInt B)` | BigInt | Kleinstes gemeinsames Vielfaches, nie negativ. Mit null ist das Ergebnis null |
| `Fcc_BIGISPRIME(BigInt N)` | Int | 0, wenn N zusammengesetzt oder kleiner als 2 ist, 1, wenn wahrscheinlich prim, 2, wenn bewiesen prim |
| `Fcc_BIGNEXTPRIME(BigInt N)` | BigInt | Nächste wahrscheinliche Primzahl, größer als N |
| `Fcc_BIGMODPOW(BigInt Base, BigInt Expoente, BigInt Modulo)` | BigInt | Rest von Base hoch Expoente, von 0 bis Modulo-1. Nicht mit geheimen Schlüsseln verwenden |
| `Fcc_BIGMODINV(BigInt N, BigInt Modulo)` | BigInt | Inverses von N im Modul, von 1 bis Modulo-1. Erfordert teilerfremde Zahlen |
| `Fcc_BIGSQRT(BigInt N)` | BigInt | Ganzzahlige Quadratwurzel, abgerundet |
| `Fcc_BIGCOMBINATION(Int N, Int K)` | BigInt | Exakte Kombinationen von N Elementen zu je K, mit 0&lt;=K&lt;=N |
| `Fcc_BIGPERMUTATION(Int N, Int K)` | BigInt | Exakte Variationen von N Elementen zu je K, mit 0&lt;=K&lt;=N |
| `Fcc_BIGCATALAN(Int N)` | BigInt | Exakte Catalan-Zahl der Ordnung N, mit N von 0 bis 8202 |

## Rechenbeispiele

Diese Beispiele decken alle 30 Funktionen von AKMAG ab. Jedes Programm ist eigenständig und verwendet exakte Ganzzahl- oder Bruchrechnung ohne Einheiten. Der Betrag von BigInt sowie der gekürzte Zähler und der positive Nenner von BigRat sind jeweils auf 16.384 Bit begrenzt. Nicht initialisierte Werte, ungültige Eingaben, Division durch null und Ergebnisse jenseits der zulässigen Größe führen zu einem Laufzeitfehler. Fcc_BIGDECIMAL liefert auf die gewünschte Anzahl an Dezimalstellen gerundeten Text, bei erforderlicher Rundung also keinen exakten Bruch. Für Primzahltests gelten die oben beschriebenen Gewissheitsgrade. Die modulare Arithmetik verwendet hier nur öffentliche Werte, keine geheimen Schlüssel. Die erwarteten Ausgaben ergeben sich aus den angegebenen Berechnungen.

### Fcc_BIGINT

$$
2^{63}=9223372036854775808
$$

- **Berechnung:** 2⁶³ = 9223372036854775808.
- **Definitionsbereich und Grenzen:** Text einer dezimalen Ganzzahl mit optionalem Vorzeichen, ohne Leerzeichen oder Exponentialschreibweise.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGINT("9223372036854775808") \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGADD

$$
\begin{gathered}
a+b \\
(2^{63}-1)+1=2^{63} 
\end{gathered}
$$

- **Berechnung:** (2⁶³ − 1) + 1 = 2⁶³.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGADD(Fcc_BIGINT("9223372036854775807"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
9223372036854775808
```

### Fcc_BIGSUB

$$
\begin{gathered}
a-b \\
10^{20}-1=99999999999999999999 
\end{gathered}
$$

- **Berechnung:** 10²⁰ − 1 = 99999999999999999999.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSUB(Fcc_BIGINT("100000000000000000000"), Fcc_BIGINT("1")) \L;
    ret 0;
::EFcc
```
```output
99999999999999999999
```

### Fcc_BIGMUL

$$
\begin{gathered}
ab \\
10^{10}\cdot10^{10}=10^{20} 
\end{gathered}
$$

- **Berechnung:** 10¹⁰ · 10¹⁰ = 10²⁰.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMUL(Fcc_BIGINT("10000000000"), Fcc_BIGINT("10000000000")) \L;
    ret 0;
::EFcc
```
```output
100000000000000000000
```

### Fcc_BIGQUOT

$$
\begin{gathered}
q=\operatorname{trunc}(a/b) \\
\operatorname{trunc}(-17/5)=-3 
\end{gathered}
$$

- **Berechnung:** trunc(−17/5) = −3.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ; b ≠ 0. Quotient durch Abschneiden in Richtung null.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGQUOT(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_BIGMOD

$$
\begin{gathered}
r=a-b\operatorname{trunc}(a/b) \\
-17-5(-3)=-2 
\end{gathered}
$$

- **Berechnung:** −17 − 5·(−3) = −2.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ; b ≠ 0. Rest der Division mit Abschneiden; bei einem Rest ungleich null hat er das Vorzeichen des Dividenden.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMOD(Fcc_BIGINT("-17"), Fcc_BIGINT("5")) \L;
    ret 0;
::EFcc
```
```output
-2
```

### Fcc_BIGPOW

$$
\begin{gathered}
a^e \\
2^{64}=18446744073709551616 
\end{gathered}
$$

- **Berechnung:** 2⁶⁴ = 18446744073709551616.
- **Definitionsbereich und Grenzen:** a ∈ ℤ; e ∈ ℤ; 0 ≤ e ≤ 16384.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPOW(Fcc_BIGINT("2"), 64) \L;
    ret 0;
::EFcc
```
```output
18446744073709551616
```

### Fcc_BIGGCD

$$
\begin{gathered}
\gcd(a,b)=\gcd(b,a\bmod b),\quad b>0 \\
\gcd(48,18)=6 
\end{gathered}
$$

- **Berechnung:** gcd(48,18) = gcd(18,12) = gcd(12,6) = 6.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGGCD(Fcc_BIGINT("48"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
6
```

### Fcc_BIGCMP

$$
\begin{gathered}
\operatorname{cmp}(a,b)=\operatorname{sgn}(a-b) \\
\operatorname{cmp}(10,20)=-1 
\end{gathered}
$$

- **Berechnung:** 10 < 20 ⇒ −1.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ. Ergebnis −1, 0 oder 1 entsprechend der Reihenfolge der Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCMP(Fcc_BIGINT("10"), Fcc_BIGINT("20")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGFACT

$$
\begin{gathered}
n!=\prod_{k=1}^n k \\
30!=265252859812191058636308480000000 
\end{gathered}
$$

- **Berechnung:** 30! = ∏ₖ₌₁³⁰ k = 265252859812191058636308480000000.
- **Definitionsbereich und Grenzen:** 0 ≤ n ≤ 1754 ist darstellbar; 1755! überschreitet die Bitgrenze. Die Eingabeprüfung weist n außerhalb von 0…2000 zurück.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFACT(30) \L;
    ret 0;
::EFcc
```
```output
265252859812191058636308480000000
```

### Fcc_BIGRAT

$$
0.125=\frac{125}{1000}=\frac18
$$

- **Berechnung:** 0.125 = 125/1000 = 1/8.
- **Definitionsbereich und Grenzen:** Text einer dezimalen Ganzzahl, endlichen Dezimalzahl oder eines Bruchs mit optionalem Vorzeichen und Dezimalpunkt '.'; Nenner ungleich null.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGRAT("0.125") \L;
    ret 0;
::EFcc
```
```output
1/8
```

### Fcc_RATFROM

$$
\begin{gathered}
\frac{a}{b},\ b\ne0 \\
\frac6{-8}=-\frac34 
\end{gathered}
$$

- **Berechnung:** 6/(−8) = −3/4.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ; b ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATFROM(Fcc_BIGINT("6"), Fcc_BIGINT("-8")) \L;
    ret 0;
::EFcc
```
```output
-3/4
```

### Fcc_RATADD

$$
\begin{gathered}
\frac ab+\frac cd=\frac{ad+bc}{bd} \\
\frac13+\frac16=\frac12 
\end{gathered}
$$

- **Berechnung:** 1/3 + 1/6 = 3/6 = 1/2.
- **Definitionsbereich und Grenzen:** a,b ∈ ℚ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATADD(Fcc_BIGRAT("1/3"), Fcc_BIGRAT("1/6")) \L;
    ret 0;
::EFcc
```
```output
1/2
```

### Fcc_RATSUB

$$
\begin{gathered}
\frac ab-\frac cd=\frac{ad-bc}{bd} \\
\frac56-\frac14=\frac7{12} 
\end{gathered}
$$

- **Berechnung:** 5/6 − 1/4 = (10−3)/12 = 7/12.
- **Definitionsbereich und Grenzen:** a,b ∈ ℚ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATSUB(Fcc_BIGRAT("5/6"), Fcc_BIGRAT("1/4")) \L;
    ret 0;
::EFcc
```
```output
7/12
```

### Fcc_RATMUL

$$
\begin{gathered}
\frac ab\frac cd=\frac{ac}{bd} \\
\frac23\cdot\frac9{10}=\frac35 
\end{gathered}
$$

- **Berechnung:** (2/3)·(9/10) = 18/30 = 3/5.
- **Definitionsbereich und Grenzen:** a,b ∈ ℚ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATMUL(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("9/10")) \L;
    ret 0;
::EFcc
```
```output
3/5
```

### Fcc_RATDIV

$$
\begin{gathered}
\frac ab\div\frac cd=\frac{ad}{bc} \\
\frac34\div\frac25=\frac{15}8 
\end{gathered}
$$

- **Berechnung:** (3/4)/(2/5) = (3/4)·(5/2) = 15/8.
- **Definitionsbereich und Grenzen:** a,b ∈ ℚ; b ≠ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDIV(Fcc_BIGRAT("3/4"), Fcc_BIGRAT("2/5")) \L;
    ret 0;
::EFcc
```
```output
15/8
```

### Fcc_RATCMP

$$
\begin{gathered}
\operatorname{cmp}(a/b,c/d)=\operatorname{sgn}(ad-bc),\quad b,d>0 \\
\operatorname{cmp}(2/3,3/4)=-1 
\end{gathered}
$$

- **Berechnung:** 2·4 = 8 < 9 = 3·3 ⇒ −1.
- **Definitionsbereich und Grenzen:** a,b ∈ ℚ. Ergebnis −1, 0 oder 1 entsprechend der Reihenfolge der Werte.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATCMP(Fcc_BIGRAT("2/3"), Fcc_BIGRAT("3/4")) \L;
    ret 0;
::EFcc
```
```output
-1
```

### Fcc_BIGDECIMAL

$$
\begin{gathered}
q_d(x)=10^{-d}\operatorname{round}_{\mathrm{even}}(10^d x) \\
 q_2(1/8)=0.12 
\end{gathered}
$$

- **Berechnung:** 1/8 = 0.125 → 0.12.
- **Definitionsbereich und Grenzen:** x ∈ ℚ; d ∈ ℤ. 0 ≤ d ≤ 4096 Dezimalstellen; bei Gleichstand wird auf die nächstgelegene gerade letzte Ziffer gerundet, hier 2.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGDECIMAL(Fcc_BIGRAT("1/8"), 2) \L;
    ret 0;
::EFcc
```
```output
0.12
```

### Fcc_RATNUM

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow p=-3 
\end{gathered}
$$

- **Berechnung:** −6/8 = −3/4 ⇒ −3.
- **Definitionsbereich und Grenzen:** x ∈ ℚ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATNUM(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
-3
```

### Fcc_RATDEN

$$
\begin{gathered}
x=\frac pq,\quad q>0,\ \gcd(|p|,q)=1 \\
-\frac68=-\frac34\Rightarrow q=4 
\end{gathered}
$$

- **Berechnung:** −6/8 = −3/4 ⇒ 4.
- **Definitionsbereich und Grenzen:** x ∈ ℚ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_RATDEN(Fcc_BIGRAT("-6/8")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGFIBONACCI

$$
\begin{gathered}
F_0=0,\ F_1=1,\ F_n=F_{n-1}+F_{n-2} \\
 F_{10}=55 
\end{gathered}
$$

- **Berechnung:** F₀=0, F₁=1, Fₙ=Fₙ₋₁+Fₙ₋₂ ⇒ F₁₀=55.
- **Definitionsbereich und Grenzen:** n ∈ ℤ; 0 ≤ n ≤ 23601.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFIBONACCI(10) \L;
    ret 0;
::EFcc
```
```output
55
```

### Fcc_BIGLCM

$$
\begin{gathered}
\operatorname{lcm}(a,b)=\frac{|ab|}{\gcd(a,b)},\ ab\ne0 \\
\operatorname{lcm}(12,18)=36 
\end{gathered}
$$

- **Berechnung:** lcm(12,18) = |12·18|/gcd(12,18) = 36.
- **Definitionsbereich und Grenzen:** a,b ∈ ℤ. Ist eines der Argumente null, ist das Ergebnis 0; andernfalls ist das kleinste gemeinsame Vielfache nicht negativ.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGLCM(Fcc_BIGINT("12"), Fcc_BIGINT("18")) \L;
    ret 0;
::EFcc
```
```output
36
```

### Fcc_BIGISPRIME

$$
\begin{gathered}
\sqrt{97}<10,\quad97\bmod2=1,\ 97\bmod3=1,\ 97\bmod5=2,\ 97\bmod7=6 \\
97\in\mathbb P 
\end{gathered}
$$

- **Berechnung:** √97 < 10; 97 mod 2 = 1, mod 3 = 1, mod 5 = 2, mod 7 = 6 ⇒ 2.
- **Definitionsbereich und Grenzen:** n ∈ ℤ. Für n ≤ 1 ist das Ergebnis 0; 2 bedeutet nachweislich prim, 1 wahrscheinlich prim.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGISPRIME(Fcc_BIGINT("97")) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_BIGNEXTPRIME

$$
\begin{gathered}
p(n)=\min\{p\in\mathbb P:p>n\} \\
 p(13)=17 
\end{gathered}
$$

- **Berechnung:** 13 < 14 < 15 < 16 < 17; 14=2·7, 15=3·5, 16=2⁴; 17.
- **Definitionsbereich und Grenzen:** n ∈ ℤ. Der nächste Primzahlkandidat ist strikt größer als n; für n < 2 ist das Ergebnis 2. Bei großen Werten gilt der obige Hinweis zur Gewissheit.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGNEXTPRIME(Fcc_BIGINT("13")) \L;
    ret 0;
::EFcc
```
```output
17
```

### Fcc_BIGMODPOW

$$
\begin{gathered}
r=a^e\bmod m,\quad0\le r<m \\
2^{10}\bmod1000=24 
\end{gathered}
$$

- **Berechnung:** 2¹⁰ mod 1000 = 1024 mod 1000 = 24.
- **Definitionsbereich und Grenzen:** a,e,m ∈ ℤ; e ≥ 0; m > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODPOW(Fcc_BIGINT("2"), Fcc_BIGINT("10"), Fcc_BIGINT("1000")) \L;
    ret 0;
::EFcc
```
```output
24
```

### Fcc_BIGMODINV

$$
\begin{gathered}
ar\equiv1\pmod m,\quad1\le r<m \\
3\cdot4\equiv1\pmod{11} 
\end{gathered}
$$

- **Berechnung:** 3·4 = 12 ≡ 1 (mod 11).
- **Definitionsbereich und Grenzen:** a,m ∈ ℤ; m > 1; gcd(a,m)=1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGMODINV(Fcc_BIGINT("3"), Fcc_BIGINT("11")) \L;
    ret 0;
::EFcc
```
```output
4
```

### Fcc_BIGSQRT

$$
\begin{gathered}
r=\lfloor\sqrt n\rfloor \\
\lfloor\sqrt{10}\rfloor=3 
\end{gathered}
$$

- **Berechnung:** 3² ≤ 10 < 4² ⇒ ⌊√10⌋ = 3.
- **Definitionsbereich und Grenzen:** n ∈ ℤ; n ≥ 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGSQRT(Fcc_BIGINT("10")) \L;
    ret 0;
::EFcc
```
```output
3
```

### Fcc_BIGCOMBINATION

$$
\begin{gathered}
\binom nk=\frac{n!}{k!(n-k)!} \\
\binom{10}{3}=120 
\end{gathered}
$$

- **Berechnung:** C(10,3) = 10!/(3!·7!) = 120.
- **Definitionsbereich und Grenzen:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCOMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_BIGPERMUTATION

$$
\begin{gathered}
P(n,k)=\frac{n!}{(n-k)!} \\
 P(10,3)=720 
\end{gathered}
$$

- **Berechnung:** P(10,3) = 10!/7! = 10·9·8 = 720.
- **Definitionsbereich und Grenzen:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 2⁶³−1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGPERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BIGCATALAN

$$
\begin{gathered}
C_n=\frac1{n+1}\binom{2n}{n} \\
 C_4=14 
\end{gathered}
$$

- **Berechnung:** C₄ = (1/5)·C(8,4) = 70/5 = 14.
- **Definitionsbereich und Grenzen:** n ∈ ℤ; 0 ≤ n ≤ 8202.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKMAG;

Int Fcc_MAIN() ::
    Psh >> Fcc_BIGCATALAN(4) \L;
    ret 0;
::EFcc
```
```output
14
```
