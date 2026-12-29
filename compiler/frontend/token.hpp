#pragma once

#include "../modules/module.hpp"

struct Token {
  string s;
  int line;
  bool literal = false;
  size_t offset = 0, length = 0;
  int scalar = -1;
  int64_t radixValue = -1;
  const Module *module = nullptr;
  bool imported() const { return module && module->imported; }
};
