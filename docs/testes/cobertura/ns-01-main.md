# NS-01 Standard Edition: main-specific coverage investigation

## Evidence (not an approval of a remaining decrease)

Base: `482866dc792001a169641b7d12d21be81fe5688b` (main, before POO).
Candidate: `c8ed452a49cb557a47aec098ef3de916cc166d8a` (PR #96).
Integration test revision: `92367b8ac799dbb7bc0391e27e96e86f4783a6f7`.
[CI run 52186228888](https://github.com/thiagoalanjs/akdlang/actions/runs/52186228888);
[original evidence archive](https://github.com/thiagoalanjs/akdlang/actions/runs/52186228888/artifacts/18007225910).
All 123 entries in its SHA256SUMS passed checksum verification.

| Gate metric (literal key) | main | NS-01 | Delta (pp) |
| --- | ---: | ---: | ---: |
| akdlangc.cpp linhas | 100.00% (1674/1674) | 99.94% (1760/1761) | -0.06 |
| akdlangc.cpp branches | 79.51% (6798/8550) | 79.26% (6981/8808) | -0.25 |
| runtime.c linhas | 99.38% | 99.38% | 0.00 |
| runtime.c branches | 97.09% | 97.09% | 0.00 |

These are the actual gate metrics from `comparacao.json` and
`cobertura-{base,pr}/resumo.json`, not develop metrics. The independent
per-file `arquivos.txt` counters report 1628/1628 -> 1714/1715 executable
source lines and 5868/6112 -> 6043/6305 non-throw branches; the two line
count methods have different denominators.

Regressions 41/41, extended 8581/8581, memory 63/63, editor 173/173,
sanitizers 120/120 (8978 mandatory checks), plus GC stress,
NS-01 74/74 normal and 74/74 stress, namespace editor 8/8 and clean Ubuntu
24.04 package job passed. The gate failed solely because coverage decreased
without an investigation record. Test results alone do not authorize merge.

## Findings and follow-up

* Instrumented paths grew by 258 branches, with 183 more branches taken
  and 175 more non-throw branches taken. Thus the percentage fell even
  though absolute covered paths increased. This does not establish that
  all historical paths remain covered; the original comparison remains
  the reference.
* The only unexecuted compiler line in `cobertura-pr/depois.gcov` is
  line 409, the closing brace of `functionRefName`. Its function was
  called 4,878 times and returned 100%; the missing generated cleanup
  call is on the exception path during C++ string construction or
  concatenation (see lines 404-409 and gcov throw counters). Ordinary
  akdLang source is not expected to induce host allocation failure. This
  is not a claim of tested allocation-failure recovery.
* The report showed genuine untested paths for the unqualified
  namespace-local VOID call (line 1242) and identifier validation
  (line 392). Added seven cases covering local VOID as statement and
  rejection as value, malformed qualifier and separator, unknown
  qualified namespace, invalid declaration and rejection of CLASS.
* Bounds checks and cross-module transitions remain intact; no deliberate
  corruption of token streams or simulated host OOM is used as an excuse
  to inflate the gate. This backport must not enable POO.
* The compiled candidate was rebuilt on Linux. Expanded NS-01 passed
  81/81 normal and 81/81 with AKDLANG_GC_STRESS=1 locally. No compiler,
  runtime, coverage flags, threshold, validator, or historical test
  identities are changed by these supplementary tests. The new full
  CI run must remeasure coverage; any remaining drop is subject to
  explicit technical review and approval.

Reproduce:
```bash
./build.sh
python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces
AKDLANG_GC_STRESS=1 python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces-stress
```
