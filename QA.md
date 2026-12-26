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
./akdlangc exec examples/qualidade/akqualy.akdl
```

The Python runner validates the library; the example itself is written in akdLang. [Library contract](docs/bibliotecas/AKQUALY.md) · [Test documentation](docs/testes/AKQUALY.md).

## Evidence

- [Test catalog](docs/testes/README.md): scenarios and traceability
- [CI workflow](.github/workflows/qualidade.yml): builds from source, runs the campaign and compares coverage against the base revision
- [Historical alpha reports and logs](docs/archive/qa/README.md): preserved records
- [GitHub Actions](https://github.com/thiagoalanjs/akade-lang/actions): results and evidence by revision
