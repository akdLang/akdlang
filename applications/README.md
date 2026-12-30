# Real applications in akdLang

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Nine complete programs. All main application logic is in akdLang. Python is used only in `testar.py`, which compiles each program and checks its results.

```bash
akdlang orbital/orbital.akdl -o orbital-app
./orbital-app terra 400 35786 200 orbita.csv
```

All applications return exit code 0 on success, 1 for an anticipated error (with a message in the output), and usage information if required arguments are missing.

| Application | What it does | Main libraries |
|---|---|---|
| [orbital](orbital/orbital.akdl) | Satellite orbit, checked against the Kepler solution | AKODE, AKASTRO |
| [circuitos](circuits/circuitos.akdl) | Voltages, currents and capacitor charging over time | AKSOLVER, AKCSV |
| [cadastro](registration/cadastro.akdl) | SQLite customers: create, list, update, delete and transfer | AKDB, AKJSON |
| [financeira](finance/financeira.akdl) | Interest, Price and SAC amortization and IRR, with exact monetary amounts | AKMAG |
| [cliente-rest](rest-client/rest.akdl) | Tasks on an HTTP server using JSON | AKNET, AKJSON |
| [imagens](images/imagens.akdl) | Filters, cropping, rotation and format conversion | AKPIXEL |
| [sinais](signals/sinais.akdl) | Measurements, strongest frequencies and low-pass filtering | AKFFT, AKSIGNAL |
| [relatorios](reports/relatorio.akdl) | Groups a CSV and writes a Markdown table | AKCSV, AKSTAT |
| [biblioteca-propria](custom-library/boletim.akdl) | Grade report using a library written with `LIB` | `IMPORT_LIB` |

## Usage and expected results

**orbital**: `orbital CORPO PERIGEU_KM APOGEU_KM PASSOS [saida.csv]`. Bodies: mercurio, venus, terra, lua, marte, jupiter, saturno. With `terra 400 35786 200`, the period is 634.675 min and the perigee speed is 10,071.94 m/s. Exit code 3 if integration does not agree with Kepler. Two bodies, without drag or perturbations.

**circuitos**: `circuitos circuito.csv [tempo_s passos no]`. The file contains columns `tipo,a,b,valor`, with types R, C, V and I; node 0 is ground. `divisor.csv` yields 3.333333 V at node 2. `rc.csv 0.005 1000 2` shows capacitor charging. Limit: 40 unknowns.

**cadastro**: `cadastro banco.db criar NOME EMAIL CENTAVOS`, `listar [TRECHO]`, `alterar CODIGO NOME EMAIL CENTAVOS`, `transferir ORIGEM DESTINO CENTAVOS`, `excluir CODIGO`. The balance is an integer in cents. A transfer is a transaction: both accounts change or neither does.

**financeira**: `financeira juros|price|sac VALOR TAXA_POR_CENTO MESES`; `financeira tir FLUXO0 FLUXO1 ...`. Use a decimal point. `price 10000 1.5 6` yields a payment of R$1,755.25. A half-cent rounds up; the last payment adjusts the cents. This does not replace official contract calculations.

**cliente-rest**: `rest URL listar|criar TITULO|concluir CODIGO|excluir CODIGO`. The server must provide `/tarefas` and `/tarefas/CODIGO`, with `id`, `titulo` and `feita`. The token comes from `API_TOKEN` and is never displayed. Only reads are retried after transient failures. `testar.py` includes an example server.

**imagens**: `imagens entrada saida OPERACAO ...`; `imagens --teste saida`. PNG and JPEG. Operations are applied in the order provided: `cinza inverter bordas nitidez espelhar virar girar=1 brilho=20 contraste=1.2 limiar=128 desfocar=1.5 tamanho=48x32 recortar=X,Y,L,A`.

**sinais**: `sinais dados.csv COLUNA TAXA_HZ [CORTE_HZ filtrado.csv]`. 8 to 4096 samples. The filter has 101 coefficients and delays the signal by 50 samples.

**relatorios**: `relatorio dados.csv COLUNA_GRUPO COLUNA_VALOR saida.md [SEPARADOR]`. With `vendas.csv regiao valor`, there are three groups and the sum is 1,850.25. Up to 8192 rows.

**biblioteca-propria**: `boletim NOME NOTA1 NOTA2 NOTA3`. Weights are 2, 3 and 5. `boletim "maria DA silva" 7 8.5 9` gives average 8.45 and grade B. The library is [estatistica-escolar.akdl](custom-library/estatistica-escolar.akdl).

## Tests

```bash
python3 applications/testar.py
```

There are 145 checks. Expected values come from a formula, Python's `decimal`, `sqlite3` or `statistics`, or a custom PNG reader, never from a prior output of the program.
