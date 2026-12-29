#pragma once

#include "../frontend/token.hpp"

// What takes the place of {0}, {1} and {2} in a message.
struct Arguments {
  string value[3];
  size_t count;
  Arguments() : count(0) {}
  Arguments(string a) : count(1) { value[0].swap(a); }
  Arguments(string a, string b) : count(2) {
    value[0].swap(a);
    value[1].swap(b);
  }
  Arguments(string a, string b, string c) : count(3) {
    value[0].swap(a);
    value[1].swap(b);
    value[2].swap(c);
  }
};
// A message in the language of the user. source is the technical reference,
// which the editor and the compiler itself use to tell messages apart.
struct Message {
  string source, text, id;
  Message(const char *format, Arguments args = Arguments());
  static string fill(string_view format, const Arguments &args) {
    string out;
    for (size_t i = 0; i < format.size(); i++) {
      const size_t n = format[i] == '{' ? size_t(format[i + 1] - '0') : 3; // no text ends in {
      if (n < args.count) {
        out += args.value[n];
        i += 2;
      } else out += format[i];
    }
    return out;
  }
};
struct SourceError : runtime_error {
  Token token;
  Message message;
  string detail; // detail is the reference text
  // named also shows the path when the error is in the main file.
  SourceError(Token t, const Message &m, bool found = true, bool named = false)
      : runtime_error(place(t, m, found, named)), token(t), message(m), detail(m.source) {}
  static string place(const Token &t, const Message &m, bool found, bool named) {
    const string text = Message("linha {0}: {1}", {to_string(t.line), m.text}).text;
    return (t.imported() || named ? t.module->path + ": " : "") + text +
           (found ? Message(" (encontrado: {0})", {t.s}).text : "");
  }
};

struct Compiler;
void printDiag(const SourceError &, bool structured, const Compiler * = nullptr);
string jsonstr(const string &);
