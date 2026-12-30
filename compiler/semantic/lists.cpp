#include "../compiler.hpp"

// List is not reserved: it is the collection only where a type of the program
// could not have <, so a program that already has this name still compiles.
auto Compiler::listAhead(size_t at) -> bool {
  return at+1<t.size()&&!t[at].literal&&t[at].s=="List"&&!t[at+1].literal&&t[at+1].s=="<";
 }

// The position after the type written at a token.
auto Compiler::typeEnd(size_t at) -> size_t {return listAhead(at)?min(at+4,t.size()-1):at+1;}

auto Compiler::listOf(Ty item) -> Ty {
  auto known=find(lists.begin(),lists.end(),item);
  if(known==lists.end())known=lists.insert(known,item);
  return Ty(LIST+(known-lists.begin()));
 }

auto Compiler::listItem(Ty ty) -> bool {
  return numeric(ty)||ty==S||ty==BOOL||ty==BYTE||ty==CHAR||isEnum(ty)||isInstance(ty);
 }

// List<Tipo>. As in a field, the CLASS or LIVE STRUCT may come later.
auto Compiler::listType() -> Ty {
  p+=2;
  const size_t at=p;
  const Ty* later=isType()?nullptr:instanceName();
  Ty item;
  if(listAhead(p))err({"List requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0}",{"List"}});
  if(later){item=*later;++p;}
  else item=type();
  if(!listItem(item))errAt(at,{"List requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, CLASS ou LIVE STRUCT, recebido {0}",{displayType(item,at)}});
  need(">");
  return listOf(item);
 }

// The same number that describes the type to the debugger.
auto Compiler::newList(Ty ty) -> void {
  const Ty item=lists[ty-LIST];
  arg(7,isClass(item)?ENUM+4:isLive(item)?ENUM+1:min(item,ENUM));
  a.emit({0x48,0x89,0xe6}); // rsi=rsp
  rt(AK_LIST_NEW);
 }

// The words of a STRUCT, or of an instance, that hold a List.
auto Compiler::listWords(Ty ty,int at,vector<pair<int,Ty>>& found) -> void {
  if(isClass(record(ty).base))listWords(record(ty).base,at,found);
  at+=record(ty).start;
  for(auto& f:record(ty).fields){
   if(isStruct(f.ty))listWords(f.ty,at+f.offset,found);
   else if(isList(f.ty))found.push_back({at+f.offset,f.ty});
  }
 }

// The instance in RAX was just created. Each List of it starts empty.
auto Compiler::instanceLists(Ty ty) -> void {
  vector<pair<int,Ty>> found;
  listWords(ty,0,found);
  for(auto [at,list]:found){
   a.emit({0x50});newList(list);a.emit({0x59,0x48,0x89,0x81});a.u32(8+8*at); // pop rcx; [rcx+8+8*at]=rax
   a.emit({0x48,0x89,0xc8});
  }
 }

// Leaves the list and the index on the native stack. Not the address of the
// item, which changes if the value to be stored makes the list grow.
auto Compiler::itemPlace(const Var& v) -> void {
  loadSlot(v);a.emit({0x50});
  need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");
  if(is("["))err({"indice a mais para {0}",{tyName(v.ty)}});
  a.emit({0x50});
 }

// RDI has the list and RSI the index. Leaves in RCX the address of the items.
auto Compiler::itemCheck() -> void {
  a.emit({0x48,0x85,0xff});rarely(0x84,AK_LIST_BAD);          // test rdi,rdi; jz
  a.emit({0x48,0x3b,0x77,0x08});rarely(0x83,AK_LIST_BAD);     // cmp rsi,[rdi+8]; jae
  a.emit({0x48,0x8b,0x0f});                                   // rcx=[rdi]
 }

// Reads the item. keep leaves the list and the index where they are.
auto Compiler::itemLoad(bool keep) -> void {
  if(keep)a.emit({0x48,0x8b,0x34,0x24,0x48,0x8b,0x7c,0x24,0x08}); // rsi=[rsp]; rdi=[rsp+8]
  else a.emit({0x5e,0x5f});
  itemCheck();
  a.emit({0x48,0x8b,0x04,0xf1}); // rax=[rcx+8*rsi]
  clean();
 }

// Items keep no underflow mark, as the objects of the libraries. The place is
// checked again, since the value may have removed items.
auto Compiler::itemStore() -> void {
  guard();
  a.emit({0x5e,0x5f});
  itemCheck();
  a.emit({0x48,0x89,0x04,0xf1});
 }

auto Compiler::itemAssignment(const Var& v,bool forInit) -> void {
  const Ty item=lists[v.ty-LIST];
  itemPlace(v);
  itemLoad(true);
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
  itemStore();
 }

// The list in v, at the dot. It stays on the stack during the call, which keeps
// it alive. Every method checks that it was created.
auto Compiler::listCall(const Var& v) -> Ty {
  struct Method {uint64_t target;int args;Ty result;};
  static const map<string,Method> known={
   {"Fcc_ADD",{AK_LIST_ADD,1,VOID_RETURN}},{"Fcc_INSERT",{AK_LIST_INSERT,2,VOID_RETURN}},{"Fcc_REMOVE",{AK_LIST_REMOVE,1,S}},
   {"Fcc_CLEAR",{AK_LIST_CLEAR,0,VOID_RETURN}},{"Fcc_LEN",{AK_LIST_LEN,0,I}},{"Fcc_FIND",{AK_LIST_FIND,1,I}},
   {"Fcc_SORT",{AK_LIST_SORT,0,VOID_RETURN}},{"Fcc_COPY",{AK_LIST_COPY,0,H}}};
  const Ty item=lists[v.ty-LIST];
  const string name=t[++p].s;
  const auto found=known.find(name);
  if(found==known.end())err({"metodo inexistente em {0}: {1}",{tyName(v.ty),name}});
  const size_t at=p++;
  need("(");
  loadSlot(v);a.emit({0x50});
  int size=1;
  vector<int> roots;
  const auto index=[&]{if(promoted(expr())!=I)err("indice deve ser Int");guard();a.emit({0x50});++size;};
  const auto value=[&]{const size_t start=p;convert(expr(),item,start);guard();a.emit({0x50});++size;};
  if(name=="Fcc_INSERT"){index();need(",");value();}
  else if(name=="Fcc_REMOVE")index();
  else if(found->second.args)value();
  else if(name=="Fcc_SORT"){
   if(!is(")")){pushFunction(roots,Func{-1,I,{item,item},0,{}},name);if(tracked)--depth;}
   else if(!numeric(item)&&item!=BYTE&&item!=CHAR&&item!=S)
    errAt(at,{"Fcc_SORT de {0} requer funcao de comparacao: Int Fcc_X({1}, {1})",{tyName(v.ty),tyName(item)}});
   else a.emit({0x6a,0});
   ++size;
  }
  need(")");
  static const vector<vector<int>> words={{0x48,0x8b,0xbc,0x24},{0x48,0x8b,0xb4,0x24},{0x48,0x8b,0x94,0x24}}; // rdi, rsi, rdx
  for(int i=0;i<size;i++){for(int byte:words[i])a.emit({byte});a.u32(8*(size-1-i));}
  if(name=="Fcc_SORT")arg(2,tracked);
  else if(size==1)a.emit({0x48,0x89,0xe6}); // the end of the stack, after the arguments
  else if(size==2)a.emit({0x48,0x89,0xe2});
  else a.emit({0x48,0x89,0xe1});
  rt(found->second.target);
  a.emit({0x48,0x81,0xc4});a.u32(8*size);
  releaseReceivers(roots);
  clean();
  const Ty result=found->second.result;
  return chain(result==S?item:result==H?v.ty:result);
 }
