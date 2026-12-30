#include "compiler.hpp"

auto Compiler::compile() -> vector<uint8_t> {
  if(!errors.empty())return {};
  usesTry=any_of(t.begin(),t.end(),[](const Token& x){return x.s=="TRY"&&!x.literal;});
  header(modules.front());
  if(!errors.empty())return {};
  for(Module* m:order){
   enter(*m);p=m->body;
   libraryConflicts();
   scanInstances();definitions();
   if(m->library.empty()&&!m->natives.empty())errAt(m->nativeAt,"IMPORT_LIB de biblioteca compilada so vale em arquivo com LIB");
   m->functions=p;
   methodSignatures();p=m->functions;
   signatures(*m);
  }
  bindContracts();
  for(const auto& root:namespaceRoots)if(origin.count(root.first))errAt(root.second,{"nome de {0} invalido ou reservado: {1}",{"NAMESPACE",root.first}});
  // A library given on the command line is checked in full, then rejected.
  const Module& main=modules.front();
  const bool program=main.library.empty();
  if(program&&!(editor&&!funcs.count("Fcc_MAIN"))&&(!funcs.count("Fcc_MAIN")||funcs.at("Fcc_MAIN").ty!=I||!funcs.at("Fcc_MAIN").args.empty()))err("Int Fcc_MAIN sem argumentos obrigatoria");
  if(modules.size()>1)for(Module& m:modules){
   m.source=a.label();
   a.data.push_back({m.source,(m.imported?m.path:sourceName)+'\0'});
  }
  if(program&&funcs.count("Fcc_MAIN")){strlit(sourceName);a.emit({0x49,0xba});a.address(AK_SOURCE);a.emit({0x49,0x89,0x02});a.emit({0x49,0xba});a.address(AK_STACK_TOP);a.emit({0x49,0x89,0x22});loadNatives();initializeStatics();a.jmp(funcs.at("Fcc_MAIN").label);}
  for(Module* m:order){enter(*m);for(auto& own:methods)if(t[own.at].module==m&&own.modifier!="ABSTRACT"){p=own.at;function();}for(size_t at:m->functionStarts){p=at;function();}}
  if(!program&&!editor)errAt(main.libraryAt,"LIB nao e um programa: use IMPORT_LIB em um arquivo com Fcc_MAIN");
  // A statement with an error took back the labels of its descriptors.
  if(!errors.empty())return {};
  tracked=true;
  for(size_t i=0;i<pending.size();i++){p=starts.at(pending[i]);function();}
  emitTables();a.finish();if(dynamic())a.nativeRuntime();return a.b;}
