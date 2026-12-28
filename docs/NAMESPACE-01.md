# NS-01: Namespaces for functions (experimental, Standard Edition)

Namespaces separate function identities without changing their calling convention.
They are not classes, access modifiers, security boundaries, or library loaders.

```akdl
NAMESPACE STOCK ::
    Int Fcc_VALIDATE(Int $VR_QTY) ::
        ret $VR_QTY + 10;
    ::EFcc
::ENSPACE

NAMESPACE POS ::
    Int Fcc_VALIDATE(Int $VR_QTY) ::
        ret $VR_QTY * 10;
    ::EFcc
::ENSPACE

Int Fcc_MAIN() ::
    Psh >> STOCK::Fcc_VALIDATE(5) \L;
    Psh >> POS::Fcc_VALIDATE(5) \L;
    ret 0;
::EFcc
```

Expected output: 15 and 50 on separate lines.

## Rules

* Declare a namespace at module level (or inside another namespace) with
  `NAMESPACE NAME :: ... ::ENSPACE`. Names follow the existing named-type
  identifier convention and cannot be reserved words.
* The same function name is permitted in distinct namespaces, including the
  global scope. Duplicate fully qualified names are rejected, including across
  reopened blocks and modules.
* `A::B::Fcc_NAME(...)` names an absolute path. An unqualified function call
  inside a namespace searches the innermost scope, then its parents, then
  global functions and the native library catalog. Unqualified global calls
  cannot find namespaced functions.
* Namespaces may be reopened. Namespace roots cannot collide with global type
  names. `Fcc_MAIN` remains global.
* Source libraries imported with `IMPORT_LIB` keep existing module visibility:
  a qualified name does not bypass the direct-import requirement. Ordinary
  functions, recursion, VOID calls, REF parameters, FBACK and native-library
  numerical callback arguments use the same resolution rules.
* Existing programs without namespaces keep their original grammar and lookup.
* This stage does not declare classes, structures, enums, aliases, constants,
  callback types or native C bindings inside namespaces. Those features and
  native compiled-library exports need their own reviewed contract. Namespaced
  functions can use existing globally declared types.

## Reproduce

```bash
./build.sh
./akdlangc examples/namespaces/main.akdl -o /tmp/akd-namespaces-demo
/tmp/akd-namespaces-demo
python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces
AKDLANG_GC_STRESS=1 python3 qa/test-namespaces.py ./akdlangc --report qa-results/namespaces-stress
node qa/test-namespaces-editor.js
```

The three-file example prints 15, 50 and 65 on separate lines. The test
runner exercises positive and negative compiler cases, diagnostics in seven
languages, callback signatures and import visibility. It writes JSON and
JUnit XML containing actual results. The editor tests validate provider behavior
without starting VS Code; the syntax grammar is generated from the compiler
keyword catalog.

## Release gate

NS-01 is an additive feature for Standard Edition, backported without POO. Run all existing quality gates,
coverage comparison, memory checks, sanitizers, and namespace-specific tests
without removing or relaxing historical checks. Review NS-02 (namespaced
types and POO) and NS-03 (compiled libraries and full integration) separately.
No automatic merge or release is implied by passing the focused suite.

## Integration with classes

Functions inside a namespace may receive or return class instances and
accept bound methods as FBACK arguments. Classes stay at file scope.
A namespace root cannot reuse the name of a class. The integration tests
in qa/namespaces.py cover both a factory call chain and an instance method
that calls a qualified function.

The merged catalog keeps main's C305 and C306 for namespaces. The former
development-only constructor visibility and override diagnostics move
to C313 and C314. The historical POO-04 evidence keeps its original IDs.
