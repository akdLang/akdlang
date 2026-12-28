# Object-oriented programming

akdLang's first object model includes classes, encapsulation, single inheritance, dynamic dispatch, interfaces, fixed-size arrays of references, scientific fields, static members, safe runtime type checks, metadata and instance callbacks. For introductory runnable examples, see [classes](language.md#classes).

## Encapsulation and interfaces

```akdlang
INTF Measure ::
    Int Fcc_VALUE();
::EINTF

CLASS Counter IMPL Measure ::
    PRIVATE Int $VR_TOTAL;
    PUBLIC Counter(Int $VR_START) ::
        this.$VR_TOTAL = $VR_START;
    ::EFcc
    PUBLIC VOID Fcc_ADD(Int $VR_STEP) ::
        this.$VR_TOTAL += $VR_STEP;
    ::EFcc
    PUBLIC Int Fcc_VALUE() ::
        ret this.$VR_TOTAL;
    ::EFcc
::ECLASS

Int Fcc_MAIN() ::
    Counter $VR_C = NEW Counter(2);
    $VR_C.Fcc_ADD(3);
    Measure $VR_M = $VR_C;
    Psh >> $VR_M.Fcc_VALUE() \L;
    ret 0;
::EFcc
```
```output
5
```

| Access | Declaring class | Derived class | Other callers |
|---|---|---|---|
| PUBLIC | Yes | Yes | Yes |
| PROTECTED | Yes | Yes | No |
| PRIVATE | Yes | No | No |

Each member requires an explicit access modifier. Constructors are public. Access checks are based on the lexical class and the declaring class, including each segment of a member path and REF arguments. A derived class may access a protected member through a base reference. An authorized REF can expose a mutable value; visibility does not make the value immutable. Private methods cannot be virtual, abstract or overriding. Overrides may retain visibility or widen PROTECTED to PUBLIC.

Declare INTF before implementing classes; an interface has public signatures ending in semicolons, at least one method, and no fields, constructor or instances. A class declares interfaces with IMPL A, B after its optional EXTENDS base. Public implementations must match name, parameter types and return type. Interfaces cannot inherit from interfaces or provide default bodies. A reference to an interface preserves object identity; dispatch uses the actual concrete class.

## Arrays and scientific fields

Local one- or two-dimensional arrays and open-dimension parameters may contain class or interface references. Elements initially hold NULL. Assignments share the instance; derived or implementing instances are accepted, but an array parameter requires identical element type and dimensionality. Array sizes can be calculated at creation and cannot be resized. Array fields are not supported. Bounds are checked before member access. See [collection example](../../examples/oop/colecao.akdl).

Vector and Matrix fields use the $VT_ prefix; Complex, BigInt and BigRat use $VR_. Initialize fields before use. Assignments share the reference and the collector follows inherited and scientific fields. See [scientific fields example](../../examples/oop/ciencia.akdl).

## Static members and type checks

STATIC methods and fields and class CONST values are accessed by the declaring class: `Sequence.Fcc_NEXT()` or `Sequence.$VR_TOTAL`. Visibility still applies. Static methods have no this or SUPER and do not participate in virtual dispatch. Static fields are initialized once to zero or their declared literal; CONST requires a literal. The program supports up to 8192 static fields and constants. Static STRUCT, File and FBACK fields are not supported.

`$VR_A is B` checks the actual instance against a class or interface. `$VR_A as B` returns the same reference if compatible or NULL otherwise; NULL inputs give FALSE and NULL respectively. The left expression is evaluated once. The cost of these operations grows with the number of compatible concrete classes.

## Calls and callbacks

Ordinary methods and constructors can overload by argument count, not parameter types with equal arity. Virtual methods and interface contracts do not support overloading. A chain such as `NEW A(9).Fcc_SELF().Fcc_VALUE()` keeps intermediate references alive and checks NULL before each call. Direct field access on temporaries requires a variable.

Pass a compatible instance method as an FBACK argument without parentheses: `Fcc_EXECUTE($VR_A.Fcc_APPLY)`. Static methods can be passed as `A.Fcc_DOUBLE`. A NULL receiver is rejected at binding; dynamic dispatch selects the actual method. The receiver stays alive during the enclosing call and synchronous forwarding. Bound callbacks cannot be stored in fields or returned. Ordinary functions remain valid callbacks. [Executable callback example](../../examples/oop/callback.akdl) prints 42.

## Compile-time metadata

Use annotations such as `%<ENTITY>`, `%<TABLE("CUSTOMER")>` and `%<COLUMN(NAME="NAME", SIZE=150, NULLABLE=FALSE)>` before CLASS, INTF or members. Annotation names start with uppercase ASCII and may contain uppercase ASCII letters, digits and underscores. Named keys must be unique within an annotation; arguments are literals (text, character, unsigned number or boolean). The compiler exports metadata as JSON, retaining literal values as strings:

```bash
./akdlang --metadata examples/oop/metadados.akdl
```

Metadata does not affect ordinary compiled objects, perform database operations or provide runtime reflection. An ORM is a separate project.

## Verification and lifecycle

Objects and LIVE STRUCT share a 64 MiB runtime allocation limit. Reachability-based garbage collection handles cycles but does not close files, sockets or database connections; close those explicitly. A virtual call from a base constructor dispatches to the actual object before derived fields have been initialized by its constructor.

See the [SQLite contact application](../../examples/oop/cadastro.akdl), [QA guide](../../QA.md), and [original POO-15–18 measurements](https://github.com/thiagoalanjs/akdlang/blob/01937681643f8cd412b281c0820162e25902d906/docs/POO-15-18.md) (historical record; not a new benchmark).
