#include "../compiler.hpp"

// A type not found may belong to a file that was not reached yet.
auto Compiler::typeElsewhere() -> void {
  if(t[p].literal)return;
  for(size_t i=2;i<t.size();i++)
   if(!t[i].literal&&!t[i-1].literal&&t[i].s==t[p].s&&!sees(t[i].module)&&
      (t[i-1].s=="DEFINITION"||t[i-1].s=="ENUM"||t[i-1].s=="STRUCT"||t[i-1].s=="CLASS"||t[i-2].s=="FBACK"))unseen(*t[i].module,p);
 }

// A qualified function uses the existing block token :: between each segment.
 // Only a path ending in Fcc_... is a function reference. Do not consume
 // the block delimiter of IF/WHILE or an ordinary enum-valued expression.
auto Compiler::namespacePart(size_t at)const -> bool {
  if(at>=t.size()||t[at].literal||t[at].s.empty())return false;
  const string& name=t[at].s;
  return name[0]>='A'&&name[0]<='Z'&&name.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_")==string::npos;
 }

auto Compiler::functionRefEnd(size_t at) -> size_t {
  if(at>=t.size()||t[at].literal)return at;
  size_t next=at;
  while(namespacePart(next)&&!functionToken(next)&&next+2<t.size()&&t[next+1].module==t[at].module&&!t[next+1].literal&&t[next+1].s=="::"){
   next+=2;
   if(functionToken(next))return next;
  }
  return at;
 }

auto Compiler::functionRefName(size_t at) -> string {
  string name=t[at].s;
  const size_t end=functionRefEnd(at);
  for(size_t i=at+2;i<=end;i+=2)name+="::"+t[i].s;
  return name;
 }

auto Compiler::namedFunction(const string& name,size_t at) -> const Func* {
  auto it=funcs.find(name);
  if(it==funcs.end())return nullptr;
  if(!sees(name))unseen(*t[origin.at(name)].module,at);
  return &it->second;
 }

auto Compiler::scopedFunction(const string& name,size_t at) -> const Func* {
  for(string scope=currentNamespace;!scope.empty();){
   if(const Func* f=namedFunction(scope+"::"+name,at))return f;
   const size_t parent=scope.rfind("::");
   scope=parent==string::npos?string():scope.substr(0,parent);
  }
  return nullptr;
 }

auto Compiler::findFunction(size_t at) -> const Func* {
  const string name=functionRefName(at);
  if(name.find("::")==string::npos)if(const Func* f=scopedFunction(name,at))return f;
  return namedFunction(name,at);
 }

auto Compiler::findEnumValue() -> const EnumValue* {
  auto it=enumValues.find(t[p].s);
  if(t[p].literal||it==enumValues.end())return nullptr;
  require(p);
  return &it->second;
 }

auto Compiler::resolveType() -> const Ty* {
  static const map<string,Ty> types={{"Char",CHAR},{"Byte",BYTE},{"Bool",BOOL},{"Int",I},{"Float",F},{"Double",D},{"Str",S},{"String",S},{"File",H},{"Matrix",M},{"Vector",V},{"Complex",C},{"BigInt",B},{"BigRat",Q}};
  if(t[p].literal)return nullptr;
  const string& name=t[p].s;
  if(name[0]<'A'||name[0]>'Z')return nullptr; // validName() asks for a capital
  static const map<string,Ty> objects=[]{
   map<string,Ty> all;
   for(auto& o:opaqueTypes())all.emplace(o.name,Ty(OPAQUE+all.size()));
   return all;
  }();
  if(listAhead(p)||mapAhead(p)){
   const size_t start=p;
   const auto inner=[&](size_t at){p=at;const Ty* found=resolveType();if(!found)found=instanceName();return found?*found:VOID_RETURN;};
   Ty ty=LIST;
   if(mapAhead(start)){
    const Ty key=inner(start+2),value=inner(min(start+4,t.size()-1));
    ty=mapKey(key)&&listItem(value)?mapOf(key,value):MAP;
   }else{
    const Ty item=inner(start+2);
    if(listItem(item))ty=listOf(item);
   }
   p=start;
   collectionFound=ty;
   return &collectionFound;
  }
  // tipos.def is in alphabetical order, as the map.
  auto object=objects.find(name);
  if(object!=objects.end()){
   const string libs=string(" ")+opaqueTypes()[object->second-OPAQUE].libs+" ";
   for(auto& lib:imports)if(libs.find(" "+lib+" ")!=string::npos)return &object->second;
  }
  auto base=types.find(name);
  if(base!=types.end())return &base->second;
  auto alias=aliases.find(name);
  if(alias!=aliases.end())return &alias->second.base;
  auto own=enumTypes.find(name);
  if(own!=enumTypes.end())return &own->second;
  auto record=structTypes.find(name);
  if(record!=structTypes.end())return &record->second;
  auto declared=classTypes.find(name);
  if(declared!=classTypes.end())return &declared->second;
  auto fback=fbackTypes.find(name);
  return fback==fbackTypes.end()?nullptr:&fback->second;
 }

// Whether the program declares the name at hand after one of these words, even
 // further ahead. The name of an FBACK comes after its result.
auto Compiler::declares(const set<string>& kinds,bool fback) -> bool {
  for(size_t i=1;i<t.size();i++)
   if(!t[i].literal&&t[i].s==t[p].s&&((!t[i-1].literal&&kinds.count(t[i-1].s))||(fback&&i>1&&!t[i-2].literal&&t[i-2].s=="FBACK")))return true;
  return false;
 }

// Whether a CLASS is the other or derives from it.
auto Compiler::derives(Ty from,Ty to) -> bool {
  if(!isClass(from)||!isClass(to))return false;
  if(record(to).contract)return from==to||record(from).contracts.count(to);
  while(from!=to&&hasBase(from))from=record(from).base;
  return from==to;
 }

// The attribute, method or constructor of a CLASS or of its nearest base.
auto Compiler::findField(Ty& ty,const string& name) -> const Field* {
  for(;;ty=record(ty).base){
   for(auto& f:record(ty).fields)if(f.name==name)return &f;
   if(!isClass(ty)||!hasBase(ty))return nullptr;
  }
 }

// Check the lexical caller against the declaring class before generating code.
auto Compiler::checkAccess(Ty owner,Access access,const string& name,size_t at) -> void {
  if(access==Access::Public)return;
  if(lexicalClass==owner||(access==Access::Protected&&derives(lexicalClass,owner)))return;
  classErrAt(at,{"acesso negado a membro {0}: {1}.{2}",
    {access==Access::Private?"PRIVATE":"PROTECTED",record(owner).name,name}});
 }

// Count top-level arguments only. Normal parsing still checks every type.
auto Compiler::arity(size_t open) -> size_t {
  if(open>=t.size()||t[open].s!="("||open+1>=t.size())return 0;
  int depth=0;size_t count=0;
  for(size_t i=open+1;i<t.size();i++){
   if(!t[i].literal){
    auto& x=t[i].s;
    if(x==")"&&!depth)return count;
    if(x==";"||x=="<EOF>")break;
    if(x=="("||x=="[")++depth;
    if(x==")"||x=="]")--depth;
    if(x==","&&!depth)++count;
   }
   if(!count)count=1;
  }
  return count;
 }

auto Compiler::overload(const string& key,size_t count) -> string {
  auto choice=key+"#"+to_string(count);
  return methodNames.count(choice)?choice:key;
 }

auto Compiler::findMethod(Ty ty,const string& name,size_t at,size_t count) -> const Func* {
  if(count==SIZE_MAX)count=arity(at+1);
  for(;;ty=record(ty).base){
   auto found=funcs.find(overload(record(ty).name+"."+name,count));
   if(found!=funcs.end()){
    if(!found->second.method)return nullptr;
    checkAccess(ty,methods.at(methodNames.at(found->first)).access,name,at);
    return &found->second;
   }
   if(!hasBase(ty))return nullptr;
  }
 }

auto Compiler::findConstructor(Ty& ty,size_t count) -> const Func* {
  for(;;ty=record(ty).base){
   auto found=funcs.find(overload(record(ty).name+"."+record(ty).name,count));
   if(found!=funcs.end())return &found->second;
   if(!hasBase(ty))return nullptr;
  }
 }

auto Compiler::thisSpelling() -> void {
  if((is("This")||is("THIS"))&&!enumValues.count(t[p].s)&&!declares({"DEFINITION","ENUM","STRUCT","CLASS"},true))
   classErr({"grafia invalida: {0}; use {1}",{t[p].s,"this"}});
 }

auto Compiler::misplacedExtends() -> void {
  if(is("EXTENDS")&&!enumValues.count(t[p].s)&&!declares({"DEFINITION","ENUM","STRUCT","CLASS"},true))classErr("EXTENDS apenas depois do nome de uma CLASS");
 }

// ABSTRACT, FINAL and CLASS, where any of them is not in capital letters.
auto Compiler::misspelledClass() -> void {
  size_t at=p;
  while(!t[at].literal&&modifiers.count(capitals(t[at].s)))++at;
  if(at==p||t[at].literal||capitals(t[at].s)!="CLASS")return;
  for(size_t i=p;i<=at;i++)if(t[i].s!=capitals(t[i].s))classErrAt(i,{"grafia invalida: {0}; use {1}",{t[i].s,capitals(t[i].s)}});
 }

auto Compiler::rejectObjectWords() -> void {
  if(is("SUPER")&&is("(",1)&&derivedConstructor())classErr(superLate); // even if a type has this name
  if(enumValues.count(t[p].s)||declares({"DEFINITION","ENUM","STRUCT"},true))return;
  if(is("List"))err("List requer o tipo dos itens: List<Int>");
  if(is("Map"))err("Map requer os tipos da chave e do valor: Map<Str, Int>");
  if(!t[p].literal&&classTypes.count(t[p].s))classErr({"nome de CLASS nao e um valor: {0}; use NEW para criar o objeto",{t[p].s}});
  if(!t[p].literal&&declares({"CLASS"},false))classErr({"CLASS precisa ser declarada antes deste uso: {0}",{t[p].s}});
  if(word(laterWords))classErr({"{0} ainda nao e aceito nesta versao",{t[p].s}});
  if(is("PUBLIC")||is("PRIVATE")||is("PROTECTED"))classErr({"{0} apenas no inicio de um membro de CLASS",{t[p].s}});
  if(t[p].literal)return;
  if(is("this")&&!vars.count("this"))classErr(thisOutside);
  misplacedExtends();
  if(is("SUPER")){
   if(is(".",1)){const size_t at=p++;superMethod();p=at;return;}
   if(!derivedConstructor()){
    const auto self=vars.find("this");
    if(is("(",1)||self==vars.end()||!hasBase(self->second.ty))classErr(superOutside);
    ++p;need(".");
   }
   ++p;need("(");
  }
  thisSpelling();
  misspelledClass();
  string upper=capitals(t[p].s);
  if(modifiers.count(t[p].s))classErr({upper=="VIRT"||upper=="OVRD"?"{0} apenas em metodo de CLASS":"{0} apenas em CLASS ou metodo de CLASS",{upper}});
  if(upper=="VIRTUAL")upper="VIRT";
  if(upper=="OVERRIDE")upper="OVRD";
  if(upper!=t[p].s&&classWords.count(upper))classErr({"grafia invalida: {0}; use {1}",{t[p].s,upper}});
 }

auto Compiler::type(bool fback) -> Ty {
  if(is("VOID"))err({"grafia invalida: {0}; use {1}",{"VOID","Void"}});
  if(is("Void"))err("Void apenas como retorno de funcao");
  rejectRef();
  if(listAhead(p)||mapAhead(p))return collectionType();
  const Ty* ty=resolveType();
  if(!ty){typeElsewhere();rejectObjectWords();err("tipo esperado");}
  require(p);
  if(isFback(*ty)&&!fback)err("FBACK apenas como tipo de parametro");
  ++p;
  return *ty;
 }

auto Compiler::libraryName(const string& name) -> bool {
  return imports.count(name) || (math && (name=="MATH"||name=="AKMATH"||name=="PI"||name=="E")) || (files && (name=="FILE"||name=="AKFILE"));
 }

// The spelling shared by types, ENUM values and libraries.
auto Compiler::validName() -> bool {
  static const set<string> reserved={"CONST","ENUM","EENUM","STRUCT","ESTRUCT","LIVE","CLASS","ECLASS","PUBLIC","NEW","Void","VOID","NULL","TRUE","FALSE","EMPTY","IF","ELSE","EIF","FOR","EFOR","WHILE","EWHILE","DO","EDO","SWITCH","ESWITCH","CASE","ECASE","DEFAULT","BREAK","CONTINUE","ASSERT","REF","FBACK","Psh","Scn","CALL_LIB","IMPORT","IMPORT_LIB","LIB","ELIB","EFcc","DEFINITION","NAMESPACE","ENSPACE"};
  const string& name=t[p].s;
  return !t[p].literal && name[0]>='A' && name[0]<='Z' &&
    name.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_")==string::npos && !isType() && !reserved.count(name) && name.rfind("Fcc_",0)!=0;
 }

// Shared by DEFINITION, ENUM, STRUCT, CLASS and the ENUM values: one namespace, one spelling.
auto Compiler::newName(const string& kind) -> string {
  const string& name=t[p].s;
  if(!validName() || enumValues.count(name) || libraryName(name))
   err({"nome de {0} invalido ou reservado: {1}",{kind,name}});
  origin.emplace(name,p++);
  return name;
 }
