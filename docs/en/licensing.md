# Licensing

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang is under the [Apache License 2.0 with the LLVM exception](../../LICENSE), including the documentation and the examples. You may use, change and distribute it, also in commercial products. This page is a summary, not legal advice.

## Your programs

The code that you write is yours, under the licence that you choose. The executable also carries other parts, and they have conditions **when you give the program to someone**:

| Part inside the executable | Licence | What to do |
|---|---|---|
| Runtime of akdLang | Apache 2.0 with the LLVM exception | Nothing. The exception covers the parts that the compiler puts in your program |
| GNU C Library | LGPL 2.1 or later | Include the notice and the licence, and let the person use another version of the library |
| GNU MP library | LGPL 3 or later, or GPL 2 or later | The same |
| GCC runtime | GPL 3 with the runtime exception | Nothing |

A program that you only use yourself has none of these obligations. The texts are in [licenses](../../licenses).

The libraries for databases, HTTP, images, cryptography and regular expressions are not inside the executable. It loads them from the system.
