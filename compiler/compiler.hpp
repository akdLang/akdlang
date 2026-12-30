#pragma once

#include "frontend/lexer.hpp"
#include "backend/x86_64.hpp"

#include "semantic/types.hpp"

struct Compiler : Libraries, CompilerTypes {
  vector<Token> t;
  size_t p = 0;
  Asm a;
  map<string, Var> vars;
  vector<string> declared; // the names in vars, in order, to take back a statement
  map<string, Func> funcs;
  int slots = 0, frame = 0;
  Ty retTy = I;
  bool recover = false, debug = false;
  int currentLine = 1;
  string sourceName, functionName;
  vector<SourceError> errors;
  set<int> debugLines;
  set<pair<string, int>> moduleLines;
  bool editor = false; // the text of an open file, which may be a module or a LIB
  Compiler(string s, bool recovery = false, bool debugging = false, string source = "")
      : recover(recovery), debug(debugging), sourceName(source) {
    Module &main = modules.emplace_back();
    error_code ec;
    main.path = filesystem::canonical(source, ec).string();
    if (ec) main.path = source;
    append(main, s);
  }
  void sourceFile();
  void location() {
    sourceFile();
    a.emit({0x49, 0xba});
    a.address(AK_LINE);
    a.emit({0x49, 0xc7, 0x02});
    a.u32(currentLine);
  }
  void point();

  void describe(string &desc, const string &name, const Var &v);

  bool is(string_view s, int off = 0) { return p + off < t.size() && !t[p + off].literal && t[p + off].s == s; }
  bool take(string_view s) {
    if (is(s)) {
      p++;
      return true;
    }
    return false;
  }
  [[noreturn]] void errAt(size_t pos, const Message &s) { throw SourceError(t.at(min(pos, t.size() - 1)), s); }
  [[noreturn]] void err(const Message &s) { errAt(p, s); }
  void need(string s);
  string ident(string prefix);
  struct Alias {
    Ty base;
    size_t declaration;
  };
  map<string, Alias> aliases;
  vector<string> enums;
  struct EnumValue {
    Ty ty;
    int64_t ordinal;
  };
  map<string, EnumValue> enumValues;
  map<string, Ty> enumTypes;
  // A STRUCT value is a run of consecutive words, with nested ones in line.
  enum class Access { Private, Protected, Public };
  struct ClassSlot {
    Ty ty;
    Access access;
    size_t literal;
    int index;
    bool constant;
  };
  map<string, ClassSlot> classSlots;
  Ty lexicalClass = I;
  struct Field {
    string name;
    Ty ty;
    int offset;
    size_t typeAt;
    Access access = Access::Public;
  };
  // In a CLASS, fields and words are only its own. The block of the base comes
  // before start, which counts 8 bytes at a time from the end of the descriptor
  // address. above is the number of words of every base.
  // table has, for each virtual method, the index in methods of the version that
  // an object of the CLASS runs. Those of the base come first, in the same order.
  struct StructType {
    string name;
    vector<Field> fields;
    int words = 0;
    Ty base = I;
    int start = 0, above = 0;
    bool abstract = false, final = false;
    vector<size_t> table{};
    bool contract = false;
    set<Ty> contracts{};
  };
  static constexpr int maxStructWords = 8192;
  vector<StructType> structs;
  map<string, Ty> structTypes;
  // A LIVE STRUCT value is one word: the address of a collected instance, or 0.
  // Names are known before the declarations, so types can refer to each other.
  vector<StructType> lives;
  map<string, Ty> liveNames;
  map<int, int> descriptors;
  // The descriptor of a CLASS with virtual methods comes after its table, which
  // is only known when every tracked entry is.
  struct Table {
    int label;
    Ty ty;
    string text;
  };
  vector<Table> tables;
  // An object is an instance too, but only NEW creates it. classTypes has the
  // declarations already read, and classNames also has those further ahead.
  vector<StructType> classes;
  map<string, Ty> classTypes, classNames;
  const StructType &record(Ty ty) {
    return isClass(ty) ? classes[ty - CLASS] : isLive(ty) ? lives[ty - LIVE] : structs[ty - STRUCT];
  }
  // The names of the parameters only document the signature. A parameter of an
  // FBACK type is one word, the address of the function: the normal entry in
  // normal code, the tracked entry in tracked code. It never crosses from one to
  // the other, since numerical callbacks only receive Double or Vector.
  struct FbackType {
    string name;
    Func sign;
  };
  vector<FbackType> fbacks;
  map<string, Ty> fbackTypes;
  // The type of the items of each List. The first one is not a type: it stands
  // for a List whose items are wrong, until type() tells the error.
  vector<Ty> lists{VOID_RETURN};
  // The types of the key and of the value of each Map. The first one stands for
  // a wrong Map, as in lists.
  vector<pair<Ty, Ty>> maps{{VOID_RETURN, VOID_RETURN}};
  Ty collectionFound = LIST; // what resolveType() points at
  bool collectionAhead(size_t at, const char *name);
  bool listAhead(size_t at) { return collectionAhead(at, "List"); }
  bool mapAhead(size_t at) { return collectionAhead(at, "Map"); }
  size_t typeEnd(size_t at);
  Ty listOf(Ty item);
  bool listItem(Ty ty);
  Ty mapOf(Ty key, Ty value);
  bool mapKey(Ty ty) { return ty == S || ty == I || ty == CHAR || ty == BYTE || ty == BOOL || isEnum(ty); }
  Ty innerType(const char *requirement, bool (Compiler::*accepted)(Ty));
  Ty collectionType();
  int debugType(Ty ty);
  void newCollection(Ty ty);
  void collectionWords(Ty ty, int at, vector<pair<int, Ty>> &found);
  void instanceCollections(Ty ty);
  Ty itemType(Ty ty) { return isMap(ty) ? maps[ty - MAP].second : lists[ty - LIST]; }
  bool itemAhead(const Var &v) { return isCollection(v.ty) && is("["); }
  void itemPlace(const Var &v);
  void itemCheck();
  void itemLoad(Ty ty, bool keep = false);
  void itemStore(Ty ty);
  void itemAssignment(const Var &v, bool forInit);
  Ty collectionCall(const Var &v);
  bool foreachAhead();
  void foreachLoop();
  set<string> walking; // the variables of the FOREACH around this point
  void scanInstances();
  // Every name declared at the top of a file, with the token that declares it.
  // The program has one namespace. A file sees its own names and those of the
  // files that it imports directly.
  deque<Module> modules; // the main file comes first
  deque<Native> natives; // compiled libraries of the program
  struct NativeCall {
    const Native *library;
    string symbol;
    vector<bool> narrow;
  };                                   // C int in each argument, then in the result
  map<string, NativeCall> nativeCalls; // by akdLang function
  vector<Module *> order, loading;     // dependencies first; files whose header is open
  const Module *module = nullptr;      // file being compiled
  map<string, size_t> origin;
  map<size_t, string> functionScopes; // declaration start -> namespace path
  map<string, size_t> namespaceRoots;
  string currentNamespace;
  void append(Module &m, const string &text);
  void enter(const Module &m) {
    module = &m;
    static_cast<Libraries &>(*this) = m.libs;
  }
  static string relative(const Module &m, const Module &from);
  string place(size_t at) { return relative(*t[at].module, modules.front()) + ":" + to_string(t[at].line); }
  void unique(size_t at) { unique(at, t[at].s); }
  void unique(size_t at, const string &name);
  static bool reaches(const Module *from, const Module *to, set<const Module *> &visited);
  [[noreturn]] void unseen(const Module &owner, size_t at);
  bool sees(const Module *owner) { return owner == module || module->direct.count(owner); }
  bool sees(const string &name) {
    auto at = origin.find(name);
    return at == origin.end() || sees(t[at->second].module);
  }
  // For a name already found: reject it if this file does not import its owner.
  void require(size_t at) {
    if (!sees(t[at].s)) unseen(*t[origin.at(t[at].s)].module, at);
  }
  void typeElsewhere();
  bool namespacePart(size_t at) const;
  bool functionToken(size_t at) { return at < t.size() && !t[at].literal && t[at].s.rfind("Fcc_", 0) == 0; }
  size_t functionRefEnd(size_t at);
  string functionRefName(size_t at);
  const Func *namedFunction(const string &name, size_t at);
  const Func *scopedFunction(const string &name, size_t at);
  const Func *findFunction(size_t at);
  const EnumValue *findEnumValue();
  static constexpr int descriptor = 4;
  int words(Ty ty) {
    return isStruct(ty) ? structs[ty - STRUCT].words : isArray(ty) ? descriptor : isRef(ty) ? 2 : 1;
  }
  const Ty *resolveType();
  bool isType() { return resolveType() != nullptr; }
  void rejectRef() {
    if (is("REF")) err("REF apenas em parametro e no argumento correspondente");
  }
  // Every error of CLASS tells the file and the line.
  [[noreturn]] void classErrAt(size_t pos, const Message &s) { throw SourceError(t.at(pos), s, true, true); }
  [[noreturn]] void classErr(const Message &s) { classErrAt(p, s); }
  bool declares(const set<string> &kinds, bool fback);
  bool hasBase(Ty ty) { return isClass(record(ty).base); }
  bool derives(Ty from, Ty to);
  const Field *findField(Ty &ty, const string &name);
  void checkAccess(Ty owner, Access access, const string &name, size_t at);
  size_t arity(size_t open);
  string overload(const string &key, size_t count);
  const Func *findMethod(Ty ty, const string &name, size_t at, size_t count = SIZE_MAX);
  const Func *findConstructor(Ty &ty, size_t count = 0);
  // Object orientation arrives in parts. The words of the next ones are not
  // reserved yet, so this runs only where the program is already wrong, and
  // never refuses a word that the program declared as a type or ENUM value.
  inline static const set<string> laterWords = {"STATIC", "CONSTRUCTOR", "IMPLEMENTS", "INTERFACE"};
  inline static const set<string> classWords = {"PRIVATE", "PROTECTED", "CLASS", "ECLASS", "PUBLIC",   "NEW",
                                                "EXTENDS", "SUPER",     "VIRT",  "OVRD",   "ABSTRACT", "FINAL"},
                                  modifiers = {"VIRT", "OVRD", "ABSTRACT", "FINAL"},
                                  topWords = {"CLASS", "STRUCT", "LIVE", "ENUM", "DEFINITION", "FBACK"};
  static constexpr const char *thisOutside = "this apenas em metodo ou construtor de CLASS";
  static constexpr const char *superOutside = "SUPER apenas em construtor de CLASS com EXTENDS";
  static constexpr const char *superLate = "SUPER precisa ser a primeira instrucao do construtor";
  void thisSpelling();
  void misplacedExtends();
  static string capitals(string s) {
    for (char &c : s) c = toupper((unsigned char)c);
    return s;
  }
  void misspelledClass();
  void rejectObjectWords();
  Ty type(bool fback = false);
  bool libraryName(const string &name);
  bool validName();
  string newName(const string &kind);
  void definition();
  void enumeration();
  // One field, from its type to the semicolon, for STRUCT and CLASS.
  struct FieldTexts {
    const char *type, *repeated, *array, *initial, *limit;
  };
  const Ty *instanceName();
  bool scientific(Ty ty) { return aggregate(ty) || ty == C || ty == B || ty == Q; }
  void fieldDeclaration(StructType &record, bool live, bool object, const FieldTexts &texts);
  void structure(bool live);
  // A method or constructor, in the order of the program. It is a function whose
  // name in funcs is Classe.Fcc_NOME, or Classe.Classe for the constructor. Its
  // types are read after every declaration, so they can come later in the file.
  // modifier is VIRT, OVRD, ABSTRACT or empty.
  struct Method {
    size_t start, at;
    string name, type;
    bool constructor;
    string modifier;
    bool final;
    int slot;
    Access access;
    bool shared = false;
  }; // start is that of the CLASS
  vector<Method> methods;
  map<size_t, size_t> methodAt; // by its first token
  map<string, size_t> methodNames;
  const Method *declaredMethod(Ty ty, const string &name);
  vector<size_t> modifierWords(const string &owner);
  string spelled(const vector<size_t> &at) {
    string s;
    for (size_t i : at) s += (s.empty() ? "" : " ") + t[i].s;
    return s;
  }
  void methodDeclaration(StructType &record, size_t start, bool visible, Access access, bool constructor,
                         bool result, const vector<size_t> &words);
  void classDeclaration(const vector<size_t> &words = {}, bool contract = false);
  bool closedAhead();
  [[noreturn]] void classOpen(size_t start) {
    errAt(start, {"CLASS sem fechamento: {0}; esperado ::ECLASS", {t[start].s}});
  }
  void baseClass(StructType &derived);
  void classWordsAhead(StructType &record, const vector<size_t> &words);
  void classBody(const vector<size_t> &words, bool contract);
  void fbackDeclaration();
  bool classAhead();
  struct Annotation {
    string target, name;
    int line;
    vector<string> args;
  };
  vector<Annotation> annotations;
  size_t annotationsAt();
  void annotate(size_t first, const string &target);
  void metadata() const;
  void definitions();
  string displayType(Ty ty, size_t at);

  Var variable(string s);
  Var writable(string s);
  int reserve(int size) {
    if (slots + size > 16384) err("limite de memoria local excedido");
    slots += size;
    return -8 * slots;
  }
  Var declare(string s, Ty ty, int count = 0, size_t at = string::npos);
  Var declareParameter(string s, Ty ty, size_t at);
  size_t afterIndices(size_t at);
  Var field(Var v);
  void loadSlot(const Var &v) {
    if (v.ref) a.load(v.ref);
    if (v.marks || v.ref) {
      a.emit({0x48, 0x8b, 0x80});
      a.u32(v.off);
    } else a.load(v.off);
  }
  void slotAddress(const Var &v) {
    if (v.ref) a.load(v.ref);
    a.emit({0x48, 0x8d, v.marks || v.ref ? 0x80 : 0x85});
    a.u32(v.off);
  }
  int descriptorLabel(Ty ty);
  void newInstance(Ty ty);
  int sizeWords(Ty ty);
  void references(Ty ty, int at, vector<uint64_t> &refs);
  // Emit a second entry only for functions reachable from a numerical
  // callback. The normal function still uses the original stack convention.
  bool tracked = false;
  map<int, int> variants;
  map<int, size_t> starts;
  vector<int> pending;
  int variant(int label);
  // Below the original locals: one byte per local slot, then one per
  // simultaneously live expression. Displacements are fixed at frame close.
  int depth = 0, temps = 0;
  int argWords = 0; // of the function being compiled
  vector<pair<int, int>> offsets;
  vector<pair<int, int>> locals;
  void tagOffset(int n);
  void clean() {
    if (tracked) {
      a.emit({0xc6, 0x85});
      tagOffset(depth);
      a.emit({0});
    }
  }
  void getTag() {
    if (tracked) {
      a.emit({0x0f, 0xb6, 0x95});
      tagOffset(depth);
    }
  }
  void putTag() {
    if (tracked) {
      a.emit({0x88, 0x95});
      tagOffset(depth);
      // CATCH stops when a marked value may have caused the error.
      if (usesTry) {
        a.emit({0x49, 0xbb});
        a.address(AK_LOST);
        a.emit({0x41, 0x08, 0x13}); // or [r11],dl
      }
    }
  }
  bool usesTry = false; // some file has the word TRY
  void numericRt(uint64_t plain, uint64_t tagged);
  void merge(int count = 2);
  void guard();
  void checked(Ty ty);
  void localTag(bool store);
  void elementMark(const Var &v, bool store);
  // R11 = address of the mark of the REF argument. Its bytes follow the words.
  void refMark(const Var &v) {
    a.emit({0x4c, 0x8b, 0x9d});
    a.u32(v.ref + 8);
  }
  void readValue(bool cell, const Var &v);
  void writeValue(bool cell, const Var &v);
  void tagAddress(bool dest);
  void localTags(bool dest, int off);
  void copyWords(int n) {
    a.emit({0xb9});
    a.u32(n);
    a.emit({0xf3, 0x48, 0xa5});
  }
  void copyBytes(int n) {
    a.emit({0xb9});
    a.u32(n);
    a.emit({0xf3, 0xa4});
  }
  void storeStruct(const Var &v);
  void localStruct(const Var &v);
  void clearStruct(const Var &v);
  void pushStruct(Ty ty);
  void returnStruct(Ty ty);
  void directTag(int off);
  void finishFrame(int &bytes);
  // Bool and Byte have distinct storage types. Only numeric consumers promote it.
  static Ty promoted(Ty t) { return (t == BOOL || t == BYTE) ? I : t; }
  bool numeric(Ty t) { return t <= D; }
  bool aggregate(Ty ty) { return ty == M || ty == V; }
  // this is a variable of the methods, declared by function().
  bool varToken() {
    return !t[p].literal && (t[p].s == "this" || t[p].s.rfind("$VR_", 0) == 0 || t[p].s.rfind("$VT_", 0) == 0);
  }
  string varIdent() {
    if (take("this")) return "this";
    return ident(t[p].s.rfind("$VT_", 0) == 0 ? "$VT_" : "$VR_");
  }
  string typedIdent(Ty ty);
  Ty address(Var v);
  void descriptorAddress(int off) {
    a.emit({0x48, 0x8d, 0x95});
    a.u32(off);
  } // rdx=rbp+off
  void elementAddress(const Var &v);
  void deref() { a.emit({0x48, 0x8b, 0x00}); }
  void storeptr() { a.emit({0x59, 0x48, 0x89, 0x01}); }
  void strlit(const string &s);

  static uint64_t bits(double x) {
    uint64_t b;
    memcpy(&b, &x, 8);
    return b;
  }
  void arg(int reg, uint64_t v) {
    a.emit({0x48, 0xb8 + reg});
    a.u64(v);
  } // rdi=7, rsi=6, rdx=2, rcx=1
  void rdi() { a.emit({0x48, 0x89, 0xc7}); }
  void rsi() { a.emit({0x48, 0x89, 0xc6}); }
  void alignStack() {
    a.emit({0x49, 0x89, 0xe2, 0x48, 0x83, 0xe4, 0xf0, 0x48, 0x83, 0xec, 0x10, 0x4c, 0x89, 0x14, 0x24});
  }
  void rt(uint64_t addr);
  // Calls the runtime only when the condition holds, with the same effect of an
  // rt() in place of what is common.
  template <class Common> void rarely(int cc, uint64_t addr, int operand, Common common) {
    int from = a.label(), back = a.label();
    a.jcc(cc, from);
    common();
    a.mark(back);
    a.cold.push_back({from, back, currentLine, addr, operand});
  }
  void rarely(int cc, uint64_t addr, int operand = 0) {
    rarely(cc, addr, operand, [] {});
  }
  void rarePaths();
  Ty realBinary(const string &op, Ty l, Ty r, Ty ty);
  void roundFloat() { a.emit({0xf2, 0x0f, 0x5a, 0xc0, 0xf3, 0x0f, 0x5a, 0xc0}); } // xmm0=(double)(float)xmm0
  void toReal(Ty from, Ty to);
  string tyName(Ty ty);
  void convert(Ty from, Ty to, size_t start = size_t(-1), size_t expectedAt = string::npos);
  void truth(Ty ty) {
    ty = promoted(ty);
    if (!numeric(ty)) err("condicao numerica esperada");
    if (ty != I) {
      rdi();
      arg(6, ty);
      rt(AK_TRUTH);
    }
    a.test();
  }
  void textout(const string &s);
  const map<string, pair<int, int>> built = {
      {"Fcc_SQRT", {0, 1}},      {"Fcc_SIN", {1, 1}},   {"Fcc_COS", {2, 1}},   {"Fcc_TAN", {3, 1}},
      {"Fcc_LN", {4, 1}},        {"Fcc_LOG", {5, 1}},   {"Fcc_LOG10", {5, 1}}, {"Fcc_EXP", {6, 1}},
      {"Fcc_ABS", {7, 1}},       {"Fcc_POW", {8, 2}},   {"Fcc_FLOOR", {9, 1}}, {"Fcc_CEIL", {10, 1}},
      {"Fcc_ISFINITE", {11, 1}}, {"Fcc_ISNAN", {12, 1}}};
  const map<string, pair<int, vector<Ty>>> fb = {
      {"Fcc_OPEN", {0, {S, S}}}, {"Fcc_CLOSE", {1, {H}}},  {"Fcc_READ", {2, {H}}},  {"Fcc_WRITE", {3, {H, S}}},
      {"Fcc_EOF", {4, {H}}},     {"Fcc_DELETE", {5, {S}}}, {"Fcc_EXISTS", {6, {S}}}};
  struct MatFn {
    int op;
    Ty ret;
    vector<Ty> args;
  };
  const map<string, MatFn> mb = {{"Fcc_MATMUL", {0, M, {M, M}}}, {"Fcc_MATADD", {1, M, {M, M}}},
                                 {"Fcc_MATSUB", {2, M, {M, M}}}, {"Fcc_DET", {3, D, {M}}},
                                 {"Fcc_INV", {4, M, {M}}},       {"Fcc_TRANSPOSE", {5, M, {M}}},
                                 {"Fcc_IDENTITY", {6, M, {I}}},  {"Fcc_TRACE", {7, D, {M}}},
                                 {"Fcc_SOLVE", {8, V, {M, V}}},  {"Fcc_DOT", {9, D, {V, V}}},
                                 {"Fcc_CROSS", {10, V, {V, V}}}, {"Fcc_NORM", {11, D, {V}}},
                                 {"Fcc_ROWS", {12, I, {M}}},     {"Fcc_COLS", {13, I, {M}}},
                                 {"Fcc_LEN", {14, I, {V}}},      {"Fcc_GAUSSJORDAN", {16, V, {M, V}}},
                                 {"Fcc_RREF", {17, M, {M}}},     {"Fcc_RANK", {18, I, {M}}},
                                 {"Fcc_LU", {19, M, {M}}},       {"Fcc_LUSOLVE", {20, V, {M, V}}},
                                 {"Fcc_LUDET", {21, D, {M}}}};
  const map<string, MatFn> sb = {{"Fcc_MEAN", {0, D, {V}}},
                                 {"Fcc_MEDIAN", {1, D, {V}}},
                                 {"Fcc_MODE", {2, D, {V}}},
                                 {"Fcc_VARIANCE", {3, D, {V}}},
                                 {"Fcc_STDDEV", {4, D, {V}}},
                                 {"Fcc_MIN", {5, D, {V}}},
                                 {"Fcc_MAX", {6, D, {V}}},
                                 {"Fcc_SUM", {7, D, {V}}},
                                 {"Fcc_PERCENTILE", {8, D, {V, D}}},
                                 {"Fcc_COVARIANCE", {9, D, {V, V}}},
                                 {"Fcc_CORRELATION", {10, D, {V, V}}},
                                 {"Fcc_REGRESSION", {11, V, {V, V}}},
                                 {"Fcc_GEOMEAN", {12, D, {V}}},
                                 {"Fcc_HARMEAN", {13, D, {V}}},
                                 {"Fcc_QUARTILE", {14, D, {V, I}}},
                                 {"Fcc_SAMPLEVAR", {15, D, {V}}},
                                 {"Fcc_SAMPLESTD", {16, D, {V}}},
                                 {"Fcc_SEED", {32, I, {I}}},
                                 {"Fcc_RANDOM", {33, D, {}}},
                                 {"Fcc_RANDINT", {34, I, {I, I}}},
                                 {"Fcc_UNIFORM", {35, D, {D, D}}},
                                 {"Fcc_NORMAL", {36, D, {D, D}}},
                                 {"Fcc_SHUFFLE", {37, V, {V}}},
                                 {"Fcc_FACTORIAL", {64, I, {I}}},
                                 {"Fcc_COMBINATION", {65, I, {I, I}}},
                                 {"Fcc_PERMUTATION", {66, I, {I, I}}},
                                 {"Fcc_BINOMIAL", {67, D, {I, I, D}}},
                                 {"Fcc_POISSON", {68, D, {D, I}}},
                                 {"Fcc_GAUSSIAN", {69, D, {D, D, D}}}};
  const map<string, MatFn> ab = {
      {"Fcc_COMPLEX", {0, C, {D, D}}},     {"Fcc_REAL", {1, D, {C}}},       {"Fcc_IMAG", {2, D, {C}}},
      {"Fcc_CABS", {3, D, {C}}},           {"Fcc_CARG", {4, D, {C}}},       {"Fcc_CONJ", {5, C, {C}}},
      {"Fcc_CADD", {6, C, {C, C}}},        {"Fcc_CSUB", {7, C, {C, C}}},    {"Fcc_CMUL", {8, C, {C, C}}},
      {"Fcc_CDIV", {9, C, {C, C}}},        {"Fcc_CSQRT", {10, C, {C}}},     {"Fcc_CEXP", {11, C, {C}}},
      {"Fcc_CLOG", {12, C, {C}}},          {"Fcc_CSIN", {13, C, {C}}},      {"Fcc_CCOS", {14, C, {C}}},
      {"Fcc_CPOW", {15, C, {C, C}}},       {"Fcc_BIGINT", {32, B, {S}}},    {"Fcc_BIGADD", {33, B, {B, B}}},
      {"Fcc_BIGSUB", {34, B, {B, B}}},     {"Fcc_BIGMUL", {35, B, {B, B}}}, {"Fcc_BIGQUOT", {36, B, {B, B}}},
      {"Fcc_BIGMOD", {37, B, {B, B}}},     {"Fcc_BIGPOW", {38, B, {B, I}}}, {"Fcc_BIGGCD", {39, B, {B, B}}},
      {"Fcc_BIGCMP", {40, I, {B, B}}},     {"Fcc_BIGFACT", {41, B, {I}}},   {"Fcc_BIGRAT", {48, Q, {S}}},
      {"Fcc_RATFROM", {49, Q, {B, B}}},    {"Fcc_RATADD", {50, Q, {Q, Q}}}, {"Fcc_RATSUB", {51, Q, {Q, Q}}},
      {"Fcc_RATMUL", {52, Q, {Q, Q}}},     {"Fcc_RATDIV", {53, Q, {Q, Q}}}, {"Fcc_RATCMP", {54, I, {Q, Q}}},
      {"Fcc_BIGDECIMAL", {55, S, {Q, I}}}, {"Fcc_RATNUM", {56, B, {Q}}},    {"Fcc_RATDEN", {57, B, {Q}}}};
  bool matrixEnabled(const string &s);
  bool advEnabled(const string &s) {
    auto it = ab.find(s);
    return it != ab.end() && (it->second.op < 32 ? complexlib : maglib);
  }
  bool sciEnabled(const string &s);
  const map<string, int> fluxOps = {
      {"Fcc_INTERPLIN", 3}, {"Fcc_LAGRANGE", 4}, {"Fcc_DERIV", 0}, {"Fcc_SIMPSON", 1}, {"Fcc_TRAPEZOID", 2}};
  const map<string, int> solverOps = {{"Fcc_NEWTON", 0}, {"Fcc_BISECTION", 1},   {"Fcc_SECANT", 2},
                                      {"Fcc_JACOBI", 3}, {"Fcc_GAUSSSEIDEL", 4}, {"Fcc_NEWTONSYSTEM", 5}};
  Ty iterativeCall(uint64_t target);
  int callbackBridge(int target, bool solving = true);
  Ty interpolationCall(bool lagrange);
  Ty systemCall();
  Ty numericalCall(int op, bool solving);
  void pushArray(Ty expected);
  void pushReference(Ty expected, size_t expectedAt);
  string signature(const Func &f);
  bool sameSignature(const Func &x, const Func &y);
  // The name of a function of the program, or a parameter passed on.
  void pushFunction(Ty expected, vector<int> &roots) {
    pushFunction(roots, fbacks[expected - FBACK].sign, "FBACK " + tyName(expected));
  }
  void pushFunction(vector<int> &roots, const Func &want, const string &kind);
  void releaseReceivers(const vector<int> &roots);
  static Ty libraryType(char letter);
  static const Func *libraryCallback(char letter);
  bool usesNative = false; // some library needs the dynamic runtime
  // The new functions of AKFILE, AKMATH and AKMAG do not reserve their names: a
  // program written before them may have its own.
  static bool grown(const LibraryFunction &f) {
    return !strcmp(f.lib, "AKFILE") || !strcmp(f.lib, "AKMATH") || !strcmp(f.lib, "AKMAG");
  }
  bool tableEnabled(const string &s);
  bool tableReserved(const string &s) { return tableEnabled(s) && !grown(*tableFunction(s)); }
  Ty tableCall(const LibraryFunction &f);
  Ty fbackCall(const Var &v);
  void callFunction(const Func &f, int slot);
  void virtualEntry(const Func &f);
  void callVirtual(const Func &f, int size);
  void emitTables();
  bool constructing = false; // the function being compiled is a constructor
  void userCall(const Func &f, int slot = 0, bool written = true, bool direct = false);
  size_t methodAhead();
  Ty chain(Ty ty);
  Ty methodCall(const Var &v);
  Ty superMethod();
  bool superAhead() { return is("SUPER") && is(".", 1); }
  // The constructor of the base, on the object of the one being compiled. The
  // nearest base that has one starts those before it.
  size_t superAt = 0; // where SUPER(...) is accepted, or zero
  const Func *baseConstructor(size_t count = 0);
  bool derivedConstructor() { return constructing && hasBase(vars.at("this").ty); }
  void startBase();
  [[noreturn]] void missingSuper(size_t at, Ty derived);
  void superCall();
  void objectAccess(Ty ty);
  Ty creation(bool *chained = nullptr);
  void construct(Ty dest, Ty source, size_t start);
  void enumName(Ty ty);
  bool classAccess() { return !t[p].literal && classTypes.count(t[p].s) && is(".", 1); }
  void staticAddress(int i) {
    a.emit({0x48, 0xb8});
    a.address(AK_CLASS_STATICS);
    a.emit({0x48, 0x05});
    a.u32(8 * i);
  }
  Ty staticMember(bool instruction);
  void initializeStatics();
  bool statement = false; // the call being compiled is a whole statement
  // The parser is recursive. Without a limit, a source with too many levels of
  // blocks, parentheses, operators or chained calls would exhaust the stack.
  static constexpr int NESTING_LIMIT = 256;
  int nesting = 0;
  [[noreturn]] void tooDeep() { err({"aninhamento acima do limite de {0} niveis", {to_string(NESTING_LIMIT)}}); }
  struct Level {
    Compiler &c;
    explicit Level(Compiler &owner) : c(owner) {
      if (c.nesting >= NESTING_LIMIT) c.tooDeep();
      ++c.nesting;
    }
    ~Level() { --c.nesting; }
    Level(const Level &) = delete;
    Level &operator=(const Level &) = delete;
  };
  Ty primary();
  Ty checkedType(Ty source);
  Ty power();
  void negate(Ty x) {
    if (x == I) {
      rdi();
      rt(AK_INEG);
    } else {
      a.emit({0x48, 0xb9});
      a.u64(1ULL << 63);
      a.emit({0x48, 0x31, 0xc8});
    }
  }
  void constantValue(const Var &v);
  void constantDeclaration();
  Ty unary();
  Ty binary(const string &op, Ty l, Ty r);
  Ty mul();
  Ty add() {
    Ty x = mul();
    while (is("+") || is("-")) {
      string op = t[p++].s;
      a.emit({0x50});
      if (tracked) ++depth;
      Ty y = mul();
      merge();
      x = binary(op, x, y);
    }
    return x;
  }
  Ty cmp();
  Ty eq();
  Ty land();
  Ty expr();
  int dimension();
  void matinit(Var v, int r, int c);
  void compoundAssignment(const Var &v, bool cell, bool decl, bool forInit);
  int64_t literalSize();
  int64_t arraySize();
  void arrayDeclaration(const string &s, Ty ty, size_t declAt);
  // Comma-separated declarations are limited to local scalar values, not
  // arrays, matrices, records, file/connection handles or FOR clauses.
  bool scalarDeclarator(Ty ty) { return ty <= S || (ty >= C && ty <= CHAR) || isEnum(ty); }
  void store(Var v, bool decl, bool forInit);
  void assignment(bool forInit = false, bool allowMultiple = false);
  // Innermost loop last. SWITCH does not add an entry, so BREAK inside a CASE
  // leaves the enclosing loop. Statements keep the native stack balanced, so a
  // plain jump is enough.
  struct Loop {
    int next, end;
    bool jumps = false;
    size_t tries = 0; // those open outside the loop
  };
  vector<Loop> loops;
  // Each open TRY has a Catch of the runtime in the frame, linked to the one
  // outside it, and ak_catcher points at the innermost. Any way out of a TRY
  // that is not an error puts back the one outside.
  static constexpr int catchWords = 13;
  vector<int> tries;
  Ty errorType = I;    // the STRUCT of CATCH, created by the first one
  set<string> caught;  // variables of the CATCH blocks being compiled
  bool blockWord(const char *name);
  bool tryAhead() { return blockWord("TRY"); }
  bool throwAhead() { return is("THROW") && !is("::", 1) && !isType(); }
  void leaveTries(size_t open);
  bool tryBlock();
  void caughtError(size_t at);
  void throwing();
  bool loopBody(int next, int end, const string &close, bool *jumps = nullptr);
  void loopJump();
  bool doLoop();
  void assertion();
  int64_t caseConstant(Ty ty);
  bool switchBody();
  bool word(const set<string> &words) { return !t[p].literal && words.count(t[p].s); }
  bool compound();
  bool simple();
  bool sequence();
  bool block(string end) {
    bool returns = sequence();
    need("::");
    need(end);
    return returns;
  }
  bool ifbody(int end);
  bool reported(const SourceError &e);
  bool stmt();
  void rejectDeclaration();
  bool stmtImpl();
  Ty returnType() {
    rejectDeclaration();
    if (is("CONST")) err("CONST apenas dentro de funcao");
    return take("Void") ? VOID_RETURN : type();
  }
  pair<string, Ty> parameter();
  string newFunctionName();
  bool libraryFunction(const string &s);
  // A library ends in ::ELIB, any other file in <EOF>.
  bool atEnd() { return is("<EOF>") || (!module->library.empty() && is("::") && is("ELIB", 1)); }
  void parameters(vector<Ty> &args, vector<size_t> &argAt, bool abstract = false);
  void bindContracts();
  void methodSignatures();
  void signatures(Module &owner);
  string prototype(const string &text, Ty ty, const vector<Ty> &args, vector<bool> &narrow);
  void nativeSignature(const string &name, Ty ty, const vector<Ty> &args, size_t result,
                       const vector<size_t> &argAt);
  void loadNatives();
  void nativeFunction(const Func &f, size_t start);
  void function();
  void library(Module &m);
  void header(Module &m);
  static void exportedFunctions(const string &file, set<string> &names);
  void importNative(Module &from, size_t at);
  void importFile(Module &from);
  void libraryConflicts();
  bool dynamic() { return usesNative || !natives.empty(); }
  vector<uint8_t> compile();
};
