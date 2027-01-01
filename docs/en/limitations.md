# Known limitations

[🇺🇸 English](../en/limitations.md) · [🇧🇷 Português (Brasil)](../pt-BR/limitations.md) · [🇪🇸 Español](../es-ES/limitations.md) · [🇫🇷 Français](../fr-FR/limitations.md) · [🇩🇪 Deutsch](../de-DE/limitations.md) · [🇯🇵 日本語](../ja-JP/limitations.md) · [🇨🇳 简体中文](../zh-CN/limitations.md)

The latest published pre-release is [beta.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-beta.1). Do not use it in production.

**Source files**

- `.akdl` is the only supported source extension. Legacy `.akd` files must be renamed and imports updated.

**Language**

- Classes and interfaces support explicit access modifiers, references and arrays. Arrays as fields are not included: for a field that grows, use a [`List`](language.md#lists). Overloading of ordinary methods and constructors distinguishes argument counts, not different types with the same count. Interfaces do not inherit from other interfaces and have no default method bodies. See [classes](language.md#classes) and [objects](objects.md).
- Blocks, parentheses, signs, calls and chained methods can be nested up to 256 levels in total. A long `ELSE IF` chain or a long sum is not nesting. `NAMESPACE` blocks are counted apart, also up to 256 levels.

**Platform**

- Linux x86-64 only. The package was tested on Ubuntu 24.04.
- One thread. There is no guarantee of real time.
- The compiled programs are static, but the libraries that use SQLite, HTTP, images, cryptography or regular expressions need the packages of the system.
- `TRY` does not catch errors of the libraries, lack of memory or `ASSERT`: the program ends with code 2. There is no `FINALLY`.

**Sizes**

- `Matrix`, `Vector` and arrays with a literal size: 8192 elements. A spectrum has up to 4096 samples.
- Texts: 1 GiB in use at the same time. Matrices and vectors: the same.
- `AKDLANG_MEMORY`, an environment variable of the compiled program, changes these limits, in MiB: `AKDLANG_MEMORY=4096 ./program` gives 4 GiB to each group. The objects of the libraries have four times as much. One text has up to 1 GiB. Near the limit, a very large text or object can be refused even when there is memory that the program no longer uses and that was not released yet.
- `List`: 1 GiB of items, shared with arrays whose size is computed. `AKDLANG_MEMORY` changes this limit too. `Fcc_SORT` uses 16 more bytes for each item while it sorts, outside the limit.
- `Map`: shares the limit of `List`, with 40 bytes for each place. The places double when they run out, so the default limit holds 16,777,216 keys. Near the limit, a map still reuses the places of removed keys.
- `BigInt`, `BigRat` and `Complex`: 262144 objects at the same time. `BigInt`: 16384 bits.

**Numbers**

- `Double` has rounding, as in any language that uses IEEE 754. For exact money, use `Int` cents or `BigRat`.
- `Psh` shows a `Double` with up to 17 digits: 33.21 appears as 33.210000000000001. Use `Fcc_FMTFIXED` or `Fcc_DOUBLESTR`.
- `Fcc_BIGDECIMAL` rounds halves to the even digit.

**Libraries**

- AKODE has no method for stiff problems.
- AKASTRO has two bodies and elliptic orbits only. It is for study, not for navigation.
- AKNET serves one connection at a time. IPv6 was not tested on a real network.
- AKDB reads the whole result into memory, and Redis has no TLS.

**Tools**

- See the [limits of the debugger](debugging.md#limits).
- The translations have [not been reviewed by native speakers](languages.md#state-of-the-translations).
- If the repository is private, access is required to download packages. There is no PPA yet, and the files are not digitally signed.
