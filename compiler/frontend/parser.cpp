#include "../compiler.hpp"

auto Compiler::need(string s) -> void {
  if (!take(s)) {
    misplacedExtends();
    if (s == ";" && p > 0) {
      Token at = t.at(p), prev = t.at(p - 1);
      at.offset = prev.offset + prev.length;
      at.length = 0;
      at.line = prev.line;
      throw SourceError(at, "esperado ';'");
    }
    err({"esperado '{0}'", {s}});
  }
}

auto Compiler::ident(string prefix) -> string {
  misplacedExtends();
  if (t[p].literal || t[p].s.rfind(prefix, 0) != 0 || t[p].s.size() == prefix.size()) {
    err({"identificador esperado: {0}", {prefix}});
  }
  string s = t[p++].s;
  for (char c : s.substr(prefix.size()))
    if (!isalnum((unsigned char)c) && c != '_') errAt(p - 1, "identificador invalido");
  return s;
}
