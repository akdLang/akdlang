# Examples

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Run these commands from the repository root using a freshly built compiler (`./build.sh`), or replace `./akdlang` with your installed command.

| Topic | Example |
|---|---|
| Basic statements and arithmetic | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Control flow and arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Maps: `Map<Key, Value>` and `FOREACH` | [collections/mapas.akdl](collections/mapas.akdl) |
| Error handling: `TRY`, `CATCH` and `THROW` | [errors/erros.akdl](errors/erros.akdl) |
| Lists: `List<Type>`, sorting and comparison | [collections/listas.akdl](collections/listas.akdl) |
| Types and structures | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Classes with public attributes | [oop/pessoa.akdl](oop/pessoa.akdl) |
| Objects: `NEW`, shared references and `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| Methods, `this` and constructors | [oop/metodos.akdl](oop/metodos.akdl) |
| Inheritance: `EXTENDS` and `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| Polymorphism: `VIRT`, `OVRD`, `ABSTRACT` and `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| References and callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Numerical methods | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Standard library samples | [libraries/](libraries/) |
| Modules and custom libraries | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [module files](modules/) |
| Quality and testing | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

The AKQUALY example writes JSON and JUnit reports. See the [AKQUALY contract](../docs/en/libraries/AKQUALY.md) and the [complete applications](../applications/README.md) for larger projects.
