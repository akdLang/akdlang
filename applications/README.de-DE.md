# Reale Anwendungen in akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Neun vollständige Programme. Die gesamte Hauptlogik der Anwendungen ist in akdLang geschrieben. Python kommt nur in `testar.py` zum Einsatz, das jedes Programm kompiliert und seine Ergebnisse prüft.

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

Alle Anwendungen geben bei Erfolg den Exitcode 0, bei einem erwarteten Fehler den Code 1 (mit einer Meldung in der Ausgabe) und bei fehlenden Argumenten einen Nutzungshinweis aus.

| Anwendung | Funktion | Hauptbibliotheken |
|---|---|---|
| [orbital](orbital/orbital.akdl) | Satellitenumlaufbahn, mit der Kepler-Lösung abgeglichen | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | Spannungen, Ströme und Kondensatorladung im Zeitverlauf | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | Kunden in SQLite: anlegen, auflisten, ändern, löschen und überweisen | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | Zinsen, Price- und SAC-Tilgung sowie interner Zinsfuß mit exakten Geldbeträgen | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | Aufgaben auf einem HTTP-Server mit JSON | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | Filter, Zuschneiden, Drehen und Formatkonvertierung | AKPIXEL |
| [sinais](signals/sinais.akdl) | Messwerte, stärkste Frequenzen und Tiefpassfilter | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | Gruppiert eine CSV-Datei und schreibt eine Markdown-Tabelle | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | Notenbericht mit einer unter Verwendung von `LIB` geschriebenen Bibliothek | `IMPORT_LIB` |

## Verwendung und erwartete Ergebnisse

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. Himmelskörper: mercurio, venus, terra, lua, marte, jupiter, saturno. Mit `terra 400 35786 200` beträgt die Umlaufzeit 634,675 min und die Geschwindigkeit im Perigäum 10.071,94 m/s. Code 3, wenn die Integration nicht mit Kepler übereinstimmt. Zwei Körper ohne Reibung und Störungen.

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. Die Datei enthält die Spalten `tipo,a,b,valor` mit den Typen R, C, V und I; Knoten 0 ist Masse. `divisor.csv` ergibt 3,333333 V an Knoten 2. `rc.csv 0.005 1000 2` zeigt den Ladevorgang des Kondensators. Höchstens 40 Unbekannte.

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. Der Kontostand ist eine ganze Zahl in Cent. Eine Überweisung ist eine Transaktion: Entweder werden beide Konten geändert oder keines.

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. Verwenden Sie einen Dezimalpunkt. `price 10000 1.5 6` ergibt eine Rate von 1.755,25 R$. Halbe Cent werden aufgerundet, die letzte Rate gleicht die Centbeträge aus. Dies ersetzt keine offizielle Vertragsberechnung.

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. Der Server muss `/tarefas` und `/tarefas/CODIGO` mit `id`, `titulo` und `feita` bereitstellen. Das Token stammt aus `API_TOKEN` und wird nie angezeigt. Bei vorübergehenden Fehlern werden nur Lesevorgänge wiederholt. `testar.py` enthält einen Beispielserver.

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG und JPEG. Die Operationen werden in der angegebenen Reihenfolge angewendet: `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. 8 bis 4096 Abtastwerte. Der Filter hat 101 Koeffizienten und verzögert das Signal um 50 Abtastwerte.

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. Mit `vendas.csv regiao valor` ergeben sich drei Gruppen und die Summe 1.850,25. Bis zu 8192 Zeilen.

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. Gewichte 2, 3 und 5. `boletim "maria DA silva" 7 8.5 9` ergibt den Durchschnitt 8,45 und die Note B. Die Bibliothek ist [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl).

## Tests

```bash
python3 applications/testar.py
```

145 Prüfungen. Der erwartete Wert stammt aus einer Formel, aus `decimal`, `sqlite3` oder `statistics` von Python oder aus einem eigenen PNG-Leser, niemals aus einer früheren Programmausgabe.
