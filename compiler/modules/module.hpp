#pragma once

#include "../common.hpp"

// What the CALL_LIB lines of one file enable.
struct Libraries {
  bool solver = false, flux = false, math = false, files = false, trix = false, statlib = false, randlib = false,
       problib = false, complexlib = false, maglib = false;
  set<string> imports;
};
// One source file. Its tokens are a run of the token vector, closed by <EOF>.
struct Module {
  string path;
  bool imported = false; // false for the file given on the command line
  Libraries libs;
  map<const Module *, size_t> direct; // imported file and the token of its path
  size_t body = 0, functions = 0;     // tokens after the header and after the types
  vector<size_t> functionStarts;      // top-level and namespace functions, in source order
  int source = -1;                    // label of the path, for runtime errors
  string library;                     // name in LIB, empty for a plain source file
  size_t libraryAt = 0;               // token of that name
  set<size_t> natives;                // compiled libraries that the file imports
  size_t nativeAt = 0;                // token of the path of the first one
};
// A compiled library (.so) and the functions of it that the program declares.
struct Native {
  string name, path;     // file name, and the path used to compile
  filesystem::path file; // canonical, the identity of the library
  set<string> exported;
  map<string, int> used; // function and its position in ak_native_functions
};
// A function of the libraries in libraries/. args has one letter per
// argument and ret one for the result, explained in libs.def.
struct LibraryFunction {
  const char *lib, *name, *ret, *args;
  int index;
  bool native;
};

const LibraryFunction *tableFunction(const string &name);
bool tableLibrary(const string &name);
