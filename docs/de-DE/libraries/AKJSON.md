# AKJSON

[🇺🇸 English](../../en/libraries/AKJSON.md) · [🇧🇷 Português (Brasil)](../../libraries/AKJSON.md) · [🇪🇸 Español](../../es-ES/libraries/AKJSON.md) · [🇫🇷 Français](../../fr-FR/libraries/AKJSON.md) · [🇩🇪 Deutsch](AKJSON.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKJSON.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKJSON.md)

JSON gemäß RFC 8259.

- `JSONPARSE` und `JSONREAD` geben bei Fehlern `NULL` zurück; `JSONERR` nennt Zeile und Grund.
- Ein `Json` besitzt seinen gesamten Inhalt. Beim Lesen eines Teils oder Einfügen eines Wertes wird eine Kopie angelegt, deren Änderung das Dokument daher unverändert lässt.
- Eine ganze Zahl, die in Int passt, bleibt exakt. Eine größere ganze Zahl wird zu Double.
- Die Reihenfolge der Eigenschaften bleibt erhalten. Ein wiederholter Name erhält den letzten Wert.
- `JSONFIND` verwendet Pfade nach RFC 6901, etwa `/itens/0/nome`.

**Grenzen.** 256 Ebenen Verschachtelungstiefe und insgesamt 256 MiB für alle Bibliotheksobjekte.

**Fehler.** Lesen eines Wertes mit einer Funktion für einen anderen Typ. `JSONTYPE` gibt den Typ vorab an.

[Ausführbares Beispiel](../../../examples/libraries/akjson.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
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
