# Classes and instance callbacks

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

Use [the example](../../examples/oop/callback.akdl) to call an instance
method through a typed function parameter. It prints 42.

Declare a class with `CLASS` and `::ECLASS`, create an instance with
`NEW`, and access its fields through `this` inside methods. Use `PRIVATE`
for internal fields and `PUBLIC` for operations available to callers.
A derived class uses `EXTENDS` and can override a `VIRT` method with
`OVRD`. An interface uses `INTF` and `::EINTF`. Classes declare
their contracts with `IMPL`.

Pass `$VR_A.Fcc_APLICAR` to a compatible `FBACK` parameter. The receiver
must be accessible and non-null. Dynamic dispatch selects its actual
implementation. Calling or forwarding the parameter keeps that object
alive until the enclosing call returns. The parameter cannot escape
into a field or a return value. Static methods and standalone functions
remain valid. Overloads differ by argument count.

See the [SQLite application](../../examples/oop/cadastro.akdl) and
[performance and GC measurements](../POO-15-18.md).
