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
