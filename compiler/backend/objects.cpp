#include "../compiler.hpp"

// Explicit Tipo(valor). The operand is already in RAX and was evaluated once.
auto Compiler::construct(Ty dest,Ty source,size_t start) -> void {
  auto reject=[&](const string& accepted){
   errAt(start,{"{0} requer {1}, recebido {2}",{tyName(dest),accepted,tyName(source)}});
  };
  bool number=numeric(promoted(source));
  if(dest==CHAR){
   if(source!=I)errAt(start,"Char requer Int");
   rdi();rt(AK_CHAR);
  }else if(dest==BOOL){
   if(!number||source==BOOL)reject("Int, Float, Double ou Byte");
   truth(source);a.boolean(0x95);
  }else if(dest==S){
   if(source==CHAR){rdi();rt(AK_CHAR_STR);}
   else if(number){rdi();arg(6,promoted(source));rt(AK_NUM_STR);}
   else if(isEnum(source))enumName(source);
   else reject("Char, Int, Float, Double, Bool, Byte ou ENUM");
  }else if(source==S){
   rdi();arg(6,dest);rt(AK_STR_NUM);
  }else if(dest==I){
   if(source==I||!(number||source==CHAR||isEnum(source)))reject("Char, Float, Double, Bool, Byte, Str ou ENUM");
   if(number)convert(source,I); // Char and ENUM already hold the ordinal
  }else{
   if(!number)reject("Int, Float, Double, Bool, Byte ou Str");
   convert(source,dest);
  }
 }

// Names in ordinal order, each one closed by NUL.
auto Compiler::enumName(Ty ty) -> void {
  vector<string> names;
  for(auto& value:enumValues)if(value.second.ty==ty){
   if(names.size()<=size_t(value.second.ordinal))names.resize(value.second.ordinal+1);
   names[value.second.ordinal]=value.first;
  }
  string table;
  for(auto& name:names)table+=name+'\0';
  int l=a.label();a.data.push_back({l,table});
  rdi();a.emit({0x48,0x8d,0x35});a.rel(l); // rsi=table
  rt(AK_ENUM_STR);
 }

auto Compiler::staticMember(bool instruction) -> Ty {
  const Ty owner=type();
  need(".");
  const size_t at=p;
  const string name=t[p].s,key=record(owner).name+"."+name;
  if(functionToken(p)){
   const string choice=overload(key,arity(p+1));
   const auto m=methodNames.find(choice);
   if(m==methodNames.end()||!methods[m->second].shared)classErr({"metodo inexistente em {0}: {1}",{record(owner).name,name}});
   checkAccess(owner,methods[m->second].access,name,at);
   const Func& f=funcs.at(choice);
   if(!instruction&&f.ty==VOID_RETURN)err("chamada Void sem valor: use como instrucao");
   ++p;need("(");userCall(f);return chain(f.ty);
  }
  auto it=classSlots.find(key);
  if(it==classSlots.end()||t[p].literal)classErr({"atributo inexistente em {0}: {1}",{record(owner).name,name}});
  const ClassSlot& slot=it->second;
  checkAccess(owner,slot.access,name,p++);
  if(isCollection(slot.ty)&&(is("[")||is("."))){ // from here on, as a variable
   staticAddress(slot.index);deref();
   const int off=reserve(1);
   a.store(off);
   const Var v=field(Var{off,slot.ty});
   if(is("."))return methodCall(v);
   if(instruction){store(v,false,false);return v.ty;}
   if(itemAhead(v)){itemPlace(v);itemLoad(v.ty);return itemType(v.ty);}
   const Ty ty=address(v);
   if(isStruct(ty))localStruct(v);else readValue(aggregate(v.ty)&&ty==D,v);
   return ty;
  }
  if(instruction){
   if(slot.constant)errAt(at,{"CONST nao pode ser alterada: {0}",{name}});
   need("=");size_t start=p;Ty from=expr();convert(from,slot.ty,start);
   a.emit({0x50});staticAddress(slot.index);a.emit({0x59,0x48,0x89,0x08});
   // A store from an ordinary function also clears a previous numerical tag.
   a.emit({0x48,0xb9});a.address(AK_STATIC_TAGS);
   if(tracked){getTag();a.emit({0x88,0x91});a.u32(slot.index);}
   else{a.emit({0xc6,0x81});a.u32(slot.index);a.emit({0});}
  }else{
   staticAddress(slot.index);deref();
   if(tracked){
    a.emit({0x48,0xb9});a.address(AK_STATIC_TAGS);
    a.emit({0x0f,0xb6,0x91});a.u32(slot.index);putTag();
   }
  }
  return slot.ty;
 }

auto Compiler::initializeStatics() -> void {
  if(classSlots.empty())return;
  a.emit({0x48,0xb8});a.address(AK_STATIC_COUNT);a.emit({0x48,0xc7,0x00});a.u32(classSlots.size());
  for(auto& pair:classSlots){
   const auto& slot=pair.second;
   if(isCollection(slot.ty)){newCollection(slot.ty);a.emit({0x50});staticAddress(slot.index);a.emit({0x59,0x48,0x89,0x08});}
   if(slot.literal==string::npos)continue;
   size_t saved=p;p=slot.literal;
   constantValue(Var{0,slot.ty});
   p=saved;
   a.emit({0x50});staticAddress(slot.index);a.emit({0x59,0x48,0x89,0x08});
  }
 }
