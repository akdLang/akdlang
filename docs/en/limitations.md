# Known limitations

The published version is an alpha pre-release. The project is in beta testing; do not use it in production.

**Source files**

- `.akdl` is the only supported source extension. Legacy `.akd` files must be renamed and imports updated.

**Language**

- [Object-oriented programming](objects.md) supports single inheritance, interfaces, access modifiers and fixed-size arrays of references. No multiple class inheritance, interface inheritance/default bodies, type-based overloading, array fields, resizable collections, escaping bound callbacks or runtime reflection. Constructors are public.
- [Namespaces](language.md#namespaces) currently group functions only, not types or compiled-library exports.
- Object and LIVE STRUCT storage shares a 64 MiB limit; resources require explicit closure.

**Platform**

- Linux x86-64 only. The package was tested on Ubuntu 24.04.
- One thread. There is no guarantee of real time.
- The compiled programs are static, but the libraries that use SQLite, HTTP, images, cryptography or regular expressions need the packages of the system.

**Sizes**

- `Matrix`, `Vector` and arrays with a literal size: 8192 elements. A spectrum has up to 4096 samples.
- Texts: 64 MiB in use at the same time. Matrices and vectors: the same.
- `BigInt`, `BigRat` and `Complex`: 8192 objects at the same time. `BigInt`: 16384 bits.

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
- The packages are only for people with access to the repository. There is no PPA yet, and the files are not signed.
