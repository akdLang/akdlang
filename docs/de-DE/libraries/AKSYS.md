# AKSYS

[🇺🇸 English](../../en/libraries/AKSYS.md) · [🇧🇷 Português (Brasil)](../../libraries/AKSYS.md) · [🇪🇸 Español](../../es-ES/libraries/AKSYS.md) · [🇫🇷 Français](../../fr-FR/libraries/AKSYS.md) · [🇩🇪 Deutsch](AKSYS.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKSYS.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKSYS.md)

System- und Prozessinformationen.

- Keine Funktion führt ein anderes Programm aus. `SETENV` und `CHDIR` ändern nur den Prozess.
- `ARG(0)` ist das erste Argument. Der Programmname zählt nicht: Verwenden Sie `PROGRAMPATH`.
- `ENV` einer fehlenden Variable gibt leeren Text zurück. `HASENV` unterscheidet fehlende von leeren Variablen.
- Arbeitsspeicher und Datenträger werden in Bytes angegeben, `UPTIME` in Sekunden und `CPUTIME` in Prozessorsekunden.
- In einem Container werden die Werte des Systems angegeben, nicht die Limits des Containers.

**Fehler.** Argument außerhalb der Grenzen und ungültiger Variablenname. Andere Fehler stehen in `SYSERR`.

[Ausführbares Beispiel](../../../examples/libraries/aksys.akdl) · [Alle Bibliotheken](../libraries.md)

## Funktionen

| Funktion | Rückgabewert | Beschreibung |
|---|---|---|
| `Fcc_OSNAME()` | Str | Name des Betriebssystems |
| `Fcc_OSVERSION()` | Str | Version des Kernels |
| `Fcc_OSARCH()` | Str | Architektur des Rechners |
| `Fcc_HOSTNAME()` | Str | Name des Rechners |
| `Fcc_CPUCOUNT()` | Int | Aktive Prozessoren |
| `Fcc_PAGESIZE()` | Int | Bytes einer Speicherseite |
| `Fcc_MEMTOTAL()` | Int | Arbeitsspeicher des Rechners in Bytes |
| `Fcc_MEMFREE()` | Int | Verfügbarer Arbeitsspeicher in Bytes |
| `Fcc_MEMUSED()` | Int | Speicher des Programms in Bytes |
| `Fcc_DISKFREE(Str Caminho)` | Int | Freie Bytes auf dem Datenträger des Pfads oder -1 |
| `Fcc_UPTIME()` | Int | Sekunden seit dem Start des Rechners |
| `Fcc_CPUTIME()` | Double | Vom Programm verbrauchte Prozessorsekunden |
| `Fcc_PID()` | Int | Nummer des Prozesses |
| `Fcc_PARENTPID()` | Int | Nummer des Elternprozesses |
| `Fcc_USERID()` | Int | Nummer des Benutzers |
| `Fcc_PROGRAMPATH()` | Str | Pfad des Programms |
| `Fcc_ARGCOUNT()` | Int | Anzahl der Argumente ohne den Programmnamen |
| `Fcc_ARG(Int Indice)` | Str | Argument an der Position, ab 0 |
| `Fcc_HASENV(Str Nome)` | Bool | Gibt an, ob die Umgebungsvariable existiert |
| `Fcc_ENV(Str Nome)` | Str | Umgebungsvariable oder leerer Text |
| `Fcc_SETENV(Str Nome, Str Valor)` | Bool | Ändert die Variable nur in diesem Programm |
| `Fcc_CWD()` | Str | Aktueller Ordner |
| `Fcc_CHDIR(Str Caminho)` | Bool | Wechselt den aktuellen Ordner |
| `Fcc_SYSERR()` | Str | Grund des letzten Fehlers |
