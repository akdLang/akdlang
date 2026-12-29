#include "../compiler.hpp"
#include <elf.h>

// LIB Nome :: declarations and functions ::ELIB. The names of libraries are
 // apart from those of types, but unique in the program.
auto Compiler::library(Module& m) -> void {
  static const set<string> native={"MATH","AKMATH","FILE","AKFILE","AKTRIX","AKSOLVER","AKFLUX","AKSTAT","AKRAND","AKPROB","AKCOMPLEX","AKMAG"};
  if(!validName()||native.count(t[p].s)||tableLibrary(t[p].s))err({"nome de LIB invalido ou reservado: {0}",{t[p].s}});
  for(auto& other:modules)if(other.library==t[p].s)
   err({"LIB repetida: {0} em {1} e {2}",{t[p].s,place(other.libraryAt),place(p)}});
  m.libraryAt=p;m.library=t[p++].s;
  need("::");
 }

// CALL_LIB, IMPORT and IMPORT_LIB, in any order. An imported file is read here, so the
 // files end up in order with every one after those that it imports.
auto Compiler::header(Module& m) -> void {
  loading.push_back(&m);
  for(;;){
   if(take("CALL_LIB")){
    imports.insert(t[p].s);if(take("MATH")||take("AKMATH"))math=true;else if(take("FILE")||take("AKFILE"))files=true;else if(take("AKTRIX"))trix=true;else if(take("AKSOLVER"))solver=true;else if(take("AKFLUX"))flux=true;else if(take("AKSTAT"))statlib=true;else if(take("AKRAND"))randlib=true;else if(take("AKPROB"))problib=true;else if(take("AKCOMPLEX"))complexlib=true;else if(take("AKMAG"))maglib=true;else if(!t[p].literal&&tableLibrary(t[p].s))++p;else err("biblioteca desconhecida");
    need(";");
   }else if(is("IMPORT")||is("IMPORT_LIB"))importFile(m);
   else break;
  }
  if(take("LIB"))library(m);
  loading.pop_back();
  m.libs=*this;m.body=p;
  order.push_back(&m);
 }

// The functions that a compiled library offers, read without loading it.
auto Compiler::exportedFunctions(const string& file,set<string>& names) -> void {
  auto get=[&](uint64_t at,auto& value){
   if(at>file.size()||file.size()-at<sizeof value)return false;
   memcpy(&value,file.data()+at,sizeof value);return true;
  };
  Elf64_Ehdr h;
  if(!get(0,h)||memcmp(h.e_ident,ELFMAG,SELFMAG)||h.e_ident[EI_CLASS]!=ELFCLASS64||h.e_machine!=EM_X86_64||h.e_type!=ET_DYN)return;
  for(int i=0;i<h.e_shnum;i++){
   Elf64_Shdr table,text;Elf64_Sym symbol;
   if(!get(h.e_shoff+uint64_t(i)*sizeof table,table)||table.sh_type!=SHT_DYNSYM)continue;
   if(!get(h.e_shoff+uint64_t(table.sh_link)*sizeof text,text))continue;
   for(uint64_t at=0;at+sizeof symbol<=table.sh_size&&get(table.sh_offset+at,symbol);at+=sizeof symbol){
    const int type=ELF64_ST_TYPE(symbol.st_info);
    const uint64_t name=text.sh_offset+symbol.st_name;
    if(symbol.st_shndx!=SHN_UNDEF&&(type==STT_FUNC||type==STT_GNU_IFUNC)&&name<file.size())
     names.insert(file.substr(name,file.find('\0',name)-name));
   }
  }
 }

auto Compiler::importNative(Module& from,size_t at) -> void {
  const string written=t[at].s;
  Native n;
  const filesystem::path path=(filesystem::path(from.path).parent_path()/written).lexically_normal();
  n.path=path.string();n.name=path.filename().string();
  error_code ec;
  n.file=filesystem::canonical(path,ec);
  if(ec==errc::no_such_file_or_directory)errAt(at,{"biblioteca compilada inexistente: {0}",{written}});
  if(from.natives.empty())from.nativeAt=at;
  for(size_t i=0;i<natives.size();i++){
   if(natives[i].file==n.file){from.natives.insert(i);return;}
   // Both would be looked up by the same name beside the executable.
   if(natives[i].name==n.name)errAt(at,{"bibliotecas compiladas com o mesmo nome: {0} e {1}",{natives[i].path,n.path}});
  }
  ifstream input;
  if(!ec&&filesystem::is_regular_file(n.file,ec))input.open(n.file,ios::binary);
  if(!input.is_open())errAt(at,{"biblioteca compilada ilegivel: {0}",{written}});
  exportedFunctions(string((istreambuf_iterator<char>(input)),{}),n.exported);
  if(n.exported.empty())errAt(at,{"biblioteca compilada invalida ou sem funcoes para Linux x86-64: {0}",{written}});
  from.natives.insert(natives.size());
  natives.push_back(n);
 }

auto Compiler::importFile(Module& from) -> void {
  const string command=t[p++].s;
  const bool library=command=="IMPORT_LIB";
  size_t at=p;
  const string written=t[p].s;
  if(!t[p].literal||t[p].scalar>=0||written.empty()||filesystem::path(written).is_absolute())err({"{0} requer caminho relativo entre aspas",{command}});
  ++p;need(";");
  const string name=filesystem::path(written).filename().string();
  if(filesystem::path(name).extension()==".so"||name.find(".so.")!=string::npos){
   if(!library)errAt(at,{"biblioteca compilada: use IMPORT_LIB \"{0}\" em um arquivo com LIB",{written}});
   importNative(from,at);
   return;
  }
  // Each command has its own kind of file.
  auto check=[&](const Module& m){
   // A misplaced LIB or ELIB has a better message of its own, further on.
   auto misplaced=[&](const Token& x){return x.module==&m&&!x.literal&&(x.s=="LIB"||x.s=="ELIB");};
   if(library&&m.library.empty()&&none_of(t.begin(),t.end(),misplaced))errAt(at,{"arquivo sem LIB: use IMPORT \"{0}\"",{written}});
   if(!library&&!m.library.empty())errAt(at,{"arquivo com LIB {0}: use IMPORT_LIB \"{1}\"",{m.library,written}});
  };
  error_code ec;
  const auto file=filesystem::canonical(filesystem::path(from.path).parent_path()/written,ec);
  if(ec==errc::no_such_file_or_directory)errAt(at,{"arquivo importado inexistente: {0}",{written}});
  ifstream input;
  if(!ec&&filesystem::is_regular_file(file,ec))input.open(file,ios::binary);
  if(!input.is_open())errAt(at,{"arquivo importado ilegivel: {0}",{written}});
  if(filesystem::path(name).extension()!=".akdl")errAt(at,{"arquivo fonte deve usar a extensao .akdl: {0}",{written}});
  auto known=find_if(modules.begin(),modules.end(),[&](const Module& m){return m.path==file.string();});
  auto open=find_if(loading.begin(),loading.end(),[&](const Module* m){return m->path==file.string();});
  if(open!=loading.end()){
   string chain;
   for(auto m=open;m!=loading.end();++m)chain+=relative(**m,modules.front())+" -> ";
   errAt(at,{"importacao circular: {0}{1}",{chain,relative(**open,modules.front())}});
  }
  if(known!=modules.end()){check(*known);from.direct.emplace(&*known,at);return;}
  Module& m=modules.emplace_back();
  m.path=file.string();m.imported=true;
  from.direct.emplace(&m,at);
  const size_t next=p;
  const Libraries mine=*this;
  static_cast<Libraries&>(*this)={};
  p=t.size();
  append(m,string((istreambuf_iterator<char>(input)),{}));
  header(m);
  static_cast<Libraries&>(*this)=mine;
  p=next;
  check(m);
 }

// A library must not silently win over an imported declaration.
auto Compiler::libraryConflicts() -> void {
  for(auto& name:origin){
   auto used=module->direct.find(t[name.second].module);
   if(used!=module->direct.end()&&(libraryName(name.first)||libraryFunction(name.first)))
    errAt(used->second,{"nome importado conflita com CALL_LIB deste arquivo: {0} em {1}",{name.first,place(name.second)}});
  }
 }
