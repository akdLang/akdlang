#include "../compiler.hpp"

auto Compiler::function() -> void {size_t start=p;enter(*t[p].module);temps=depth=0;offsets.clear();locals.clear();
  const auto method=methodAt.find(p);const Method* m=method==methodAt.end()?nullptr:&methods[method->second];
  currentNamespace=m?"":functionScopes.at(start);
  constructing=m&&m->constructor;
  retTy=constructing?VOID_RETURN:returnType();const string s=t[p++].s;functionName=m?m->name:(currentNamespace.empty()?s:currentNamespace+"::"+s);auto& f=funcs.at(functionName);f.defined=true;vars.clear();declared.clear();slots=argWords=0;vector<Var> params;need("(");
  lexicalClass=m?classTypes.at(m->type):I;
  if(m&&!m->shared)params.push_back(declareParameter("this",f.args[0],m->at));
  if(!is(")")){do{auto [name,ty]=parameter();params.push_back(declareParameter(name,ty,f.argAt[params.size()]));}while(take(","));}need(")");if(is("=")){nativeFunction(f,start);return;}need("::");if(!tracked)starts[f.label]=start;a.mark(tracked?variants.at(f.label):f.label);a.emit({0x55,0x48,0x89,0xe5,0x48,0x81,0xec});frame=a.b.size();a.u32(0);a.emit({0x48,0x89,0xe7,0x31,0xc0,0xb9});int zeroCount=a.b.size();a.u32(0);a.emit({0xf3,0x48,0xab});for(Ty ty:f.args)argWords+=words(ty);
  int at=0; // word of the argument, counted from the first one
  for(size_t i=0;i<params.size();at+=words(f.args[i++])){
   int n=words(f.args[i]),from=16+8*(argWords-at-n);
   if(params[i].ref||isStruct(params[i].ty)||params[i].dims){
    a.emit({0x48,0x8d,0xb5});a.u32(from);a.emit({0x48,0x8d,0xbd});a.u32(params[i].ref?params[i].ref:params[i].off);copyWords(n);
    if(tracked&&!params[i].dims&&!params[i].ref){a.emit({0x49,0x8d,0xb2});a.u32(at);localTags(true,params[i].off);copyBytes(n);} // rsi=R10+at
    continue;
   }
   a.load(from);a.store(params[i].off);
   if(tracked){
    a.emit({0x41,0x8a,0x92});a.u32(at); // dl = R10[at]
    a.emit({0x48,0x8d,0x8d});a.u32(params[i].off);localTag(true);
   }}
  const size_t body=p;
  try{startBase();}catch(const SourceError& e){if(!recover||errors.size()>=19)throw;errors.push_back(e);p=body;}
  bool returns=block("EFcc");
  if((retTy==BOOL||retTy==BYTE||retTy==CHAR||retTy>=ENUM)&&!returns)errAt(start,{"retorno {0} obrigatorio em todos os caminhos",{displayType(retTy,start)}});
  if(retTy!=VOID_RETURN){a.imm(0);if(tracked)a.emit({0x31,0xd2});}
  a.emit({0xc9,0xc3});int bytes=(slots*8+15)&~15;finishFrame(bytes);a.patch(frame,bytes);a.patch(zeroCount,bytes/8);rarePaths();}
