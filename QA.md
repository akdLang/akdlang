# Quality assurance

The [contribution policy](CONTRIBUTING.md) governs all changes, including documentation. Each new revision must pass the current quality gate; historical reports do not establish the result of a new revision.

## Run locally

From the root of a source checkout with the development dependencies installed:

```bash
./build.sh
./testar-regressao.sh
./testar-completo.sh
./testar-ferramentas.sh
./testar-memoria.sh
./testar-memoria-sanitizada.sh
```

## Native testing with AKQUALY

```bash
python3 qa/test-akqualy.py ./akdlangc
AKDLANG_GC_STRESS=1 python3 qa/test-akqualy.py ./akdlangc
./akdlang exec examples/quality/akqualy.akdl
```

The Python runner validates the library; the example itself is written in akdLang. [Library contract](docs/libraries/AKQUALY.md) · [Test documentation](docs/tests/AKQUALY.md).

## Evidence

- [Test catalog](docs/tests/README.md): scenarios and traceability
- [CI workflow](.github/workflows/qualidade.yml): builds from source, runs the campaign and compares coverage against the base revision
- [Historical alpha reports and logs](docs/archive/qa/README.md): preserved records
- [GitHub Actions](https://github.com/akdLang/akdlang/actions): results and evidence by revision

## Namespace regression gate (NS-01)

See [the experimental namespace contract](docs/NAMESPACE-01.md).

```bash
python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces
AKDLANG_GC_STRESS=1 python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces-stress
node qa/test-namespaces-editor.js
```

The focused namespace gate is additive to the historical suite and coverage
measurement. It does not replace any existing scenario.

## Servers used by the tests

```bash
python3 qa/test-servidores.py
```

The database and network cases start real servers. Each one has up to three
attempts, with a new folder and port, and every failed attempt is printed with
its reason. This runner checks that start with fake servers. Additive.

## Nesting limit of the compiler

```bash
python3 qa/test-nesting.py ./akdlangc
```

Additive, like the namespace gate. [Contract and cases](docs/tests/aninhamento.md).

## Local reproduction of the pull request job

On Linux x86-64 with Docker, run `.github/qa/local.sh BASE /tmp/akd-evidence`
from the checkout. BASE must resolve to a local commit and the destination
must be new. Commit changes first. The job compares BASE and HEAD using
Git archives, just like Actions. Use a checkout readable by container UID
1000. The Ubuntu 24.04 image uses the MongoDB digest from the workflow.
Package versions may drift with Ubuntu updates. Network access is required
to build the image. Tests run on loopback only. Logs and checksums are
copied out even on a failed campaign. Check the exit status before using
the results. This command does not publish anything.

The legacy akadec reports are in qa-results/coverage-akadec-historical.
Current coverage is generated in the ignored qa-results/coverage directory.
The summary records revision, gcov version and whether the measured tests
passed. The overall job can still fail at later stages.

## Compiler timing comparison

Run `python3 qa/benchmark-compiler.py BASE_BINARY NEW_BINARY > times.json`
on two optimized builds on an idle host. Use distinct paths. Each mode
(check, check-all with error recovery, and ELF generation) uses 100, 1000, 5000 and 10000 integer additions.
One warm-up pair is discarded. The next 11 pairs alternate order. The default
alert requires both a median increase above 20% and at least 9 pairs above
the same threshold. Use --limit to change the percentage and --fail to exit
with code 1 on alerts. A command failure invalidates the run. A same-build
comparison checks noise. A wrapper adding a delay checks alert detection.
The QA job rebuilds BASE and saves benchmark.json and benchmark.log in
the evidence bundle. Timing alerts generate a workflow warning for review.
Build or measurement errors fail the job. The optional --fail mode is for
controlled runs on idle hosts.

### VFS and sanitizer checks

On Docker hosts using the VFS storage driver use
`AKD_QA_TMPFS=1 .github/qa/local.sh BASE /tmp/akd-evidence`.
The runner extracts only mongod from the pinned image and installs the same
Ubuntu package list directly in a disposable container. Allow 4 GiB of
temporary memory for /tmp plus room for the build processes and APT.
The container disconnects from the bridge before testing. A package install
failure stops the run. Both modes run as ubuntu and copy the evidence before
container cleanup. Use a regular checkout with its own .git directory.

The sanitizer script first checks the runtime's shared library alternatives
with `python3 qa/check-native-deps.py`. Missing components stop the campaign
with code 2 and diagnostics listing Ubuntu packages. With all components
installed the full suite runs. The HTTP failure fixture supplies a fixed
message for curl code 7 to check exact fallback propagation independently
of libcurl wording. An explicit error buffer must still take precedence.

In tmpfs mode set AKD_QA_MONGOD_CACHE to a previously extracted mongod
when disk space is limited. The runner checks both the workflow image pin
and the binary SHA-256 before starting Docker. Omit this variable to extract
the binary directly from the workflow image.
