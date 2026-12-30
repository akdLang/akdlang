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
