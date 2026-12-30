# 类与实例方法回调

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

使用[示例](../../examples/oop/callback.akdl)了解如何通过具有指定类型的函数参数调用实例方法。该示例输出 42。

使用 `CLASS` 和 `::ECLASS` 声明类，使用 `NEW` 创建实例，在方法内部通过 `this` 访问字段。使用 `PRIVATE` 声明内部字段，使用 `PUBLIC` 声明调用者可以访问的操作。派生类使用 `EXTENDS`，并可通过 `OVRD` 重写 `VIRT` 方法。接口使用 `INTF` 和 `::EINTF`。类使用 `IMPL` 声明其实现的接口合同。

将 `$VR_A.Fcc_APLICAR` 传递给兼容的 `FBACK` 参数。接收者必须可访问且非空。动态分派选择实际实现。调用该参数或将其转发时，相关对象保持存活，直到外层调用返回。该参数不得逃逸到字段或返回值中。静态方法和独立函数仍然有效。重载以参数个数区分。

参阅 [SQLite 应用程序](../../examples/oop/cadastro.akdl) 和[性能与垃圾回收测量（原文）](../POO-15-18.md)。
