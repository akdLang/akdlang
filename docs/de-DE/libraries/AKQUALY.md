# AKQUALY

[🇺🇸 English](../../en/libraries/AKQUALY.md) · [🇧🇷 Português (Brasil)](../../libraries/AKQUALY.md) · [🇪🇸 Español](../../es-ES/libraries/AKQUALY.md) · [🇫🇷 Français](../../fr-FR/libraries/AKQUALY.md) · [🇩🇪 Deutsch](AKQUALY.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKQUALY.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKQUALY.md)

In akdLang geschriebene Tests und Qualitätsnachweise. Importieren Sie die Bibliothek mit `CALL_LIB AKQUALY;`.

- `Qualy` ist ein vom Garbage Collector verwaltetes Bibliotheksobjekt mit Referenzsemantik. Jedes `Fcc_SUITE` erzeugt eine unabhängige Suite; die Zuweisung einer Variablen an eine andere teilt dieselbe Suite.
- `CHECK` registriert die Bedingung, nachdem sie vom Programm ausgewertet wurde. Die Funktionen `ASSERT...` geben Bool zurück, ohne den Prozess zu unterbrechen. Verwenden Sie zur Registrierung `CHECK` oder geben Sie den Bool-Wert eines `TEST`-Callbacks zurück. Die Sprachanweisung `ASSERT` behält ihr ursprüngliches Verhalten: Ein fataler Fehler beendet das Programm mit Code 2 und wird von AKQUALY nicht abgefangen.
- `TEST` erhält den Namen der Funktion Bool() ohne Klammern (FBACK), führt sie sofort aus und misst die Laufzeit mit einer monotonen Uhr. `TESTWITH` erhält drei Bool()-Callbacks und führt sie in der Reihenfolge Vorbereitung, Testfall, Nachbereitung aus. Schlägt die Vorbereitung fehl, wird der Testfall nicht ausgeführt; die Nachbereitung wird dennoch aufgerufen. Jede falsche Rückgabe lässt den Testfall fehlschlagen. Ein fataler Laufzeitfehler unterbricht alle Callbacks.
- `CHECK` und `SKIP` registrieren die Dauer 0, da sie keinen Testcode ausführen. `TESTDURATION` misst nur die Summe der Callback-Laufzeiten in Nanosekunden. JUnit-Berichte verwenden Sekunden mit neun Nachkommastellen.
- `TESTEXIT` gibt 0 zurück, falls mindestens ein Test bestanden wurde und kein Fehler vorliegt. Bei einem fehlgeschlagenen Testfall, einer leeren Suite oder einer Suite, in der alle Testfälle übersprungen wurden, wird 1 zurückgegeben. Geben Sie diesen Code in `Fcc_MAIN` zurück. Um in CI auch übersprungene Tests zu verbieten, prüfen Sie zusätzlich `TESTSKIPPED`.
- Int-Vergleiche sind exakt (64 Bit); Str vergleicht UTF-8-Bytes ohne Normalisierung. `ASSERTNEAR` verwendet die absolute Differenz mit erweiterter Genauigkeit, akzeptiert eine endliche, nichtnegative Toleranz und lehnt NaN, unendlich und ungültige Toleranzen ab. Verwenden Sie zum Prüfen von Nullreferenzen `ASSERTTRUE(Objeto==NULL)`.
- Limits: 1024 Testfälle pro Suite, eindeutige nichtleere Namen mit bis zu 256 Byte, Begründungen bis zu 1024 Byte. `SKIP` verlangt eine nichtleere Begründung. Namen/Begründungen müssen gültiges, in XML 1.0 darstellbares UTF-8 ohne verbotene Steuerzeichen sein. Verstöße sind Laufzeitfehler; auch ein `Qualy`-Wert `NULL` ist ein Fehler.
- `REPORTJSON` und `REPORTJUNIT` schreiben atomare Momentaufnahmen in den angegebenen Pfad und geben Bool zurück. Nach einem Fehler nennt `QUALYERR` den Grund; jede erfolgreiche Schreiboperation löscht diesen Fehler. Das JSON enthält Testfälle, Status, Begründung und Laufzeit in Nanosekunden. Das XML maskiert nicht vertrauenswürdige Inhalte. Berichte werden nicht automatisch erzeugt; das Programm muss Schreibfehler prüfen.
- Diese erste API implementiert keine Dateierkennung, parallele Ausführung, automatischen Mocks, Abfangen fataler Fehler, Prozessisolation oder Zeitlimits. Verwenden Sie für Prozesstests mit fatalem Fehler einen externen Test-Runner. Für Parametrisierung iterieren Sie mit FOR und geben den Testfällen unterschiedliche Namen.

[Ausführbares Beispiel](../../../examples/quality/akqualy.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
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
| `Fcc_TESTEXIT(Qualy Suite)` | Int | 0, wenn mindestens ein Testfall bestanden wurde und keiner fehlgeschlagen ist, sonst 1 |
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
