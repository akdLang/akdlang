# AKPROB

[🇺🇸 English](../../en/libraries/AKPROB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKPROB.md) · [🇪🇸 Español](../../es-ES/libraries/AKPROB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKPROB.md) · [🇩🇪 Deutsch](AKPROB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKPROB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKPROB.md)

Wahrscheinlichkeitsverteilungen.

[Ausführbares Beispiel](../../../examples/estatistica.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_FACTORIAL(Int)` | Int | Exakte Int64-Fakultät; 0&lt;=n&lt;=20 |
| `Fcc_COMBINATION(Int, Int)` | Int | Exaktes C(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_PERMUTATION(Int, Int)` | Int | Exaktes P(n,k) in Int64, 0&lt;=k&lt;=n; Überlauf wird abgelehnt |
| `Fcc_BINOMIAL(Int, Int, Double)` | Double | P(X=k) der Binomialverteilung, 0&lt;=n&lt;=1000000, 0&lt;=k&lt;=n, 0&lt;=p&lt;=1 |
| `Fcc_POISSON(Double, Int)` | Double | P(X=k) der Poisson-Verteilung, lambda>=0, 0&lt;=k&lt;=1000000 |
| `Fcc_GAUSSIAN(Double, Double, Double)` | Double | Dichte der Normalverteilung (nicht CDF), Abweichung>0 |

## Rechenbeispiele

Jedes eigenständige Programm veranschaulicht eine kombinatorische Anzahl oder eine Wahrscheinlichkeitsverteilung. Anzahlen sind exakte Int-Werte; Werte oberhalb der Grenze vorzeichenbehafteter 64-Bit-Ganzzahlen werden abgewiesen. Die Ergebnisse der Binomial- und Poisson-Verteilung sind Einzelwahrscheinlichkeiten, keine kumulierten Wahrscheinlichkeiten. Gaussian liefert eine Wahrscheinlichkeitsdichte, keine Wahrscheinlichkeit oder Verteilungsfunktion. Hier sind x, μ und σ dimensionslos; hat x eine physikalische Einheit, haben μ und σ dieselbe Einheit und die Dichte deren Kehrwert. Gleitkommaeingaben müssen endlich sein; sechs Nachkommastellen sind reine Ausgabeformatierung und keine Genauigkeitsgarantie.

### Fcc_FACTORIAL

- **Berechnung:** 5! = 5·4·3·2·1 = 120.
- **Definitionsbereich im Beispiel:** n ∈ ℤ; 0 ≤ n ≤ 20.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_FACTORIAL(5) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_COMBINATION

- **Berechnung:** C(10,3) = 10!/(3!·7!) = 120.
- **Definitionsbereich im Beispiel:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_COMBINATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
120
```

### Fcc_PERMUTATION

- **Berechnung:** P(10,3) = 10!/7! = 720.
- **Definitionsbereich im Beispiel:** n,k ∈ ℤ; 0 ≤ k ≤ n.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;

Int Fcc_MAIN() ::
    Psh >> Fcc_PERMUTATION(10, 3) \L;
    ret 0;
::EFcc
```
```output
720
```

### Fcc_BINOMIAL

- **Berechnung:** P(X=2) = C(4,2)·0.5²·(1−0.5)² = 6/16 = 0.375.
- **Definitionsbereich im Beispiel:** n,k ∈ ℤ; 0 ≤ k ≤ n ≤ 10⁶; 0 ≤ p ≤ 1.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BINOMIAL(4, 2, 0.5), 6) \L;
    ret 0;
::EFcc
```
```output
0.375000
```

### Fcc_POISSON

- **Berechnung:** P(X=3) = e⁻²·2³/3! ≈ 0.180447.
- **Definitionsbereich im Beispiel:** λ ≥ 0; k ∈ ℤ; 0 ≤ k ≤ 10⁶.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_POISSON(2.0, 3), 6) \L;
    ret 0;
::EFcc
```
```output
0.180447
```

### Fcc_GAUSSIAN

- **Berechnung:** f(x;μ,σ) = exp(−(x−μ)²/(2σ²))/(σ√(2π)); f(0;0,1)=1/√(2π) ≈ 0.398942.
- **Definitionsbereich im Beispiel:** x,μ,σ ∈ ℝ; σ > 0.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKPROB;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_GAUSSIAN(0.0, 0.0, 1.0), 6) \L;
    ret 0;
::EFcc
```
```output
0.398942
```
