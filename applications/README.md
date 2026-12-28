# Applied demonstrations

Nine complete programs demonstrate akdLang rather than production-ready products. Their business and numerical logic is written in akdLang; Python is used only by the independent test runner.

| Application | Functionality | Libraries |
|---|---|---|
| [Orbital](orbital/orbital.akdl) | Two-body satellite orbit validated against Kepler's solution | AKODE, AKASTRO |
| [Circuits](circuits/circuitos.akdl) | Voltages, currents and capacitor charging | AKSOLVER, AKCSV |
| [Customers](customers/cadastro.akdl) | SQLite create/list/update/delete and atomic transfers | AKDB, AKJSON |
| [Finance](finance/financeira.akdl) | Interest, Price, SAC and IRR with exact money | AKMAG |
| [REST client](rest-client/rest.akdl) | Tasks on an HTTP JSON server | AKNET, AKJSON |
| [Images](images/imagens.akdl) | Filters, crop, rotate and convert | AKPIXEL |
| [Signals](signals/sinais.akdl) | Measurements, dominant frequencies and low-pass filtering | AKFFT, AKSIGNAL |
| [Reports](reports/relatorio.akdl) | Aggregate a CSV and write Markdown | AKCSV, AKSTAT |
| [Custom library](custom-library/boletim.akdl) | Report card using an akdLang LIB | IMPORT_LIB |

## Run from the repository root

```bash
./build.sh
./akdlang applications/orbital/orbital.akdl -o /tmp/orbital-app
/tmp/orbital-app terra 400 35786 200 /tmp/orbit.csv
python3 applications/test.py ./akdlangc
```

The orbital example gives a period of 634.675 minutes and periapsis speed of 10071.94 m/s. It assumes two bodies without drag or perturbations. Exit 0 means success, 1 an expected input error, 3 an orbital consistency error. Other applications print usage when arguments are missing.

Existing demonstration command arguments, example data and expected output are retained as compatibility fixtures (some strings are Portuguese). For the exact per-application command syntax, see the usage printed by the source program or the [original application guide](https://github.com/thiagoalanjs/akdlang/blob/01937681643f8cd412b281c0820162e25902d906/aplicacoes/README.md). The runner independently derives results from formulas, Python decimal/statistics/sqlite3 or a PNG reader, not previous program output. The REST runner starts a local test server, not a live external service.
