# Examples

Run these commands from the repository root using a freshly built compiler (`./build.sh`), or replace `./akdlang` with your installed command.

| Topic | Example |
|---|---|
| Basic statements and arithmetic | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Control flow and arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Types and structures | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Classes with public attributes | [poo/pessoa.akdl](poo/pessoa.akdl) |
| Objects: `NEW`, shared references and `NULL` | [poo/objetos.akdl](poo/objetos.akdl) |
| Methods, `this` and constructors | [poo/metodos.akdl](poo/metodos.akdl) |
| Inheritance: `EXTENDS` and `SUPER` | [poo/heranca.akdl](poo/heranca.akdl) |
| Polymorphism: `VIRT`, `OVRD`, `ABSTRACT` and `FINAL` | [poo/polimorfismo.akdl](poo/polimorfismo.akdl) |
| References and callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Numerical methods | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Standard library samples | [bibliotecas/](bibliotecas/) |
| Modules and custom libraries | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [module files](modulos/) |
| Quality and testing | [qualidade/akqualy.akdl](qualidade/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/qualidade/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

The AKQUALY example writes JSON and JUnit reports. See the [AKQUALY contract](../docs/bibliotecas/AKQUALY.md) and the [complete applications](../aplicacoes/README.md) for larger projects.
