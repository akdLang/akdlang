#include "../compiler.hpp"

auto Compiler::displayType(Ty ty,size_t at) -> string {
  if(at<t.size()){
   auto it=aliases.find(t[at].s);
   if(it!=aliases.end() && it->second.base==ty)return t[it->second.declaration].s+" ("+tyName(ty)+")";
  }
  return tyName(ty);
 }

auto Compiler::variable(string s) -> Var {auto i=vars.find(s);if(i==vars.end()&&s=="this")classErrAt(p-1,thisOutside);if(i==vars.end())errAt(p?p-1:0,{"variavel nao declarada: {0}",{s}});return i->second;}

auto Compiler::writable(string s) -> Var {Var v=variable(s);if(s=="this"&&!is("."))classErrAt(p-1,"this nao pode ser alterado");if(v.constant())errAt(p-1,{"CONST nao pode ser alterada: {0}",{s}});if(isFback(v.ty))errAt(p-1,{"parametro FBACK so pode ser chamado ou repassado: {0}",{s}});return v;}

auto Compiler::declare(string s,Ty ty,int count,size_t at) -> Var {if(vars.count(s))err({"variavel duplicada: {0}",{s}});int off=reserve(count?count:words(ty));declared.push_back(s);return vars[s]={off,ty,count,at};}

// The type of an array becomes its element type and dims in the variable.
auto Compiler::declareParameter(string s,Ty ty,size_t at) -> Var {
  Var v=declare(s,ty,0,at);
  if(isArray(ty)){v.ty=arrayElement(ty);v.dims=arrayDimensions(ty);vars[s]=v;}
  if(isRef(ty)){v.ty=Ty(ty-REF);v.ref=v.off;v.off=0;vars[s]=v;}
  return v;
 }

// Follow .campo from a variable. The offset is known at compile time, except
 // that each instance on the way is loaded and checked, and stays in RAX.
 // Skip complete indices only for lookahead. address() still parses and
 // bounds-checks each index once before the object is dereferenced.
auto Compiler::afterIndices(size_t at) -> size_t {
  while(at<t.size()&&!t[at].literal&&t[at].s=="["){
   int depth=1;
   while(depth&&++at<t.size())if(!t[at].literal){
    if(t[at].s=="[")++depth;
    if(t[at].s=="]")--depth;
   }
   if(depth)return t.size()-1;
   ++at;
  }
  return min(at,t.size()-1);
 }

auto Compiler::field(Var v) -> Var {
  if(isClass(v.ty)&&v.array()){
   if(is("."))need("[");
   if(is("[")&&t[afterIndices(p)].s=="."){
    address(v);
    deref();
    int off=reserve(1);
    a.store(off);
    v=Var{off,v.ty,0,v.typeAt};
   }
  }
  for(;;){
   if(itemAhead(v)&&t[afterIndices(p)].s=="."){
    const Ty item=itemType(v.ty);
    itemPlace(v);itemLoad(v.ty);
    int off=reserve(1);
    a.store(off);
    v=Var{off,item};
   }
   if(!is(".")||functionToken(p+1))return v;
   if(!isStruct(v.ty)&&!isInstance(v.ty))err({"acesso a campo requer STRUCT, recebido {0}",{(v.array()?"array":tyName(v.ty))}});
   ++p;
   if(isClass(v.ty)&&!t[p].literal&&classTypes.count(t[p].s))rejectObjectWords();
   string name=varToken()?varIdent():ident("$VR_");
   Ty owner=v.ty;
   const Field* found=findField(owner,name);
   if(!found&&isClass(v.ty))classErrAt(p-1,{"atributo inexistente em {0}: {1}",{tyName(v.ty),name}});
   if(!found)errAt(p-1,{"campo inexistente em {0}: {1}",{tyName(v.ty),name}});
   checkAccess(owner,found->access,name,p-1);
   const StructType& type=record(owner);
   Var next{v.off+8*found->offset,found->ty,0,found->typeAt};
   if(isInstance(v.ty)){
    loadSlot(v);
    int ok=a.label();
    a.test();a.jnz(ok);
    strlit(name);rdi();rt(isClass(v.ty)?AK_OBJECT_NULL:AK_LIVE_NULL);
    a.mark(ok);
    // Descriptor, words, then one mark byte per word. In an object, the marks
    // are completed up to a multiple of 8, and the block of a derived CLASS follows.
    next.off=8+8*(type.start+found->offset);
    next.marks=8*type.words-7*found->offset;
   }else{
    if(v.marks)next.marks=v.marks-7*found->offset;
    next.ref=v.ref;
   }
   v=next;
  }
 }
