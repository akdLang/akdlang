#pragma once

#include "../common.hpp"

// Type encodings and symbol layouts shared by the parser and code generator.
struct CompilerTypes {
  // Each ENUM of the program is the type ENUM+k, each STRUCT is STRUCT+k, each
  // LIVE STRUCT is LIVE+k and each CLASS is CLASS+k, in declaration order.
  // ARRAY+k is only the type of a parameter: the element type, plus 3 for two dimensions. REF+k is only
  // the type of a parameter that receives the address of a k. FBACK+k is the
  // type of a parameter that receives a function with that signature.
  enum Ty : int {
    I,
    F,
    D,
    S,
    H,
    N,
    M,
    V,
    C,
    B,
    Q,
    BOOL,
    BYTE,
    CHAR,
    VOID_RETURN,
    ENUM,
    OPAQUE = (1 << 24) - 64,
    STRUCT = 1 << 24,
    LIVE = 1 << 25,
    CLASS = 3 << 24,
    ARRAY = 1 << 26,
    LIST = 7 << 24,
    MAP = 15 << 23,
    REF = 1 << 27,
    FBACK = 1 << 28
  };
  static bool isEnum(Ty ty) { return ty >= ENUM && ty < OPAQUE; }
  // A type of a library: one word, the address of a collected object, or 0.
  // Its name exists only in a file that imports one of the libraries.
  static bool isOpaque(Ty ty) { return ty >= OPAQUE && ty < STRUCT; }
  struct OpaqueType {
    const char *name, *libs;
    char letter;
  };
  static const vector<OpaqueType> &opaqueTypes() {
    static const vector<OpaqueType> types = {
#define OBJETO(name, letter, libs) {#name, libs, letter},
#include "../../libraries/tipos.def"
#undef OBJETO
    };
    return types;
  }
  static bool isStruct(Ty ty) { return ty >= STRUCT && ty < LIVE; }
  static bool isLive(Ty ty) { return ty >= LIVE && ty < CLASS; }
  static bool isClass(Ty ty) { return ty >= CLASS && ty < ARRAY; }
  // One word, the address of a collected instance with fields, or 0.
  static bool isInstance(Ty ty) { return isLive(ty) || isClass(ty); }
  static bool isArray(Ty ty) { return ty >= ARRAY && ty < LIST; }
  // Each List<Tipo> of the program is LIST+k, in the order of the first use.
  // One word, the address of the list.
  static bool isList(Ty ty) { return ty >= LIST && ty < MAP; }
  // Each Map<Chave, Valor> is MAP+k, in the same way.
  static bool isMap(Ty ty) { return ty >= MAP && ty < REF; }
  static bool isCollection(Ty ty) { return ty >= LIST && ty < REF; }
  static bool isRef(Ty ty) { return ty >= REF && ty < FBACK; }
  static bool isFback(Ty ty) { return ty >= FBACK; }
  static Ty arrayOf(Ty element, int dims) {
    if (isClass(element)) return Ty(ARRAY + 8 + 2 * (element - CLASS) + dims - 1);
    return Ty(ARRAY + 3 * (dims - 1) + element);
  }
  static Ty arrayElement(Ty ty) {
    return ty >= ARRAY + 8 ? Ty(CLASS + (ty - ARRAY - 8) / 2) : Ty((ty - ARRAY) % 3);
  }
  static int arrayDimensions(Ty ty) { return 1 + (ty >= ARRAY + 8 ? (ty - ARRAY - 8) % 2 : (ty - ARRAY) / 3); }
  struct Var {
    int off;
    Ty ty;
    int count = 0;
    size_t typeAt = string::npos;
    size_t literalAt = string::npos;
    bool constant() const { return literalAt != string::npos; }
    // For a field of an instance, off counts from the instance in RAX, and marks
    // is the distance from the field to its underflow mark. Zero for a local.
    int marks = 0;
    // Dimensions of an array reached through a descriptor of four words at off:
    // elements, rows, columns and marks. Zero for any other variable, including
    // an array of literal size, which has its elements in the frame and count.
    int dims = 0;
    // A REF parameter, or a field reached through one, lies outside this frame.
    // ref is the offset of two words, the address of the argument and the address
    // of its underflow mark, and off counts from that address. Zero otherwise.
    int ref = 0;
    // Declared by a FOREACH, so another one after it may use the same name.
    bool each = false;
    bool array() const { return count || dims; }
  };
  struct Func {
    int label;
    Ty ty;
    vector<Ty> args;
    size_t returnAt;
    vector<size_t> argAt;
    bool defined = false;
    // For a method, args[0] is the object, which the call takes from the left of the dot.
    bool method = false;
    // The position of a virtual method in the table of its CLASS, or -1.
    int slot = -1;
    bool abstract = false;
  };
};
