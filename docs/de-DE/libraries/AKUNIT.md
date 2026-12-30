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

## Durchgerechnete Beispiele

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

Rechnet endliche Werte zwischen Einheiten mit gleichen SI-Dimensionen um. Der Faktor ist a und der Offset b (null bei linearen Einheiten). Das Beispiel rechnet Geschwindigkeit und absolute Temperatur um. Unbekannte Einheiten, inkompatible Dimensionen und Ergebnisse außerhalb des Wertebereichs verursachen einen Fehler. Die Prüfung des absoluten Nullpunkts gilt für Offset-Umrechnungen zwischen verschiedenen Symbolen; sie ist keine allgemeine Temperaturvalidierung.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

Vergleicht die sieben SI-Exponenten in der Reihenfolge m, kg, s, A, K, mol, cd. Gleiche Dimensionen bedeuten nicht dieselbe physikalische Bedeutung (etwa Drehmoment und Energie). Gibt bei gleichen Dimensionen 1, sonst 0 zurück; unbekannte Einheiten verursachen einen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

Prüft, ob die Einheit bekannt und syntaktisch gültig ist, ohne das Programm zu beenden. Bei Symbolen wird zwischen Groß- und Kleinschreibung unterschieden; ganzzahlige Exponenten müssen ungleich null sein und zwischen −20 und 20 liegen. Die Offset-Einheiten degC und degF sind für die eigenständige Verwendung vorgesehen.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

Gibt den Multiplikator zur entsprechenden SI-Einheit als Double zurück, nicht den Temperaturoffset. Das Ergebnis für km/h wird zur Anzeige auf sechs Nachkommastellen gerundet. Ungültige Einheiten verursachen einen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

Gibt das kanonische Produkt der SI-Basiseinheiten mit Exponenten ungleich null zurück; eine dimensionslose Größe ergibt `1`. Das Beispiel zeigt die Dimension einer Kraft. Ungültige Einheiten verursachen einen Fehler.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

Wenn UNITVALID eine Einheit zurückweist, liefert UNITERR den Grund als Text. Das Beispiel prüft, ob der Text nicht leer ist, unabhängig von der Sprache der Meldung. Lesen Sie ihn unmittelbar nach dem Fehler; eine spätere erfolgreiche Prüfung garantiert nicht, dass der gespeicherte Fehler gelöscht wird.

Erwartete Ausgabe:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
