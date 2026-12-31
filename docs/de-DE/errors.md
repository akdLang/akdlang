# Fehler und Meldungen

[🇺🇸 English](../en/errors.md) · [🇧🇷 Português (Brasil)](../pt-BR/errors.md) · [🇪🇸 Español](../es-ES/errors.md) · [🇫🇷 Français](../fr-FR/errors.md) · [🇩🇪 Deutsch](../de-DE/errors.md) · [🇯🇵 日本語](../ja-JP/errors.md) · [🇨🇳 简体中文](../zh-CN/errors.md)

Diese Seite wird aus den Meldungskatalogen erzeugt.

## Editor-Codes

Die Erweiterung fasst Kompilierungsfehler unter diesen Codes zusammen.

| Code | Gruppe | Maßnahme |
|---|---|---|
| AKD101 | Lexik | Verwenden Sie :: zum Öffnen und Schließen von Blöcken, zum Beispiel ::EFcc. |
| AKD102 | Lexik | Schließen Sie den Text vor dem Zeilenende mit doppelten Anführungszeichen. |
| AKD103 | Lexik | Zulässige Escapes: \n, \L, \t, \" und \\. |
| AKD104 | Lexik | Verwenden Sie einen Exponenten mit Ziffern, zum Beispiel 1.2e-3. |
| AKD105 | Lexik | Verwenden Sie 0x mit Hexadezimalziffern oder 0b mit 0 und 1, ohne Trennzeichen und Suffixe. |
| AKD106 | Lexik | Der größte Betrag eines Int-Literals ist 0x7FFFFFFFFFFFFFFF. Das Vorzeichen ist ein eigener Operator. |
| AKD107 | Lexik | Schließen Sie den Kommentar mit */. Blockkommentare lassen sich nicht verschachteln. |
| AKD199 | Kompilierung | Alle anderen Kompilierungsfehler. |
| AKD201 | Syntax | Ein von der Grammatik erwartetes Element fehlt. Die Meldung nennt es. |
| AKD202 | Syntax | Das Präfix Fcc_ gehört der Sprache. Wählen Sie danach einen anderen Namen, zum Beispiel Fcc_ADDIEREN. |
| AKD203 | Syntax | Prüfen Sie Schlüsselwörter, Operatoren und Trennzeichen; akdLang unterscheidet Groß- und Kleinschreibung. |
| AKD301 | Semantik | Deklarieren Sie die Variable vor der Verwendung und prüfen Sie Schreibweise und Präfix. |
| AKD302 | Semantik | Verwenden Sie einen anderen Namen oder entfernen Sie die doppelte Deklaration. |
| AKD303 | Semantik | Importieren Sie die genannte Bibliothek am Anfang der Datei. |
| AKD304 | Typen | Verwenden Sie Typ(Wert) mit einem der genannten Ausgangstypen. Ein Wert, der den Typ schon hat, braucht keine Umwandlung. |
| AKD305 | Dimensionen | Verwenden Sie positive Größen und prüfen Sie die Anzahl der Initialisierer. Ein Array akzeptiert einen Int-Ausdruck und bis zu zwei Dimensionen. Matrix und Vector verlangen Literale, bis 8192 Elemente. In Parametern verwenden Sie [] oder [][]. |
| AKD306 | Bibliothek | Die Bibliothek existiert nicht. `akdlangc --libs` listet die Bibliotheken auf. |
| AKD307 | Semantik | Deklarieren Sie Int Fcc_MAIN () :: ... ::EFcc ohne Parameter. |
| AKD308 | Numerik | Prüfen Sie den Wertebereich des numerischen Typs. |
| AKD309 | Semantik | BREAK und CONTINUE gelten nur in FOR, WHILE oder DO. Ein SWITCH allein ist keine Schleife. |
| AKD310 | Semantik | SWITCH akzeptiert Int, Char oder ENUM. Verwenden Sie Konstanten desselben Typs ohne Wiederholung und optional DEFAULT am Schluss. |
| AKD311 | Semantik | Deklarieren Sie CONST in der Funktion mit einem Literal des eigenen Typs und ändern Sie sie danach nicht. |
| AKD312 | Semantik | Deklarieren Sie ENUM vor den Funktionen, mit in der Datei eindeutigen Namen. Die Werte lassen sich nur mit == und != innerhalb desselben ENUM vergleichen. |
| AKD313 | Semantik | Deklarieren Sie STRUCT vor den Funktionen, mit Feldern Typ $VR_NAME; bereits deklarierter Typen. Lesen, vergleichen und drucken Sie die Felder, nicht die ganze Struktur. Nur LIVE STRUCT akzeptiert ==, NULL, ein Feld des eigenen Typs, Matrix und Vector. |
| AKD314 | Syntax | Verwenden Sie ASSERT Bedingung; oder ASSERT Bedingung, "Meldung";. Die Meldung ist ein Textliteral in doppelten Anführungszeichen, ohne Variablen oder Ausdrücke. |
| AKD315 | Semantik | Schreiben Sie REF im Parameter und im Aufruf: Void Fcc_F(REF Int $VR_X) und Fcc_F(REF $VR_A). Das Argument ist eine Variable, ein Feld oder ein Array-Element, kein Ausdruck. Ein ganzes Array wird schon ohne REF geteilt. |
| AKD316 | Semantik | Deklarieren Sie FBACK Typ Name(Parameter); vor den Funktionen und verwenden Sie Name nur als Parameter. Übergeben Sie den Namen einer Funktion mit gleicher Signatur, ohne Anführungszeichen und Klammern. Der Parameter kann nur aufgerufen oder weitergereicht werden. |
| AKD317 | Module | Der Pfad ist relativ zum Ordner dieser Datei. Verwenden Sie IMPORT für gewöhnlichen Quelltext und IMPORT_LIB für eine Datei mit LIB. Jede Datei importiert direkt, was sie benutzt, ohne Zyklen und doppelte Namen. |
| AKD318 | Semantik | Deklarieren Sie CLASS-Mitglieder mit PUBLIC, PRIVATE oder PROTECTED. Konstruktoren erfordern PUBLIC. Verwenden Sie für externe Zugriffe eine öffentliche Methode. |
| AKD319 | Semantik | Schreiben Sie List&lt;Typ> mit einem zulässigen Elementtyp. Lesen oder ersetzen Sie jeweils ein Element; REF akzeptiert die Liste, nicht das Element. Fcc_SORT für Objekte, ENUM und Bool erhält den Namen einer Funktion Int(Typ, Typ). |
| AKD320 | Syntax | Schließen Sie TRY mit ::ETRY und schreiben Sie danach CATCH Error $VR_NAME :: ... ::ECATCH. Mit THROW und einem Str-Text erzeugen Sie einen Fehler. |
| AKD321 | Semantik | Schreiben Sie Map&lt;Schlüssel, Wert> mit einem Schlüssel vom Typ Str, Int, Char, Byte, Bool oder ENUM und durchlaufen Sie List oder Map mit FOREACH Typ $VR_NAME IN Sammlung :: ... ::EFOREACH. Bei einer Map liefert FOREACH die Schlüssel. REF akzeptiert die Map, nicht das Element. |
| AKD900 | Editor | Der Compiler konnte nicht ausgeführt werden. |

## Compiler

Exit-Code 1. `{0}` wird durch einen Namen in Ihrem Programm ersetzt. Die Kennung steht im Feld `id` von `AKD_DIAG`.

| ID | Meldung |
|---|---|
| C001 | Zeile {0}: {1} |
| C002 |  (gefunden: {0}) |
| C003 | Kommentar nicht geschlossen |
| C004 | leeres oder ungültiges Char-Literal |
| C005 | unvollständige Char-Escapesequenz |
| C006 | ungültige Char-Escapesequenz |
| C007 | ungültiges UTF-8 in Char |
| C008 | ein einzelner Skalar und das Ende des Char erwartet |
| C009 | Zeichenkette nicht geschlossen |
| C010 | ungültige Escapesequenz in der Zeichenkette |
| C011 | ungültiges Ganzzahlliteral |
| C012 | Ganzzahlliteral außerhalb des Bereichs |
| C013 | ungültiger Dezimalexponent |
| C014 | nicht erkanntes Zeichen: {0} |
| C015 | doppelte Sprungmarke |
| C016 | nicht aufgelöste Sprungmarke |
| C017 | ';' erwartet |
| C018 | '{0}' erwartet |
| C019 | Bezeichner erwartet: {0} |
| C020 | ungültiger Bezeichner |
| C021 | Name in mehreren Modulen: {0} in {1} und {2} |
| C022 | {0} steht in {1}, das diese Datei importiert |
| C023 | {0} steht in {1}; importieren Sie "{2}" |
| C024 | {0} steht in {1}; importieren Sie mit IMPORT_LIB "{2}" |
| C025 | REF ist nur in einem Parameter und in dessen Argument erlaubt |
| C026 | Void ist nur als Funktionsergebnis erlaubt |
| C027 | Typ erwartet |
| C028 | FBACK ist nur als Parametertyp erlaubt |
| C029 | ungültiger oder reservierter Name für {0}: {1} |
| C030 | doppelter Alias: {0} |
| C031 | die Basis von DEFINITION muss ein deklarierbarer Typ oder ein früherer Alias sein |
| C032 | doppeltes ENUM: {0} |
| C033 | wiederholter ENUM-Wert: {0} |
| C034 | ENUM-Wert |
| C035 | doppelte STRUCT: {0} |
| C036 | STRUCT-Feld erfordert einen bereits deklarierten Typ: {0} |
| C037 | LIVE STRUCT-Feld erfordert Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix oder Vector, erhalten {0} |
| C038 | STRUCT-Feld erfordert Int, Float, Double, Bool, Byte, Char, Str, ENUM oder STRUCT, erhalten {0} |
| C039 | wiederholtes STRUCT-Feld: {0} |
| C040 | ein STRUCT-Feld darf kein Array sein |
| C041 | ein STRUCT-Feld darf keinen Anfangswert haben |
| C042 | Grenze von 8192 Feldern je STRUCT überschritten |
| C043 | eine STRUCT braucht mindestens ein Feld |
| C044 | doppeltes FBACK: {0} |
| C045 | wiederholter FBACK-Parameter: {0} |
| C046 | {0} vor LIB |
| C047 | nur eine LIB je Datei, nach CALL_LIB, IMPORT und IMPORT_LIB und vor jeder Deklaration |
| C048 | CALL_LIB muss vor DEFINITION und ENUM oder STRUCT stehen |
| C049 | {0} muss vor DEFINITION, ENUM, STRUCT, FBACK und den Funktionen stehen |
| C050 | nicht deklarierte Variable: {0} |
| C051 | CONST kann nicht geändert werden: {0} |
| C052 | ein FBACK-Parameter kann nur aufgerufen oder weitergegeben werden: {0} |
| C053 | lokale Speichergrenze überschritten |
| C054 | doppelte Variable: {0} |
| C055 | Feldzugriff erfordert STRUCT, erhalten {0} |
| C056 | Feld nicht vorhanden in {0}: {1} |
| C057 | Metadatenstapel nicht ausgeglichen |
| C058 | ein $VT_-Bezeichner muss in Großbuchstaben stehen |
| C059 | der Index muss Int sein |
| C060 | die Variable ist kein Array |
| C061 | zu viele Indizes für das Array {0} |
| C062 | Str akzeptiert kein NUL-Byte |
| C063 | inkompatible Typen: erwartet {0}, erhalten {1} |
| C064 | numerische Bedingung erwartet |
| C065 | AKSOLVER erfordert Int für MaxIter |
| C066 | AKSOLVER erfordert den literalen Namen einer Funktion Vector(Vector) |
| C067 | {0} erfordert den literalen Namen einer Funktion Double(Double) |
| C068 | AKSOLVER erfordert Int für die Iterationen |
| C069 | AKFLUX erfordert Int für die Unterteilungen |
| C070 | der Parameter erfordert ein Array {0} ohne Index |
| C071 | ein REF-Parameter erfordert REF auch im Aufruf |
| C072 | REF erfordert eine Variable, ein Feld oder ein Arrayelement, keinen Ausdruck |
| C073 | REF akzeptiert kein Element von Matrix oder Vector |
| C074 | REF erfordert ein Arrayelement. Das ganze Array wird bereits geteilt |
| C075 | FBACK erfordert den Namen einer Programmfunktion oder einen FBACK-Parameter, ohne Klammern |
| C076 | Signatur nicht vereinbar mit {0}: erwartet {1}, erhalten {2} |
| C077 | REF im Aufruf erfordert einen REF-Parameter |
| C078 | für den Zugriff auf ein Feld das Ergebnis zuerst in einer STRUCT-Variablen ablegen |
| C079 | {0} erfordert {1}, erhalten {2} |
| C080 | Char erfordert Int |
| C081 | Int, Float, Double oder Byte |
| C082 | Char, Int, Float, Double, Bool, Byte oder ENUM |
| C083 | Char, Float, Double, Bool, Byte, Str oder ENUM |
| C084 | Int, Float, Double, Bool, Byte oder Str |
| C085 | ein Alias ist kein Konstruktor: {0} |
| C086 | Byte erfordert Int |
| C087 | Feldzugriff erfordert eine STRUCT-Variable |
| C088 | Dezimalzahl außerhalb des Bereichs |
| C089 | ungültige Dezimalzahl |
| C090 | Ganzzahl außerhalb des Bereichs |
| C091 | ungültige Ganzzahl |
| C092 | ein Void-Aufruf hat keinen Wert: als Anweisung verwenden |
| C093 | READLINE erfordert eine Str-Variable |
| C094 | Funktion nicht vorhanden: {0} |
| C095 | Funktion nicht vorhanden: {0}; importieren Sie CALL_LIB {1}; |
| C096 | numerischer Ausdruck erwartet |
| C097 | CONST erfordert einen Literalwert {0} |
| C098 | CONST erfordert einen Literalwert, keinen Ausdruck |
| C099 | CONST erfordert Int, Float, Double, Bool, Char, Str oder ENUM, erhalten {0} |
| C100 | der unäre Operator erfordert eine Zahl |
| C101 | Operator nicht mit den Typen vereinbar |
| C102 | Operator % erfordert Int |
| C103 | die Dimension muss eine konstante Ganzzahl sein |
| C104 | Dimension zwischen 1 und 8192 |
| C105 | mehr Anfangswerte als die Dimension |
| C106 | mehr Anfangswerte als Zeilen |
| C107 | mehr Anfangswerte als Spalten |
| C108 | zusammengesetzte Zuweisung in einer Deklaration ungültig |
| C109 | zusammengesetzte Zuweisung in der FOR-Initialisierung ungültig |
| C110 | zusammengesetzte Zuweisung erfordert ein Ziel vom Typ Int, Float oder Double |
| C111 | Arraygröße in der Deklaration erforderlich |
| C112 | die Arraygröße muss größer als null sein |
| C113 | die Arraygröße muss Int sein |
| C114 | ein Array hat höchstens zwei Dimensionen |
| C115 | mehr Anfangswerte als die Arraygröße |
| C116 | Grenze von 8192 Matrix/Vector-Elementen |
| C117 | das Array muss einen numerischen Typ haben |
| C118 | das Inkrement erfordert eine Zahl |
| C119 | Zuweisung erwartet |
| C120 | {0} außerhalb einer Schleife |
| C121 | ASSERT fehlgeschlagen |
| C122 | ASSERT erfordert einen literalen Text als Meldung |
| C123 | CASE erfordert einen Wert von ENUM {0} |
| C124 | CASE erfordert eine Char-Konstante |
| C125 | CASE erfordert eine Int-Konstante |
| C126 | SWITCH erfordert Int oder Char, erhalten {0} (ENUM ist auch erlaubt) |
| C127 | wiederholte CASE-Konstante |
| C128 | DEFAULT darf nur einmal und zuletzt vorkommen |
| C129 | CASE, DEFAULT oder ::ESWITCH erwartet |
| C130 | {0} muss vor den Funktionen stehen |
| C131 | Psh gibt weder File noch NULL aus |
| C132 | Psh gibt kein Bibliotheksobjekt aus: {0} |
| C133 | Psh gibt keine LIVE STRUCT aus: {0} |
| C134 | Psh gibt keine STRUCT aus: {0} |
| C135 | Psh gibt kein ENUM aus: {0} |
| C136 | Scn erfordert eine numerische oder Char-Variable |
| C137 | ret in Void erlaubt nur ';' |
| C138 | ret ohne Wert erfordert eine Void-Funktion |
| C139 | nicht unterstützte Anweisung |
| C140 | CONST ist nur innerhalb einer Funktion erlaubt |
| C141 | REF gilt nicht für FBACK |
| C142 | REF gilt nicht für ein Array, das bereits geteilt wird |
| C143 | ein Arrayparameter verwendet [] ohne Größe |
| C144 | ein Funktionsname darf das Präfix Fcc_ nicht wiederholen: {0} |
| C145 | eine importierte Datei darf kein Fcc_MAIN enthalten |
| C146 | eine LIB darf kein Fcc_MAIN enthalten |
| C147 | Int Fcc_MAIN ohne Argumente ist erforderlich |
| C148 | doppelte oder reservierte Funktion |
| C149 | nach ::ELIB darf nichts folgen |
| C150 | C-Typ im Prototyp nicht erlaubt: {0} |
| C151 | C-Prototyp weicht von der Deklaration ab: {0} für {1} |
| C152 | ungültiger C-Prototyp: {0} |
| C153 | C-Prototyp ungültig oder mit anderer Parameterzahl: {0} |
| C154 | eine Funktion einer kompilierten Bibliothek ist nur innerhalb einer LIB erlaubt |
| C155 | Typ in einer Funktion einer kompilierten Bibliothek nicht erlaubt: {0} |
| C156 | Name der kompilierten Funktion in Anführungszeichen erwartet |
| C157 | LIB ohne kompilierte Bibliothek: IMPORT_LIB einer .so-Datei fehlt |
| C158 | Funktion in mehreren kompilierten Bibliotheken: {0} in {1} und {2} |
| C159 | Funktion fehlt in der kompilierten Bibliothek: {0} |
| C160 | Ergebnis {0} auf allen Pfaden erforderlich |
| C161 | ungültiger oder reservierter LIB-Name: {0} |
| C162 | wiederholte LIB: {0} in {1} und {2} |
| C163 | unbekannte Bibliothek |
| C164 | kompilierte Bibliothek nicht gefunden: {0} |
| C165 | kompilierte Bibliotheken mit gleichem Namen: {0} und {1} |
| C166 | kompilierte Bibliothek nicht lesbar: {0} |
| C167 | kompilierte Bibliothek ungültig oder ohne Funktionen für Linux x86-64: {0} |
| C168 | {0} erfordert einen relativen Pfad in Anführungszeichen |
| C169 | kompilierte Bibliothek: IMPORT_LIB "{0}" in einer Datei mit LIB verwenden |
| C170 | Datei ohne LIB: IMPORT "{0}" verwenden |
| C171 | Datei mit LIB {0}: IMPORT_LIB "{1}" verwenden |
| C172 | importierte Datei nicht gefunden: {0} |
| C173 | importierte Datei nicht lesbar: {0} |
| C174 | zirkulärer Import: {0}{1} |
| C175 | importierter Name kollidiert mit einem CALL_LIB dieser Datei: {0} in {1} |
| C176 | IMPORT_LIB einer kompilierten Bibliothek ist nur in einer Datei mit LIB erlaubt |
| C177 | eine LIB ist kein Programm: IMPORT_LIB in einer Datei mit Fcc_MAIN verwenden |
| C178 | Laufzeit-ELF ohne verfügbares Segment |
| C179 | die ausführbare Datei konnte nicht erstellt werden |
| C180 | die Datei konnte nicht geschrieben oder ausführbar gemacht werden |
| C181 | akdLang: Fehler: {0} |
| C182 | Astronomie: Bahnen, Koordinaten und Entfernungen |
| C183 | komplexe Zahlen |
| C184 | Umwandlungen, Zahlensysteme und Bits |
| C185 | Hash, HMAC, Schlüsselableitung und AES |
| C186 | Lesen und Schreiben von CSV |
| C187 | SQLite, PostgreSQL, MySQL, MariaDB, MongoDB und Redis |
| C188 | Fourier-Transformation |
| C189 | Dateien und Ordner |
| C190 | Ableitung, Integral und Interpolation |
| C191 | Formatierung von Zahlen, Geldbeträgen und Text |
| C192 | Geometrie, Koordinaten und Drehungen |
| C193 | Lesen, Schreiben und Bearbeiten von JSON |
| C194 | exakte Ganzzahlen und Brüche |
| C195 | elementare mathematische Funktionen |
| C196 | TCP, UDP, DNS, HTTP und HTTPS |
| C197 | gewöhnliche Differentialgleichungen |
| C198 | physikalische Formeln und Konstanten |
| C199 | Bildverarbeitung |
| C200 | Wahrscheinlichkeit und Kombinatorik |
| C201 | Zufallszahlen |
| C202 | reguläre Ausdrücke |
| C203 | Signale, Fenster und Filter |
| C204 | Nullstellen und Gleichungssysteme |
| C205 | Unicode-Text und Textlisten |
| C206 | Informationen zu System und Prozess |
| C207 | Datum, Uhrzeit und Zeitzonen |
| C208 | Matrizen und Vektoren |
| C209 | Maßeinheiten |
| C210 | Verwendung: akdlang datei.akdl -o programm \| akdlang exec datei.akdl \| akdlang --check datei.akdl \| akdlang --debug datei.akdl -o programm \| akdlang --help |
| C211 | unbekannte Sprache: {0}; möglich sind:{1} |
| C212 | kompiliert und schreibt die ausführbare Datei |
| C213 | kompiliert und führt aus, ohne Dateien zu hinterlassen |
| C214 | prüft bis zum ersten Fehler, ohne zu schreiben |
| C215 | prüft und zeigt bis zu 20 Fehler |
| C216 | dasselbe, mit dem Text aus der Standardeingabe |
| C217 | kompiliert für den Debugger von VS Code |
| C218 | listet die Bibliotheken auf |
| C219 | zeigt die Version |
| C220 | zeigt diese Hilfe |
| C221 | speichert die Sprache der Meldungen |
| C222 | zeigt die gespeicherte Sprache |
| C223 | kehrt zur Sprache der Installation zurück |
| C224 | verwendet die Sprache nur für diesen Befehl |
| C225 | Befehle: |
| C226 | Sprachen: |
| C227 | Exitcodes: 0 Erfolg, 1 Kompilier- oder Dateifehler, 2 ungültiger Befehl. |
| C228 | Mit exec gilt der Code des Programms oder 128 plus die Nummer des Signals, das es beendet hat. |
| C229 | Benutzerordner unbekannt: HOME setzen |
| C230 | die Konfiguration konnte nicht geschrieben werden: {0} |
| C231 | die Quelldatei konnte nicht geöffnet werden |
| C232 | die Ausgabe ist die Quelldatei |
| C233 | die Ausgabe ist eine importierte Datei |
| C234 | die Debugtabelle konnte nicht geschrieben werden |
| C235 | der temporäre Ordner konnte nicht erstellt werden |
| C236 | das Programm konnte nicht gestartet werden |
| C237 | akdLang: kompiliert nach {0} |
| C238 | Optimierung |
| C239 | Statistik |
| C241 | Quelldatei muss die Erweiterung .akdl verwenden: {0} |
| C240 | Tests und Qualitätsberichte |
| C243 | {0} ist in dieser Version noch nicht erlaubt |
| C245 | ungültige Schreibweise: {0}; verwenden Sie {1} |
| C246 | CLASS-Attribut erfordert Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT oder CLASS, erhalten {0} |
| C247 | wiederholtes CLASS-Attribut: {0} |
| C248 | ein CLASS-Attribut darf kein Array sein |
| C249 | ein CLASS-Attribut darf keinen Anfangswert haben |
| C250 | Grenze von 8192 Attributen je CLASS überschritten |
| C251 | doppelte CLASS: {0} |
| C252 | CLASS nicht geschlossen: {0}; ::ECLASS erwartet |
| C255 | ein CLASS-Attribut erfordert PUBLIC / PRIVATE / PROTECTED |
| C257 | eine Deklaration innerhalb einer CLASS ist nicht erlaubt: {0} |
| C258 | ein CLASS-Name ist kein Wert: {0}; erstellen Sie das Objekt mit NEW |
| C259 | die CLASS muss vor dieser Verwendung deklariert werden: {0} |
| C260 | Attribut existiert nicht in {0}: {1} |
| C261 | der Zugriff auf ein Attribut erfordert eine Variable |
| C262 | NEW erfordert eine CLASS, erhalten {0} |
| C263 | NEW erfordert Klammern: NEW {0}() |
| C265 | Psh gibt kein Objekt einer CLASS aus: {0} |
| C266 | das mit NEW erstellte Objekt muss gespeichert werden: {0} |
| C267 | this nur in einer Methode oder einem Konstruktor einer CLASS |
| C268 | {0} nur am Anfang eines CLASS-Members |
| C269 | ein CLASS-Konstruktor hat keinen Rückgabewert: {0} |
| C270 | eine CLASS-Methode erfordert PUBLIC / PRIVATE / PROTECTED: {0} |
| C271 | Fcc_MAIN kann keine CLASS-Methode sein |
| C272 | eine CLASS erlaubt nur einen Konstruktor: {0} |
| C273 | doppelte CLASS-Methode: {0} |
| C274 | eine CLASS braucht mindestens ein Attribut, eine Methode oder einen Konstruktor |
| C275 | this kann nicht geändert werden |
| C276 | FBACK erfordert eine Methode ohne Klammern: {0} |
| C277 | ein Methodenaufruf erfordert ein Objekt einer CLASS, erhalten {0} |
| C278 | {0} hat keine Methode {1} |
| C279 | ein Methodenaufruf erfordert eine Variable oder this |
| C280 | EXTENDS erfordert eine CLASS, erhalten {0} |
| C281 | die Basis-CLASS muss vorher deklariert werden: {0} |
| C282 | eine CLASS hat nur eine Basis: {0} |
| C283 | das Attribut existiert bereits in der Basis {0}: {1} |
| C284 | die Methode existiert bereits in der Basis {0}: {1} |
| C285 | SUPER nur im Konstruktor einer CLASS mit EXTENDS |
| C286 | SUPER muss die erste Anweisung des Konstruktors sein |
| C287 | der Konstruktor der Basis {0} erfordert Argumente: SUPER(...) im Konstruktor von {1} verwenden |
| C288 | EXTENDS nur nach dem Namen einer CLASS |
| C289 | die {0}-Methode existiert bereits in der Basis {1}: {2}; verwenden Sie OVRD |
| C290 | OVRD ohne VIRT- oder ABSTRACT-Methode in der Basis: {0} |
| C291 | die OVRD-Signatur weicht von der Basis {0} ab: {1} |
| C292 | die Methode ist in der Klasse {0} FINAL: {1} |
| C293 | eine FINAL CLASS erlaubt kein EXTENDS: {0} |
| C294 | eine ABSTRACT CLASS erlaubt kein NEW: {0} |
| C295 | CLASS {0} benötigt OVRD für die ABSTRACT-Methode von {1}: {2} |
| C296 | eine ABSTRACT-Methode erfordert eine ABSTRACT CLASS: {0} |
| C297 | eine ABSTRACT-Methode hat keinen Rumpf: {0} |
| C298 | {0} nur bei einer CLASS-Methode |
| C299 | {0} nur bei einer CLASS oder einer CLASS-Methode |
| C300 | FINAL bei einer Methode erfordert OVRD: {0} |
| C301 | ungültige Kombination von Modifikatoren: {0} |
| C302 | eine ABSTRACT-Methode kann nicht mit SUPER aufgerufen werden: {0} |
| C303 | SUPER.Fcc_ nur in einer CLASS mit EXTENDS |
| C304 | SUPER gibt keinen Zugriff auf Attribute; verwenden Sie this |
| C305 | Fcc_MAIN darf nicht in NAMESPACE deklariert werden |
| C306 | native Funktionen in NAMESPACE werden noch nicht unterstützt |
| C313 | CLASS-Konstruktor erfordert PUBLIC |
| C314 | OVRD darf Sichtbarkeit nicht einschränken: {0} |
| C307 | Zugriff auf {0}-Mitglied verweigert: {1}.{2} |
| C308 | IMPL erfordert eine bereits deklarierte, nicht wiederholte INTF: {0} |
| C309 | INTF erfordert eine öffentliche Methodensignatur |
| C310 | NEW akzeptiert keine INTF: {0} |
| C311 | {0} erfordert eine öffentliche Methode für {1} |
| C312 | Signatur nicht mit {0} kompatibel |
| C315 | Verschachtelung über der Grenze von {0} Ebenen |
| C316 | REF akzeptiert kein Element einer {0} |
| C317 | ein Element einer {0} wird hier nicht akzeptiert; verwenden Sie eine Variable |
| C318 | Psh gibt keine List aus: {0} |
| C319 | List erfordert Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS oder LIVE STRUCT, erhalten {0} |
| C320 | überzähliger Index für {0} |
| C321 | Fcc_SORT von {0} erfordert eine Vergleichsfunktion: Int Fcc_X({1}, {1}) |
| C322 | List erfordert den Typ ihrer Elemente: List&lt;Int> |
| C323 | TRY erfordert CATCH Error $VR_NAME :: nach ::ETRY |
| C324 | CATCH nur einmal, nach ::ETRY |
| C325 | Map erfordert einen Schlüssel vom Typ Str, Int, Char, Byte, Bool oder ENUM, erhalten {0} |
| C326 | Map erfordert einen Wert vom Typ Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS oder LIVE STRUCT, erhalten {0} |
| C327 | Map erfordert die Typen des Schlüssels und des Werts: Map&lt;Str, Int> |
| C328 | Psh gibt keine Map aus: {0} |
| C329 | FOREACH erfordert List oder Map, erhalten {0} |
| C330 | FOREACH erfordert Typ $VR_NAME IN Sammlung |

## Laufendes Programm und Bibliotheken

Exit-Code 2, wenn die Meldung das Programm beendet. Andere Meldungen werden von Funktionen wie `Fcc_FILEERR()` zurückgegeben. Platzhalter wie `%s` und `%d` werden durch Werte ersetzt.

| ID | Meldung |
|---|---|
| R001 | ASSERT fehlgeschlagen |
| R002 | Grenze der GC-Metadaten überschritten |
| R003 | nicht genug GC-Speicher |
| R004 | ungültiger GC-Stapel |
| R005 | Debuggen erfordert den akdLang-Adapter in VS Code |
| R006 | ungültige Debugmetadaten |
| R007 | Umwandlung in Int außerhalb des Bereichs |
| R008 | ungültiger Operator |
| R009 | Int-Division durch null |
| R010 | Int-Überlauf |
| R011 | ungültiger Int-Operator |
| R012 | negativer Int-Exponent; Double verwenden |
| R013 | Byte außerhalb von 0..255 |
| R014 | Speichergrenze für LIVE STRUCT überschritten |
| R015 | Zugriff auf ein Feld einer LIVE STRUCT, die NULL ist: %.255s |
| R016 | Arrayindex außerhalb der Grenzen |
| R017 | Arraygröße kleiner als 1 |
| R018 | Speichergrenze für Arrays überschritten |
| R019 | Array nicht initialisiert |
| R020 | mehr Anfangswerte als die Arraygröße |
| R021 | Str-Speichergrenze überschritten |
| R022 | FILE enthält ein NUL-Byte; nur Text |
| R023 | Char außerhalb des Unicode-Bereichs |
| R024 | Char NUL in Str nicht darstellbar |
| R025 | Char-Ausgabe fehlgeschlagen |
| R026 | Lesefehler in Scn Char |
| R027 | abgeschnittenes UTF-8 in Scn Char |
| R028 | EOF in Scn Char |
| R029 | ungültiges UTF-8 in Scn Char |
| R030 | Str zu lang |
| R031 | File null oder geschlossen |
| R032 | nicht genug Speicher |
| R033 | die Datei überschreitet die Str-Grenze |
| R034 | Lesefehler |
| R035 | FILE-Schreibfehler |
| R036 | ungültige FILE-Operation |
| R037 | die Zeile überschreitet die Str-Grenze |
| R038 | ungültiger Dezimaltext |
| R039 | ungültiger Int-Text |
| R040 | Dezimaltext außerhalb des Bereichs |
| R041 | Int-Text außerhalb des Bereichs |
| R042 | Schreibfehler |
| R043 | Eingabe fehlt |
| R044 | Eingabe zu lang |
| R045 | ungültige Int-Eingabe |
| R046 | ungültige Dezimaleingabe |
| R047 | maximale Tiefe überschritten |
| R048 | die numerischen Statusflags konnten nicht gesichert werden |
| R049 | die numerischen Statusflags konnten nicht wiederhergestellt werden |
| R050 | der Unterlauf der Operation konnte nicht isoliert werden |
| R051 | der Unterlauf der Operation konnte nicht wiederhergestellt werden |
| R052 | Callback ohne Kontext |
| R053 | der Unterlauf konnte nicht isoliert werden |
| R054 | der Unterlauf konnte nicht wiederhergestellt werden |
| R055 | Auswertungsgrenze |
| R056 | nicht endlicher Abtastwert |
| R057 | Unterlauf im Abtastwert |
| R058 | ungültige Schrittweite |
| R059 | Ableitung null oder schlecht konditioniert |
| R060 | Divergenz durch Überlauf |
| R061 | Unterlauf im Schritt |
| R062 | Stagnation |
| R063 | zyklische Divergenz |
| R064 | Divergenz des Residuums |
| R065 | keine Konvergenz |
| R066 | ungültiges Intervall |
| R067 | Intervall ohne Vorzeichenwechsel |
| R068 | Stagnation der Bisektion |
| R069 | gleiche Schätzwerte |
| R070 | Sekantennenner null oder schlecht konditioniert |
| R071 | Stagnation des Sekantenverfahrens |
| R072 | ungültige Toleranz |
| R073 | nicht endlicher Parameter |
| R074 | ungültige Iterationsgrenze |
| R075 | ungültige Unterteilungen |
| R076 | Gitter ohne Auflösung |
| R077 | Ergebnis außerhalb des Bereichs |
| R078 | Unterlauf in AKFLUX (ABI ohne Metadaten) |
| R079 | ungültige mathematische Funktion |
| R080 | Matrix/Vector nicht initialisiert |
| R081 | ungültige Matrix/Vector-Dimension |
| R082 | AKTRIX-Speichergrenze überschritten |
| R083 | Matrix/Vector-Index außerhalb der Grenzen |
| R084 | nicht genug Speicher für Metadaten |
| R085 | Unterlauf in einer numerischen Abhängigkeit |
| R086 | Zelle ohne Besitzer |
| R087 | inkompatible AKTRIX-Dimensionen |
| R088 | AKTRIX erfordert eine quadratische Matrix |
| R089 | nicht genug AKTRIX-Speicher |
| R090 | AKTRIX erfordert endliche Werte |
| R091 | nicht endliches AKTRIX-Ergebnis |
| R092 | singuläre Matrix |
| R093 | numerisch singuläre Matrix (Pivot nahe null) |
| R094 | singuläre Matrix, unlösbares System |
| R095 | singuläre Matrix, unterbestimmtes System (unendlich viele Lösungen) |
| R096 | Lösung außerhalb des Double-Bereichs |
| R097 | zu großes Residuum |
| R098 | inkompatible Dimensionen |
| R099 | numerisch unlösbares System |
| R100 | numerisch unterbestimmtes System, freie Variable [%zu] |
| R101 | Gauss-Jordan außerhalb des numerischen Bereichs |
| R102 | das Kreuzprodukt erfordert 3 Elemente |
| R103 | ungültige AKTRIX-Operation |
| R104 | AKSTAT/AKRAND erfordert endliche Werte |
| R105 | nicht endliches wissenschaftliches Ergebnis |
| R106 | Perzentil außerhalb von 0..100 |
| R107 | Quartil außerhalb von 0..4 |
| R108 | der Mittelwert erfordert positive Werte |
| R109 | die Stichprobe erfordert mindestens 2 Werte |
| R110 | Korrelation nicht definiert |
| R111 | Regression nicht definiert |
| R112 | ungültige AKSTAT-Operation |
| R113 | ungültiges Zufallsintervall |
| R114 | ungültige Parameter der Normalverteilung |
| R115 | ungültige AKRAND-Operation |
| R116 | die Fakultät erfordert n >= 0 |
| R117 | die Kombinatorik erfordert 0 &lt;= k &lt;= n |
| R118 | ungültige Binomialparameter |
| R119 | ungültige Poisson-Parameter |
| R120 | ungültige Gauß-Parameter |
| R121 | ungültige AKPROB-Operation |
| R122 | ungültiger GC-Typ |
| R123 | Objektgrenze von AKMAG/AKCOMPLEX überschritten |
| R124 | Complex nicht initialisiert |
| R125 | BigInt nicht initialisiert |
| R126 | BigRat nicht initialisiert |
| R127 | nicht endliches Complex-Ergebnis |
| R128 | AKMAG-Genauigkeitsgrenze überschritten |
| R129 | AKMAG-Division durch null |
| R130 | BigInt-Literal ungültig oder zu lang |
| R131 | BigRat-Literal ungültig oder zu lang |
| R132 | ungültiges BigRat-Literal |
| R133 | AKMAG-Nachkommastellen zwischen 0 und 4096 |
| R134 | AKMAG/AKCOMPLEX-Wert nicht initialisiert |
| R135 | ungültiger AKMAG-Typ |
| R136 | Complex-Division durch null |
| R137 | Complex-Logarithmus von null |
| R138 | ungültige AKCOMPLEX-Operation |
| R139 | AKMAG-Fakultät außerhalb der Grenzen 0 bis 2000 |
| R140 | BigInt-Exponent außerhalb der Grenzen |
| R141 | ungültige BigInt-Operation |
| R142 | ungültige BigRat-Operation |
| R143 | ungültige LU-Dimension |
| R144 | ungültige LU-Größe |
| R145 | ungültige LU-Ausrichtung |
| R146 | LU außerhalb des Double-Bereichs |
| R147 | ungültige LU-Zerlegung |
| R148 | LU-Permutation verändert |
| R149 | LU-Faktoren verändert |
| R150 | LU erfordert endliche Werte |
| R151 | singuläre Matrix in LU |
| R152 | numerisch singuläre Matrix in LU |
| R153 | ungenaue LU-Rekonstruktion |
| R154 | inkompatible LU-Dimensionen |
| R155 | Determinante außerhalb des Double-Bereichs |
| R156 | ungültige LU-Operation |
| R157 | erfordert endliche Koeffizienten |
| R158 | Diagonale mit null |
| R159 | numerisch unsichere Diagonale |
| R160 | erfordert endliche Vektoren |
| R161 | Überlauf oder Divergenz |
| R162 | Stagnation ohne Konvergenz |
| R163 | Oszillation mit Periode zwei |
| R164 | keine Konvergenz innerhalb von MaxIter |
| R165 | inkompatible Gauss-Seidel-Dimensionen |
| R166 | inkompatible Jacobi-Dimensionen |
| R167 | erfordert eine positive endliche Toleranz |
| R168 | erfordert ein positives MaxIter |
| R169 | Gauss-Seidel-Speichergrenze überschritten |
| R170 | Jacobi-Speichergrenze überschritten |
| R171 | Vector-Ergebnis ungültig oder mit falscher Dimension |
| R172 | falsche Dimension im Callback |
| R173 | der Callback hat seine Eingabe verändert |
| R174 | nicht endliche Komponente im Callback |
| R175 | möglicher Unterlauf im Callback |
| R176 | Störung außerhalb des Double-Bereichs |
| R177 | nicht unterscheidbare Störungen |
| R178 | nicht endliche Ableitung |
| R179 | singuläre Jacobi-Matrix oder Differenzen ohne Auflösung |
| R180 | die Dimension von X0 muss zwischen 1 und 90 liegen |
| R181 | eine positive endliche Toleranz ist erforderlich |
| R182 | MaxIter muss positiv sein |
| R183 | nicht genug Speicher für Newton |
| R184 | X0 nicht endlich |
| R185 | Jacobi-Matrix singulär oder numerisch unsicher |
| R186 | zu großes Residuum beim Lösen der Jacobi-Matrix |
| R187 | Überlauf bei der Newton-Aktualisierung |
| R188 | Unterlauf bei der Newton-Aktualisierung |
| R189 | Newton: Stagnation ohne Konvergenz |
| R190 | Newton: Oszillation mit Periode zwei |
| R191 | Newton: keine Konvergenz innerhalb von MaxIter |
| R192 | mindestens zwei Punkte |
| R193 | die Abfrage erfordert einen endlichen Wert |
| R194 | die Daten müssen endlich sein |
| R195 | X muss streng monoton steigend sein |
| R196 | Abfrage außerhalb des Intervalls |
| R197 | Unterlauf bei der Interpolation |
| R198 | Grenze der Lagrange-Punkte überschritten |
| R199 | wiederholte Stützstellen in Lagrange |
| R200 | Ergebnis außerhalb des numerischen Bereichs von Lagrange |
| R201 | Lagrange-Genauigkeitsgrenze überschritten |
| R202 | Unterlauf in Lagrange |
| R203 | Bibliothek nicht gefunden |
| R204 | Bibliothek konnte nicht geladen werden |
| R205 | nicht genug Speicher für die Bibliothek |
| R206 | Funktion fehlt in der Bibliothek |
| R207 | Bibliotheksfunktion lieferte eine Str, die null ist: %s |
| R208 | Wert außerhalb des 32-Bit-int von C: %s |
| R209 | unbekannter Himmelskörper: %.40s |
| R210 | die Sonne hat keine Bahn in der Tabelle |
| R211 | eine Rotverschiebung über -1 ist erforderlich |
| R212 | Radius außerhalb der Bahn |
| R213 | eine positive Halbachse und eine Exzentrizität zwischen 0 und 1 sind erforderlich |
| R214 | positive und verschiedene Perioden sind erforderlich |
| R215 | Werte außerhalb des Definitionsbereichs |
| R216 | eine Exzentrizität zwischen 0 und 1 ist erforderlich |
| R217 | eine positive Periode ist erforderlich |
| R218 | eine elliptische Bahn und ein positives GM sind erforderlich |
| R219 | entarteter Bahnzustand |
| R220 | eine elliptische Bahn ist erforderlich |
| R221 | Breite oder Deklination außerhalb von -PI/2 bis PI/2 |
| R222 | ungültige Stunde, Minute oder Sekunde |
| R223 | ungültige Bogenminute oder Bogensekunde |
| R224 | Zahlenbasis zwischen 2 und 36 |
| R225 | Int-Text für die Basis ungültig |
| R226 | Anzahl der Ziffern zwischen 0 und 64 |
| R227 | ungültiger Bool-Text |
| R228 | vertauschte Grenzen |
| R229 | signifikante Ziffern zwischen 0 und 17 |
| R230 | OpenSSL-Operation fehlgeschlagen |
| R231 | AKCRYPTO erfordert hexadezimalen Text mit gerader Ziffernzahl |
| R232 | leerer Schlüssel |
| R233 | Anzahl der Bytes zwischen 1 und 1024 |
| R234 | Iterationen zwischen 1 und 100000000 |
| R235 | ungültige scrypt-Parameter |
| R236 | scrypt über 256 MiB |
| R237 | AES-Schlüssel mit 16 oder 32 Bytes |
| R238 | fehlerhafter Geheimtext |
| R239 | der Inhalt hat ein NUL-Byte und passt nicht in Str |
| R240 | Authentifizierung fehlgeschlagen: Schlüssel, Daten oder Kontext falsch |
| R241 | Speichergrenze für Bibliotheksobjekte überschritten |
| R242 | das CSV-Trennzeichen muss ein ASCII-Zeichen sein, außer Anführungszeichen und Zeilenende |
| R243 | die Datei enthält ein NUL-Byte |
| R244 | leeres Dokument |
| R245 | Anführungszeichen nicht geschlossen |
| R246 | Text nach den Anführungszeichen |
| R247 | Anführungszeichen mitten im Feld |
| R248 | abweichende Spaltenzahl |
| R249 | Zeile %zu: %s |
| R250 | CSV-Zelle außerhalb der Grenzen |
| R251 | Anzahl der CSV-Spalten zwischen 1 und 16384 |
| R252 | CSV-Spalte außerhalb der Grenzen |
| R253 | nicht numerische CSV-Zelle: Zeile %lu, Spalte %lu |
| R254 | CSV ohne Zeilen |
| R255 | Fehler ohne Beschreibung des Datenbankclients |
| R256 | Datenbank: sqlite, postgresql, mysql, mariadb, mongodb oder redis |
| R257 | Datenbankverbindung geschlossen |
| R258 | ungültiger Verbindungstext: name=wert erwartet |
| R259 | ungültiger Verbindungstext: Anführungszeichen nicht geschlossen |
| R260 | unbekannte Verbindungsoption; möglich sind:%s |
| R261 | ungültiger Verbindungsport |
| R262 | Zeitlimit abgelehnt |
| R263 | ungültige MongoDB-Adresse: mongodb://server:port/datenbank erwartet |
| R264 | Zeitlimit zwischen 1 und 86400000 Millisekunden |
| R265 | die Datenbank lieferte Text mit NUL oder kein UTF-8 |
| R266 | binärer Inhalt zu groß |
| R267 | leerer SQL-Befehl |
| R268 | nur ein SQL-Befehl je Aufruf |
| R269 | die Parameterzahl passt nicht zum SQL-Befehl |
| R270 | Zeitlimit überschritten |
| R271 | zu viele Parameter |
| R272 | COPY wird nicht unterstützt |
| R273 | Transaktion wegen eines früheren Fehlers zurückgerollt |
| R274 | abgeschnittener Inhalt |
| R275 | MongoDB und Redis verwenden Fcc_DBCOMMAND |
| R276 | nicht unterstützte Redis-Antwort |
| R277 | ein Redis-Befehl akzeptiert kein NULL |
| R278 | leerer Redis-Befehl |
| R279 | Schreibvorgang von MongoDB abgelehnt |
| R280 | ungültige MongoDB-Antwort |
| R281 | Fcc_DBCOMMAND ist für MongoDB und Redis; für SQL Fcc_DBQUERY oder Fcc_DBEXEC verwenden |
| R282 | Transaktion abgebrochen: ein beobachteter Schlüssel wurde geändert |
| R283 | es ist bereits eine Transaktion offen |
| R284 | keine offene Transaktion |
| R285 | Ergebniszelle außerhalb der Grenzen |
| R286 | Ergebnisspalte außerhalb der Grenzen |
| R287 | die Ergebniszelle ist NULL |
| R288 | die Ergebniszelle ist keine Ganzzahl |
| R289 | die Ergebniszelle ist nicht numerisch |
| R290 | Vector erforderlich |
| R291 | das Spektrum erfordert eine Matrix mit zwei Spalten |
| R292 | Grenze von 4096 Abtastwerten überschritten |
| R293 | das Spektrum gehört nicht zu einem reellen Signal; Fcc_IFFT verwenden |
| R294 | ungültige Anzahl der Abtastwerte oder Abtastrate |
| R295 | Frequenz außerhalb des Spektrums |
| R296 | Berechtigung zwischen 0 und 511 (0777 oktal) |
| R297 | Dateimodus: r, w, a, r+, w+ oder a+ |
| R298 | Anzahl der Bytes größer als das Array |
| R299 | negative Dateiposition |
| R300 | Nachkommastellen zwischen 0 und 100 |
| R301 | das Füllzeichen muss genau ein Zeichen sein |
| R302 | ungültige Feldbreite |
| R303 | Anzahl der Ziffern zwischen 0 und 200 |
| R304 | Vector mit %zu Koordinaten erforderlich |
| R305 | Vector mit %zu bis %zu Koordinaten erforderlich |
| R306 | Punkte mit verschiedenen Dimensionen |
| R307 | Richtung null oder außerhalb des Bereichs |
| R308 | Punkte auf einer Geraden bestimmen keine Ebene |
| R309 | Ebene mit Normalenvektor null |
| R310 | Gerade parallel zur Ebene |
| R311 | parallele Geraden |
| R312 | negativer Radius |
| R313 | die Gerade trifft den Kreis oder die Kugel nicht |
| R314 | ungültiger Radius oder Winkel |
| R315 | negative Halbachse |
| R316 | negatives Maß |
| R317 | die Seiten bilden kein Dreieck |
| R318 | das Polygon erfordert eine Matrix mit mindestens 3 Zeilen und 2 Spalten |
| R319 | Polygon ohne Fläche |
| R320 | Rohrradius zwischen 0 und dem größeren Radius |
| R321 | 3x3-Matrix erforderlich |
| R322 | Dimensionen von Transformation und Punkt inkompatibel |
| R323 | Punkt im Unendlichen |
| R324 | Quaternion null |
| R325 | ungültige \u-Escapesequenz |
| R326 | Text nicht geschlossen |
| R327 | Steuerzeichen im Text |
| R328 | ungültiges UTF-8 |
| R329 | ungültige Escapesequenz im Text |
| R330 | unvollständiges Unicode-Ersatzzeichenpaar |
| R331 | ungültiges Unicode-Ersatzzeichenpaar |
| R332 | NUL-Zeichen in Str nicht darstellbar |
| R333 | ungültige Zahl |
| R334 | Zahl mit führender Null |
| R335 | Zahl außerhalb des Double-Bereichs |
| R336 | Wert erwartet |
| R337 | Grenze von 256 Ebenen überschritten |
| R338 | Eigenschaftsname erwartet |
| R339 | ':' erwartet |
| R340 | ',' oder ']' erwartet |
| R341 | ',' oder '}' erwartet |
| R342 | Inhalt nach dem Dokument |
| R343 | Zeile %zu, Spalte %zu: %s |
| R344 | Json vom Typ %s, erwartet %s |
| R345 | Grenze von 256 Json-Ebenen überschritten |
| R346 | Json erfordert gültigen UTF-8-Text |
| R347 | Json-Einrückung zwischen 1 und 16 |
| R348 | Json ohne Elemente: array oder object erwartet |
| R349 | Json-Index außerhalb der Grenzen |
| R350 | ein Json-Pfad muss leer sein oder mit / beginnen |
| R351 | ungültiger Json-Pfad nach ~ |
| R352 | Socket geschlossen |
| R353 | die Operation erfordert eine TCP-Verbindung |
| R354 | Port außerhalb der Grenzen |
| R355 | die Operation erfordert einen TCP-Server |
| R356 | Anzahl der Bytes zwischen 1 und 16777216 |
| R357 | Textgrenze ab 4 Bytes |
| R358 | die Daten haben ein NUL-Byte: Fcc_NETRECVBYTES verwenden |
| R359 | Verbindung mitten in einem Zeichen beendet |
| R360 | Zeile über der Grenze |
| R361 | Anzahl der Bytes größer als das Array |
| R362 | Byte außerhalb von 0 bis 255 |
| R363 | die Operation erfordert einen UDP-Socket |
| R364 | %s: Adresse einer anderen IP-Familie |
| R365 | das Datagramm hat ein NUL-Byte |
| R366 | HTTP-Methode: GET, POST, PUT, PATCH, DELETE, HEAD oder OPTIONS |
| R367 | der HTTP-Header erfordert Text |
| R368 | ungültiger HTTP-Header |
| R369 | Option von libcurl abgelehnt |
| R370 | Antwort über der Grenze von %ld Bytes |
| R371 | der HTTP-Inhalt hat ein NUL-Byte: Fcc_HTTPSAVE verwenden |
| R372 | HTTP-Grenze zwischen 1 und 134217728 Bytes |
| R373 | Weiterleitungen zwischen 0 und 20 |
| R374 | die Funktion lieferte eine andere Dimension als der Zustand |
| R375 | die Funktion lieferte einen nicht endlichen Wert |
| R376 | die Lösung hat den Double-Bereich verlassen |
| R377 | Intervall außerhalb von Double |
| R378 | ein Anfangszustand mit 1 bis 1000 Komponenten ist erforderlich |
| R379 | Schritt kleiner als die Genauigkeit von T |
| R380 | Anzahl der Schritte zwischen 1 und 10000000 |
| R381 | die Trajektorie erfordert verschiedene Zeitpunkte |
| R382 | eine Toleranz zwischen 1e-14 und 1 ist erforderlich |
| R383 | Schrittgrenze vor dem Ende des Intervalls erreicht |
| R384 | Schritt kleiner als die Genauigkeit von T; das Problem ist möglicherweise steif oder singulär |
| R385 | Iterationsgrenze zwischen 1 und 10000000 |
| R386 | Gradient mit anderer Dimension als der Punkt |
| R387 | nicht endlicher Gradient |
| R388 | ein Anfangs-Vector mit 1 bis 100 Komponenten ist erforderlich |
| R389 | ein aufsteigendes Intervall ist erforderlich |
| R390 | konvergiert |
| R391 | Iterationsgrenze erreicht |
| R392 | keine Abstiegsrichtung gefunden |
| R393 | keine Verringerung des Werts bei der verfügbaren Genauigkeit |
| R394 | keine Suche ausgeführt |
| R395 | unbekannte Konstante: %.40s |
| R396 | der Körper hält vor dieser Strecke an |
| R397 | Geschwindigkeit, Winkel oder Fallbeschleunigung ungültig |
| R398 | negative Masse |
| R399 | Koeffizient oder Normalkraft negativ |
| R400 | Winkel, Reibung oder Fallbeschleunigung ungültig |
| R401 | negative Federkonstante |
| R402 | Dichte, Koeffizient oder Fläche negativ |
| R403 | positive Werte sind erforderlich |
| R404 | positive Massen sind erforderlich |
| R405 | eine positive Zeit ist erforderlich |
| R406 | Massen oder Abstand ungültig |
| R407 | Masse oder Abstand ungültig |
| R408 | ein positiver Radius ist erforderlich |
| R409 | positive Masse und Federkonstante sind erforderlich |
| R410 | positive Länge und Fallbeschleunigung sind erforderlich |
| R411 | Dichte oder Tiefe negativ |
| R412 | Dichte oder Volumen negativ |
| R413 | Stoffmenge, Temperatur oder Volumen ungültig |
| R414 | Masse oder spezifische Wärme negativ |
| R415 | negative Länge |
| R416 | absolute Temperaturen ungültig |
| R417 | Leitfähigkeit, Fläche oder Dicke ungültig |
| R418 | Emissionsgrad, Fläche oder Temperatur ungültig |
| R419 | Temperatur oder molare Masse ungültig |
| R420 | Druck, Volumina oder Exponent ungültig |
| R421 | Stoffmenge, Temperatur oder Volumina ungültig |
| R422 | eine positive absolute Temperatur ist erforderlich |
| R423 | ein positiver Abstand ist erforderlich |
| R424 | negativer Widerstand |
| R425 | negative Kapazität |
| R426 | relative Permittivität, Fläche oder Abstand ungültig |
| R427 | Widerstand, Kapazität oder Zeit ungültig |
| R428 | negative Windungsdichte |
| R429 | Windungen oder Zeit ungültig |
| R430 | negative Frequenz |
| R431 | positive Geschwindigkeit und Frequenz sind erforderlich |
| R432 | eine Geschwindigkeit unterhalb der Lichtgeschwindigkeit ist erforderlich |
| R433 | Bildabmessungen außerhalb der Grenzen |
| R434 | ungültiger PPM- oder PGM-Header oder Kanal ungleich 8 Bit |
| R435 | unvollständige PPM- oder PGM-Datei |
| R436 | ungültiger BMP-Header |
| R437 | nur unkomprimiertes BMP mit 24 oder 32 Bit |
| R438 | unvollständige BMP-Datei |
| R439 | Format nicht erkannt: PNG, JPEG, BMP, PPM oder PGM verwenden |
| R440 | Dateiendung nicht erkannt: .png, .jpg, .bmp oder .ppm verwenden |
| R441 | Abmessungen zwischen 1 und 32768, mit höchstens 67108864 Pixeln |
| R442 | Pixel außerhalb des Bildes |
| R443 | Farbe außerhalb von 0xRRGGBBAA |
| R444 | Kanal außerhalb von 0 bis 255 |
| R445 | Kanal zwischen 0 und 3 |
| R446 | negativer Kontrast |
| R447 | Ausschnitt außerhalb des Bildes |
| R448 | ein Kern mit ungeraden Abmessungen bis 63 ist erforderlich |
| R449 | Abweichung der Unschärfe zwischen 0 und 10 |
| R450 | Ausdruck mit mehr als 65536 Bytes |
| R451 | Position %zu: %s |
| R452 | ungültiger regulärer Ausdruck: %s |
| R453 | Verarbeitungsgrenze überschritten |
| R454 | Anzahl der Abtastwerte zwischen 1 und 8192 |
| R455 | eine positive Abtastrate ist erforderlich |
| R456 | ein Nullsignal kann nicht normalisiert werden |
| R457 | Faltung über 8192 Abtastwerten |
| R458 | Fenster rect, hann, hamming oder blackman |
| R459 | ungerade Anzahl von Koeffizienten zwischen 3 und 8191 |
| R460 | Grenzfrequenz zwischen 0 und der halben Abtastrate |
| R461 | ein aufsteigendes Band ist erforderlich |
| R462 | erster A-Koeffizient ist null |
| R463 | ein positiver Q-Faktor ist erforderlich |
| R464 | eine 2x3-Matrix mit Koeffizienten ist erforderlich |
| R465 | ein ungerades Fenster zwischen 1 und 8191 ist erforderlich |
| R466 | Faktor zwischen 1 und der Signallänge |
| R467 | StrList-Index außerhalb der Grenzen |
| R468 | ungültiger UTF-8-Text |
| R469 | Textposition außerhalb der Grenzen |
| R470 | negative Anzahl von Zeichen |
| R471 | leerer Suchtext |
| R472 | negative Anzahl von Wiederholungen |
| R473 | ungültiger Name einer Umgebungsvariablen |
| R474 | Programmargumente nicht verfügbar |
| R475 | Programmargument außerhalb der Grenzen |
| R476 | Systemuhr nicht verfügbar |
| R477 | Jahr zwischen 1 und 9999 |
| R478 | Monat zwischen 1 und 12 |
| R479 | Zeitpunkt außerhalb der Jahre 1 bis 9999 |
| R480 | Datum außerhalb des Bereichs |
| R481 | Tag für den Monat ungültig |
| R482 | ungültige Uhrzeit |
| R483 | Ortszeit existiert nicht |
| R484 | Datumsteil: year, month, day, hour, minute, second, weekday oder yearday |
| R485 | das Datumsformat akzeptiert %Y %m %d %H %M %S %j %w %z und %% |
| R486 | das Lesen von Datumswerten akzeptiert %Y %m %d %H %M %S %z und %% |
| R487 | Datum für das Format ungültig |
| R488 | negative Wartezeit |
| R489 | ungültige Einheit: %.80s |
| R490 | ungültiger Exponent: %.80s |
| R491 | unbekannte Einheit: %s |
| R492 | degC und degF sind in zusammengesetzten Einheiten nicht erlaubt; K oder degR verwenden |
| R493 | Einheit außerhalb des Bereichs: %.80s |
| R494 | %.80s und %.80s messen verschiedene Größen |
| R495 | Temperatur unter dem absoluten Nullpunkt |
| R496 | %s ist null oder nicht initialisiert |
| R497 | ungültiges Bibliotheksobjekt |
| R498 | %s erfordert endliche Werte |
| R499 | nicht endliches Ergebnis von %s |
| R500 | Systemkomponente fehlt: %.*s; installieren Sie das Paket %s |
| R501 | inkompatible Version von %.*s: %s fehlt |
| R502 | ungültiger oder zu langer Text |
| R503 | Testfallgrenze überschritten |
| R504 | doppelter Testfallname |
| R505 | Speichergrenze für Objekte überschritten |
| R506 | Zugriff auf ein Attribut eines Objekts, das NULL ist: %.255s |
| R507 | Methodenaufruf auf einem NULL-Objekt: %.255s |
| R508 | Fcc_SIGN akzeptiert kein NaN |
| R509 | %s erfordert eine Zahl größer als null |
| R510 | %s: Array kleiner als die %lu Ergebnisse |
| R511 | Fcc_PRIMES akzeptiert bis zu %d Zahlen pro Aufruf |
| R512 | Fcc_ISQRT erfordert eine nicht negative Zahl |
| R513 | Fcc_MODPOW erfordert einen nicht negativen Exponenten und einen Modul größer als null |
| R514 | Fcc_MODINV erfordert einen Modul größer als 1 |
| R515 | Fcc_MODINV erfordert teilerfremde Zahlen |
| R516 | %s erfordert eine nicht negative Zahl |
| R517 | Fcc_BIGMODPOW erfordert einen nicht negativen Exponenten und einen Modul größer als null |
| R518 | Fcc_BIGMODINV erfordert einen Modul größer als 1 |
| R519 | Fcc_BIGMODINV erfordert teilerfremde Zahlen |
| R520 | AKDLANG_MEMORY erfordert MiB zwischen 1 und 1048576 |
| R521 | List nicht initialisiert |
| R522 | eine List kann während Fcc_SORT nicht verwendet werden |
| R523 | List-Index außerhalb der Grenzen |
| R524 | Speichergrenze für List überschritten |
| R525 | Map nicht initialisiert |
| R526 | Schlüssel nicht in Map vorhanden: %.255s |
| R527 | Speichergrenze für Map überschritten |
| R528 | Sammlung während FOREACH geändert |
