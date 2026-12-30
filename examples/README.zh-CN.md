# 示例

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

使用新构建的编译器（`./build.sh`）在仓库根目录执行以下命令，或将 `./akdlang` 替换为已安装的命令。

| 主题 | 示例 |
|---|---|
| 基本语句和算术 | [calculo.akdl](calculo.akdl), [fatorial.akdl](fatorial.akdl) |
| 控制流与数组 | [controle-fluxo.akdl](controle-fluxo.akdl), [arrays-dinamicos.akdl](arrays-dinamicos.akdl) |
| 类型与结构体 | [struct.akdl](struct.akdl), [live-struct.akdl](live-struct.akdl), [definition.akdl](definition.akdl) |
| 具有公开属性的类 | [oop/pessoa.akdl](oop/pessoa.akdl) |
| 对象：`NEW`、共享引用和 `NULL` | [oop/objetos.akdl](oop/objetos.akdl) |
| 方法、`this` 和构造函数 | [oop/metodos.akdl](oop/metodos.akdl) |
| 继承：`EXTENDS` 和 `SUPER` | [oop/heranca.akdl](oop/heranca.akdl) |
| 多态：`VIRT`、`OVRD`、`ABSTRACT` 和 `FINAL` | [oop/polimorfismo.akdl](oop/polimorfismo.akdl) |
| 引用与回调 | [ref.akdl](ref.akdl), [fback.akdl](fback.akdl) |
| 数值方法 | [matrizes.akdl](matrizes.akdl), [gauss-seidel.akdl](gauss-seidel.akdl), [lagrange.akdl](lagrange.akdl) |
| 标准库示例 | [libraries/](libraries/) |
| 模块和自定义库 | [import.akdl](import.akdl), [biblioteca.akdl](biblioteca.akdl), [模块文件](modules/) |
| 质量与测试 | [quality/akqualy.akdl](quality/akqualy.akdl) |

```bash
./akdlang exec examples/fatorial.akdl
./akdlang examples/quality/akqualy.akdl -o teste-akqualy
./teste-akqualy
```

AKQUALY 示例生成 JSON 和 JUnit 报告。更大型的项目请参阅 [AKQUALY 技术规范](../docs/zh-CN/libraries/AKQUALY.md)和[完整应用程序](../applications/README.zh-CN.md)。
