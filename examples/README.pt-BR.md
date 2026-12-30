# Exemplos

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Execute estes comandos na raiz do repositório usando um compilador recém-compilado (`./build.sh`), ou substitua `./akdlang` pelo comando instalado.

| Tema | Exemplo |
|---|---|
| Instruções básicas e aritmética | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Fluxo de controle e arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Tipos e estruturas | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Classes com atributos públicos | [oop/pessoa.akdl](oop/pessoa.akdl) |
| Objetos: `NEW`, referências compartilhadas e `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| Métodos, `this` e construtores | [oop/metodos.akdl](oop/metodos.akdl) |
| Herança: `EXTENDS` e `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| Polimorfismo: `VIRT`, `OVRD`, `ABSTRACT` e `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| Referências e callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Métodos numéricos | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Exemplos das bibliotecas padrão | [libraries/](libraries/) |
| Módulos e bibliotecas próprias | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [arquivos de módulos](modules/) |
| Qualidade e testes | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

O exemplo AKQUALY grava relatórios JSON e JUnit. Para projetos maiores, consulte o [contrato da AKQUALY](../docs/libraries/AKQUALY.md) e as [aplicações completas](../applications/README.pt-BR.md).
