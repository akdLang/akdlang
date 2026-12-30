# AKCSV

[🇺🇸 English](../../en/libraries/AKCSV.md) · [🇧🇷 Português (Brasil)](../../libraries/AKCSV.md) · [🇪🇸 Español](../../es-ES/libraries/AKCSV.md) · [🇫🇷 Français](../../fr-FR/libraries/AKCSV.md) · [🇩🇪 Deutsch](AKCSV.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKCSV.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKCSV.md)

CSV gemäß RFC 4180, mit einem beliebigen einzelnen ASCII-Zeichen als Trennzeichen.

- Alle Zeilen besitzen dieselbe Anzahl Spalten. Abweichungen sind ein Fehler, mit Angabe der Zeilennummer.
- Die Kopfzeile ist optional und zählt nicht zu den Datenzeilen. `CSVCOLUMN` gibt die Position anhand des Namens zurück, andernfalls -1.
- `CSVSTR` und `CSVWRITE` setzen Anführungszeichen nur bei Bedarf.
- `CSVVECTOR` liefert eine numerische Spalte an AKSTAT und andere Bibliotheken. Ein Vector besitzt bis zu 8.192 Elemente.
- Der Text wird unverändert eingelesen. Zur Verwendung mit AKSTR muss er UTF-8 sein.

**Fehler.** Zelle außerhalb der Tabelle und nicht numerische Zelle bei `CSVINT`, `CSVDOUBLE` und `CSVVECTOR`.

[Ausführbares Beispiel](../../../examples/libraries/akcsv.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_CSVPARSE(Str Texto, Str Separador, Bool Cabecalho)` | Csv | Tabelle aus dem Text oder NULL, wenn ungültig |
| `Fcc_CSVREAD(Str Caminho, Str Separador, Bool Cabecalho)` | Csv | Liest eine Tabelle oder liefert NULL bei Fehler |
| `Fcc_CSVERR()` | Str | Zeile und Grund des letzten Fehlers |
| `Fcc_CSVNEW(Int Colunas)` | Csv | Leere Tabelle |
| `Fcc_CSVSTR(Csv Tabela, Str Separador)` | Str | CSV-Text, wo nötig mit Anführungszeichen |
| `Fcc_CSVWRITE(Csv Tabela, Str Caminho, Str Separador)` | Bool | Schreibt die Tabelle |
| `Fcc_CSVROWS(Csv Tabela)` | Int | Anzahl der Zeilen ohne Kopfzeile |
| `Fcc_CSVCOLS(Csv Tabela)` | Int | Anzahl der Spalten |
| `Fcc_CSVADDROW(Csv Tabela)` | Void | Fügt eine leere Zeile an |
| `Fcc_CSVCELL(Csv Tabela, Int Linha, Int Coluna)` | Str | Text der Zelle |
| `Fcc_CSVSETCELL(Csv Tabela, Int Linha, Int Coluna, Str Texto)` | Void | Ändert die Zelle |
| `Fcc_CSVHEADER(Csv Tabela, Int Coluna)` | Str | Name der Spalte |
| `Fcc_CSVSETHEADER(Csv Tabela, Int Coluna, Str Nome)` | Void | Ändert den Namen der Spalte |
| `Fcc_CSVCOLUMN(Csv Tabela, Str Nome)` | Int | Position der Spalte mit dem Namen oder -1 |
| `Fcc_CSVINT(Csv Tabela, Int Linha, Int Coluna)` | Int | Zelle als Int |
| `Fcc_CSVDOUBLE(Csv Tabela, Int Linha, Int Coluna)` | Double | Zelle als Double |
| `Fcc_CSVVECTOR(Csv Tabela, Int Coluna)` | Vector | Numerische Spalte als Vector, für AKSTAT |
