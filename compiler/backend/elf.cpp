#include "elf.hpp"
#include <cstring>
#include <elf.h>
#include <fstream>
#include <sys/stat.h>
#define AKD_EMBED_IMAGES
#include "runtime_blob.h"
#undef AKD_EMBED_IMAGES

using namespace std;

void elf(const string &out, const vector<uint8_t> &code, bool native) {
  vector<uint8_t> b(runtime_blob, runtime_blob + sizeof(runtime_blob));
  if (native) b.assign(runtime_native_blob, runtime_native_blob + sizeof(runtime_native_blob));
  Elf64_Ehdr h;
  memcpy(&h, b.data(), sizeof h);
  size_t off = (b.size() + 4095) & ~size_t(4095);
  bool found = false;
  for (int i = 0; i < h.e_phnum; i++) {
    size_t pos = h.e_phoff + i * h.e_phentsize;
    Elf64_Phdr ph;
    memcpy(&ph, b.data() + pos, sizeof ph);
    if (ph.p_type == PT_NOTE) {
      ph = {};
      ph.p_type = PT_LOAD;
      ph.p_flags = PF_R | PF_X;
      ph.p_offset = off;
      ph.p_vaddr = ph.p_paddr = 0x10000000;
      ph.p_filesz = ph.p_memsz = code.size();
      ph.p_align = 4096;
      memcpy(b.data() + pos, &ph, sizeof ph);
      found = true;
      break;
    }
  }
  if (!found) throw runtime_error("runtime ELF sem segmento disponivel");
  b.resize(off);
  b.insert(b.end(), code.begin(), code.end());
  ofstream f(out, ios::binary | ios::trunc);
  if (!f) throw runtime_error("nao foi possivel criar executavel");
  f.write((const char *)b.data(), b.size());
  f.close();
  if (!f || chmod(out.c_str(), 0755)) throw runtime_error("falha ao gravar ou tornar executavel");
}
