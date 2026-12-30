# AKFILE

[🇺🇸 English](../../en/libraries/AKFILE.md) · [🇧🇷 Português (Brasil)](../../libraries/AKFILE.md) · [🇪🇸 Español](../../es-ES/libraries/AKFILE.md) · [🇫🇷 Français](../../fr-FR/libraries/AKFILE.md) · [🇩🇪 Deutsch](AKFILE.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKFILE.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKFILE.md)

Erweiterung von AKFILE. Die früheren acht Funktionen bleiben unverändert.

- Bei einem Systemfehler werden `FALSE`, -1 oder `NULL` zurückgegeben; `FILEERR` nennt den Grund.
- `FILECOPY` und `FILEMOVE` ersetzen das Ziel erst, nachdem der gesamte Inhalt geschrieben wurde. `FILEMOVE` funktioniert auch über Datenträgergrenzen hinweg.
- `RMDIR` entfernt nur ein leeres Verzeichnis. Keine rekursive Entfernung.
- `READBYTES` und `WRITEBYTES` arbeiten mit `Int[]`, einem Byte pro Position, und akzeptieren NUL.
- `CHMOD` erhält die Zugriffsrechte als Int. Das Oktalliteral kann aus `Fcc_PARSEINT("644", 8)` stammen.

**Fehler.** Ungültiger Öffnungsmodus, Byte außerhalb von 0 bis 255 und negative Position.

[Ausführbares Beispiel](../../../examples/libraries/akfile.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_OPEN(Str, Str)` | File | File; NULL bei Fehler; Modi r (lesen), w (leeren und schreiben), a (anhängen) |
| `Fcc_CLOSE(File)` | Int | Int 1 bei erfolgreichem Schließen, 0 bei einem Fehler |
| `Fcc_READ(File)` | Str | Str mit dem restlichen Text, Zeilenumbrüche bleiben erhalten |
| `Fcc_WRITE(File, Str)` | Int | Int Anzahl der geschriebenen Bytes; fügt keinen Zeilenumbruch an |
| `Fcc_EOF(File)` | Int | Int 1 am Ende, sonst 0 (liest voraus) |
| `Fcc_DELETE(Str)` | Int | Int 1, wenn die Datei gelöscht wurde, sonst 0; löscht keine Ordner |
| `Fcc_EXISTS(Str)` | Int | Int 1, wenn die reguläre Datei existiert, sonst 0 |
| `Fcc_READLINE(File, Str (variável))` | Int | Int 1, wenn eine (auch leere) Zeile gelesen wurde, 0 bei EOF; aktualisiert die Str-Variable; entfernt LF und CR am Ende |
| `Fcc_FILEERR()` | Str | Grund des letzten AKFILE-Fehlers |
| `Fcc_FILESIZE(Str Caminho)` | Int | Größe in Bytes oder -1 |
| `Fcc_FILETIME(Str Caminho)` | Int | Zeitpunkt der letzten Änderung oder -1 |
| `Fcc_FILEMODE(Str Caminho)` | Int | Berechtigungsbits oder -1 |
| `Fcc_CHMOD(Str Caminho, Int Modo)` | Bool | Ändert die Berechtigungen |
| `Fcc_CANREAD(Str Caminho)` | Bool | Gibt an, ob der Pfad lesbar ist |
| `Fcc_CANWRITE(Str Caminho)` | Bool | Gibt an, ob der Pfad änderbar ist |
| `Fcc_FILECOPY(Str Origem, Str Destino)` | Bool | Kopiert eine Datei und ersetzt das Ziel |
| `Fcc_FILEMOVE(Str Origem, Str Destino)` | Bool | Verschiebt eine Datei, auch zwischen Datenträgern |
| `Fcc_RENAME(Str Antigo, Str Novo)` | Bool | Benennt eine Datei oder einen Ordner um |
| `Fcc_ISDIR(Str Caminho)` | Bool | Gibt an, ob der Pfad ein Ordner ist |
| `Fcc_MKDIR(Str Caminho)` | Bool | Erstellt einen Ordner |
| `Fcc_RMDIR(Str Caminho)` | Bool | Entfernt einen leeren Ordner |
| `Fcc_DIRLIST(Str Caminho)` | StrList | Sortierte Namen im Ordner oder NULL. Der Typ StrList stammt aus AKSTR |
| `Fcc_FILEOPEN(Str Caminho, Str Modo)` | File | Öffnet mit r, w, a, r+, w+ oder a+. NULL bei Fehler |
| `Fcc_READBYTES(File Arquivo, Int[] Bytes)` | Int | Liest, bis das Int-Array voll ist. Liefert die Anzahl, 0 am Ende oder -1 |
| `Fcc_WRITEBYTES(File Arquivo, Int[] Bytes, Int Quantidade)` | Int | Schreibt die ersten Bytes des Int-Arrays oder liefert -1 |
| `Fcc_SEEK(File Arquivo, Int Posicao)` | Bool | Springt zur Byteposition |
| `Fcc_TELL(File Arquivo)` | Int | Aktuelle Byteposition oder -1 |
| `Fcc_FLUSH(File Arquivo)` | Bool | Übergibt ausstehende Daten an das System |
