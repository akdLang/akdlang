# Bibliotheken

[🇺🇸 English](../en/libraries.md) · [🇧🇷 Português (Brasil)](../pt-BR/libraries.md) · [🇪🇸 Español](../es-ES/libraries.md) · [🇫🇷 Français](../fr-FR/libraries.md) · [🇩🇪 Deutsch](../de-DE/libraries.md) · [🇯🇵 日本語](../ja-JP/libraries.md) · [🇨🇳 简体中文](../zh-CN/libraries.md)

31 Bibliotheken, 700 Funktionen. Schreiben Sie `CALL_LIB NAME;` an den Dateianfang. Die Parameternamen entsprechen dem Compiler. Grenzen und Annahmen finden Sie in den Verträgen.

- [AKMATH](#akmath): Mathematik
- [AKFILE](#akfile): Dateien und Ordner
- [AKTRIX](#aktrix): Matrizen und Vektoren
- [AKSOLVER](#aksolver): Lineare Gleichungssysteme und Nullstellen
- [AKSTAT](#akstat): Statistik
- [AKRAND](#akrand): Zufallszahlen
- [AKPROB](#akprob): Wahrscheinlichkeit
- [AKCOMPLEX](#akcomplex): Komplexe Zahlen
- [AKMAG](#akmag): Exakte Zahlen mit beliebiger Genauigkeit
- [AKFLUX](#akflux): Interpolation, Ableitungen und Integrale
- [AKSTR](#akstr): Texte und Textlisten
- [AKCONVERT](#akconvert): Konvertierungen
- [AKFORMAT](#akformat): Formatierung
- [AKTIME](#aktime): Datum und Uhrzeit
- [AKJSON](#akjson): JSON
- [AKCSV](#akcsv): CSV-Tabellen
- [AKSYS](#aksys): Betriebssystem
- [AKGEOMATH](#akgeomath): Geometrie
- [AKUNIT](#akunit): Maßeinheiten
- [AKPHYS](#akphys): Physik
- [AKASTRO](#akastro): Astronomie
- [AKOPT](#akopt): Optimierung
- [AKODE](#akode): Differentialgleichungen
- [AKFFT](#akfft): Fouriertransformation
- [AKSIGNAL](#aksignal): Signale und Filter
- [AKPIXEL](#akpixel): Bilder
- [AKQUALY](#akqualy): Tests und Qualitätsberichte
- [AKREGEX](#akregex): Reguläre Ausdrücke
- [AKCRYPTO](#akcrypto): Kryptografie
- [AKDB](#akdb): Datenbanken
- [AKNET](#aknet): Netzwerk und HTTP

## AKMATH

Mathematik. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKMATH.md).

| Funktion | Rückgabe | Beschreibung |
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
| `Fcc_GAMMA(Double X)` | Double | Gammafunktion. Für ganze Zahlen die Fakultät von X-1 |
| `Fcc_LGAMMA(Double X)` | Double | Natürlicher Logarithmus des Betrags der Gammafunktion |
| `Fcc_BETA(Double X, Double Y)` | Double | Betafunktion positiver Zahlen |
| `Fcc_ERF(Double X)` | Double | Fehlerfunktion |
| `Fcc_ERFC(Double X)` | Double | Komplementäre Fehlerfunktion, 1 - erf(X), auch für große X genau |
| `Fcc_BESSELJ(Int Ordem, Double X)` | Double | Bessel-Funktion erster Art, der Ordnung 0 bis 1000000 |
| `Fcc_BESSELY(Int Ordem, Double X)` | Double | Bessel-Funktion zweiter Art, der Ordnung 0 bis 1000000, für positive X |
| `Fcc_ZETA(Double X)` | Double | Riemannsche Zetafunktion, für X ab 1 |
| `Fcc_LAMBERTW(Double X)` | Double | Hauptzweig der Lambertschen W-Funktion: W mit W*exp(W) = X, für X ab -1/e |

## AKFILE

Dateien und Ordner. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKFILE.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL bei Fehler; Modi r (lesen), w (leeren und schreiben), a (anhängen) |
| `Fcc_CLOSE(File)` | Int | Int 1 bei erfolgreichem Schließen, 0 bei einem Fehler |
| `Fcc_READ(File)` | Str | Str mit dem restlichen Text, Zeilenumbrüche bleiben erhalten |
| `Fcc_WRITE(File, Str)` | Int | Int Anzahl der geschriebenen Bytes; fügt keinen Zeilenumbruch an |
| `Fcc_EOF(File)` | Int | Int 1 am Ende, sonst 0 (liest voraus) |
| `Fcc_DELETE(Str)` | Int | Int 1, wenn die Datei gelöscht wurde, sonst 0; löscht keine Ordner |
| `Fcc_EXISTS(Str)` | Int | Int 1, wenn die reguläre Datei existiert, sonst 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1, wenn eine (auch leere) Zeile gelesen wurde, 0 bei EOF; aktualisiert die Str-Variable; entfernt LF und CR am Ende |
| `Fcc_FILEERR()` | Str | Grund des letzten AKFILE-Fehlers |
| `Fcc_FILESIZE(Str Caminho)` | Int | Größe in Bytes oder -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Zeitpunkt der letzten Änderung oder -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Berechtigungsbits oder -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Ändert die Berechtigungen |
| `Fcc_CANREAD(Str Caminho)` | Bool | Gibt an, ob der Pfad lesbar ist |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Gibt an, ob der Pfad änderbar ist |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Kopiert eine Datei und ersetzt das Ziel |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Verschiebt eine Datei, auch zwischen Datenträgern |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Benennt eine Datei oder einen Ordner um |
| `Fcc_ISDIR(Str Caminho)` | Bool | Gibt an, ob der Pfad ein Ordner ist |
| `Fcc_MKDIR(Str Caminho)` | Bool | Erstellt einen Ordner |
| `Fcc_RMDIR(Str Caminho)` | Bool | Entfernt einen leeren Ordner |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Sortierte Namen im Ordner oder NULL. Der Typ StrList stammt aus AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Öffnet mit r, w, a, r+, w+ oder a+. NULL bei Fehler |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Liest, bis das Int-Array voll ist. Liefert die Anzahl, 0 am Ende oder -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Schreibt die ersten Bytes des Int-Arrays oder liefert -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Springt zur Byteposition |
| `Fcc_TELL(File Arquivo)` | Int | Aktuelle Byteposition oder -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Übergibt ausstehende Daten an das System |

## AKTRIX

Matrizen und Vektoren. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKTRIX.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_MATMUL(Matrix, Matrix)` | Matrix | Matrixprodukt: Matrix |
| `Fcc_MATADD(Matrix, Matrix)` | Matrix | Summe: Matrix |
| `Fcc_MATSUB(Matrix, Matrix)` | Matrix | Differenz: Matrix |
| `Fcc_DET(Matrix)` | Double | Determinante einer quadratischen Matrix: Double |
| `Fcc_INV(Matrix)` | Matrix | Inverse einer regulären quadratischen Matrix: Matrix |
| `Fcc_TRANSPOSE(Matrix)` | Matrix | Transponierte: Matrix |
| `Fcc_IDENTITY(Int)` | Matrix | n × n-Einheitsmatrix: Matrix |
| `Fcc_TRACE(Matrix)` | Double | Spur einer quadratischen Matrix: Double |
| `Fcc_SOLVE(Matrix, Vector)` | Vector | Lösung von Ax=b nach Gauß mit partieller Pivotisierung. Verfügbar in AKTRIX oder AKSOLVER. |
| `Fcc_DOT(Vector, Vector)` | Double | Skalarprodukt gleich langer Vektoren: Double |
| `Fcc_CROSS(Vector, Vector)` | Vector | Kreuzprodukt zweier Vektoren mit 3 Elementen: Vector |
| `Fcc_NORM(Vector)` | Double | Euklidische Norm: Double |
| `Fcc_ROWS(Matrix)` | Int | Anzahl der Zeilen: Int |
| `Fcc_COLS(Matrix)` | Int | Anzahl der Spalten: Int |
| `Fcc_LEN(Vector)` | Int | Größe: Int. Nimmt auch ein numerisches Array ohne Bibliothek und liefert die Gesamtzahl der Elemente |

## AKSOLVER

Lineare Gleichungssysteme und Nullstellen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKSOLVER.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Berechnet die Determinante aus Fcc_LU, einschließlich des Vorzeichens der Permutationen. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Löst Ax=b mit der von Fcc_LU gelieferten Faktormatrix. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach Jacobi ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Löst Ax=B nach dem sequenziellen Gauß-Seidel-Verfahren ab X0. Verlangt eine positive endliche Toleranz, ein positives MaxIter und eine sichere Diagonale. Prüft das Residuum in Double. |
| `Fcc_LU(Matrix)` | Matrix | Zerlegt PA=LU mit partieller Pivotisierung. Die letzte Spalte enthält die Permutation. |
| `Fcc_RANK(Matrix)` | Int | Numerischer Rang mit relativer Schwelle je Spalte. |
| `Fcc_RREF(Matrix)` | Matrix | Reduzierte Stufenform einer quadratischen oder rechteckigen Matrix. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Löst Ax=b nach Gauß-Jordan mit partieller Pivotisierung und eindeutiger Lösung. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Mehrdimensionales Newton-Verfahren mit dem wörtlichen Namen einer Vector(Vector)-Funktion, zentraler Jacobi-Matrix und absoluter Toleranz je Gleichung. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisektion mit Double(Double)-Funktion, Toleranz und Iterationsgrenze |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Sekantenverfahren mit Double(Double)-Funktion, zwei Schätzwerten, Toleranz und Iterationsgrenze |

## AKSTAT

Statistik. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKSTAT.md).

| Funktion | Rückgabe | Beschreibung |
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

## AKRAND

Zufallszahlen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKRAND.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_SEED(Int)` | Int | Setzt den Startwert; liefert Int 0 |
| `Fcc_RANDOM()` | Double | Gleichverteilter Double in [0,1) |
| `Fcc_RANDINT(Int, Int)` | Int | Gleichverteilter Int in [a,b], einschließlich, auch für ganz Int64 |
| `Fcc_UNIFORM(Double, Double)` | Double | Double in [a,b); bei Gleichheit a |
| `Fcc_NORMAL(Double, Double)` | Double | Normalverteilte Stichprobe; Abweichung >=0, bei null der Mittelwert |
| `Fcc_SHUFFLE(Vector)` | Vector | Neuer gemischter Vektor; das Original bleibt unverändert |

## AKPROB

Wahrscheinlichkeit. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKPROB.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exakte Int64-Fakultät; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exaktes C(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exaktes P(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) der Binomialverteilung, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) der Poisson-Verteilung, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Dichte der Normalverteilung (nicht CDF), Abweichung>0 |

## AKCOMPLEX

Komplexe Zahlen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKCOMPLEX.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_COMPLEX(Double, Double)` | Complex | Erzeugt eine komplexe Zahl |
| `Fcc_REAL(Complex)` | Double | Realteil |
| `Fcc_IMAG(Complex)` | Double | Imaginärteil |
| `Fcc_CABS(Complex)` | Double | Betrag einer komplexen Zahl |
| `Fcc_CARG(Complex)` | Double | Argument im Bogenmaß |
| `Fcc_CONJ(Complex)` | Complex | Konjugierte |
| `Fcc_CADD(Complex, Complex)` | Complex | Komplexe Summe |
| `Fcc_CSUB(Complex, Complex)` | Complex | Komplexe Differenz |
| `Fcc_CMUL(Complex, Complex)` | Complex | Komplexes Produkt |
| `Fcc_CDIV(Complex, Complex)` | Complex | Komplexe Division |
| `Fcc_CSQRT(Complex)` | Complex | Komplexe Hauptwurzel |
| `Fcc_CEXP(Complex)` | Complex | Komplexe Exponentialfunktion |
| `Fcc_CLOG(Complex)` | Complex | Komplexer Hauptlogarithmus |
| `Fcc_CSIN(Complex)` | Complex | Komplexer Sinus |
| `Fcc_CCOS(Complex)` | Complex | Komplexer Kosinus |
| `Fcc_CPOW(Complex, Complex)` | Complex | Komplexe Potenz |

## AKMAG

Exakte Zahlen mit beliebiger Genauigkeit. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKMAG.md).

| Funktion | Rückgabe | Beschreibung |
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
| `Fcc_BIGDECIMAL(BigRat, Int)` | Str | Dezimalzahl mit festen Stellen, Rundung der Hälfte zur geraden Ziffer |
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

## AKFLUX

Interpolation, Ableitungen und Integrale. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKFLUX.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_LAGRANGE(Vector X, Vector Y, Double XQ)` | Double | Globale Polynominterpolation mit 2 bis 256 Stützstellen, ohne Extrapolation |
| `Fcc_INTERPLIN(Vector X, Vector Y, Double XQ)` | Double | Lineare Interpolation in streng steigendem X, ohne Extrapolation |
| `Fcc_DERIV(Str, Number, Number)` | Double | Zentrale Ableitung mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_SIMPSON(Str, Number, Number, Int)` | Double | Zusammengesetzte Simpson-Regel mit dem wörtlichen Namen einer Double(Double)-Funktion |
| `Fcc_TRAPEZOID(Str, Number, Number, Int)` | Double | Zusammengesetzte Trapezregel mit dem wörtlichen Namen einer Double(Double)-Funktion |

## AKSTR

Texte und Textlisten. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKSTR.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_STRLEN(Str Texto)` | Int | Anzahl der Unicode-Zeichen |
| `Fcc_STRBYTES(Str Texto)` | Int | Anzahl der Bytes in UTF-8 |
| `Fcc_STRVALID(Str Texto)` | Bool | Gibt an, ob der Text gültiges UTF-8 ist |
| `Fcc_STRCAT(Str A, Str B)` | Str | Verkettet zwei Texte |
| `Fcc_SUBSTR(Str Texto, Int Inicio, Int Quantidade)` | Str | Teil des Textes, begrenzt auf das Ende |
| `Fcc_STRAT(Str Texto, Int Posicao)` | Char | Zeichen an der Position, ab 0 |
| `Fcc_STRFIND(Str Texto, Str Procurado, Int Inicio)` | Int | Position des ersten Vorkommens ab Inicio oder -1 |
| `Fcc_STRRFIND(Str Texto, Str Procurado)` | Int | Position des letzten Vorkommens oder -1 |
| `Fcc_STRCOUNT(Str Texto, Str Procurado)` | Int | Anzahl der Vorkommen ohne Überlappung |
| `Fcc_STRREPLACE(Str Texto, Str Antigo, Str Novo)` | Str | Ersetzt alle Vorkommen |
| `Fcc_UPPER(Str Texto)` | Str | Großbuchstaben, auch mit Akzenten |
| `Fcc_LOWER(Str Texto)` | Str | Kleinbuchstaben, auch mit Akzenten |
| `Fcc_TRIM(Str Texto)` | Str | Entfernt Leerzeichen an beiden Enden |
| `Fcc_LTRIM(Str Texto)` | Str | Entfernt Leerzeichen am Anfang |
| `Fcc_RTRIM(Str Texto)` | Str | Entfernt Leerzeichen am Ende |
| `Fcc_SPLIT(Str Texto, Str Separador)` | StrList | Teilt den Text. Ein leeres Trennzeichen teilt nach Zeichen |
| `Fcc_JOIN(StrList Lista, Str Separador)` | Str | Verbindet die Elemente der Liste |
| `Fcc_LISTNEW()` | StrList | Leere Textliste |
| `Fcc_LISTLEN(StrList Lista)` | Int | Anzahl der Elemente |
| `Fcc_LISTGET(StrList Lista, Int Indice)` | Str | Element der Liste, ab 0 |
| `Fcc_LISTSET(StrList Lista, Int Indice, Str Texto)` | Void | Ersetzt ein Element der Liste |
| `Fcc_LISTADD(StrList Lista, Str Texto)` | Void | Fügt am Ende ein Element an |
| `Fcc_STRCMP(Str A, Str B)` | Int | -1, 0 oder 1 nach der Reihenfolge der Unicode-Codes |
| `Fcc_STRICMP(Str A, Str B)` | Int | Vergleich ohne Beachtung der Groß-/Kleinschreibung |
| `Fcc_STARTSWITH(Str Texto, Str Prefixo)` | Bool | Gibt an, ob der Text mit Prefixo beginnt |
| `Fcc_ENDSWITH(Str Texto, Str Sufixo)` | Bool | Gibt an, ob der Text mit Sufixo endet |
| `Fcc_STRREPEAT(Str Texto, Int Vezes)` | Str | Wiederholt den Text |
| `Fcc_STRREVERSE(Str Texto)` | Str | Kehrt die Reihenfolge der Zeichen um |

## AKCONVERT

Konvertierungen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKCONVERT.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_CANINT(Str Texto, Int Base)` | Bool | Gibt an, ob der Text in der Basis ein gültiger Int ist |
| `Fcc_PARSEINT(Str Texto, Int Base)` | Int | Text in Int zur Basis 2 bis 36, optional mit Präfix 0x, 0b oder 0o |
| `Fcc_CANDOUBLE(Str Texto)` | Bool | Gibt an, ob Double(Text) zulässig ist |
| `Fcc_TOBASE(Int Valor, Int Base)` | Str | Int mit Vorzeichen zur Basis 2 bis 36 |
| `Fcc_TOHEX(Int Valor, Int Digitos)` | Str | Hexadezimal der 64 Bits, mit Nullen bis Digitos |
| `Fcc_TOBIN(Int Valor, Int Digitos)` | Str | Binär der 64 Bits, mit Nullen bis Digitos |
| `Fcc_TOOCT(Int Valor, Int Digitos)` | Str | Oktal der 64 Bits, mit Nullen bis Digitos |
| `Fcc_CANBOOL(Str Texto)` | Bool | Gibt an, ob der Text TRUE, FALSE, true, false, 1 oder 0 ist |
| `Fcc_PARSEBOOL(Str Texto)` | Bool | Text in Bool |
| `Fcc_BOOLSTR(Bool Valor)` | Str | TRUE oder FALSE |
| `Fcc_FITSINT(Double Valor)` | Bool | Gibt an, ob der Double ganzzahlig ist und in Int passt |
| `Fcc_FITSBYTE(Int Valor)` | Bool | Gibt an, ob der Int in Byte passt |
| `Fcc_FITSCHAR(Int Valor)` | Bool | Gibt an, ob der Int ein Unicode-Zeichen ist |
| `Fcc_ISEXACT(Int Valor)` | Bool | Gibt an, ob der Int verlustfrei in Double passt |
| `Fcc_ROUNDINT(Double Valor)` | Int | Nächster Int. Hälften werden von null weg gerundet |
| `Fcc_CLAMP(Int Valor, Int Minimo, Int Maximo)` | Int | Begrenzt den Wert auf den Bereich |
| `Fcc_DOUBLESTR(Double Valor, Int Digitos)` | Str | Text mit Digitos signifikanten Stellen. Bei 0 der kürzeste, der den Wert wiederherstellt |
| `Fcc_DOUBLEBITS(Double Valor)` | Int | Die 64 IEEE-754-Bits des Double |
| `Fcc_BITSDOUBLE(Int Bits)` | Double | Double mit den angegebenen 64 Bits |

## AKFORMAT

Formatierung. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKFORMAT.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Zahl mit festen Nachkommastellen |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Wissenschaftliche Notation |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int mit Tausendertrennzeichen |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Zahl mit den angegebenen Trennzeichen |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Prozentwert: 0.125 mit 1 Stelle ergibt 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Exakter Geldbetrag in Cent |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Rechtsbündig, füllt den Anfang auf |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Linksbündig, füllt das Ende auf |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Zentriert den Text |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int mit führenden Nullen |

## AKTIME

Datum und Uhrzeit. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKTIME.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_NOW()` | Int | Aktuelle Zeit in Unix-Sekunden |
| `Fcc_NOWMS()` | Int | Aktuelle Zeit in Unix-Millisekunden |
| `Fcc_MONOTONIC()` | Int | Monotone Uhr in Nanosekunden zum Messen von Zeitspannen |
| `Fcc_DATEUTC(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Zeitpunkt eines UTC-Datums |
| `Fcc_DATELOCAL(Int Ano, Int Mes, Int Dia, Int Hora, Int Minuto, Int Segundo)` | Int | Zeitpunkt eines Datums in der lokalen Zeitzone |
| `Fcc_TIMEPART(Int Instante, Str Parte, Bool Utc)` | Int | year, month, day, hour, minute, second, weekday (0 ist Sonntag) oder yearday |
| `Fcc_TIMEFORMAT(Int Instante, Str Formato, Bool Utc)` | Str | Text mit %Y %m %d %H %M %S %j %w %z |
| `Fcc_TIMEISO(Int Instante)` | Str | ISO-8601-Text in UTC |
| `Fcc_TIMEVALID(Str Texto, Str Formato)` | Bool | Gibt an, ob der Text im Format ein gültiges Datum ist |
| `Fcc_TIMEPARSE(Str Texto, Str Formato, Bool Utc)` | Int | Zeitpunkt aus einem Text mit %Y %m %d %H %M %S %z |
| `Fcc_TIMEDIFF(Int Fim, Int Inicio)` | Int | Differenz in Sekunden |
| `Fcc_DAYDIFF(Int Fim, Int Inicio)` | Int | Differenz in UTC-Kalendertagen |
| `Fcc_ADDDAYS(Int Instante, Int Dias)` | Int | Addiert Tage zu 24 Stunden |
| `Fcc_ADDMONTHS(Int Instante, Int Meses)` | Int | Addiert Monate in UTC und begrenzt den Tag auf das Monatsende |
| `Fcc_ISLEAP(Int Ano)` | Bool | Gibt an, ob das Jahr ein Schaltjahr ist |
| `Fcc_DAYSINMONTH(Int Ano, Int Mes)` | Int | Anzahl der Tage im Monat |
| `Fcc_UTCOFFSET(Int Instante)` | Int | Abweichung der lokalen Zeitzone von UTC in Sekunden |
| `Fcc_SLEEP(Int Milissegundos)` | Void | Hält das Programm an |

## AKJSON

JSON. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKJSON.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_JSONPARSE(Str Texto)` | Json | Dokument aus dem Text oder NULL, wenn ungültig |
| `Fcc_JSONVALID(Str Texto)` | Bool | Gibt an, ob der Text gültiges JSON ist |
| `Fcc_JSONERR()` | Str | Zeile, Spalte und Grund des letzten Fehlers |
| `Fcc_JSONSTR(Json Documento)` | Str | Kompakter JSON-Text |
| `Fcc_JSONPRETTY(Json Documento, Int Recuo)` | Str | Eingerückter JSON-Text |
| `Fcc_JSONOBJECT()` | Json | Leeres Objekt |
| `Fcc_JSONARRAY()` | Json | Leeres Array |
| `Fcc_JSONNULL()` | Json | Wert null |
| `Fcc_JSONFROMSTR(Str Texto)` | Json | Textwert |
| `Fcc_JSONFROMINT(Int Valor)` | Json | Ganzzahlwert |
| `Fcc_JSONFROMDOUBLE(Double Valor)` | Json | Endlicher reeller Wert |
| `Fcc_JSONFROMBOOL(Bool Valor)` | Json | Boolescher Wert |
| `Fcc_JSONTYPE(Json Valor)` | Str | null, bool, int, double, string, array oder object |
| `Fcc_JSONISNULL(Json Valor)` | Bool | Gibt an, ob der Wert null ist oder fehlt |
| `Fcc_JSONTEXT(Json Valor)` | Str | Inhalt eines Textes |
| `Fcc_JSONINT(Json Valor)` | Int | Inhalt einer Ganzzahl |
| `Fcc_JSONDOUBLE(Json Valor)` | Double | Inhalt einer Zahl |
| `Fcc_JSONBOOL(Json Valor)` | Bool | Inhalt eines booleschen Werts |
| `Fcc_JSONLEN(Json Valor)` | Int | Anzahl der Elemente oder Eigenschaften |
| `Fcc_JSONHAS(Json Objeto, Str Nome)` | Bool | Gibt an, ob die Eigenschaft existiert |
| `Fcc_JSONGET(Json Objeto, Str Nome)` | Json | Kopie der Eigenschaft oder NULL, wenn sie fehlt |
| `Fcc_JSONAT(Json Array, Int Indice)` | Json | Kopie des Elements |
| `Fcc_JSONKEY(Json Objeto, Int Indice)` | Str | Name der Eigenschaft an der Position |
| `Fcc_JSONFIND(Json Documento, Str Caminho)` | Json | Kopie des Teils unter einem Pfad /name/0 (RFC 6901) oder NULL |
| `Fcc_JSONSET(Json Objeto, Str Nome, Json Valor)` | Void | Erstellt oder ändert eine Eigenschaft |
| `Fcc_JSONDELETE(Json Objeto, Str Nome)` | Bool | Entfernt eine Eigenschaft |
| `Fcc_JSONPUSH(Json Array, Json Valor)` | Void | Fügt am Ende ein Element an |
| `Fcc_JSONPUT(Json Array, Int Indice, Json Valor)` | Void | Ersetzt ein Element |
| `Fcc_JSONREMOVE(Json Array, Int Indice)` | Void | Entfernt ein Element |
| `Fcc_JSONEQUAL(Json A, Json B)` | Bool | Vergleicht die Werte. Die Reihenfolge der Eigenschaften spielt keine Rolle |
| `Fcc_JSONREAD(Str Caminho)` | Json | Liest ein Dokument oder liefert NULL bei Fehler |
| `Fcc_JSONWRITE(Json Documento, Str Caminho)` | Bool | Schreibt das Dokument mit Einrückung |

## AKCSV

CSV-Tabellen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKCSV.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabelle aus dem Text oder NULL, wenn ungültig |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Liest eine Tabelle oder liefert NULL bei Fehler |
| `Fcc_CSVERR()` | Str | Zeile und Grund des letzten Fehlers |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Leere Tabelle |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV-Text, wo nötig mit Anführungszeichen |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Schreibt die Tabelle |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Anzahl der Zeilen ohne Kopfzeile |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Anzahl der Spalten |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Fügt eine leere Zeile an |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Text der Zelle |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Ändert die Zelle |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Name der Spalte |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Ändert den Namen der Spalte |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position der Spalte mit dem Namen oder -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Zelle als Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Zelle als Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Numerische Spalte als Vector, für AKSTAT |

## AKSYS

Betriebssystem. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKSYS.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_OSNAME()` | Str | Name des Betriebssystems |
| `Fcc_OSVERSION()` | Str | Version des Kernels |
| `Fcc_OSARCH()` | Str | Architektur des Rechners |
| `Fcc_HOSTNAME()` | Str | Name des Rechners |
| `Fcc_CPUCOUNT()` | Int | Aktive Prozessoren |
| `Fcc_PAGESIZE()` | Int | Bytes einer Speicherseite |
| `Fcc_MEMTOTAL()` | Int | Arbeitsspeicher des Rechners in Bytes |
| `Fcc_MEMFREE()` | Int | Verfügbarer Arbeitsspeicher in Bytes |
| `Fcc_MEMUSED()` | Int | Speicher des Programms in Bytes |
| `Fcc_DISKFREE(Str Caminho)` | Int | Freie Bytes auf dem Datenträger des Pfads oder -1 |
| `Fcc_UPTIME()` | Int | Sekunden seit dem Start des Rechners |
| `Fcc_CPUTIME()` | Double | Vom Programm verbrauchte Prozessorsekunden |
| `Fcc_PID()` | Int | Nummer des Prozesses |
| `Fcc_PARENTPID()` | Int | Nummer des Elternprozesses |
| `Fcc_USERID()` | Int | Nummer des Benutzers |
| `Fcc_PROGRAMPATH()` | Str | Pfad des Programms |
| `Fcc_ARGCOUNT()` | Int | Anzahl der Argumente ohne den Programmnamen |
| `Fcc_ARG(Int Indice)` | Str | Argument an der Position, ab 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Gibt an, ob die Umgebungsvariable existiert |
| `Fcc_ENV(Str Nome)` | Str | Umgebungsvariable oder leerer Text |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Ändert die Variable nur in diesem Programm |
| `Fcc_CWD()` | Str | Aktueller Ordner |
| `Fcc_CHDIR(Str Caminho)` | Bool | Wechselt den aktuellen Ordner |
| `Fcc_SYSERR()` | Str | Grund des letzten Fehlers |

## AKGEOMATH

Geometrie. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKGEOMATH.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Grad in Bogenmaß |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Bogenmaß in Grad |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Gleicher Winkel zwischen -PI und PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Punkt der Ebene |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Punkt des Raums |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Abstand zwischen Punkten |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Mittelpunkt |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Winkel zwischen zwei Vektoren, von 0 bis PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Abstand zur Geraden durch A und B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Abstand zur Strecke von A nach B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Ebene durch drei Punkte: Einheitsnormale und Abstand |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Abstand zur Ebene |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Schnittpunkt von Gerade und Ebene |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Gibt an, ob die Vektoren parallel sind |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Schnittpunkt der Geraden AB und CD in der Ebene |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Gibt an, ob sich die Strecken AB und CD berühren |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Anzahl der Schnittpunkte der Geraden mit Kreis oder Kugel |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Schnittpunkte der Geraden mit Kreis oder Kugel, einer je Zeile |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Fläche des Kreises |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Umfang des Kreises |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Fläche des Kreissektors |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Fläche der Ellipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Fläche des Trapezes |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Fläche des Dreiecks aus den Seiten |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Fläche des Dreiecks aus den Eckpunkten |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Fläche des einfachen Polygons, ein Eckpunkt je Zeile |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Umfang des Polygons |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Schwerpunkt des Polygons |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Gibt an, ob der Punkt im Polygon oder auf dem Rand liegt |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Oberfläche der Kugel |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volumen der Kugel |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Gesamtoberfläche des Zylinders |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volumen des Zylinders |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Gesamtoberfläche des Kegels |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volumen des Kegels |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Oberfläche des Quaders |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volumen des Quaders |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volumen der Pyramide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volumen des Tetraeders |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volumen des Torus |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polar in kartesisch |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Kartesisch in polar |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Sphärisch in kartesisch. Der Polarwinkel beginnt an der z-Achse |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Kartesisch in sphärisch |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Zylindrisch in kartesisch |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Kartesisch in zylindrisch |
| `Fcc_ROT2(Double Angulo)` | Matrix | Drehung der Ebene |
| `Fcc_ROTX(Double Angulo)` | Matrix | Drehung um x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Drehung um y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Drehung um z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Drehung um eine Achse |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Drehung Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Skalierung je Achse |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | 4x4-Transformation: 3x3-Matrix, danach Verschiebung |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Wendet die 2x2-, 3x3- oder 4x4-Transformation an |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] der Drehung |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produkt von Quaternionen: erst Q, dann P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Dreht den Punkt |

## AKUNIT

Maßeinheiten. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKUNIT.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Rechnet zwischen Einheiten derselben Größe um |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Gibt an, ob die Einheiten dieselbe Größe messen |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Gibt an, ob die Einheit bekannt ist |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Wert der Einheit im SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI-Basiseinheiten, etwa m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Grund der letzten ungültigen Einheit |

## AKPHYS

Physik. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKPHYS.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_PHYSCONST(Str Nome)` | Double | CODATA-2022-Konstante: c, G, h, hbar, k, e, NA, R, F, eps0, mu0, sigma, wien, me, mp, mn, u, a0, Rinf, alpha, g oder atm |
| `Fcc_POSITIONAT(Double X0, Double V0, Double A, Double T)` | Double | Ort bei gleichmäßig beschleunigter Bewegung |
| `Fcc_VELOCITYAT(Double V0, Double A, Double T)` | Double | Geschwindigkeit bei gleichmäßig beschleunigter Bewegung |
| `Fcc_TORRICELLI(Double V0, Double A, Double Deslocamento)` | Double | Geschwindigkeit nach der Strecke |
| `Fcc_LAUNCHRANGE(Double V, Double Angulo, Double G)` | Double | Wurfweite ohne Luftwiderstand |
| `Fcc_LAUNCHHEIGHT(Double V, Double Angulo, Double G)` | Double | Maximale Wurfhöhe |
| `Fcc_LAUNCHTIME(Double V, Double Angulo, Double G)` | Double | Flugdauer des Wurfs |
| `Fcc_LAUNCHAT(Double V, Double Angulo, Double G, Double T)` | Vector | Position [x, y] des Wurfs |
| `Fcc_FORCE(Double Massa, Double Aceleracao)` | Double | Resultierende Kraft oder Gewichtskraft mit der Schwerkraft |
| `Fcc_FRICTION(Double Coeficiente, Double Normal)` | Double | Reibungskraft |
| `Fcc_INCLINE(Double Angulo, Double Atrito, Double G)` | Double | Beschleunigung auf der schiefen Ebene |
| `Fcc_MOMENTUM(Double Massa, Double Velocidade)` | Double | Impuls |
| `Fcc_SPRINGFORCE(Double K, Double Deformacao)` | Double | Federkraft |
| `Fcc_DRAG(Double Densidade, Double Velocidade, Double Coeficiente, Double Area)` | Double | Quadratischer Luftwiderstand |
| `Fcc_TERMINALSPEED(Double Massa, Double G, Double Densidade, Double Coeficiente, Double Area)` | Double | Endgeschwindigkeit |
| `Fcc_ELASTIC(Double M1, Double V1, Double M2, Double V2)` | Vector | Geschwindigkeiten nach dem elastischen Stoß |
| `Fcc_INELASTIC(Double M1, Double V1, Double M2, Double V2)` | Double | Geschwindigkeit nach dem vollkommen unelastischen Stoß |
| `Fcc_KINETIC(Double Massa, Double Velocidade)` | Double | Kinetische Energie |
| `Fcc_POTENTIAL(Double Massa, Double G, Double Altura)` | Double | Potentielle Energie |
| `Fcc_SPRINGENERGY(Double K, Double Deformacao)` | Double | Federenergie |
| `Fcc_MASSENERGY(Double Massa)` | Double | Ruheenergie |
| `Fcc_WORK(Double Forca, Double Deslocamento, Double Angulo)` | Double | Arbeit |
| `Fcc_POWER(Double Trabalho, Double Tempo)` | Double | Mittlere Leistung |
| `Fcc_GRAVITY(Double M1, Double M2, Double Distancia)` | Double | Gravitationskraft |
| `Fcc_GRAVFIELD(Double Massa, Double Distancia)` | Double | Gravitationsfeld |
| `Fcc_GRAVENERGY(Double M1, Double M2, Double Distancia)` | Double | Potentielle Energie zwischen zwei Massen |
| `Fcc_CENTRIPETAL(Double Velocidade, Double Raio)` | Double | Zentripetalbeschleunigung |
| `Fcc_ANGULARSPEED(Double Periodo)` | Double | Winkelgeschwindigkeit |
| `Fcc_SPRINGPERIOD(Double Massa, Double K)` | Double | Periode des Oszillators |
| `Fcc_PENDULUMPERIOD(Double Comprimento, Double G)` | Double | Periode des Pendels bei kleinen Ausschlägen |
| `Fcc_HYDROSTATIC(Double P0, Double Densidade, Double G, Double Profundidade)` | Double | Druck in der Flüssigkeit |
| `Fcc_BUOYANCY(Double Densidade, Double Volume, Double G)` | Double | Auftrieb |
| `Fcc_IDEALGAS(Double Mols, Double Temperatura, Double Volume)` | Double | Druck des idealen Gases |
| `Fcc_HEAT(Double Massa, Double CalorEspecifico, Double Variacao)` | Double | Fühlbare Wärme |
| `Fcc_EXPANSION(Double Comprimento, Double Coeficiente, Double Variacao)` | Double | Länge nach der Ausdehnung |
| `Fcc_CARNOT(Double Quente, Double Fria)` | Double | Maximaler Wirkungsgrad zwischen absoluten Temperaturen |
| `Fcc_CONDUCTION(Double Condutividade, Double Area, Double Variacao, Double Espessura)` | Double | Wärmestrom |
| `Fcc_RADIATION(Double Emissividade, Double Area, Double Temperatura)` | Double | Strahlungsleistung |
| `Fcc_GASSPEED(Double Temperatura, Double MassaMolar)` | Double | Quadratisch gemittelte Geschwindigkeit |
| `Fcc_ADIABATIC(Double P1, Double V1, Double V2, Double Gama)` | Double | Druck nach der adiabatischen Zustandsänderung |
| `Fcc_ISOTHERMALWORK(Double Mols, Double Temperatura, Double V1, Double V2)` | Double | Arbeit des Gases bei der isothermen Zustandsänderung |
| `Fcc_ENTROPY(Double Calor, Double Temperatura)` | Double | Entropieänderung |
| `Fcc_COULOMB(Double Q1, Double Q2, Double Distancia)` | Double | Elektrische Kraft. Positiv bei Abstoßung |
| `Fcc_ELECTRICFIELD(Double Carga, Double Distancia)` | Double | Elektrisches Feld |
| `Fcc_ELECTRICPOTENTIAL(Double Carga, Double Distancia)` | Double | Elektrisches Potential |
| `Fcc_OHM(Double Resistencia, Double Corrente)` | Double | Spannung |
| `Fcc_JOULE(Double Resistencia, Double Corrente)` | Double | Verlustleistung |
| `Fcc_RSERIES(Vector Resistencias)` | Double | Reihenwiderstand |
| `Fcc_RPARALLEL(Vector Resistencias)` | Double | Parallelwiderstand |
| `Fcc_CAPENERGY(Double Capacitancia, Double Tensao)` | Double | Energie des Kondensators |
| `Fcc_PLATECAP(Double Permissividade, Double Area, Double Distancia)` | Double | Kapazität paralleler Platten |
| `Fcc_CAPCHARGE(Double R, Double C, Double Tensao, Double T)` | Double | Spannung des ladenden Kondensators |
| `Fcc_WIREFIELD(Double Corrente, Double Distancia)` | Double | Magnetfeld des geraden Leiters |
| `Fcc_SOLENOIDFIELD(Double EspirasPorMetro, Double Corrente)` | Double | Magnetfeld der Zylinderspule |
| `Fcc_FARADAY(Double Espiras, Double VariacaoFluxo, Double Tempo)` | Double | Induzierte elektromotorische Kraft |
| `Fcc_LORENTZ(Double Carga, Vector E, Vector V, Vector B)` | Vector | Kraft auf die Ladung |
| `Fcc_PHOTON(Double Frequencia)` | Double | Energie des Photons |
| `Fcc_WAVELENGTH(Double Velocidade, Double Frequencia)` | Double | Wellenlänge |
| `Fcc_LORENTZFACTOR(Double Velocidade)` | Double | Lorentzfaktor |

## AKASTRO

Astronomie. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKASTRO.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_BODYGM(Str Corpo)` | Double | Gravitationsparameter: sol, mercurio, venus, terra, lua, marte, jupiter, saturno, urano oder netuno |
| `Fcc_BODYMASS(Str Corpo)` | Double | Masse |
| `Fcc_BODYRADIUS(Str Corpo)` | Double | Mittlerer Radius |
| `Fcc_BODYAXIS(Str Corpo)` | Double | Große Halbachse der Bahn |
| `Fcc_PARALLAX(Double Segundos)` | Double | Entfernung in Parsec aus der Parallaxe in Bogensekunden |
| `Fcc_MAGDIST(Double Aparente, Double Absoluta)` | Double | Entfernung in Parsec aus den Helligkeiten |
| `Fcc_ABSMAG(Double Aparente, Double Parsecs)` | Double | Absolute Helligkeit |
| `Fcc_REDSHIFTSPEED(Double Z)` | Double | Relativistische Radialgeschwindigkeit |
| `Fcc_ORBITPERIOD(Double Semieixo, Double GM)` | Double | Umlaufzeit |
| `Fcc_ORBITSPEED(Double Raio, Double GM)` | Double | Geschwindigkeit der Kreisbahn |
| `Fcc_ESCAPESPEED(Double Raio, Double GM)` | Double | Fluchtgeschwindigkeit |
| `Fcc_VISVIVA(Double Raio, Double Semieixo, Double GM)` | Double | Geschwindigkeit an einem Punkt der Bahn |
| `Fcc_ORBITAXIS(Double Periodo, Double GM)` | Double | Große Halbachse aus der Umlaufzeit |
| `Fcc_PERIAPSIS(Double Semieixo, Double Excentricidade)` | Double | Kleinster Abstand |
| `Fcc_APOAPSIS(Double Semieixo, Double Excentricidade)` | Double | Größter Abstand |
| `Fcc_SYNODIC(Double T1, Double T2)` | Double | Synodische Periode |
| `Fcc_HILL(Double Semieixo, Double Excentricidade, Double Massa, Double MassaCentral)` | Double | Radius der Hill-Sphäre |
| `Fcc_ROCHE(Double Raio, Double Densidade, Double DensidadeSatelite)` | Double | Roche-Grenze des starren Satelliten |
| `Fcc_SCHWARZSCHILD(Double Massa)` | Double | Schwarzschild-Radius |
| `Fcc_KEPLER(Double AnomaliaMedia, Double Excentricidade)` | Double | Exzentrische Anomalie |
| `Fcc_TRUEANOMALY(Double AnomaliaExcentrica, Double Excentricidade)` | Double | Wahre Anomalie |
| `Fcc_MEANANOMALY(Double Tempo, Double Periodo)` | Double | Mittlere Anomalie seit dem Periapsisdurchgang |
| `Fcc_ORBITRADIUS(Double Semieixo, Double Excentricidade, Double AnomaliaVerdadeira)` | Double | Abstand zum Brennpunkt |
| `Fcc_HOHMANN(Double R1, Double R2, Double GM)` | Vector | Zwei Geschwindigkeitsänderungen und die Transferzeit |
| `Fcc_ORBITSTATE(Vector Elementos, Double GM)` | Vector | Ort und Geschwindigkeit aus [a, e, i, Knoten, Argument, Anomalie] |
| `Fcc_ORBITELEMENTS(Vector Estado, Double GM)` | Vector | Bahnelemente aus Ort und Geschwindigkeit |
| `Fcc_JULIANDATE(Double SegundosUnix)` | Double | Julianisches Datum |
| `Fcc_SIDEREAL(Double DataJuliana, Double Longitude)` | Double | Mittlere lokale Sternzeit im Bogenmaß |
| `Fcc_EQ2ECL(Double Ascensao, Double Declinacao)` | Vector | Äquatorial in ekliptikal J2000 |
| `Fcc_ECL2EQ(Double Longitude, Double Latitude)` | Vector | Ekliptikal in äquatorial J2000 |
| `Fcc_EQ2GAL(Double Ascensao, Double Declinacao)` | Vector | Äquatorial in galaktisch |
| `Fcc_GAL2EQ(Double Longitude, Double Latitude)` | Vector | Galaktisch in äquatorial |
| `Fcc_EQ2HOR(Double Ascensao, Double Declinacao, Double Latitude, Double TempoSideral)` | Vector | Azimut, von Nord nach Ost, und Höhe |
| `Fcc_HOR2EQ(Double Azimute, Double Altura, Double Latitude, Double TempoSideral)` | Vector | Rektaszension und Deklination |
| `Fcc_SKYDIST(Double A1, Double D1, Double A2, Double D2)` | Double | Winkelabstand |
| `Fcc_HMS2RAD(Double Horas, Double Minutos, Double Segundos)` | Double | Rektaszension im Bogenmaß |
| `Fcc_DMS2RAD(Double Graus, Double Minutos, Double Segundos)` | Double | Winkel im Bogenmaß. Das Vorzeichen ist das der Grade |

## AKOPT

Optimierung. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKOPT.md).

| Funktion | Rückgabe | Beschreibung |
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

## AKODE

Differentialgleichungen. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKODE.md).

| Funktion | Rückgabe | Beschreibung |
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

## AKFFT

Fouriertransformation. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKFFT.md).

| Funktion | Rückgabe | Beschreibung |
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

## AKSIGNAL

Signale und Filter. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKSIGNAL.md).

| Funktion | Rückgabe | Beschreibung |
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

## AKPIXEL

Bilder. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKPIXEL.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_RGB(Int R, Int G, Int B)` | Int | Deckende Farbe 0xRRGGBBAA |
| `Fcc_RGBA(Int R, Int G, Int B, Int A)` | Int | Farbe mit Transparenz |
| `Fcc_COLORCHANNEL(Int Cor, Int Canal)` | Int | Kanal der Farbe: 0 R, 1 G, 2 B, 3 A |
| `Fcc_IMGNEW(Int Largura, Int Altura, Int Cor)` | Image | Mit einer Farbe gefülltes Bild |
| `Fcc_IMGCOPY(Image Imagem)` | Image | Unabhängige Kopie |
| `Fcc_IMGWIDTH(Image Imagem)` | Int | Breite |
| `Fcc_IMGHEIGHT(Image Imagem)` | Int | Höhe |
| `Fcc_IMGPIXEL(Image Imagem, Int X, Int Y)` | Int | Farbe des Pixels |
| `Fcc_IMGSET(Image Imagem, Int X, Int Y, Int Cor)` | Void | Ändert das Pixel |
| `Fcc_IMGGRAY(Image Imagem)` | Image | Graustufen (BT.601) |
| `Fcc_IMGINVERT(Image Imagem)` | Image | Negativ |
| `Fcc_IMGBRIGHT(Image Imagem, Double Soma)` | Image | Helligkeit |
| `Fcc_IMGCONTRAST(Image Imagem, Double Fator)` | Image | Kontrast |
| `Fcc_IMGTHRESHOLD(Image Imagem, Int Limite)` | Image | Schwarzweiß |
| `Fcc_IMGCROP(Image Imagem, Int X, Int Y, Int Largura, Int Altura)` | Image | Zuschnitt |
| `Fcc_IMGRESIZE(Image Imagem, Int Largura, Int Altura)` | Image | Ändert die Größe durch Interpolation oder Flächenmittel |
| `Fcc_IMGNEAREST(Image Imagem, Int Largura, Int Altura)` | Image | Ändert die Größe nach dem nächsten Pixel |
| `Fcc_IMGROTATE(Image Imagem, Int Quartos)` | Image | Dreht um Vierteldrehungen im Uhrzeigersinn |
| `Fcc_IMGTURN(Image Imagem, Double Angulo, Int Fundo)` | Image | Dreht um einen beliebigen Winkel im Bogenmaß im Uhrzeigersinn |
| `Fcc_IMGFLIPH(Image Imagem)` | Image | Spiegelt horizontal |
| `Fcc_IMGFLIPV(Image Imagem)` | Image | Spiegelt vertikal |
| `Fcc_IMGFILTER(Image Imagem, Matrix Nucleo)` | Image | Wendet einen Kern mit ungeraden Maßen an |
| `Fcc_IMGBLUR(Image Imagem, Double Desvio)` | Image | Gaußscher Weichzeichner |
| `Fcc_IMGSHARPEN(Image Imagem)` | Image | Schärfe |
| `Fcc_IMGEDGES(Image Imagem)` | Image | Kanten (Sobel) |
| `Fcc_IMGMATRIX(Image Imagem, Int Canal)` | Matrix | Kanal als Matrix |
| `Fcc_IMGFROMMATRIX(Matrix Valores)` | Image | Bild in Graustufen |
| `Fcc_IMGERR()` | Str | Grund des letzten Fehlers |
| `Fcc_IMGLOAD(Str Caminho)` | Image | Liest PNG, JPEG, BMP, PPM oder PGM oder liefert NULL |
| `Fcc_IMGSAVE(Image Imagem, Str Caminho)` | Bool | Schreibt PNG, JPEG, BMP oder PPM je nach Dateiendung |

## AKQUALY

Tests und Qualitätsberichte. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKQUALY.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_SUITE(Str Nome)` | Qualy | Erstellt eine unabhängige Testsuite |
| `Fcc_CHECK(Qualy Suite, Str Nome, Bool Condicao, Str Mensagem)` | Bool | Erfasst einen Testfall und gibt die Bedingung zurück |
| `Fcc_TEST(Qualy Suite, Str Nome, FBACK Bool() Caso)` | Bool | Führt einen Bool-Callback aus und erfasst das Ergebnis |
| `Fcc_TESTWITH(Qualy Suite, Str Nome, FBACK Bool() Antes, FBACK Bool() Caso, FBACK Bool() Depois)` | Bool | Führt Vorbereitung, Test und Aufräumen aus |
| `Fcc_SKIP(Qualy Suite, Str Nome, Str Motivo)` | Void | Erfasst einen übersprungenen Testfall mit Grund |
| `Fcc_TESTCOUNT(Qualy Suite)` | Int | Anzahl erfasster Testfälle |
| `Fcc_TESTPASSED(Qualy Suite)` | Int | Anzahl bestandener Testfälle |
| `Fcc_TESTFAILED(Qualy Suite)` | Int | Anzahl fehlgeschlagener Testfälle |
| `Fcc_TESTSKIPPED(Qualy Suite)` | Int | Anzahl übersprungener Testfälle |
| `Fcc_TESTEXIT(Qualy Suite)` | Int | Null bei Erfolg ohne Fehlschlag, sonst eins |
| `Fcc_TESTDURATION(Qualy Suite)` | Int | Gesamtdauer in Nanosekunden |
| `Fcc_ASSERTEQUALINT(Int Obtido, Int Esperado)` | Bool | Vergleicht Ganzzahlen exakt |
| `Fcc_ASSERTNOTEQUALINT(Int Obtido, Int Esperado)` | Bool | Prüft Ganzzahlen auf Ungleichheit |
| `Fcc_ASSERTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Vergleicht Texte exakt |
| `Fcc_ASSERTNOTEQUALSTR(Str Obtido, Str Esperado)` | Bool | Prüft Texte auf Ungleichheit |
| `Fcc_ASSERTTRUE(Bool Condicao)` | Bool | Prüft eine wahre Bedingung |
| `Fcc_ASSERTFALSE(Bool Condicao)` | Bool | Prüft eine falsche Bedingung |
| `Fcc_ASSERTNEAR(Double Obtido, Double Esperado, Double Tolerancia)` | Bool | Vergleicht endliche Werte mit absoluter Toleranz |
| `Fcc_ASSERTCONTAINS(Str Texto, Str Procurado)` | Bool | Prüft, ob ein Text eine Teilzeichenfolge enthält |
| `Fcc_REPORTJSON(Qualy Suite, Str Arquivo)` | Bool | Schreibt den JSON-Bericht atomar |
| `Fcc_REPORTJUNIT(Qualy Suite, Str Arquivo)` | Bool | Schreibt den JUnit-XML-Bericht atomar |
| `Fcc_QUALYERR()` | Str | Grund des letzten Schreibfehlers |

## AKREGEX

Reguläre Ausdrücke. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKREGEX.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_REGEXVALID(Str Expressao)` | Bool | Gibt an, ob der Ausdruck gültig ist |
| `Fcc_REGEXERR()` | Str | Position und Grund des letzten ungültigen Ausdrucks |
| `Fcc_REGEXTEST(Str Expressao, Str Texto)` | Bool | Gibt an, ob der Ausdruck im Text vorkommt |
| `Fcc_REGEXMATCH(Str Expressao, Str Texto)` | Bool | Gibt an, ob der Ausdruck den ganzen Text beschreibt |
| `Fcc_REGEXFIND(Str Expressao, Str Texto, Int Inicio)` | Int | Position des ersten Vorkommens oder -1 |
| `Fcc_REGEXGROUPS(Str Expressao, Str Texto)` | StrList | Gesamter Treffer und seine Gruppen oder NULL |
| `Fcc_REGEXALL(Str Expressao, Str Texto)` | StrList | Alle Vorkommen |
| `Fcc_REGEXREPLACE(Str Expressao, Str Texto, Str Novo)` | Str | Ersetzt die Vorkommen. $1 ist die erste Gruppe und $$ ein Dollarzeichen |

## AKCRYPTO

Kryptografie. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKCRYPTO.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_SHA256(Str Texto)` | Str | SHA-256 des Textes, hexadezimal |
| `Fcc_SHA512(Str Texto)` | Str | SHA-512 des Textes, hexadezimal |
| `Fcc_SHA256HEX(Str Hex)` | Str | SHA-256 hexadezimal angegebener Bytes |
| `Fcc_SHA256FILE(Str Caminho)` | Str | SHA-256 einer Datei oder leerer Text bei Fehler |
| `Fcc_HMACSHA256(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-256 |
| `Fcc_HMACSHA512(Str ChaveHex, Str Texto)` | Str | HMAC-SHA-512 |
| `Fcc_RANDOMHEX(Int Bytes)` | Str | Sichere Zufallsbytes, hexadezimal |
| `Fcc_PBKDF2(Str Senha, Str SalHex, Int Iteracoes, Int Bytes)` | Str | Mit PBKDF2-HMAC-SHA-256 abgeleiteter Schlüssel |
| `Fcc_SCRYPT(Str Senha, Str SalHex, Int N, Int R, Int P, Int Bytes)` | Str | Mit scrypt abgeleiteter Schlüssel |
| `Fcc_HKDF(Str ChaveHex, Str SalHex, Str Contexto, Int Bytes)` | Str | Mit HKDF-SHA-256 abgeleiteter Schlüssel |
| `Fcc_AESENCRYPT(Str ChaveHex, Str Texto, Str Contexto)` | Str | AES-GCM mit zufälliger Nonce: Nonce, Daten und Authentifizierung hexadezimal |
| `Fcc_AESVERIFY(Str ChaveHex, Str Cifrado, Str Contexto)` | Bool | Gibt an, ob Schlüssel, Daten und Kontext zusammenpassen |
| `Fcc_AESDECRYPT(Str ChaveHex, Str Cifrado, Str Contexto)` | Str | Ursprünglicher Text. Beendet das Programm, wenn die Authentifizierung fehlschlägt |
| `Fcc_HASHEQUAL(Str A, Str B)` | Bool | Vergleicht Hashwerte in konstanter Zeit |
| `Fcc_CRYPTOERR()` | Str | Grund des letzten Fehlers |

## AKDB

Datenbanken. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKDB.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Öffnet sqlite, postgresql, mysql, mariadb, mongodb oder redis. NULL bei Fehler |
| `Fcc_DBCLOSE(Database Banco)` | Void | Schließt die Verbindung und macht die offene Transaktion rückgängig |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Gibt an, ob der Datenbankclient installiert ist |
| `Fcc_DBERR()` | Str | Grund des letzten Fehlers |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Führt einen SQL-Befehl aus und liefert die geänderten Zeilen oder -1 |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Führt eine SQL-Abfrage aus oder liefert NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB-Befehl als Objekt oder Redis-Befehl als Array oder NULL bei Fehler |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Beginnt eine Transaktion |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Bestätigt die Transaktion |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Macht die Transaktion rückgängig |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Anzahl der Zeilen |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Anzahl der Spalten |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Name der Spalte |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position der Spalte mit dem Namen oder -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Gibt an, ob die Zelle NULL ist |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Zelle als Text |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Ganzzahlige Zelle |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Numerische Zelle |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array mit einem Objekt je Zeile |

## AKNET

Netzwerk und HTTP. [Vertrag und Grenzen (Portugiesisch)](../libraries/AKNET.md).

| Funktion | Rückgabe | Beschreibung |
|---|---|---|
| `Fcc_NETERR()` | Str | Grund des letzten Fehlers |
| `Fcc_TCPCONNECT(Str Servidor, Int Porta, Int Milissegundos)` | Socket | Verbindet über IPv4 oder IPv6 oder liefert NULL |
| `Fcc_TCPLISTEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Öffnet einen Server. Port 0 wählt einen freien |
| `Fcc_TCPACCEPT(Socket Servidor)` | Socket | Wartet auf einen Client oder liefert NULL |
| `Fcc_NETSEND(Socket Conexao, Str Texto)` | Bool | Sendet den gesamten Text |
| `Fcc_NETRECV(Socket Conexao, Int Limite)` | Str | Empfängt, was angekommen ist. Leerer Text am Ende oder bei Fehler |
| `Fcc_NETRECVLINE(Socket Conexao, Int Limite)` | Str | Empfängt eine Zeile ohne Zeilenende |
| `Fcc_NETSENDBYTES(Socket Conexao, Int[] Bytes, Int Quantidade)` | Bool | Sendet die ersten Bytes des Int-Arrays |
| `Fcc_NETRECVBYTES(Socket Conexao, Int[] Bytes)` | Int | Empfängt Bytes in das Int-Array. Liefert die Anzahl, 0 am Ende oder -1 |
| `Fcc_NETEOF(Socket Conexao)` | Bool | Gibt an, ob die Gegenseite beendet hat |
| `Fcc_NETTIMEOUT(Socket Socket, Int Milissegundos)` | Void | Ändert das Zeitlimit |
| `Fcc_NETPORT(Socket Socket)` | Int | Lokaler Port |
| `Fcc_NETPEER(Socket Socket)` | Str | Adresse und Port der Gegenseite |
| `Fcc_NETCLOSE(Socket Socket)` | Void | Schließt den Socket |
| `Fcc_UDPOPEN(Str Endereco, Int Porta, Int Milissegundos)` | Socket | Öffnet einen UDP-Socket. Port 0 wählt einen freien |
| `Fcc_UDPSEND(Socket Socket, Str Servidor, Int Porta, Str Texto)` | Bool | Sendet ein Datagramm |
| `Fcc_UDPRECV(Socket Socket)` | Str | Empfängt ein Datagramm. Fcc_NETERR ist ohne Fehler leer und Fcc_NETPEER enthält den Absender |
| `Fcc_DNSLOOKUP(Str Nome)` | StrList | Adressen des Namens oder NULL |
| `Fcc_ISIPV4(Str Texto)` | Bool | Gibt an, ob es eine IPv4-Adresse ist |
| `Fcc_ISIPV6(Str Texto)` | Bool | Gibt an, ob es eine IPv6-Adresse ist |
| `Fcc_HTTPREQUEST(Str Metodo, Str Url, Json Cabecalhos, Str Corpo, Int Milissegundos)` | HttpResponse | HTTP- oder HTTPS-Anfrage oder NULL bei Fehler |
| `Fcc_HTTPGET(Str Url, Int Milissegundos)` | HttpResponse | GET ohne eigene Kopfzeilen |
| `Fcc_HTTPSTATUS(HttpResponse Resposta)` | Int | Code der Antwort |
| `Fcc_HTTPSIZE(HttpResponse Resposta)` | Int | Bytes des Inhalts |
| `Fcc_HTTPBODY(HttpResponse Resposta)` | Str | Inhalt als Text |
| `Fcc_HTTPJSON(HttpResponse Resposta)` | Json | Inhalt als Json oder NULL, wenn ungültig |
| `Fcc_HTTPHEADER(HttpResponse Resposta, Str Nome)` | Str | Kopfzeile der Antwort oder leerer Text |
| `Fcc_HTTPSAVE(HttpResponse Resposta, Str Caminho)` | Bool | Speichert den Inhalt, auch binär |
| `Fcc_HTTPLIMIT(Int Bytes)` | Void | Maximale Größe der nächsten Antworten. Anfangswert 16 MiB |
| `Fcc_HTTPREDIRECTS(Int Quantidade)` | Void | Befolgte Weiterleitungen bei den nächsten Anfragen. Anfangswert 0 |
| `Fcc_HTTPCA(Str Caminho)` | Void | PEM-Datei mit den akzeptierten Zertifizierungsstellen oder leer für die des Systems |
| `Fcc_URLENCODE(Str Texto)` | Str | Für eine URL kodierter Text |
