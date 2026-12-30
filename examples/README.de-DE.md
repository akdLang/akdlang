# Beispiele

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

Führen Sie diese Befehle im Stammverzeichnis des Repositorys mit einem frisch erstellten Compiler (`./build.sh`) aus, oder ersetzen Sie `./akdlang` durch den installierten Befehl.

| Thema | Beispiel |
|---|---|
| Grundlegende Anweisungen und Arithmetik | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| Kontrollfluss und Arrays | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| Typen und Strukturen | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| Klassen mit öffentlichen Attributen | [oop/pessoa.akdl](oop/pessoa.akdl) |
| Objekte: `NEW`, gemeinsame Referenzen und `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| Methoden, `this` und Konstruktoren | [oop/metodos.akdl](oop/metodos.akdl) |
| Vererbung: `EXTENDS` und `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| Polymorphie: `VIRT`, `OVRD`, `ABSTRACT` und `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| Referenzen und Callbacks | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| Numerische Methoden | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| Beispiele der Standardbibliotheken | [libraries/](libraries/) |
| Module und eigene Bibliotheken | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [Moduldateien](modules/) |
| Qualität und Tests | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

Das AKQUALY-Beispiel schreibt JSON- und JUnit-Berichte. Für größere Projekte siehe den [AKQUALY-Vertrag](../docs/de-DE/libraries/AKQUALY.md) und die [vollständigen Anwendungen](../applications/README.de-DE.md).
