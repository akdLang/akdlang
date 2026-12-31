#include "../compiler.hpp"

// List and Map are not reserved: each is the collection only where a type of
// the program could not have <, so a program that already has this name still
// compiles.
auto Compiler::collectionAhead(size_t at,const char* name) -> bool {
  return at+1<t.size()&&!t[at].literal&&t[at].s==name&&!t[at+1].literal&&t[at+1].s=="<";
 }

// The position after the type written at a token.
auto Compiler::typeEnd(size_t at) -> size_t {return listAhead(at)?min(at+4,t.size()-1):mapAhead(at)?min(at+6,t.size()-1):at+1;}

auto Compiler::listOf(Ty item) -> Ty {
  auto known=find(lists.begin(),lists.end(),item);
  if(known==lists.end())known=lists.insert(known,item);
  return Ty(LIST+(known-lists.begin()));
 }

auto Compiler::mapOf(Ty key,Ty value) -> Ty {
  const pair<Ty,Ty> types{key,value};
  auto known=find(maps.begin(),maps.end(),types);
  if(known==maps.end())known=maps.insert(known,types);
  return Ty(MAP+(known-maps.begin()));
 }

auto Compiler::listItem(Ty ty) -> bool {
  return numeric(ty)||ty==S||ty==BOOL||ty==BYTE||ty==CHAR||isEnum(ty)||isInstance(ty);
 }

// A type between < and >. As in a field, the CLASS or LIVE STRUCT may come later.
auto Compiler::innerType(const char* requirement,bool (Compiler::*accepted)(Ty)) -> Ty {
  const size_t at=p;
  const Ty* later=isType()?nullptr:instanceName();
  Ty item;
  if(listAhead(p)||mapAhead(p))err({requirement,{t[p].s}});
  if(later){item=*later;++p;}
  else item=type();
  if(!(this->*accepted)(item))errAt(at,{requirement,{displayType(item,at)}});
  return item;
 }

// List<Tipo> or Map<Chave, Valor>
auto Compiler::collectionType() -> Ty {
  const bool map=mapAhead(p);
  p+=2;
  Ty key=I;
  if(map){
   key=innerType("Map requer chave Str, Int, Char, Byte, Bool ou ENUM, recebido {0}",&Compiler::mapKey);
   if(is(">"))err("Map requer os tipos da chave e do valor: Map<Str, Int>");
   need(",");
  }
  const Ty item=innerType(map?"Map requer valor Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0}":"List requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0}",&Compiler::listItem);
  need(">");
  return map?mapOf(key,item):listOf(item);
 }

auto Compiler::newCollection(Ty ty) -> void {
  if(isMap(ty)){
   arg(7,debugType(maps[ty-MAP].first));arg(6,debugType(maps[ty-MAP].second));
   a.emit({0x48,0x89,0xe2}); // rdx=rsp
   rt(AK_MAP_NEW);
   return;
  }
  arg(7,debugType(lists[ty-LIST]));
  a.emit({0x48,0x89,0xe6}); // rsi=rsp
  rt(AK_LIST_NEW);
 }

// The words of a STRUCT, or of an instance, that hold a collection.
auto Compiler::collectionWords(Ty ty,int at,vector<pair<int,Ty>>& found) -> void {
  if(isClass(record(ty).base))collectionWords(record(ty).base,at,found);
  at+=record(ty).start;
  for(auto& f:record(ty).fields){
   if(isStruct(f.ty))collectionWords(f.ty,at+f.offset,found);
   else if(isCollection(f.ty))found.push_back({at+f.offset,f.ty});
  }
 }

// The instance in RAX was just created. Each collection of it starts empty.
auto Compiler::instanceCollections(Ty ty) -> void {
  vector<pair<int,Ty>> found;
  collectionWords(ty,0,found);
  for(auto [at,kind]:found){
   a.emit({0x50});newCollection(kind);a.emit({0x59,0x48,0x89,0x81});a.u32(8+8*at); // pop rcx; [rcx+8+8*at]=rax
   a.emit({0x48,0x89,0xc8});
  }
 }

// Leaves the collection, and the index or key, on the native stack. Not the
// address of the item, which changes if the value to be stored adds others.
auto Compiler::itemPlace(const Var& v) -> void {
  loadSlot(v);a.emit({0x50});
  need("[");
  if(isMap(v.ty)){const size_t start=p;convert(expr(),maps[v.ty-MAP].first,start);}
  else if(promoted(expr())!=I)err("indice deve ser Int");
  guard();need("]");
  if(is("["))err({"indice a mais para {0}",{tyName(v.ty)}});
  a.emit({0x50});
 }

// RDI has the list and RSI the index. Leaves in RCX the address of the items.
auto Compiler::itemCheck() -> void {
  a.emit({0x48,0x85,0xff});rarely(0x84,AK_LIST_BAD);          // test rdi,rdi; jz
  a.emit({0x48,0x3b,0x77,0x08});rarely(0x83,AK_LIST_BAD);     // cmp rsi,[rdi+8]; jae
  a.emit({0x48,0x8b,0x0f});                                   // rcx=[rdi]
 }

// Reads the item. keep leaves the collection and the index where they are.
auto Compiler::itemLoad(Ty ty,bool keep) -> void {
  if(keep)a.emit({0x48,0x8b,0x34,0x24,0x48,0x8b,0x7c,0x24,0x08}); // rsi=[rsp]; rdi=[rsp+8]
  else a.emit({0x5e,0x5f});
  if(isMap(ty))rt(AK_MAP_GET);
  else{itemCheck();a.emit({0x48,0x8b,0x04,0xf1});} // rax=[rcx+8*rsi]
  clean();
 }

// Items keep no underflow mark, as the objects of the libraries. The place is
// looked for again, since the value may have removed items. A new key of a Map
// can start the collector, so everything stays on the stack.
auto Compiler::itemStore(Ty ty) -> void {
  guard();
  if(isMap(ty)){
   a.emit({0x50,0x48,0x89,0xc2,0x48,0x8b,0x74,0x24,0x08,0x48,0x8b,0x7c,0x24,0x10,0x48,0x89,0xe1}); // push rax; rdx=rax; rsi=[rsp+8]; rdi=[rsp+16]; rcx=rsp
   rt(AK_MAP_PUT);
   a.emit({0x48,0x83,0xc4,24}); // add rsp,24
   return;
  }
  a.emit({0x5e,0x5f});
  itemCheck();
  a.emit({0x48,0x89,0x04,0xf1});
 }

auto Compiler::itemAssignment(const Var& v,bool forInit) -> void {
  const Ty item=itemType(v.ty);
  itemPlace(v);
  // Only an assignment creates a key. In a List, the index has to exist.
  if(!isMap(v.ty)||!is("="))itemLoad(v.ty,true);
  if(!t[p].literal&&compoundToken(t[p].s)){
   if(forInit)err("atribuicao composta invalida na inicializacao de FOR");
   if(!numeric(item))err("atribuicao composta requer alvo numerico Int, Float ou Double");
   const string op=t[p++].s.substr(0,1);
   a.emit({0x50});
   if(tracked)++depth;
   const size_t start=p;
   const Ty right=expr();
   merge();
   convert(binary(op,item,right),item,start);
  }else if(take("=")){
   const size_t start=p;
   convert(expr(),item,start);
  }else if(is("++")||is("--")){
   if(!numeric(item))err("incremento requer numero");
   const string op=t[p++].s.substr(0,1);
   a.emit({0x50});a.imm(1);
   binary(op,item,I);
  }else err("atribuicao esperada");
  itemStore(v.ty);
 }

// The collection in v, at the dot. It stays on the stack during the call, which
// keeps it alive. Every method checks that it was created.
auto Compiler::collectionCall(const Var& v) -> Ty {
  // Each letter is an argument: index, key, value or comparison. In the result,
  // S is the type of the value, H that of the collection and N a List of keys.
  struct Method {uint64_t target;const char* args;Ty result;};
  static const map<string,Method> known[]={{
   {"Fcc_ADD",{AK_LIST_ADD,"v",VOID_RETURN}},{"Fcc_INSERT",{AK_LIST_INSERT,"iv",VOID_RETURN}},{"Fcc_REMOVE",{AK_LIST_REMOVE,"i",S}},
   {"Fcc_CLEAR",{AK_LIST_CLEAR,"",VOID_RETURN}},{"Fcc_LEN",{AK_LIST_LEN,"",I}},{"Fcc_FIND",{AK_LIST_FIND,"v",I}},
   {"Fcc_SORT",{AK_LIST_SORT,"c",VOID_RETURN}},{"Fcc_COPY",{AK_LIST_COPY,"",H}}},{
   {"Fcc_HAS",{AK_MAP_HAS,"k",BOOL}},{"Fcc_REMOVE",{AK_MAP_REMOVE,"k",S}},{"Fcc_CLEAR",{AK_MAP_CLEAR,"",VOID_RETURN}},
   {"Fcc_LEN",{AK_MAP_LEN,"",I}},{"Fcc_KEYS",{AK_MAP_KEYS,"",N}},{"Fcc_COPY",{AK_MAP_COPY,"",H}}}};
  const auto& methods=known[isMap(v.ty)];
  const Ty item=itemType(v.ty),key=isMap(v.ty)?maps[v.ty-MAP].first:I;
  const string name=t[++p].s;
  const auto found=methods.find(name);
  if(found==methods.end())err({"metodo inexistente em {0}: {1}",{tyName(v.ty),name}});
  const Method& method=found->second;
  const size_t at=p++;
  need("(");
  loadSlot(v);a.emit({0x50});
  int size=1;
  vector<int> roots;
  for(const char* kind=method.args;*kind;++kind){
   if(size>1)need(",");
   if(*kind=='c'){
    if(!is(")")){pushFunction(roots,Func{-1,I,{item,item},0,{}},name);if(tracked)--depth;}
    else if(!numeric(item)&&item!=BYTE&&item!=CHAR&&item!=S)
     errAt(at,{"Fcc_SORT de {0} requer funcao de comparacao: Int Fcc_X({1}, {1})",{tyName(v.ty),tyName(item)}});
    else a.emit({0x6a,0});
   }else{
    const size_t start=p;
    const Ty given=expr();
    if(*kind!='i')convert(given,*kind=='k'?key:item,start);
    else if(promoted(given)!=I)err("indice deve ser Int");
    guard();a.emit({0x50});
   }
   ++size;
  }
  need(")");
  static const vector<vector<int>> words={{0x48,0x8b,0xbc,0x24},{0x48,0x8b,0xb4,0x24},{0x48,0x8b,0x94,0x24}}; // rdi, rsi, rdx
  for(int i=0;i<size;i++){for(int byte:words[i])a.emit({byte});a.u32(8*(size-1-i));}
  if(*method.args=='c')arg(2,tracked);
  else if(size==1)a.emit({0x48,0x89,0xe6}); // the end of the stack, after the arguments
  else if(size==2)a.emit({0x48,0x89,0xe2});
  else a.emit({0x48,0x89,0xe1});
  rt(method.target);
  a.emit({0x48,0x81,0xc4});a.u32(8*size);
  releaseReceivers(roots);
  clean();
  const Ty result=method.result;
  return chain(result==S?item:result==H?v.ty:result==N?listOf(key):result);
 }
