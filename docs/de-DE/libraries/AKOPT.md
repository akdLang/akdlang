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
