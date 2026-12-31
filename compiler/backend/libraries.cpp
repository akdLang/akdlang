#include "../compiler.hpp"

auto Compiler::matrixEnabled(const string& s) -> bool {
  auto it=mb.find(s);
  if(it!=mb.end() && it->second.op>=16)return solver;
  return (trix && it!=mb.end()) || (solver && s=="Fcc_SOLVE");
 }

auto Compiler::sciEnabled(const string& s) -> bool {auto it=sb.find(s);if(it==sb.end())return false;int op=it->second.op;return op<32?statlib:op<64?randlib:problib;}

auto Compiler::iterativeCall(uint64_t target) -> Ty {
  // Keep earlier operands rooted on the generated stack during nested calls.
  for(Ty expected:{M,V,V,D}){
   size_t start=p;Ty actual=expr();convert(actual,expected,start);checked(expected);
   a.emit({0x50});need(",");
  }
  if(promoted(expr())!=I)err("AKSOLVER requer Int para MaxIter");guard();
  need(")");
  a.emit({0x49,0x89,0xc0,0x59,0x5a,0x5e,0x5f}); // r8=limit, pop rcx,rdx,rsi,rdi
  rt(target);clean();return V;
 }

auto Compiler::callbackBridge(int target,bool solving) -> int {
  int bridge=a.label(),resume=a.label();
  a.jmp(resume);a.mark(bridge);
  // SysV uint64_t(uint64_t) -> akdLang stack argument, bits returned in RAX.
  if(tracked || (solving && !recover)){
   // R10 points at clean argument metadata. Return bits in RAX,
   // provenance in RDX. Publish only to the current invocation.
   a.emit({0x6a,0,0x49,0x89,0xe2,0x57});a.call(variant(target));
   a.emit({0x48,0x83,0xc4,16,0x48,0x89,0xd6});rdi();rt(AK_PUBLISH);a.emit({0xc3});
  }else{
   a.emit({0x57});a.call(target);
   if(modules.size()>1)location(); // the callback may be in another file
   a.emit({0x59,0xc3});
  }
  a.mark(resume);
  return bridge;
 }

auto Compiler::interpolationCall(bool lagrange) -> Ty {
  for(Ty expected:{V,V}){
   size_t start=p;Ty actual=expr();convert(actual,expected,start);guard();
   a.emit({0x50});need(",");
  }
  size_t start=p;Ty actual=expr();convert(actual,D,start);guard();need(")");
  a.emit({0x48,0x89,0xc2,0x5e,0x5f}); // rdx=q, rsi=Y, rdi=X
  if(tracked){rt(lagrange?AK_LAGRANGE_TAGGED:AK_INTERPLIN_TAGGED);putTag();}
  else rt(lagrange?AK_LAGRANGE:AK_INTERPLIN);
  return D;
 }

auto Compiler::systemCall() -> Ty {
  const Func* fn=findFunction(p);
  if(!fn || fn->ty!=V || fn->args.size()!=1 || fn->args.front()!=V)
   err("AKSOLVER requer nome literal de funcao Vector(Vector)");
  p=functionRefEnd(p)+1;
  for(Ty expected:{V,D}){
   need(",");size_t start=p;Ty actual=expr();convert(actual,expected,start);checked(expected);
   a.emit({0x50});
  }
  need(",");if(promoted(expr())!=I)err("AKSOLVER requer Int para MaxIter");guard();
  need(")");
  int bridge=callbackBridge(fn->label);
  // rcx=limit, rdx=tolerance, rsi=initial vector, rdi=callback.
  a.emit({0x48,0x89,0xc1,0x5a,0x5e,0x48,0x8d,0x3d});a.rel(bridge);
  rt(AK_NEWTONSYSTEM);clean();return V;
 }

auto Compiler::numericalCall(int op,bool solving) -> Ty {
  bool third=solving && op;
  // Resolve the name, quoted or not, at compile time. No runtime symbol lookup.
  const Func* fn=findFunction(p);
  if(!fn || fn->ty!=D || fn->args.size()!=1 || fn->args.front()!=D)
   err({"{0} requer nome literal de funcao Double(Double)",{solving?"AKSOLVER":"AKFLUX"}});
  p=functionRefEnd(p)+1;
  for(int i=0;i<(third?3:2);i++){
   need(",");size_t start=p;Ty x=expr();convert(x,D,start);if(solving)guard();else if(tracked)++depth;a.emit({0x50});
  }
  if(solving||op){
   need(",");if(promoted(expr())!=I)err(solving?"AKSOLVER requer Int para iteracoes":"AKFLUX requer Int para subdivisoes");guard();
   a.emit({0x48,0x89,0xc1}); // rcx = n
  }else arg(1,0);
  need(")");
  int bridge=callbackBridge(fn->label,solving);
  if(third)a.emit({0x41,0x59}); // pop r9 (tolerance)
  a.emit({0x5a,0x5e,0x48,0x8d,0x3d});a.rel(bridge); // rdx, rsi, rdi
  a.emit({0x41,0xb8});a.u32(op);
  if(tracked && !solving){rt(AK_FLUX_TAGGED);putTag();merge(3);}
  else{rt(solving?AK_SOLVER:AK_FLUX);clean();}
  return D;
 }

// The caller consumes the name and opening parenthesis. Arguments use
 // the existing ABI. A procedure has no result slot or shadow byte.
 // The whole array, without index. The function receives a descriptor, never a
 // copy of the elements. Arrays cannot be returned or stored, so one in the
 // frame of the caller outlives every use of its address.
auto Compiler::pushArray(Ty expected) -> void {
  size_t start=p;
  Var v{0,I};
  if(varToken())v=variable(varIdent());
  if(!v.array()||is("["))errAt(start,{"parametro requer array {0}, sem indice",{tyName(expected)}});
  Ty actual=arrayOf(v.ty,v.dims?v.dims:1);
  if(actual!=expected)errAt(start,{"tipos incompativeis: esperado {0}, recebido {1}",{tyName(expected),tyName(actual)}});
  if(v.dims)for(int i=descriptor;i--;){a.emit({0xff,0xb5});a.u32(v.off+8*i);} // push [rbp+off+8*i]
  else{
   if(tracked){a.emit({0x48,0x8d,0x85});locals.emplace_back(a.b.size(),v.off/8);a.u32(0);a.emit({0x50});}
   else a.emit({0x6a,0});
   a.emit({0x6a,1,0x68});a.u32(v.count);
   a.emit({0x48,0x8d,0x85});a.u32(v.off);a.emit({0x50});
  }
  if(tracked){depth+=descriptor;temps=max(temps,depth);} // the descriptor has no marks of its own
 }

// REF followed by a variable, a field or an element of an array, of exactly the
 // type of the parameter. The function receives the address and never stores it
 // elsewhere. The frame of the caller, or the address itself for an instance or
 // an array in the heap, keeps the target alive during the call.
auto Compiler::pushReference(Ty expected,size_t expectedAt) -> void {
  if(!take("REF"))err("parametro REF exige REF tambem na chamada");
  const char* accepted="REF requer variavel, campo ou elemento de array, sem expressao";
  size_t start=p;
  if(!varToken()){rejectObjectWords();err(accepted);}
  Var v=field(writable(varIdent()));
  if(aggregate(v.ty)&&is("["))err("REF nao aceita elemento de Matrix ou Vector");
  if(itemAhead(v))err({"REF nao aceita item de {0}",{isMap(v.ty)?"Map":"List"}});
  if(v.array()&&!is("["))errAt(start,"REF requer elemento do array. O array inteiro ja e compartilhado");
  Ty actual=address(v);
  if(!is(",")&&!is(")"))err(accepted);
  if(actual!=expected)errAt(start,{"tipos incompativeis: esperado {0}, recebido {1}",{displayType(expected,expectedAt),displayType(actual,v.typeAt)}});
  if(tracked){
   if(v.marks){a.emit({0x4c,0x8d,0x98});a.u32(v.marks);} // r11=rax+marks
   else if(v.dims)elementMark(v,false);
   else if(v.ref){refMark(v);a.emit({0x4d,0x8d,0x9b});a.u32(v.off/8);} // r11+=off/8
   else{
    a.emit({0x49,0x89,0xc3,0x49,0x29,0xeb,0x49,0xc1,0xfb,3}); // r11=(rax-rbp)/8
    a.emit({0x4e,0x8d,0x9c,0x1d});locals.emplace_back(a.b.size(),0);a.u32(0); // r11=rbp+r11+marks
   }
   a.emit({0x41,0x53});
  }else a.emit({0x6a,0});
  a.emit({0x50});
  if(tracked){depth+=words(REF);temps=max(temps,depth);} // the address has no marks of its own
 }

auto Compiler::signature(const Func& f) -> string {
  string s=tyName(f.ty)+"(";
  for(size_t i=0;i<f.args.size();i++)s+=(i?", ":"")+tyName(f.args[i]);
  return s+")";
 }

// Two FBACK types with the same signature are interchangeable. A type only
 // refers to earlier ones, so the recursion ends.
auto Compiler::sameSignature(const Func& x,const Func& y) -> bool {
  return x.ty==y.ty&&x.args.size()==y.args.size()&&equal(x.args.begin(),x.args.end(),y.args.begin(),[&](Ty a,Ty b){
   return a==b||(isFback(a)&&isFback(b)&&sameSignature(fbacks[a-FBACK].sign,fbacks[b-FBACK].sign));});
 }

auto Compiler::pushFunction(vector<int>& roots,const Func& want,const string& kind) -> void {
  const char* accepted="FBACK requer nome de funcao do programa ou parametro FBACK, sem parenteses";
  size_t start=p;
  const Func* f=nullptr;
  Var v{0,I};
  if(classAccess()){
   Ty owner=type();need(".");
   size_t at=p;string name=ident("Fcc_");
   string key=overload(record(owner).name+"."+name,want.args.size());
   auto it=methodNames.find(key);
   if(it==methodNames.end()||!methods[it->second].shared)errAt(start,accepted);
   checkAccess(owner,methods[it->second].access,name,at);
   f=&funcs.at(key);
  }else if(varToken()){
   if(const size_t at=methodAhead()){
    Var receiver=field(variable(varIdent()));
    string name=t[at].s;
    if(!isClass(receiver.ty)||p+1!=at||t[at+1].s=="(")
     classErrAt(at,{"FBACK requer metodo sem parenteses: {0}",{name}});
    auto target=findMethod(receiver.ty,name,at,want.args.size());
    if(!target)classErrAt(at,{"metodo inexistente em {0}: {1}",{record(receiver.ty).name,name}});
    Func sign=*target;
    sign.args.erase(sign.args.begin());
    sign.method=false;
    if(!sameSignature(sign,want))errAt(at,{"assinatura incompativel com {0}: esperado {1}, recebido {2}",{kind,signature(want),signature(sign)}});
    p=at+1;
    loadSlot(receiver);
    int ok=a.label();
    a.test();a.jnz(ok);strlit(name);rdi();rt(AK_METHOD_NULL);a.mark(ok);
    // FBACK cannot escape. Keep [entry, receiver] in the caller's GC-scanned
    // frame. Complement its address to distinguish it from user code pointers.
    int pair=reserve(2);
    a.store(pair+8);
    roots.push_back(pair+8);
    if(target->slot>=0){
     a.emit({0x48,0x89,0xc1});virtualEntry(*target);
     a.emit({0x4c,0x89,0xd8});
    }else{a.emit({0x48,0x8d,0x05});a.rel(tracked?variant(target->label):target->label);}
    a.store(pair);
    a.emit({0x48,0x8d,0x85});a.u32(pair);
    a.emit({0x48,0xf7,0xd0,0x50});
    clean();if(tracked)++depth;
    return;
   }
   v=variable(varIdent());
   if(isFback(v.ty))f=&fbacks[v.ty-FBACK].sign;
  }else if(!t[p].literal&&t[p].s!="Fcc_MAIN"){
   f=findFunction(p);
   if(f)p=functionRefEnd(p)+1;
  }
  if(!f||(!is(",")&&!is(")")))errAt(start,accepted);
  if(!sameSignature(*f,want))errAt(start,{"assinatura incompativel com {0}: esperado {1}, recebido {2}",{kind,signature(want),signature(*f)}});
  clean();
  if(isFback(v.ty)){a.emit({0xff,0xb5});a.u32(v.off);} // push [rbp+off]
  else{a.emit({0x48,0x8d,0x05});a.rel(tracked?variant(f->label):f->label);a.emit({0x50});} // lea rax,[function]
  if(tracked)++depth;
 }

// Drop only receivers created by this call. Forwarded callbacks belong
 // to an outer frame and can be invoked repeatedly until its call returns.
auto Compiler::releaseReceivers(const vector<int>& roots) -> void {
  for(int off:roots){a.emit({0x48,0xc7,0x85});a.u32(off);a.u32(0);}
 }

auto Compiler::libraryType(char letter) -> Ty {
  static const string letters="I-DSHNMVCBQbycv";
  size_t at=letters.find(letter);
  if(at!=string::npos)return Ty(at);
  for(at=0;opaqueTypes().at(at).letter!=letter;)++at;
  return Ty(OPAQUE+at);
 }

// Functions that a library can call. The letters are those of libs.def.
auto Compiler::libraryCallback(char letter) -> const Func* {
  static const map<char,Func> kinds={{'1',{-1,D,{D},0,{}}},{'2',{-1,D,{D,D},0,{}}},{'3',{-1,D,{V},0,{}}},{'4',{-1,V,{V},0,{}}},{'5',{-1,V,{D,V},0,{}}},{'6',{-1,BOOL,{},0,{}}}};
  auto found=kinds.find(letter);
  return found==kinds.end()?nullptr:&found->second;
 }

auto Compiler::tableEnabled(const string& s) -> bool {
  const LibraryFunction* f=tableFunction(s);
  return f&&(imports.count(f->lib)||(files&&!strcmp(f->lib,"AKFILE"))||(math&&!strcmp(f->lib,"AKMATH")));
 }

// The caller consumes the name and the opening parenthesis. The arguments stay
 // on the stack, the first one at the highest address, and the runtime receives
 // the address of the first and the position in the table.
auto Compiler::tableCall(const LibraryFunction& f) -> Ty {
  const int first=depth;
  int size=0;
  bool opaque=isOpaque(libraryType(*f.ret));
  vector<int> scalars,roots;
  for(const char* arg=f.args;*arg;arg++){
   if(arg!=f.args)need(",");
   if(is("REF"))err("REF na chamada exige parametro REF");
   if(const Func* want=libraryCallback(*arg)){pushFunction(roots,*want,f.name);++size;continue;}
   if(*arg=='i'||*arg=='d'){pushArray(arrayOf(*arg=='i'?I:D,1));size+=descriptor;continue;}
   const Ty want=libraryType(*arg);
   size_t start=p;
   convert(expr(),want,start);
   if(aggregate(want))checked(want);
   else if(isOpaque(want))opaque=true;
   a.emit({0x50});++size;
   if(tracked)scalars.push_back(depth++);
  }
  need(")");
  if(tracked){ // the result depends on every scalar argument
   a.emit({0x31,0xd2});
   for(int slot:scalars){a.emit({0x0a,0x95});tagOffset(slot);} // or dl,[rbp+slot]
   depth=first;putTag();
   if(opaque)guard(); // an object of a library does not keep marks
  }
  a.emit({0x48,0x8d,0xbc,0x24});a.u32(8*(size-1)); // rdi = first argument
  arg(6,f.index);
  if(f.native){usesNative=true;numericRt(AK_NATIVE_LIB,AK_NATIVE_LIB_TAGGED);}
  else numericRt(AK_LIB,AK_LIB_TAGGED);
  if(size){a.emit({0x48,0x81,0xc4});a.u32(8*size);}
  releaseReceivers(roots);
  return libraryType(*f.ret);
 }
