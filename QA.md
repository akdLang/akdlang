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
- [GitHub Actions](https://github.com/thiagoalanjs/akdlang/actions): results and evidence by revision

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
