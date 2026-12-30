# AKDB

[🇺🇸 English](../../en/libraries/AKDB.md) · [🇧🇷 Português (Brasil)](../../libraries/AKDB.md) · [🇪🇸 Español](../../es-ES/libraries/AKDB.md) · [🇫🇷 Français](../../fr-FR/libraries/AKDB.md) · [🇩🇪 Deutsch](AKDB.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKDB.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKDB.md)

Zugriff auf SQLite, PostgreSQL, MySQL/MariaDB, MongoDB und Redis über die jeweiligen Datenbankclients. Kein Protokoll wurde neu implementiert.

| Datenbank | Name in `DBOPEN` | Verbindung | Komponente |
|---|---|---|---|
| SQLite | `sqlite` | Dateipfad oder `:memory:` | `libsqlite3.so.0` |
| PostgreSQL | `postgresql` | `host=... port=... user=... password=... dbname=...` und weitere Optionen von libpq wie `sslmode` | `libpq.so.5` |
| MySQL und MariaDB | `mysql` oder `mariadb` | `host port user password dbname socket sslca` | `libmariadb.so.3` |
| MongoDB | `mongodb` | `mongodb://servidor:porta/banco` | `libmongoc-1.0.so.0` |
| Redis | `redis` | `host port user password dbname` | `libhiredis.so` |

**Abfragen**

- SQL-Datenbanken verwenden `DBEXEC` und `DBQUERY`. Werte werden als Json-Array getrennt vom Befehl übergeben und niemals als SQL interpretiert. Der Platzhalter ist `?`, bei PostgreSQL `$1`, `$2`.
- Jeder Aufruf akzeptiert einen Befehl.
- MongoDB und Redis verwenden `DBCOMMAND`, das Json erhält und zurückgibt: `{"find":"produto","filter":{}}` oder `["SET","chave","valor"]`.
- `DBBEGIN`, `DBCOMMIT` und `DBROLLBACK` unterstützen alle fünf. MongoDB benötigt hierfür einen Replikatsatz.
- Dezimalzahlen aus der Datenbank kommen als Text in `DBTEXT` an, ohne Stellen zu verlieren. Binärdaten werden hexadezimal dargestellt.

**Fehler.** `DBOPEN` und `DBQUERY` geben `NULL` zurück, `DBEXEC` -1. `DBERR` nennt den Grund und wiederholt niemals den Verbindungstext. Das Zeitlimit in Millisekunden gilt für die Verbindung und jeden Befehl.

**Sicherheit**

- Schreiben Sie keine Passwörter in den Code. Lesen Sie sie mit `Fcc_ENV` aus AKSYS ein.
- Validiert mit dem MySQL Community Server 8.4 von Oracle: `qa/test-mysql.py` führt die Fälle der normalerweise MariaDB verwendenden Testsuite mit der Authentifizierung `caching_sha2_password` aus.
- MySQL verwendet TLS mit Zertifikatsprüfung nur, wenn `sslca` angegeben ist. Verwenden Sie bei PostgreSQL `sslmode=verify-full`, bei MongoDB `tls=true` in der Adresse.
- **Auf Redis wird ohne TLS zugegriffen.** Verwenden Sie Redis in einem vertrauenswürdigen lokalen Netzwerk.

**Grenzen.** Das gesamte Ergebnis verbleibt im Speicher, bis zu 256 MiB zusammen mit den übrigen Objekten. Zeilenweiser Zugriff, Verbindungspools und `BLOB` als Bytes sind für die Beta vorgesehen.

[Ausführbares Beispiel](../../../examples/libraries/akdb.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_DBOPEN(Str Banco, Str Conexao, Int Milissegundos)` | Database | Öffnet sqlite, postgresql, mysql, mariadb, mongodb oder redis. NULL bei Fehler |
| `Fcc_DBCLOSE(Database Banco)` | Void | Schließt die Verbindung und macht die offene Transaktion rückgängig |
| `Fcc_DBAVAILABLE(Str Banco)` | Bool | Gibt an, ob der Datenbankclient installiert ist |
| `Fcc_DBERR()` | Str | Grund des letzten Fehlers |
| `Fcc_DBEXEC(Database Banco, Str Sql, Json Parametros)` | Int | Führt einen SQL-Befehl aus und gibt die Anzahl der geänderten Zeilen oder -1 zurück |
| `Fcc_DBQUERY(Database Banco, Str Sql, Json Parametros)` | DbResult | Führt eine SQL-Abfrage aus oder liefert NULL |
| `Fcc_DBCOMMAND(Database Banco, Json Comando)` | Json | MongoDB-Befehl als Objekt oder Redis-Befehl als Array oder NULL bei Fehler |
| `Fcc_DBBEGIN(Database Banco)` | Bool | Beginnt eine Transaktion |
| `Fcc_DBCOMMIT(Database Banco)` | Bool | Bestätigt die Transaktion |
| `Fcc_DBROLLBACK(Database Banco)` | Bool | Macht die Transaktion rückgängig |
| `Fcc_DBROWS(DbResult Resultado)` | Int | Anzahl der Zeilen |
| `Fcc_DBCOLS(DbResult Resultado)` | Int | Anzahl der Spalten |
| `Fcc_DBCOLNAME(DbResult Resultado, Int Coluna)` | Str | Name der Spalte |
| `Fcc_DBCOLUMN(DbResult Resultado, Str Nome)` | Int | Position der Spalte mit dem Namen oder -1 |
| `Fcc_DBISNULL(DbResult Resultado, Int Linha, Int Coluna)` | Bool | Gibt an, ob die Zelle NULL ist |
| `Fcc_DBTEXT(DbResult Resultado, Int Linha, Int Coluna)` | Str | Zelle als Text |
| `Fcc_DBINT(DbResult Resultado, Int Linha, Int Coluna)` | Int | Ganzzahlige Zelle |
| `Fcc_DBDOUBLE(DbResult Resultado, Int Linha, Int Coluna)` | Double | Numerische Zelle |
| `Fcc_DBJSON(DbResult Resultado)` | Json | Array mit einem Objekt je Zeile |
