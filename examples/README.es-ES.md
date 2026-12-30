# Ejemplos

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Ejecute estos comandos desde la raíz del repositorio con un compilador recién compilado (`./build.sh`), o sustituya `./akdlang` por el comando instalado.

| Tema | Ejemplo |
|---|---|
| Instrucciones básicas y aritmética | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Flujo de control y arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Tipos y estructuras | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Clases con atributos públicos | [oop/pessoa.akdl](oop/pessoa.akdl) |
| Objetos: `NEW`, referencias compartidas y `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| Métodos, `this` y constructores | [oop/metodos.akdl](oop/metodos.akdl) |
| Herencia: `EXTENDS` y `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| Polimorfismo: `VIRT`, `OVRD`, `ABSTRACT` y `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| Referencias y callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Métodos numéricos | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Ejemplos de las bibliotecas estándar | [libraries/](libraries/) |
| Módulos y bibliotecas propias | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [archivos de módulos](modules/) |
| Calidad y pruebas | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

El ejemplo de AKQUALY genera informes JSON y JUnit. Para proyectos mayores, consulte el [contrato de AKQUALY](../docs/es-ES/libraries/AKQUALY.md) y las [aplicaciones completas](../applications/README.es-ES.md).
