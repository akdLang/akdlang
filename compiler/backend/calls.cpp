#include "../compiler.hpp"

// The caller consumes the name of the parameter.
auto Compiler::fbackCall(const Var& v) -> Ty {
  if(!take("("))errAt(p-1,{"parametro FBACK so pode ser chamado ou repassado: {0}",{t[p-1].s}});
  const Func& f=fbacks[v.ty-FBACK].sign;
  userCall(f,v.off);
  return f.ty;
 }

// slot is the offset of the FBACK parameter to call, or zero for f itself.
auto Compiler::callFunction(const Func& f,int slot) -> void {
  if(slot){
   int plain=a.label(),done=a.label();
   a.load(slot);a.test();a.emit({0x0f,0x89});a.rel(plain); // jns
   a.emit({0x48,0xf7,0xd0,0xff,0x10,0x48,0x83,0xc4,8}); // call [~slot], discard extra word
   a.jmp(done);a.mark(plain);
   if(tracked)a.emit({0x49,0xff,0xc2}); // skip receiver mark
   a.emit({0xff,0xd0});a.mark(done);
  }
  else a.call(tracked?variant(f.label):f.label);
 }

// Two words of 4 bytes for each method, going back from the descriptor: the
 // distance from the end of the word to the normal entry, and to the tracked
 // one. The object is the first argument, size words above the top.
auto Compiler::virtualEntry(const Func& f) -> void {
  const int at=-8*(f.slot+1)+4*tracked;
  if(tracked)for(size_t i=0;i<classes.size();i++)if(!classes[i].contract&&derives(Ty(CLASS+i),f.args[0])){
   const Func& version=funcs.at(methods[classes[i].table[f.slot]].name);
   if(!version.abstract)variant(version.label);
  }

  a.emit({0x48,0x8b,0x09});                      // rcx=descriptor
  a.emit({0x4c,0x63,0x99});a.u32(at);            // r11=distance
  a.emit({0x4d,0x8d,0x9c,0x0b});a.u32(at+4);     // r11=entry
 }

auto Compiler::callVirtual(const Func& f,int size) -> void {
  a.emit({0x48,0x8b,0x8c,0x24});a.u32(8*(size-1)); // rcx=object
  virtualEntry(f);
  a.emit({0x41,0xff,0xd3});
 }

auto Compiler::emitTables() -> void {
  for(auto& table:tables){
   const vector<size_t>& versions=record(table.ty).table;
   for(size_t i=versions.size();i--;){
    if(versions[i]==SIZE_MAX){a.u32(0);a.u32(0);continue;}
    const int label=funcs.at(methods[versions[i]].name).label;
    a.rel(label);
    if(variants.count(label))a.rel(variants.at(label));else a.u32(0);
   }
   a.mark(table.label);
   a.b.insert(a.b.end(),table.text.begin(),table.text.end());
  }
 }

// The object of a method is in RAX, already checked.
 // Without arguments in the source, there are no parentheses to read.
auto Compiler::userCall(const Func& f,int slot,bool written,bool direct) -> void {
  const auto call=[&](int size){if(f.slot<0||direct)callFunction(f,slot);else callVirtual(f,size);};
  vector<int> roots;
  int size=0,result=0,hidden=0;
  const size_t first=f.method;
  for(Ty ty:f.args)size+=words(ty);
  if(isStruct(f.ty)){
   if(f.method)a.emit({0x48,0x89,0xc1}); // rcx=rax
   // One result area per call in the source, so nested calls never share it.
   result=reserve(words(f.ty));
   if(tracked){localTags(true,result);a.emit({0x57});++hidden;}
   a.emit({0x48,0x8d,0x85});a.u32(result);a.emit({0x50});++hidden;
   if(f.method)a.emit({0x48,0x89,0xc8}); // rax=rcx
  }
  if(slot){
   int plain=a.label();
   a.load(slot);a.test();a.emit({0x0f,0x89});a.rel(plain);
   a.emit({0x48,0xf7,0xd0,0xff,0x70,8}); // push receiver before explicit arguments
   a.mark(plain);clean();if(tracked)++depth;
  }
  if(f.method){clean();a.emit({0x50});if(tracked)++depth;}
  for(size_t i=first;i<f.args.size();i++){
   if(i>first)need(",");
   if(isRef(f.args[i])){pushReference(Ty(f.args[i]-REF),f.argAt[i]);continue;}
   if(is("REF"))err("REF na chamada exige parametro REF");
   if(isFback(f.args[i])){pushFunction(f.args[i],roots);continue;}
   if(isArray(f.args[i])){pushArray(f.args[i]);continue;}
   size_t pos=p;
   Ty x=expr();
   convert(x,f.args[i],pos,f.argAt[i]);
   if(isStruct(x)){pushStruct(x);continue;}
   a.emit({0x50});
   if(tracked)++depth;
  }
  if(written)need(")");
  if(tracked){
   depth-=size+(slot!=0);
   if(slot||!f.args.empty()||f.ty!=VOID_RETURN){
    a.emit({0x4c,0x8d,0x95});tagOffset(depth);
   }
   call(size);
   if(isStruct(f.ty))clean(); // the marks are in the result area
   else if(f.ty!=VOID_RETURN)putTag();
  }else call(size);
  releaseReceivers(roots);
  if(size+hidden){
   a.emit({0x48,0x81,0xc4});
   a.u32(8*(size+hidden));
  }
  if(isStruct(f.ty)){a.emit({0x48,0x8d,0x85});a.u32(result);}
  if(!is(".")||!functionToken(p+1))objectAccess(f.ty);
  if((isStruct(f.ty)||isLive(f.ty))&&is("."))err("acesso a campo do retorno requer variavel STRUCT");
 }

// The position of Fcc_NOME in $VR_A.$VR_B.Fcc_NOME, from the variable at
 // hand, or zero.
auto Compiler::methodAhead() -> size_t {
  if(!varToken())return 0;
  size_t at=afterIndices(p+1);
  while(t[at].s=="."&&!t[at].literal&&!functionToken(at+1)&&t[at+1].s!="<EOF>")at=afterIndices(at+2);
  return t[at].s=="."&&!t[at].literal&&functionToken(at+1)?at+1:0;
 }

// After the path to the object, at the dot. The object is checked before the
 // arguments are evaluated, and stays on the stack during the call.
auto Compiler::chain(Ty ty) -> Ty {
  if((isClass(ty)||isCollection(ty))&&is(".")&&functionToken(p+1)){
   int off=reserve(1);
   a.store(off);
   return methodCall(Var{off,ty});
  }
  return ty;
 }

auto Compiler::methodCall(const Var& v) -> Ty {
  const Level level(*this);
  if(isCollection(v.ty))return collectionCall(v);
  const bool self=t[p-1].s=="this";
  ++p;
  const string name=t[p].s;
  if(!isClass(v.ty))classErr({"chamada de metodo requer objeto de CLASS, recebido {0}",{v.array()?"array":tyName(v.ty)}});
  const Func* found=findMethod(v.ty,name,p);
  if(!found)classErr({"metodo inexistente em {0}: {1}",{record(v.ty).name,name}});
  ++p;need("(");
  loadSlot(v);
  if(!self){
   int ok=a.label();
   a.test();a.jnz(ok);
   strlit(name);rdi();rt(AK_METHOD_NULL);
   a.mark(ok);
  }
  userCall(*found);
  return chain(found->ty);
 }

// SUPER.Fcc_NOME(...), after SUPER. Always the version above this CLASS.
auto Compiler::superMethod() -> Ty {
  const auto self=vars.find("this");
  if(self==vars.end()||!hasBase(self->second.ty))classErrAt(p-1,"SUPER.Fcc_ apenas em CLASS com EXTENDS");
  need(".");
  if(varToken())classErr("SUPER nao da acesso a atributo; use this");
  const Ty base=record(self->second.ty).base;
  const string name=ident("Fcc_");
  const Func* found=findMethod(base,name,p-1);
  if(!found)classErrAt(p-1,{"metodo inexistente em {0}: {1}",{record(base).name,name}});
  if(found->abstract)classErrAt(p-1,{"metodo ABSTRACT nao pode ser chamado com SUPER: {0}",{name}});
  need("(");
  loadSlot(self->second);
  userCall(*found,0,true,true);
  return chain(found->ty);
 }

auto Compiler::baseConstructor(size_t count) -> const Func* {
  Ty base=record(vars.at("this").ty).base;
  return isClass(base)?findConstructor(base,count):nullptr;
 }

auto Compiler::startBase() -> void {
  superAt=0;
  if(!derivedConstructor())return;
  superAt=p;
  if(is("SUPER")&&is("(",1))return;
  const Func* f=baseConstructor();
  if(!f)return;
  if(f->args.size()>1){
   // One in the wrong place or with the wrong spelling explains more.
   const size_t start=p;
   for(;!is("EFcc")&&!is("<EOF>");++p)
    if(is("(",1)&&(t[p-1].literal||t[p-1].s!="NEW")){
     if(is("SUPER"))classErr(superLate);
     if(is("Super")||is("super"))rejectObjectWords();
    }
   p=start;
   missingSuper(vars.at("this").typeAt,vars.at("this").ty);
  }
  loadSlot(vars.at("this"));
  userCall(*f,0,false);
 }

auto Compiler::missingSuper(size_t at,Ty derived) -> void {
  Ty base=record(derived).base;
  findConstructor(base);
  classErrAt(at,{"construtor da base {0} exige argumentos: use SUPER(...) no construtor de {1}",{tyName(base),tyName(derived)}});
 }

auto Compiler::superCall() -> void {
  if(!derivedConstructor())classErr(superOutside);
  if(p!=superAt)classErr(superLate);
  p+=2;
  const Func* f=baseConstructor(arity(p-1));
  if(!f){need(")");return;}
  loadSlot(vars.at("this"));
  userCall(*f);
 }

// An attribute is reached only from a variable, as the field of a STRUCT.
auto Compiler::objectAccess(Ty ty) -> void {if(isClass(ty)&&is(".")&&functionToken(p+1))classErr("chamada de metodo requer variavel ou this");if(isClass(ty)&&is("."))classErr("acesso a atributo requer variavel");}

// NEW Nome(), after NEW. The object is in RAX, with the default of each
 // attribute. While it waits as an operand, the machine stack is its root.
auto Compiler::creation(bool* chained) -> Ty {
  const size_t at=p;
  const Ty* known=resolveType();
  if(!known)typeElsewhere();
  if(!known||!isClass(*known))classErr({"NEW requer uma CLASS, recebido {0}",{known?displayType(*known,p):t[p].s}});
  if(record(*known).contract)classErr({"NEW nao aceita INTF: {0}",{record(*known).name}});
  if(record(*known).abstract)classErr({"CLASS ABSTRACT nao aceita NEW: {0}",{record(*known).name}});
  require(p++);
  if(!take("("))classErrAt(at,{"NEW requer parenteses: NEW {0}()",{t[at].s}});
  newInstance(*known);
  Ty owner=*known;
  const Func* constructor=findConstructor(owner,arity(p-1));
  if(!constructor)need(")");
  else{
   a.emit({0x50}); // the result, and a root during the call
   userCall(*constructor);
   a.emit({0x58});
  }
  clean();
  if(is(".")&&functionToken(p+1)){if(chained)*chained=true;return chain(*known);}
  objectAccess(*known);
  return *known;
 }
