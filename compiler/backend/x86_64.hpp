#pragma once

#include "../common.hpp"
#include "runtime_blob.h"

struct Asm {
  vector<uint8_t> b;
  vector<int> labels;
  struct Fix {
    int at, id;
  };
  vector<Fix> fix;
  vector<pair<int, string>> data;
  void emit(initializer_list<int> x) {
    for (int v : x) b.push_back(v);
  }
  vector<int> runtimeAt; // addresses of the static runtime
  // Rare paths of the function being compiled. They follow its last instruction,
  // so that the common path has no jump. Here, and not in Compiler, to go back
  // with the code when a statement has an error.
  struct Cold {
    int from, back, line;
    uint64_t runtime;
    int operand;
  };
  vector<Cold> cold;
  void address(uint64_t x) {
    runtimeAt.push_back(b.size());
    u64(x);
  }
  // A program with a compiled library runs on the dynamic runtime.
  void nativeRuntime() {
    for (int at : runtimeAt) {
      uint64_t x;
      memcpy(&x, &b[at], 8);
      for (auto &pair : runtime_native_map)
        if (pair[0] == x) {
          memcpy(&b[at], &pair[1], 8);
          break;
        }
    }
  }
  void u32(uint32_t x) {
    for (int i = 0; i < 4; i++) b.push_back(x >> (8 * i));
  }
  void jcc(int cc, int l) {
    emit({0x0f, cc});
    rel(l);
  }
  void u64(uint64_t x) {
    for (int i = 0; i < 8; i++) b.push_back(x >> (8 * i));
  }
  int label() {
    labels.push_back(-1);
    return labels.size() - 1;
  }
  void mark(int l) {
    if (labels[l] != -1) throw runtime_error("rotulo duplicado");
    labels[l] = b.size();
  }
  void patch(int p, int32_t x) {
    for (int i = 0; i < 4; i++) b[p + i] = uint32_t(x) >> (i * 8);
  }
  void rel(int l) {
    fix.push_back({(int)b.size(), l});
    u32(0);
  }
  void jmp(int l) {
    emit({0xe9});
    rel(l);
  }
  void jz(int l) {
    emit({0x0f, 0x84});
    rel(l);
  }
  void jnz(int l) {
    emit({0x0f, 0x85});
    rel(l);
  }
  void call(int l) {
    emit({0xe8});
    rel(l);
  }
  void imm(int64_t x) {
    emit({0x48, 0xb8});
    u64(x);
  }
  void load(int d) {
    emit({0x48, 0x8b, 0x85});
    u32(d);
  }
  void store(int d) {
    emit({0x48, 0x89, 0x85});
    u32(d);
  }
  void test() { emit({0x48, 0x85, 0xc0}); }
  void boolean(int cc) { emit({0x0f, cc, 0xc0, 0x48, 0x0f, 0xb6, 0xc0}); }
  void write(const string &s) {
    if (s.empty()) return;
    int l = label();
    data.push_back({l, s});
    emit({0xb8, 1, 0, 0, 0, 0xbf, 1, 0, 0, 0, 0x48, 0x8d, 0x35});
    rel(l);
    emit({0xba});
    u32(s.size());
    emit({0x0f, 0x05});
  }
  void finish() {
    for (auto &d : data) {
      mark(d.first);
      b.insert(b.end(), d.second.begin(), d.second.end());
    }
    for (auto f : fix) {
      if (labels[f.id] < 0) throw runtime_error("rotulo nao resolvido");
      patch(f.at, labels[f.id] - f.at - 4);
    }
  }
};
