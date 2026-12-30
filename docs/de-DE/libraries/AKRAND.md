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
