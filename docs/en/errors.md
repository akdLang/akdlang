# Errors and messages

[🇺🇸 English](../en/errors.md) · [🇧🇷 Português (Brasil)](../pt-BR/errors.md) · [🇪🇸 Español](../es-ES/errors.md) · [🇫🇷 Français](../fr-FR/errors.md) · [🇩🇪 Deutsch](../de-DE/errors.md) · [🇯🇵 日本語](../ja-JP/errors.md) · [🇨🇳 简体中文](../zh-CN/errors.md)

This page is generated from the message catalogs.

## Codes of the editor

The extension groups the compilation errors under these codes.

| Code | Group | What to do |
|---|---|---|
| AKD101 | Lexical | Use :: to open and close blocks, for example ::EFcc. |
| AKD102 | Lexical | Close the text with double quotes before the end of the line. |
| AKD103 | Lexical | Allowed escapes: \n, \L, \t, \" and \\. |
| AKD104 | Lexical | Use an exponent with digits, for example 1.2e-3. |
| AKD105 | Lexical | Use 0x with hexadecimal digits or 0b with 0 and 1, without separators or suffixes. |
| AKD106 | Lexical | The largest magnitude of an Int literal is 0x7FFFFFFFFFFFFFFF. The sign is a separate operator. |
| AKD107 | Lexical | Close the comment with */. Block comments do not nest. |
| AKD199 | Compilation | Any other compilation error. |
| AKD201 | Syntax | Something expected by the grammar is missing. The message names it. |
| AKD202 | Syntax | The prefix Fcc_ belongs to the language. Choose another name after it, for example Fcc_ADD. |
| AKD203 | Syntax | Check keywords, operators and delimiters; akdLang is case-sensitive. |
| AKD301 | Semantics | Declare the variable before using it, and check its spelling and prefix. |
| AKD302 | Semantics | Use a different name or remove the repeated declaration. |
| AKD303 | Semantics | Import the named library at the start of the file. |
| AKD304 | Types | Use Type(value) with one of the listed source types. A value that already has the type needs no conversion. |
| AKD305 | Dimensions | Use positive sizes and check the number of initializers. An array accepts an Int expression and up to two dimensions. Matrix and Vector require literals, up to 8192 elements. In parameters, use [] or [][]. |
| AKD306 | Library | The library does not exist. `akdlangc --libs` lists them. |
| AKD307 | Semantics | Declare Int Fcc_MAIN () :: ... ::EFcc, without parameters. |
| AKD308 | Numeric | Check the range that the numeric type can represent. |
| AKD309 | Semantics | BREAK and CONTINUE are only valid inside FOR, WHILE or DO. A SWITCH alone is not a loop. |
| AKD310 | Semantics | SWITCH accepts Int, Char or ENUM. Use constants of the same type without repetition, and an optional DEFAULT last. |
| AKD311 | Semantics | Declare CONST inside the function, with a literal of its own type, and do not change it later. |
| AKD312 | Semantics | Declare ENUM before the functions, with names that are unique in the file. The values only compare with == and != inside the same ENUM. |
| AKD313 | Semantics | Declare STRUCT before the functions, with fields Type $VR_NAME; of types already declared. Read, compare and print the fields, not the whole structure. Only LIVE STRUCT accepts ==, NULL, a field of its own type, Matrix and Vector. |
| AKD314 | Syntax | Use ASSERT condition; or ASSERT condition, "message";. The message is a literal text in double quotes, without variables or expressions. |
| AKD315 | Semantics | Write REF in the parameter and in the call: Void Fcc_F(REF Int $VR_X) and Fcc_F(REF $VR_A). The argument is a variable, a field or an array element, not an expression. A whole array is already shared, without REF. |
| AKD316 | Semantics | Declare FBACK Type Name(parameters); before the functions and use Name only in a parameter. Pass the name of a function with the same signature, without quotes or parentheses. The parameter can only be called or passed on. |
| AKD317 | Modules | The path is relative to the folder of this file. Use IMPORT for ordinary source and IMPORT_LIB for a file with LIB. Each file imports directly what it uses, without cycles or repeated names. |
| AKD318 | Semantics | Declare CLASS members with PUBLIC, PRIVATE or PROTECTED. Constructors require PUBLIC. Check the declaring class and use a public method for external access. |
| AKD319 | Semantics | Write List&lt;Type>, with an accepted item type. Read or replace one item at a time; REF accepts the list, not the item. Fcc_SORT of objects, ENUM and Bool takes the name of an Int(Type, Type) function. |
| AKD320 | Syntax | Close TRY with ::ETRY and then write CATCH Error $VR_NAME :: ... ::ECATCH. Use THROW with a Str text to create an error. |
| AKD321 | Semantics | Write Map&lt;Key, Value>, with a Str, Int, Char, Byte, Bool or ENUM key, and go through a List or Map with FOREACH Type $VR_NAME IN collection :: ... ::EFOREACH. In a Map, FOREACH gives the keys. REF accepts the map, not the item. |
| AKD900 | Editor | The compiler could not be run. |

## Compiler

Exit code 1. `{0}` is replaced by a name of your program. The identifier is in the field `id` of `AKD_DIAG`.

| Id | Message |
|---|---|
| C001 | line {0}: {1} |
| C002 |  (found: {0}) |
| C003 | unclosed comment |
| C004 | empty or invalid Char literal |
| C005 | incomplete Char escape |
| C006 | invalid Char escape |
| C007 | invalid UTF-8 in Char |
| C008 | expected a single scalar and the end of the Char |
| C009 | unclosed string |
| C010 | invalid string escape |
| C011 | invalid integer literal |
| C012 | integer literal out of range |
| C013 | invalid decimal exponent |
| C014 | unrecognized character: {0} |
| C015 | duplicate label |
| C016 | unresolved label |
| C017 | expected ';' |
| C018 | expected '{0}' |
| C019 | identifier expected: {0} |
| C020 | invalid identifier |
| C021 | name repeated across modules: {0} in {1} and {2} |
| C022 | {0} is in {1}, which imports this file |
| C023 | {0} is in {1}; import "{2}" |
| C024 | {0} is in {1}; import it with IMPORT_LIB "{2}" |
| C025 | REF is only allowed in a parameter and in its argument |
| C026 | Void is only allowed as a function result |
| C027 | type expected |
| C028 | FBACK is only allowed as a parameter type |
| C029 | invalid or reserved {0} name: {1} |
| C030 | duplicate alias: {0} |
| C031 | the base of DEFINITION must be a declarable type or an earlier alias |
| C032 | duplicate ENUM: {0} |
| C033 | repeated ENUM value: {0} |
| C034 | ENUM value |
| C035 | duplicate STRUCT: {0} |
| C036 | STRUCT field requires a type declared earlier: {0} |
| C037 | LIVE STRUCT field requires Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix or Vector, got {0} |
| C038 | STRUCT field requires Int, Float, Double, Bool, Byte, Char, Str, ENUM or STRUCT, got {0} |
| C039 | repeated STRUCT field: {0} |
| C040 | a STRUCT field cannot be an array |
| C041 | a STRUCT field cannot have an initial value |
| C042 | limit of 8192 fields per STRUCT exceeded |
| C043 | a STRUCT needs at least one field |
| C044 | duplicate FBACK: {0} |
| C045 | repeated FBACK parameter: {0} |
| C046 | {0} before LIB |
| C047 | one LIB per file, after CALL_LIB, IMPORT and IMPORT_LIB and before any declaration |
| C048 | CALL_LIB must come before DEFINITION and ENUM or STRUCT |
| C049 | {0} must come before DEFINITION, ENUM, STRUCT, FBACK and functions |
| C050 | undeclared variable: {0} |
| C051 | CONST cannot be changed: {0} |
| C052 | an FBACK parameter can only be called or passed on: {0} |
| C053 | local memory limit exceeded |
| C054 | duplicate variable: {0} |
| C055 | field access requires a STRUCT, got {0} |
| C056 | no such field in {0}: {1} |
| C057 | unbalanced metadata stack |
| C058 | a $VT_ identifier must be in upper case |
| C059 | the index must be Int |
| C060 | the variable is not an array |
| C061 | too many indexes for array {0} |
| C062 | Str does not accept a NUL byte |
| C063 | incompatible types: expected {0}, got {1} |
| C064 | numeric condition expected |
| C065 | AKSOLVER requires Int for MaxIter |
| C066 | AKSOLVER requires the literal name of a Vector(Vector) function |
| C067 | {0} requires the literal name of a Double(Double) function |
| C068 | AKSOLVER requires Int for the iterations |
| C069 | AKFLUX requires Int for the subdivisions |
| C070 | the parameter requires an array {0}, without index |
| C071 | a REF parameter requires REF in the call too |
| C072 | REF requires a variable, field or array element, not an expression |
| C073 | REF does not accept an element of Matrix or Vector |
| C074 | REF requires an array element. The whole array is already shared |
| C075 | FBACK requires the name of a function of the program or an FBACK parameter, without parentheses |
| C076 | signature incompatible with {0}: expected {1}, got {2} |
| C077 | REF in the call requires a REF parameter |
| C078 | to access a field of the result, store it in a STRUCT variable first |
| C079 | {0} requires {1}, got {2} |
| C080 | Char requires Int |
| C081 | Int, Float, Double or Byte |
| C082 | Char, Int, Float, Double, Bool, Byte or ENUM |
| C083 | Char, Float, Double, Bool, Byte, Str or ENUM |
| C084 | Int, Float, Double, Bool, Byte or Str |
| C085 | an alias is not a constructor: {0} |
| C086 | Byte requires Int |
| C087 | field access requires a STRUCT variable |
| C088 | decimal out of range |
| C089 | invalid decimal |
| C090 | integer out of range |
| C091 | invalid integer |
| C092 | a Void call has no value: use it as a statement |
| C093 | READLINE requires a Str variable |
| C094 | no such function: {0} |
| C095 | no such function: {0}; import CALL_LIB {1}; |
| C096 | numeric expression expected |
| C097 | CONST requires a literal value {0} |
| C098 | CONST requires a literal value, not an expression |
| C099 | CONST requires Int, Float, Double, Bool, Char, Str or ENUM, got {0} |
| C100 | the unary operator requires a number |
| C101 | operator incompatible with the types |
| C102 | operator % requires Int |
| C103 | the dimension must be a constant integer |
| C104 | dimension between 1 and 8192 |
| C105 | more initializers than the dimension |
| C106 | more initializers than rows |
| C107 | more initializers than columns |
| C108 | compound assignment is not valid in a declaration |
| C109 | compound assignment is not valid in the FOR initialization |
| C110 | compound assignment requires an Int, Float or Double target |
| C111 | array size required in the declaration |
| C112 | the array size must be greater than zero |
| C113 | the array size must be Int |
| C114 | an array has at most two dimensions |
| C115 | more initializers than the array size |
| C116 | limit of 8192 Matrix/Vector elements |
| C117 | an array must have a numeric type |
| C118 | the increment requires a number |
| C119 | assignment expected |
| C120 | {0} outside a loop |
| C121 | ASSERT failed |
| C122 | ASSERT requires a literal text as message |
| C123 | CASE requires a value of ENUM {0} |
| C124 | CASE requires a Char constant |
| C125 | CASE requires an Int constant |
| C126 | SWITCH requires Int or Char, got {0} (ENUM is also accepted) |
| C127 | repeated CASE constant |
| C128 | DEFAULT must be unique and come last |
| C129 | expected CASE, DEFAULT or ::ESWITCH |
| C130 | {0} must come before the functions |
| C131 | Psh does not print File or NULL |
| C132 | Psh does not print a library object: {0} |
| C133 | Psh does not print a LIVE STRUCT: {0} |
| C134 | Psh does not print a STRUCT: {0} |
| C135 | Psh does not print an ENUM: {0} |
| C136 | Scn requires a numeric or Char variable |
| C137 | ret in Void takes only ';' |
| C138 | ret without a value requires a Void function |
| C139 | unsupported statement |
| C140 | CONST is only allowed inside a function |
| C141 | REF does not apply to FBACK |
| C142 | REF does not apply to an array, which is already shared |
| C143 | an array parameter uses [] without a size |
| C144 | a function name cannot repeat the Fcc_ prefix: {0} |
| C145 | an imported file cannot have Fcc_MAIN |
| C146 | a LIB cannot have Fcc_MAIN |
| C147 | Int Fcc_MAIN without arguments is required |
| C148 | duplicate or reserved function |
| C149 | nothing can come after ::ELIB |
| C150 | C type not accepted in the prototype: {0} |
| C151 | C prototype differs from the declaration: {0} for {1} |
| C152 | invalid C prototype: {0} |
| C153 | C prototype invalid or with another number of parameters: {0} |
| C154 | a compiled library function is only allowed inside a LIB |
| C155 | type not accepted in a compiled library function: {0} |
| C156 | expected the name of the compiled function in quotes |
| C157 | LIB without a compiled library: add IMPORT_LIB of a .so file |
| C158 | function in more than one compiled library: {0} in {1} and {2} |
| C159 | function missing from the compiled library: {0} |
| C160 | {0} result required on every path |
| C161 | invalid or reserved LIB name: {0} |
| C162 | repeated LIB: {0} in {1} and {2} |
| C163 | unknown library |
| C164 | compiled library not found: {0} |
| C165 | compiled libraries with the same name: {0} and {1} |
| C166 | unreadable compiled library: {0} |
| C167 | compiled library invalid or without functions for Linux x86-64: {0} |
| C168 | {0} requires a relative path in quotes |
| C169 | compiled library: use IMPORT_LIB "{0}" in a file with LIB |
| C170 | file without LIB: use IMPORT "{0}" |
| C171 | file with LIB {0}: use IMPORT_LIB "{1}" |
| C172 | imported file not found: {0} |
| C173 | unreadable imported file: {0} |
| C174 | circular import: {0}{1} |
| C175 | imported name conflicts with a CALL_LIB of this file: {0} in {1} |
| C176 | IMPORT_LIB of a compiled library is only allowed in a file with LIB |
| C177 | a LIB is not a program: use IMPORT_LIB in a file with Fcc_MAIN |
| C178 | runtime ELF without an available segment |
| C179 | could not create the executable |
| C180 | could not write the file or make it executable |
| C181 | akdLang: error: {0} |
| C182 | astronomy: orbits, coordinates and distances |
| C183 | complex numbers |
| C184 | conversions, number bases and bits |
| C185 | hash, HMAC, key derivation and AES |
| C186 | CSV reading and writing |
| C187 | SQLite, PostgreSQL, MySQL, MariaDB, MongoDB and Redis |
| C188 | Fourier transform |
| C189 | files and folders |
| C190 | derivative, integral and interpolation |
| C191 | formatting of numbers, money and text |
| C192 | geometry, coordinates and rotations |
| C193 | JSON reading, writing and editing |
| C194 | exact integers and fractions |
| C195 | elementary mathematical functions |
| C196 | TCP, UDP, DNS, HTTP and HTTPS |
| C197 | ordinary differential equations |
| C198 | physics formulas and constants |
| C199 | image processing |
| C200 | probability and combinatorics |
| C201 | random numbers |
| C202 | regular expressions |
| C203 | signals, windows and filters |
| C204 | roots and systems of equations |
| C205 | Unicode text and text lists |
| C206 | system and process information |
| C207 | dates, times and time zones |
| C208 | matrices and vectors |
| C209 | units of measurement |
| C210 | Usage: akdlang file.akdl -o program \| akdlang exec file.akdl \| akdlang --check file.akdl \| akdlang --debug file.akdl -o program \| akdlang --help |
| C211 | unknown language: {0}; accepted:{1} |
| C212 | compiles and writes the executable |
| C213 | compiles and runs, leaving no files |
| C214 | checks up to the first error, writes nothing |
| C215 | checks and shows up to 20 errors |
| C216 | the same, with the text on standard input |
| C217 | compiles for the VS Code debugger |
| C218 | lists the libraries |
| C219 | shows the version |
| C220 | shows this help |
| C221 | stores the language of the messages |
| C222 | shows the stored language |
| C223 | goes back to the language of the installation |
| C224 | uses the language only in this command |
| C225 | Commands: |
| C226 | Languages: |
| C227 | Exit codes: 0 success, 1 compilation or file error, 2 invalid command. |
| C228 | With exec, the exit code is that of the program, or 128 plus the number of the signal that ended it. |
| C229 | unknown home folder: set HOME |
| C230 | could not write the configuration: {0} |
| C231 | could not open the source file |
| C232 | the output is the source file |
| C233 | the output is an imported file |
| C234 | could not write the debug map |
| C235 | could not create a temporary folder |
| C236 | could not start the program |
| C237 | akdLang: compiled to {0} |
| C238 | optimization |
| C239 | statistics |
| C241 | source file must use the .akdl extension: {0} |
| C240 | tests and quality reports |
| C243 | {0} is not accepted yet in this version |
| C245 | invalid spelling: {0}; use {1} |
| C246 | CLASS attribute requires Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT or CLASS, got {0} |
| C247 | repeated CLASS attribute: {0} |
| C248 | a CLASS attribute cannot be an array |
| C249 | a CLASS attribute cannot have an initial value |
| C250 | limit of 8192 attributes per CLASS exceeded |
| C251 | duplicate CLASS: {0} |
| C252 | CLASS not closed: {0}; expected ::ECLASS |
| C255 | a CLASS attribute requires PUBLIC / PRIVATE / PROTECTED |
| C257 | declaration inside a CLASS is not accepted: {0} |
| C258 | a CLASS name is not a value: {0}; use NEW to create the object |
| C259 | the CLASS must be declared before this use: {0} |
| C260 | {0} has no attribute {1} |
| C261 | to access an attribute, store the object in a variable first |
| C262 | NEW requires a CLASS, got {0} |
| C263 | NEW requires parentheses: NEW {0}() |
| C265 | Psh does not print an object of a CLASS: {0} |
| C266 | the object created by NEW must be stored: {0} |
| C267 | this only in a method or constructor of a CLASS |
| C268 | {0} only at the start of a CLASS member |
| C269 | a CLASS constructor has no return value: {0} |
| C270 | a CLASS method requires PUBLIC / PRIVATE / PROTECTED: {0} |
| C271 | Fcc_MAIN cannot be a CLASS method |
| C272 | a CLASS accepts only one constructor: {0} |
| C273 | repeated CLASS method: {0} |
| C274 | a CLASS needs at least one attribute, method or constructor |
| C275 | this cannot be changed |
| C276 | FBACK requires a method without parentheses: {0} |
| C277 | a method call requires an object of a CLASS, got {0} |
| C278 | {0} has no method {1} |
| C279 | to call a method, store the object in a variable first |
| C280 | EXTENDS requires a CLASS, got {0} |
| C281 | declare the base CLASS first: {0} |
| C282 | a CLASS has only one base: {0} |
| C283 | the base {0} already has this attribute: {1} |
| C284 | the base {0} already has this method: {1} |
| C285 | SUPER is only for the constructor of a CLASS with EXTENDS |
| C286 | SUPER must be the first statement of the constructor |
| C287 | the constructor of the base {0} requires arguments: use SUPER(...) in the constructor of {1} |
| C288 | EXTENDS goes only after the name of a CLASS |
| C289 | the base {1} already has this {0} method: {2}; use OVRD |
| C290 | OVRD without a VIRT or ABSTRACT method in the base: {0} |
| C291 | the OVRD signature differs from that of the base {0}: {1} |
| C292 | the method is FINAL in the class {0}: {1} |
| C293 | a FINAL CLASS does not accept EXTENDS: {0} |
| C294 | an ABSTRACT CLASS does not accept NEW: {0} |
| C295 | CLASS {0} needs OVRD for the ABSTRACT method of {1}: {2} |
| C296 | an ABSTRACT method requires an ABSTRACT CLASS: {0} |
| C297 | an ABSTRACT method has no body: {0} |
| C298 | {0} is only for a CLASS method |
| C299 | {0} is only for a CLASS or a CLASS method |
| C300 | FINAL on a method requires OVRD: {0} |
| C301 | invalid combination of modifiers: {0} |
| C302 | an ABSTRACT method cannot be called with SUPER: {0} |
| C303 | SUPER.Fcc_ is only for a CLASS with EXTENDS |
| C304 | SUPER does not give access to attributes; use this |
| C305 | Fcc_MAIN cannot be declared inside a NAMESPACE |
| C306 | native functions inside a NAMESPACE are not supported yet |
| C313 | CLASS constructor requires PUBLIC |
| C314 | OVRD cannot reduce visibility: {0} |
| C307 | access denied to {0} member: {1}.{2} |
| C308 | IMPL requires a previously declared, non-repeated INTF: {0} |
| C309 | INTF requires a public method signature |
| C310 | NEW cannot instantiate INTF: {0} |
| C311 | {0} requires a public method for {1} |
| C312 | signature incompatible with {0} |
| C315 | nesting above the limit of {0} levels |
| C316 | REF does not accept an item of a {0} |
| C317 | an item of a {0} is not accepted here; use a variable |
| C318 | Psh does not print a List: {0} |
| C319 | List requires Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS or LIVE STRUCT, got {0} |
| C320 | extra index for {0} |
| C321 | Fcc_SORT of {0} requires a comparison function: Int Fcc_X({1}, {1}) |
| C322 | List requires the type of its items: List&lt;Int> |
| C323 | TRY requires CATCH Error $VR_NAME :: after ::ETRY |
| C324 | only one CATCH is allowed, after ::ETRY |
| C325 | Map requires a Str, Int, Char, Byte, Bool or ENUM key, got {0} |
| C326 | Map requires a value of type Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS or LIVE STRUCT, got {0} |
| C327 | Map requires the types of the key and of the value: Map&lt;Str, Int> |
| C328 | Psh does not print a Map: {0} |
| C329 | FOREACH requires a List or a Map, got {0} |
| C330 | FOREACH requires Type $VR_NAME IN collection |

## Running program and libraries

Exit code 2 when the message stops the program. The others are returned by functions such as `Fcc_FILEERR()`. Specifiers such as `%s` and `%d` are replaced by values.

| Id | Message |
|---|---|
| R001 | ASSERT failed |
| R002 | GC metadata limit exceeded |
| R003 | not enough GC memory |
| R004 | invalid GC stack |
| R005 | debugging requires the akdLang adapter in VS Code |
| R006 | invalid debug metadata |
| R007 | conversion to Int out of range |
| R008 | invalid operator |
| R009 | Int division by zero |
| R010 | Int overflow |
| R011 | invalid Int operator |
| R012 | negative Int exponent; use Double |
| R013 | Byte out of range 0..255 |
| R014 | LIVE STRUCT memory limit exceeded |
| R015 | access to a field of a NULL LIVE STRUCT: %.255s |
| R016 | array index out of bounds |
| R017 | array size smaller than 1 |
| R018 | array memory limit exceeded |
| R019 | uninitialized array |
| R020 | more initializers than the array size |
| R021 | Str memory limit exceeded |
| R022 | the FILE has a NUL byte; text only |
| R023 | Char outside the Unicode domain |
| R024 | Char NUL cannot be represented in Str |
| R025 | Char output failed |
| R026 | read error in Scn Char |
| R027 | truncated UTF-8 in Scn Char |
| R028 | EOF in Scn Char |
| R029 | invalid UTF-8 in Scn Char |
| R030 | Str too long |
| R031 | null or closed File |
| R032 | out of memory |
| R033 | the file exceeds the Str limit |
| R034 | read error |
| R035 | FILE write error |
| R036 | invalid FILE operation |
| R037 | the line exceeds the Str limit |
| R038 | invalid decimal text |
| R039 | invalid Int text |
| R040 | decimal text out of range |
| R041 | Int text out of range |
| R042 | write error |
| R043 | missing input |
| R044 | input too long |
| R045 | invalid Int input |
| R046 | invalid decimal input |
| R047 | maximum depth exceeded |
| R048 | could not save the numeric flags |
| R049 | could not restore the numeric flags |
| R050 | could not isolate the underflow of the operation |
| R051 | could not restore the underflow of the operation |
| R052 | callback without context |
| R053 | could not isolate the underflow |
| R054 | could not restore the underflow |
| R055 | evaluation limit |
| R056 | non-finite sample |
| R057 | underflow in the sample |
| R058 | invalid step |
| R059 | zero or ill-conditioned derivative |
| R060 | divergence by overflow |
| R061 | underflow in the step |
| R062 | stagnation |
| R063 | cyclic divergence |
| R064 | divergence of the residual |
| R065 | no convergence |
| R066 | invalid interval |
| R067 | interval without a change of sign |
| R068 | bisection stagnation |
| R069 | equal estimates |
| R070 | zero or ill-conditioned secant denominator |
| R071 | secant stagnation |
| R072 | invalid tolerance |
| R073 | non-finite parameter |
| R074 | invalid iteration limit |
| R075 | invalid subdivisions |
| R076 | mesh without resolution |
| R077 | result out of range |
| R078 | underflow in AKFLUX (ABI without metadata) |
| R079 | invalid mathematical function |
| R080 | uninitialized Matrix/Vector |
| R081 | invalid Matrix/Vector dimension |
| R082 | AKTRIX memory limit exceeded |
| R083 | Matrix/Vector index out of bounds |
| R084 | not enough metadata memory |
| R085 | underflow in a numeric dependency |
| R086 | cell without an owner |
| R087 | incompatible AKTRIX dimensions |
| R088 | AKTRIX requires a square matrix |
| R089 | not enough AKTRIX memory |
| R090 | AKTRIX requires finite values |
| R091 | non-finite AKTRIX result |
| R092 | singular matrix |
| R093 | numerically singular matrix (pivot close to zero) |
| R094 | singular matrix, inconsistent system |
| R095 | singular matrix, underdetermined system (infinitely many solutions) |
| R096 | solution out of the Double range |
| R097 | excessive residual |
| R098 | incompatible dimensions |
| R099 | numerically inconsistent system |
| R100 | numerically underdetermined system, free variable [%zu] |
| R101 | Gauss-Jordan out of the numeric range |
| R102 | the cross product requires 3 elements |
| R103 | invalid AKTRIX operation |
| R104 | AKSTAT/AKRAND requires finite values |
| R105 | non-finite scientific result |
| R106 | percentile outside 0..100 |
| R107 | quartile outside 0..4 |
| R108 | the mean requires positive values |
| R109 | the sample requires at least 2 values |
| R110 | undefined correlation |
| R111 | undefined regression |
| R112 | invalid AKSTAT operation |
| R113 | invalid random interval |
| R114 | invalid normal parameters |
| R115 | invalid AKRAND operation |
| R116 | the factorial requires n >= 0 |
| R117 | combinatorics requires 0 &lt;= k &lt;= n |
| R118 | invalid binomial parameters |
| R119 | invalid Poisson parameters |
| R120 | invalid Gaussian parameters |
| R121 | invalid AKPROB operation |
| R122 | invalid GC type |
| R123 | AKMAG/AKCOMPLEX object limit exceeded |
| R124 | uninitialized Complex |
| R125 | uninitialized BigInt |
| R126 | uninitialized BigRat |
| R127 | non-finite Complex result |
| R128 | AKMAG precision limit exceeded |
| R129 | AKMAG division by zero |
| R130 | BigInt literal invalid or too long |
| R131 | BigRat literal invalid or too long |
| R132 | invalid BigRat literal |
| R133 | AKMAG decimal places between 0 and 4096 |
| R134 | uninitialized AKMAG/AKCOMPLEX value |
| R135 | invalid AKMAG type |
| R136 | Complex division by zero |
| R137 | Complex logarithm of zero |
| R138 | invalid AKCOMPLEX operation |
| R139 | AKMAG factorial outside the limits 0 to 2000 |
| R140 | BigInt exponent out of bounds |
| R141 | invalid BigInt operation |
| R142 | invalid BigRat operation |
| R143 | invalid LU dimension |
| R144 | invalid LU size |
| R145 | invalid LU alignment |
| R146 | LU out of the Double range |
| R147 | invalid LU factorization |
| R148 | modified LU permutation |
| R149 | modified LU factors |
| R150 | LU requires finite values |
| R151 | singular matrix in LU |
| R152 | numerically singular matrix in LU |
| R153 | inaccurate LU reconstruction |
| R154 | incompatible LU dimensions |
| R155 | determinant out of the Double range |
| R156 | invalid LU operation |
| R157 | requires finite coefficients |
| R158 | zero diagonal |
| R159 | numerically unsafe diagonal |
| R160 | requires finite vectors |
| R161 | overflow or divergence |
| R162 | stagnation without convergence |
| R163 | oscillation of period two |
| R164 | no convergence within MaxIter |
| R165 | incompatible Gauss-Seidel dimensions |
| R166 | incompatible Jacobi dimensions |
| R167 | requires a finite positive tolerance |
| R168 | requires a positive MaxIter |
| R169 | Gauss-Seidel memory limit exceeded |
| R170 | Jacobi memory limit exceeded |
| R171 | invalid Vector result or wrong dimension |
| R172 | wrong dimension in the callback |
| R173 | the callback changed its input |
| R174 | non-finite component in the callback |
| R175 | possible underflow in the callback |
| R176 | perturbation out of the Double range |
| R177 | indistinguishable perturbations |
| R178 | non-finite derivative |
| R179 | singular Jacobian or differences without resolution |
| R180 | the dimension of X0 must be between 1 and 90 |
| R181 | a finite positive tolerance is required |
| R182 | MaxIter must be positive |
| R183 | not enough memory for Newton |
| R184 | non-finite X0 |
| R185 | singular or numerically unsafe Jacobian |
| R186 | excessive residual when solving the Jacobian |
| R187 | overflow in the Newton update |
| R188 | underflow in the Newton update |
| R189 | Newton: stagnation without convergence |
| R190 | Newton: oscillation of period two |
| R191 | Newton: no convergence within MaxIter |
| R192 | at least two points |
| R193 | the query requires a finite value |
| R194 | the data must be finite |
| R195 | X must be strictly increasing |
| R196 | query outside the interval |
| R197 | underflow in the interpolation |
| R198 | Lagrange point limit exceeded |
| R199 | repeated nodes in Lagrange |
| R200 | result out of the numeric range of Lagrange |
| R201 | Lagrange precision limit exceeded |
| R202 | underflow in Lagrange |
| R203 | library not found |
| R204 | could not load library |
| R205 | not enough memory for the library |
| R206 | function missing from library |
| R207 | library function returned a null Str: %s |
| R208 | value outside the 32-bit int of C: %s |
| R209 | unknown body: %.40s |
| R210 | the Sun has no orbit in the table |
| R211 | a redshift above -1 is required |
| R212 | radius outside the orbit |
| R213 | a positive semi-axis and an eccentricity between 0 and 1 are required |
| R214 | positive and different periods are required |
| R215 | values outside the domain |
| R216 | an eccentricity between 0 and 1 is required |
| R217 | a positive period is required |
| R218 | an elliptical orbit and a positive GM are required |
| R219 | degenerate orbital state |
| R220 | an elliptical orbit is required |
| R221 | latitude or declination outside -PI/2 to PI/2 |
| R222 | invalid hour, minute or second |
| R223 | invalid arc minute or arc second |
| R224 | number base between 2 and 36 |
| R225 | Int text invalid for the base |
| R226 | number of digits between 0 and 64 |
| R227 | invalid Bool text |
| R228 | inverted limits |
| R229 | significant digits between 0 and 17 |
| R230 | OpenSSL operation failed |
| R231 | AKCRYPTO requires hexadecimal text with an even number of digits |
| R232 | empty key |
| R233 | number of bytes between 1 and 1024 |
| R234 | iterations between 1 and 100000000 |
| R235 | invalid scrypt parameters |
| R236 | scrypt above 256 MiB |
| R237 | AES key of 16 or 32 bytes |
| R238 | malformed ciphertext |
| R239 | the content has a NUL byte and does not fit in Str |
| R240 | authentication failed: wrong key, data or context |
| R241 | library object memory limit exceeded |
| R242 | the CSV separator must be one ASCII character, except quotes and end of line |
| R243 | the file has a NUL byte |
| R244 | empty document |
| R245 | unclosed quotes |
| R246 | text after the quotes |
| R247 | quotes in the middle of the field |
| R248 | different number of columns |
| R249 | line %zu: %s |
| R250 | CSV cell out of bounds |
| R251 | number of CSV columns between 1 and 16384 |
| R252 | CSV column out of bounds |
| R253 | non-numeric CSV cell: line %lu, column %lu |
| R254 | CSV without rows |
| R255 | failure without a description from the database client |
| R256 | database: sqlite, postgresql, mysql, mariadb, mongodb or redis |
| R257 | closed database connection |
| R258 | invalid connection text: expected name=value |
| R259 | invalid connection text: unclosed quotes |
| R260 | unknown connection option; accepted:%s |
| R261 | invalid connection port |
| R262 | timeout refused |
| R263 | invalid MongoDB address: expected mongodb://server:port/database |
| R264 | timeout between 1 and 86400000 milliseconds |
| R265 | the database returned text with NUL or that is not UTF-8 |
| R266 | binary content too large |
| R267 | empty SQL command |
| R268 | only one SQL command per call |
| R269 | number of parameters differs from the SQL command |
| R270 | timeout exceeded |
| R271 | too many parameters |
| R272 | COPY is not supported |
| R273 | transaction rolled back by an earlier error |
| R274 | truncated content |
| R275 | MongoDB and Redis use Fcc_DBCOMMAND |
| R276 | unsupported Redis reply |
| R277 | a Redis command does not accept NULL |
| R278 | empty Redis command |
| R279 | write refused by MongoDB |
| R280 | invalid MongoDB reply |
| R281 | Fcc_DBCOMMAND serves MongoDB and Redis; for SQL use Fcc_DBQUERY or Fcc_DBEXEC |
| R282 | transaction cancelled: a watched key changed |
| R283 | a transaction is already open |
| R284 | no open transaction |
| R285 | result cell out of bounds |
| R286 | result column out of bounds |
| R287 | the result cell is NULL |
| R288 | the result cell is not an integer |
| R289 | the result cell is not numeric |
| R290 | Vector required |
| R291 | the spectrum requires a Matrix with two columns |
| R292 | limit of 4096 samples exceeded |
| R293 | the spectrum is not that of a real signal; use Fcc_IFFT |
| R294 | invalid number of samples or sampling rate |
| R295 | frequency outside the spectrum |
| R296 | permission between 0 and 511 (0777 in octal) |
| R297 | file mode: r, w, a, r+, w+ or a+ |
| R298 | number of bytes larger than the array |
| R299 | negative file position |
| R300 | decimal places between 0 and 100 |
| R301 | the padding must be one character |
| R302 | invalid field width |
| R303 | number of digits between 0 and 200 |
| R304 | Vector with %zu coordinates required |
| R305 | Vector with %zu to %zu coordinates required |
| R306 | points with different dimensions |
| R307 | direction null or out of range |
| R308 | aligned points do not define a plane |
| R309 | plane with a null normal |
| R310 | line parallel to the plane |
| R311 | parallel lines |
| R312 | negative radius |
| R313 | the line does not meet the circle or sphere |
| R314 | invalid radius or angle |
| R315 | negative semi-axis |
| R316 | negative measure |
| R317 | the sides do not form a triangle |
| R318 | the polygon requires a Matrix with at least 3 rows and 2 columns |
| R319 | polygon without area |
| R320 | tube radius between 0 and the larger radius |
| R321 | 3x3 Matrix required |
| R322 | incompatible dimensions of the transformation and the point |
| R323 | point at infinity |
| R324 | null quaternion |
| R325 | invalid \u escape |
| R326 | unclosed text |
| R327 | control character in text |
| R328 | invalid UTF-8 |
| R329 | invalid text escape |
| R330 | incomplete Unicode surrogate pair |
| R331 | invalid Unicode surrogate pair |
| R332 | NUL character cannot be represented in Str |
| R333 | invalid number |
| R334 | number with a leading zero |
| R335 | number out of the Double range |
| R336 | value expected |
| R337 | limit of 256 levels exceeded |
| R338 | property name expected |
| R339 | expected ':' |
| R340 | expected ',' or ']' |
| R341 | expected ',' or '}' |
| R342 | content after the document |
| R343 | line %zu, column %zu: %s |
| R344 | Json of type %s, expected %s |
| R345 | limit of 256 Json levels exceeded |
| R346 | Json requires valid UTF-8 text |
| R347 | Json indentation between 1 and 16 |
| R348 | Json without items: expected array or object |
| R349 | Json index out of bounds |
| R350 | a Json path must be empty or start with / |
| R351 | invalid Json path after ~ |
| R352 | closed Socket |
| R353 | the operation requires a TCP connection |
| R354 | port out of bounds |
| R355 | the operation requires a TCP server |
| R356 | number of bytes between 1 and 16777216 |
| R357 | text limit of at least 4 bytes |
| R358 | the data has a NUL byte: use Fcc_NETRECVBYTES |
| R359 | connection closed in the middle of a character |
| R360 | line above the limit |
| R361 | number of bytes larger than the array |
| R362 | byte outside 0 to 255 |
| R363 | the operation requires a UDP Socket |
| R364 | %s: address of another IP family |
| R365 | the datagram has a NUL byte |
| R366 | HTTP method: GET, POST, PUT, PATCH, DELETE, HEAD or OPTIONS |
| R367 | the HTTP header requires text |
| R368 | invalid HTTP header |
| R369 | option refused by libcurl |
| R370 | response above the limit of %ld bytes |
| R371 | the HTTP body has a NUL byte: use Fcc_HTTPSAVE |
| R372 | HTTP limit between 1 and 134217728 bytes |
| R373 | redirects between 0 and 20 |
| R374 | the function returned a dimension different from the state |
| R375 | the function returned a non-finite value |
| R376 | the solution left the Double range |
| R377 | interval out of the Double range |
| R378 | an initial state with 1 to 1000 components is required |
| R379 | step smaller than the precision of T |
| R380 | number of steps between 1 and 10000000 |
| R381 | the trajectory requires different instants |
| R382 | a tolerance between 1e-14 and 1 is required |
| R383 | step limit reached before the end of the interval |
| R384 | step smaller than the precision of T; the problem may be stiff or singular |
| R385 | iteration limit between 1 and 10000000 |
| R386 | gradient with a dimension different from the point |
| R387 | non-finite gradient |
| R388 | an initial Vector with 1 to 100 components is required |
| R389 | an increasing interval is required |
| R390 | converged |
| R391 | iteration limit reached |
| R392 | no descent direction found |
| R393 | no reduction of the value at the available precision |
| R394 | no search was run |
| R395 | unknown constant: %.40s |
| R396 | the object stops before this displacement |
| R397 | invalid speed, angle or gravity |
| R398 | negative mass |
| R399 | negative coefficient or normal force |
| R400 | invalid angle, friction or gravity |
| R401 | negative spring constant |
| R402 | negative density, coefficient or area |
| R403 | positive values are required |
| R404 | positive masses are required |
| R405 | a positive time is required |
| R406 | invalid masses or distance |
| R407 | invalid mass or distance |
| R408 | a positive radius is required |
| R409 | a positive mass and spring constant are required |
| R410 | a positive length and gravity are required |
| R411 | negative density or depth |
| R412 | negative density or volume |
| R413 | invalid amount, temperature or volume |
| R414 | negative mass or specific heat |
| R415 | negative length |
| R416 | invalid absolute temperatures |
| R417 | invalid conductivity, area or thickness |
| R418 | invalid emissivity, area or temperature |
| R419 | invalid temperature or molar mass |
| R420 | invalid pressure, volumes or exponent |
| R421 | invalid amount, temperature or volumes |
| R422 | a positive absolute temperature is required |
| R423 | a positive distance is required |
| R424 | negative resistance |
| R425 | negative capacitance |
| R426 | invalid relative permittivity, area or distance |
| R427 | invalid resistance, capacitance or time |
| R428 | negative turn density |
| R429 | invalid turns or time |
| R430 | negative frequency |
| R431 | a positive speed and frequency are required |
| R432 | a speed below that of light is required |
| R433 | image dimensions out of bounds |
| R434 | invalid PPM or PGM header, or channel other than 8 bits |
| R435 | incomplete PPM or PGM file |
| R436 | invalid BMP header |
| R437 | only uncompressed BMP of 24 or 32 bits |
| R438 | incomplete BMP file |
| R439 | unrecognized format: use PNG, JPEG, BMP, PPM or PGM |
| R440 | unrecognized extension: use .png, .jpg, .bmp or .ppm |
| R441 | dimensions between 1 and 32768, with up to 67108864 pixels |
| R442 | pixel outside the image |
| R443 | color outside 0xRRGGBBAA |
| R444 | channel outside 0 to 255 |
| R445 | channel between 0 and 3 |
| R446 | negative contrast |
| R447 | crop outside the image |
| R448 | a kernel with odd dimensions up to 63 is required |
| R449 | blur deviation between 0 and 10 |
| R450 | expression with more than 65536 bytes |
| R451 | position %zu: %s |
| R452 | invalid regular expression: %s |
| R453 | processing limit exceeded |
| R454 | number of samples between 1 and 8192 |
| R455 | a positive sampling rate is required |
| R456 | a null signal cannot be normalized |
| R457 | convolution above 8192 samples |
| R458 | window rect, hann, hamming or blackman |
| R459 | odd number of coefficients between 3 and 8191 |
| R460 | cutoff between 0 and half the sampling rate |
| R461 | an increasing band is required |
| R462 | first A coefficient is zero |
| R463 | a positive Q factor is required |
| R464 | a 2x3 Matrix of coefficients is required |
| R465 | an odd window between 1 and 8191 is required |
| R466 | factor between 1 and the signal size |
| R467 | StrList index out of bounds |
| R468 | invalid UTF-8 text |
| R469 | text position out of bounds |
| R470 | negative number of characters |
| R471 | empty search text |
| R472 | negative number of repetitions |
| R473 | invalid environment variable name |
| R474 | program arguments unavailable |
| R475 | program argument out of bounds |
| R476 | system clock unavailable |
| R477 | year between 1 and 9999 |
| R478 | month between 1 and 12 |
| R479 | instant outside years 1 to 9999 |
| R480 | date out of range |
| R481 | invalid day for the month |
| R482 | invalid time |
| R483 | nonexistent local time |
| R484 | date part: year, month, day, hour, minute, second, weekday or yearday |
| R485 | the date format accepts %Y %m %d %H %M %S %j %w %z and %% |
| R486 | date reading accepts %Y %m %d %H %M %S %z and %% |
| R487 | invalid date for the format |
| R488 | negative waiting time |
| R489 | invalid unit: %.80s |
| R490 | invalid exponent: %.80s |
| R491 | unknown unit: %s |
| R492 | degC and degF cannot be part of a compound unit; use K or degR |
| R493 | unit out of range: %.80s |
| R494 | %.80s and %.80s measure different quantities |
| R495 | temperature below absolute zero |
| R496 | %s null or uninitialized |
| R497 | invalid library object |
| R498 | %s requires finite values |
| R499 | non-finite %s result |
| R500 | system component missing: %.*s; install the package %s |
| R501 | incompatible version of %.*s: %s is missing |
| R502 | invalid or excessively long text |
| R503 | test case limit exceeded |
| R504 | duplicate test case name |
| R505 | object memory limit exceeded |
| R506 | access to an attribute of a NULL object: %.255s |
| R507 | method call on a NULL object: %.255s |
| R508 | Fcc_SIGN does not accept NaN |
| R509 | %s requires a number greater than zero |
| R510 | %s: array smaller than the %lu results |
| R511 | Fcc_PRIMES accepts up to %d numbers per call |
| R512 | Fcc_ISQRT requires a non-negative number |
| R513 | Fcc_MODPOW requires a non-negative exponent and a modulus greater than zero |
| R514 | Fcc_MODINV requires a modulus greater than 1 |
| R515 | Fcc_MODINV requires coprime numbers |
| R516 | %s requires a non-negative number |
| R517 | Fcc_BIGMODPOW requires a non-negative exponent and a modulus greater than zero |
| R518 | Fcc_BIGMODINV requires a modulus greater than 1 |
| R519 | Fcc_BIGMODINV requires coprime numbers |
| R520 | AKDLANG_MEMORY requires MiB between 1 and 1048576 |
| R521 | List not initialized |
| R522 | a List cannot be used during Fcc_SORT |
| R523 | List index out of bounds |
| R524 | memory limit for List exceeded |
| R525 | Map not initialized |
| R526 | key not found in Map: %.255s |
| R527 | memory limit for Map exceeded |
| R528 | collection changed during FOREACH |
