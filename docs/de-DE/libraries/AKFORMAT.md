# AKFORMAT

[🇺🇸 English](../../en/libraries/AKFORMAT.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFORMAT.md) · [🇪🇸 Español](../../es-ES/libraries/AKFORMAT.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFORMAT.md) · [🇩🇪 Deutsch](AKFORMAT.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFORMAT.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFORMAT.md)

Zahlen und Texte zur Anzeige.

- Trennzeichen werden immer angegeben. Die Systemsprache spielt keine Rolle.
- `FMTMONEY` erhält den Wert als Int in Cent und ist deshalb exakt.
- Rundung bei halbem Abstand erfolgt wie bei `printf` anhand des exakten Binärwerts: 2,675 mit zwei Nachkommastellen ergibt 2.67, weil der Double-Wert unter 2,675 liegt.
- `PADLEFT`, `PADRIGHT` und `CENTER` zählen Zeichen und kürzen den Text niemals.
- `ZEROFILL` zählt nur die Ziffern, ohne Vorzeichen.

**Fehler.** Mehr als 100 Nachkommastellen, negative Breite oder Füllzeichen aus mehr als einem Zeichen.

[Ausführbares Beispiel](../../../examples/libraries/akformat.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_FMTFIXED(Double Valor, Int Casas)` | Str | Zahl mit festen Nachkommastellen |
| `Fcc_FMTSCI(Double Valor, Int Casas)` | Str | Wissenschaftliche Notation |
| `Fcc_FMTINT(Int Valor, Str Milhar)` | Str | Int mit Tausendertrennzeichen |
| `Fcc_FMTNUM(Double Valor, Int Casas, Str Decimal, Str Milhar)` | Str | Zahl mit den angegebenen Trennzeichen |
| `Fcc_FMTPERCENT(Double Fracao, Int Casas)` | Str | Prozentwert: 0.125 mit 1 Stelle ergibt 12.5% |
| `Fcc_FMTMONEY(Int Centavos, Str Simbolo, Str Decimal, Str Milhar)` | Str | Exakter Geldbetrag in Cent |
| `Fcc_PADLEFT(Str Texto, Int Largura, Str Caractere)` | Str | Rechtsbündig, füllt den Anfang auf |
| `Fcc_PADRIGHT(Str Texto, Int Largura, Str Caractere)` | Str | Linksbündig, füllt das Ende auf |
| `Fcc_CENTER(Str Texto, Int Largura, Str Caractere)` | Str | Zentriert den Text |
| `Fcc_ZEROFILL(Int Valor, Int Digitos)` | Str | Int mit führenden Nullen |
