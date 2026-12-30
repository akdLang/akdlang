# AKUNIT

[🇺🇸 English](../../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKUNIT.md) · [🇪🇸 Español](../../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](AKUNIT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKUNIT.md)

Einheitenumrechnung mit Dimensionsprüfung.

- Eine Einheit ist ein Produkt von Symbolen mit ganzzahligen Potenzen: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` ist dasselbe wie `m/s^2`: Jeder Schrägstrich dividiert nur durch das folgende Symbol.
- SI-Präfixe gelten für SI-Einheiten, von `y` bis `Y`. Ein exaktes Symbol hat Vorrang vor einem Präfix: `min` bedeutet Minute und `cd` Candela.
- `degC` und `degF` besitzen einen eigenen Nullpunkt und gelten nur allein. Für Temperaturdifferenzen verwenden Sie `K` oder `degR`.
- Radiant und Umdrehung sind dimensionslos, deshalb sind `rad/s` und `Hz` kompatibel. Beachten Sie die Bedeutung.
- `kn` bedeutet Knoten. Die Faktoren stammen exakt aus SI, CODATA 2022 und IAU.

**Fehler.** Unbekannte Einheit, abweichende Dimensionen und Temperaturen unter dem absoluten Nullpunkt. `UNITVALID` und `UNITCOMPATIBLE` prüfen im Voraus.

[Ausführbares Beispiel](../../../examples/libraries/akunit.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Rechnet zwischen Einheiten derselben Größe um |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Gibt an, ob die Einheiten dieselbe Größe messen |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Gibt an, ob die Einheit bekannt ist |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Wert der Einheit im SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | SI-Basiseinheiten, etwa m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Grund der letzten ungültigen Einheit |
