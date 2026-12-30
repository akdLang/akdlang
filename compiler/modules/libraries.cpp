#include "module.hpp"

static const vector<LibraryFunction>& libraryTable(){
 static const vector<LibraryFunction> table=[]{
  vector<LibraryFunction> all;
  int at=0;
#define AK(lib,name,function,ret,args,...) all.push_back({#lib,"Fcc_" #name,ret,args,at++,native});
  bool native=false;
#include "../../libraries/libs.def"
  native=true;at=0;
#include "../../libraries/libs_nativas.def"
#undef AK
  return all;
 }();
 return table;
}
const LibraryFunction* tableFunction(const string& name){
 static const map<string,const LibraryFunction*> index=[]{
  map<string,const LibraryFunction*> all;
  for(auto& f:libraryTable())all.emplace(f.name,&f);
  return all;
 }();
 auto found=index.find(name);
 return found==index.end()?nullptr:found->second;
}
bool tableLibrary(const string& name){
 for(auto& f:libraryTable())if(name==f.lib)return true;
 return false;
}
