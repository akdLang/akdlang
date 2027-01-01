# Bekannte Einschränkungen

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

Die zuletzt veröffentlichte Vorabversion ist [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1). Setzen Sie sie nicht produktiv ein.

**Quelldateien**

- `.akdl` ist die einzige unterstützte Quelldateierweiterung. Alte `.akd`-Dateien müssen umbenannt und Importe angepasst werden.

**Sprache**

- [Klassen](language.md#klassen) benötigen explizite Zugriffsmodifikatoren (`PUBLIC`, `PROTECTED`, `PRIVATE`); Konstruktoren sind `PUBLIC`. Schnittstellen (`INTF`/`IMPL`) und Klassen- bzw. Schnittstellenarrays (lokale Variablen und Parameter, eine oder zwei Dimensionen) werden unterstützt; solche Arrays sind keine Felder. Gewöhnliche Methoden und Konstruktoren werden nach Argumentanzahl überladen, nicht nach Typ bei gleicher Argumentanzahl. Weitere Einzelheiten: [Klassen und Instanz-Callbacks](objects.md).
- Blöcke, Klammern, Vorzeichen, Aufrufe und verkettete Methoden lassen sich insgesamt bis zu 256 Ebenen verschachteln. Eine lange `ELSE IF`-Kette oder eine lange Summe gilt nicht als Verschachtelung. `NAMESPACE`-Blöcke werden gesondert gezählt, ebenfalls bis zu 256 Ebenen.

**Plattform**

- Nur Linux x86-64. Das Paket wurde unter Ubuntu 24.04 getestet.
- Ein Thread. Keine Echtzeitgarantie.
- Die kompilierten Programme sind statisch, aber die Bibliotheken, die SQLite, HTTP, Bilder, Kryptografie oder reguläre Ausdrücke verwenden, benötigen Systempakete.
- `TRY` fängt keine Fehler der Bibliotheken, keinen Speichermangel und kein `ASSERT` ab: Das Programm endet mit Code 2. `FINALLY` gibt es nicht.

**Größen**

- `Matrix`, `Vector` und Arrays mit Literalgröße: 8192 Elemente. Ein Spektrum hat bis zu 4096 Abtastwerte.
- Texte: gleichzeitig 1 GiB in Benutzung. Matrizen und Vektoren: ebenso.
- `AKDLANG_MEMORY`, eine Umgebungsvariable des kompilierten Programms, ändert diese Grenzen, in MiB: `AKDLANG_MEMORY=4096 ./programm` gibt jeder Gruppe 4 GiB. Die Bibliotheksobjekte erhalten das Vierfache. Ein Text umfasst höchstens 1 GiB. Nahe der Grenze kann ein sehr großer Text oder ein sehr großes Objekt abgelehnt werden, obwohl es Speicher gibt, den das Programm nicht mehr benutzt und der noch nicht freigegeben wurde.
- `List`: 1 GiB an Elementen, gemeinsam mit Arrays berechneter Größe. `AKDLANG_MEMORY` ändert auch diese Grenze. `Fcc_SORT` belegt beim Sortieren zusätzlich 16 Byte pro Element, außerhalb dieser Grenze.
- `Map`: teilt sich die Grenze mit `List`, mit 40 Byte pro Platz. Reichen die Plätze nicht, verdoppeln sie sich; die Standardgrenze fasst daher 16.777.216 Schlüssel. Nahe der Grenze nutzt die Map weiterhin die Plätze entfernter Schlüssel.
- `BigInt`, `BigRat` und `Complex`: gleichzeitig 262144 Objekte. `BigInt`: 16384 Bit.

**Zahlen**

- Bei `Double` treten Rundungen auf, wie bei jeder Sprache, die IEEE 754 verwendet. Verwenden Sie für exakte Geldbeträge `Int` in Cent oder `BigRat`.
- `Psh` zeigt `Double` mit bis zu 17 Ziffern an: 33.21 erscheint als 33.210000000000001. Verwenden Sie `Fcc_FMTFIXED` oder `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` rundet bei genau halbem Abstand auf die gerade Ziffer.

**Bibliotheken**

- AKODE verfügt über kein Verfahren für steife Aufgaben.
- AKASTRO unterstützt nur zwei Körper und elliptische Umlaufbahnen. Die Bibliothek ist für Studienzwecke gedacht, nicht zur Navigation.
- AKNET bedient jeweils eine Verbindung. IPv6 wurde nicht in einem realen Netzwerk getestet.
- AKDB liest das ganze Ergebnis in den Speicher, und Redis verfügt über kein TLS.

**Werkzeuge**

- Siehe [Einschränkungen des Debuggers](debugging.md#einschränkungen).
- Die Übersetzungen wurden [noch nicht von Muttersprachlern geprüft](languages.md#stand-der-übersetzungen).
- Ist das Repository privat, ist für den Download der Pakete Zugriff erforderlich. Es gibt noch kein PPA und die Dateien sind nicht digital signiert.
