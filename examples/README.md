# Examples

Run these commands from the repository root using a freshly built compiler (`./build.sh`), or replace `./akdlangc` with your installed compiler.

| Topic | Example |
|---|---|
| Basic statements and arithmetic | [calculo.akd](calculo.akd), [fatorial.akd](fatorial.akd) |
| Control flow and arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Types and structures | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| References and callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Numerical methods | [matrizes.akd](matrizes.akd), [gauss-seidel.akd](gauss-seidel.akd), [lagrange.akd](lagrange.akd) |
| Standard library samples | [bibliotecas/](bibliotecas/) |
| Modules and custom libraries | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [module files](modulos/) |
| Quality and testing | [qualidade/akqualy.akdl](qualidade/akqualy.akdl) |

```bash
./akdlangc exec examples/fatorial.akd
./akdlangc examples/qualidade/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

The AKQUALY example writes JSON and JUnit reports. See the [AKQUALY contract](../docs/bibliotecas/AKQUALY.md) and the [complete applications](../aplicacoes/README.md) for larger projects.
