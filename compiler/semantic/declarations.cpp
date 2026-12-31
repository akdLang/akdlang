#include "../compiler.hpp"

auto Compiler::definition() -> void {
  size_t at=p;
  unique(p);
  if(aliases.count(t[p].s))err({"alias duplicado: {0}",{t[p].s}});
  string name=newName("DEFINITION");
  need("=");
  if(!isType()){typeElsewhere();rejectObjectWords();err("base de DEFINITION deve ser tipo declaravel ou alias anterior");}
  Ty base=type();
  need(";");
  aliases.emplace(name,Alias{base,at});
 }

auto Compiler::enumeration() -> void {
  unique(p);
  if(enumTypes.count(t[p].s))err({"ENUM duplicado: {0}",{t[p].s}});
  string name=newName("ENUM");
  Ty ty=Ty(ENUM+enums.size());
  enums.push_back(name);
  enumTypes.emplace(name,ty);
  need("::");
  int64_t ordinal=0;
  do{
   unique(p);
   if(enumValues.count(t[p].s))err({"valor de ENUM repetido: {0}",{t[p].s}});
   string value=newName("valor de ENUM");
   enumValues.emplace(value,EnumValue{ty,ordinal++});
  }while(take(","));
  need("::");need("EENUM");
 }

// A LIVE STRUCT or CLASS of this file, declared before or after this point.
auto Compiler::instanceName() -> const Ty* {
  if(t[p].literal)return nullptr;
  for(auto* names:{&liveNames,&classNames}){
   auto found=names->find(t[p].s);
   if(found!=names->end())return &found->second;
  }
  return nullptr;
 }

auto Compiler::fieldDeclaration(StructType& record,bool live,bool object,const FieldTexts& texts) -> void {
  size_t at=p;
  const Ty* later=isType()?nullptr:instanceName();
  Ty ty;
  if(later){ty=*later;++p;}
  else ty=type();
  if(!isLive(ty)&&!isCollection(ty)&&!(object&&(isClass(ty)||scientific(ty)||isOpaque(ty)))&&!(live&&(aggregate(ty)||isOpaque(ty)))&&!numeric(ty)&&ty!=S&&ty!=BOOL&&ty!=BYTE&&ty!=CHAR&&!isEnum(ty)&&!isStruct(ty))
   errAt(at,{texts.type,{displayType(ty,at)}});
  string name=typedIdent(ty);
  for(auto& field:record.fields)if(field.name==name)errAt(p-1,{texts.repeated,{name}});
  if(object&&isClass(record.base)){
   Ty base=record.base;
   if(findField(base,name))errAt(p-1,{"atributo ja existe na base {0}: {1}",{this->record(base).name,name}});
  }
  if(is("["))err(texts.array);
  if(is("="))err(texts.initial);
  need(";");
  record.fields.push_back({name,ty,record.words,at});
  record.words+=words(ty);
  if(record.above+record.words>maxStructWords)errAt(at,texts.limit);
 }

auto Compiler::structure(bool live) -> void {
  unique(p);
  if(structTypes.count(t[p].s))err({"STRUCT duplicada: {0}",{t[p].s}});
  StructType record;
  record.name=newName("STRUCT");
  need("::");
  const FieldTexts texts={live?"campo de LIVE STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM, STRUCT, LIVE STRUCT, Matrix ou Vector, recebido {0}":"campo de STRUCT requer Int, Float, Double, Bool, Byte, Char, Str, ENUM ou STRUCT, recebido {0}",
   "campo de STRUCT repetido: {0}","campo de STRUCT nao aceita array","campo de STRUCT nao aceita valor inicial","limite de 8192 campos por STRUCT excedido"};
  while(!is("::")){
   if(!live&&is(record.name))err({"campo de STRUCT requer tipo ja declarado: {0}",{record.name}});
   fieldDeclaration(record,live,false,texts);
  }
  if(record.fields.empty())err("STRUCT exige ao menos um campo");
  need("::");need("ESTRUCT");
  if(live){
   Ty ty=liveNames.at(record.name);
   structTypes.emplace(record.name,ty);
   lives[ty-LIVE]=record;
  }else{
   structTypes.emplace(record.name,Ty(STRUCT+structs.size()));
   structs.push_back(record);
  }
 }

// The method with this name in the CLASS or in its nearest base.
auto Compiler::declaredMethod(Ty ty,const string& name) -> const Method* {
  for(;isClass(ty);ty=record(ty).base){
   auto found=methodNames.find(record(ty).name+"."+name);
   if(found!=methodNames.end())return &methods[found->second];
  }
  return nullptr;
 }

// VIRT, OVRD, ABSTRACT and FINAL, before a method or CLASS. They are not
 // reserved: before a name, one of them can still be a type of the program.
auto Compiler::modifierWords(const string& owner) -> vector<size_t> {
  vector<size_t> found;
  while(word(modifiers)&&!(is(owner)&&is("(",1))&&!((isType()||instanceName())&&!t[p+1].literal&&(functionToken(p+1)||t[p+1].s[0]=='$')))found.push_back(p++);
  return found;
 }

// Checks the name and skips the rest, up to ::EFcc.
auto Compiler::methodDeclaration(StructType& record,size_t start,bool visible,Access access,bool constructor,bool result,const vector<size_t>& words) -> void {
  const size_t at=p;
  const string& owner=record.name;
  const Ty base=record.base;
  if(result)errAt(typeEnd(p),{"construtor de CLASS nao tem retorno: {0}",{owner}});
  if(!constructor)p=typeEnd(p);
  if(!visible)err({"metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: {0}",{t[p].s}});
  string name=owner+"."+(constructor?t[p++].s:newFunctionName());
  if(name==owner+".Fcc_MAIN")errAt(p-1,"Fcc_MAIN nao pode ser metodo de CLASS");
  if(methodNames.count(name)){
   const auto& first=methods[methodNames.at(name)];
   if(words.empty()&&first.slot<0&&!record.contract&&arity(constructor?first.at+1:typeEnd(first.at)+1)!=arity(p))
    name+="#"+to_string(arity(p));
  }
  if(methodNames.count(name))
   errAt(p-1,constructor?Message("CLASS aceita um so construtor: {0}",{owner}):Message("metodo de CLASS repetido: {0}",{t[p-1].s}));
  const string own=t[p-1].s,modifier=record.contract?"ABSTRACT":words.empty()?"":t[words[0]].s;
  const Method* above=constructor?nullptr:declaredMethod(base,own);
  if(modifier=="FINAL"&&words.size()==1)errAt(words[0],{"FINAL em metodo exige OVRD: {0}",{own}});
  if(words.size()>1&&spelled(words)!="OVRD FINAL")errAt(words[1],{"combinacao invalida de modificadores: {0}",{spelled(words)}});
  if(constructor && access!=Access::Public)
   errAt(at,"construtor de CLASS exige PUBLIC");
  if(access==Access::Private && !modifier.empty())
   errAt(words[0],{"combinacao invalida de modificadores: {0}",{"PRIVATE "+spelled(words)}});
  if(above && modifier=="OVRD" && access<above->access)
   errAt(at,{"OVRD nao pode reduzir visibilidade: {0}",{own}});
  if(above&&above->slot<0)errAt(p-1,{"metodo ja existe na base {0}: {1}",{above->type,own}});
  if(above&&above->final)errAt(p-1,{"metodo FINAL na classe {0}: {1}",{above->type,own}});
  if(above&&modifier!="OVRD")errAt(p-1,{"metodo {0} ja existe na base {1}: {2}; use OVRD",{above->modifier,above->type,own}});
  if(!above&&modifier=="OVRD")errAt(p-1,{"OVRD sem metodo VIRT ou ABSTRACT na base: {0}",{own}});
  if(modifier=="ABSTRACT"&&!record.abstract)errAt(p-1,{"metodo ABSTRACT exige ABSTRACT CLASS: {0}",{own}});
  int slot=-1;
  if(above){slot=above->slot;record.table[slot]=methods.size();}
  else if(!modifier.empty()){slot=record.table.size();record.table.push_back(methods.size());}
  need("(");
  if(modifier=="ABSTRACT"){
   while(!is("<EOF>")&&!is(")")&&!is(";")&&!is("::"))++p;
   need(")");
   if(is("::")&&!is("ECLASS",1))err({"metodo ABSTRACT nao tem corpo: {0}",{own}});
   need(";");
  }else{
  while(!is("<EOF>")&&!(is("::")&&(is("EFcc",1)||is("ECLASS",1))))++p;
  need("::");need("EFcc");
  }
  methodAt.emplace(at,methods.size());
  methodNames.emplace(name,methods.size());
  methods.push_back({start,at,name,owner,constructor,modifier,words.size()>1,slot,access});
 }

// CLASS Nome :: with PUBLIC attributes, methods and a constructor, closed by
 // ::ECLASS. The rest of object orientation is refused by name.
auto Compiler::classDeclaration(const vector<size_t>& words,bool contract) -> void {
  try{classBody(words,contract);}catch(const SourceError& e){throw SourceError(e.token,e.message,true,true);}
 }

// Whether there is an ::ECLASS ahead besides those of other CLASSes. If not, the
 // declaration at hand is of the file, and the CLASS was left open.
auto Compiler::closedAhead() -> bool {
  int others=0;
  for(size_t i=p;t[i].s!="<EOF>";i++)if(!t[i].literal){
   if(t[i].s=="ECLASS"&&!others--)return true;
   if(t[i].s=="CLASS")++others;
  }
  return false;
 }

// The base of a CLASS, after EXTENDS. It is already declared, so there are no
 // cycles, and the position of each attribute is known at once.
auto Compiler::baseClass(StructType& derived) -> void {
  const Ty* base=resolveType();
  if(!base){
   const Ty* later=instanceName();
   if(later&&isClass(*later))err({"CLASS base precisa ser declarada antes: {0}",{t[p].s}});
   typeElsewhere();
  }
  if(!base||!isClass(*base)||record(*base).contract)err({"EXTENDS requer uma CLASS, recebido {0}",{base?displayType(*base,p):t[p].s}});
  require(p++);
  if(is(","))err({"CLASS aceita uma so base: {0}",{derived.name}});
  const StructType& from=record(*base);
  if(from.final)errAt(p-1,{"CLASS FINAL nao aceita EXTENDS: {0}",{from.name}});
  derived.base=*base;
  derived.table=from.table;
  derived.contracts=from.contracts;
  derived.start=from.start+from.words+(from.words+7)/8;
  derived.above=from.above+from.words;
 }

// The words before CLASS: none, ABSTRACT or FINAL.
auto Compiler::classWordsAhead(StructType& record,const vector<size_t>& words) -> void {
  for(size_t at:words)if(t[at].s=="VIRT"||t[at].s=="OVRD")errAt(at,{"{0} apenas em metodo de CLASS",{t[at].s}});
  if(words.size()>1)errAt(words[1],{"combinacao invalida de modificadores: {0}",{spelled(words)}});
  if(!words.empty())(t[words[0]].s=="FINAL"?record.final:record.abstract)=true;
 }

auto Compiler::classBody(const vector<size_t>& words,bool contract) -> void {
  const FieldTexts texts={"atributo de CLASS requer Int, Float, Double, Bool, Byte, Char, Str, Matrix, Vector, Complex, BigInt, BigRat, ENUM, STRUCT, LIVE STRUCT ou CLASS, recebido {0}",
   "atributo de CLASS repetido: {0}","atributo de CLASS nao aceita array","atributo de CLASS nao aceita valor inicial","limite de 8192 atributos por CLASS excedido"};
  unique(p);
  if(classTypes.count(t[p].s))err({"CLASS duplicada: {0}",{t[p].s}});
  if(word(modifiers)&&!t[p+1].literal&&isupper((unsigned char)t[p+1].s[0])&&!is("EXTENDS",1)&&(is("::",2)||is("EXTENDS",2)))err({"combinacao invalida de modificadores: {0}",{"CLASS "+t[p].s}});
  const size_t start=p;
  StructType record;
  classWordsAhead(record,words);
  record.contract=contract;
  record.name=newName(contract?"INTF":"CLASS");
  if(contract)record.abstract=true;
  if(!contract&&take("EXTENDS"))baseClass(record);
  if(!contract&&take("IMPL"))do{
   const Ty* ty=resolveType();
   if(!ty||!isClass(*ty)||!this->record(*ty).contract||!record.contracts.insert(*ty).second)
    err({"IMPL exige INTF anterior e nao repetida: {0}",{t[p].s}});
   require(p++);
  }while(take(","));
  if(!is("::"))rejectObjectWords();
  need("::");
  while(!is("::")){
   size_t first=annotationsAt();
   if(first!=annotations.size()){
    size_t i=p;
    while(i<t.size()&&!t[i].literal&&(modifiers.count(t[i].s)||t[i].s=="PUBLIC"||t[i].s=="PRIVATE"||
          t[i].s=="PROTECTED"||t[i].s=="STATIC"||t[i].s=="CONST"))++i;
    if(i+1>=t.size())err("tipo esperado");
    if(t[i+1].s!="(")i=typeEnd(i);
    annotate(first,record.name+"."+t[i].s);
   }
   if(contract){
    take("PUBLIC");
    if(is("<EOF>")||!functionToken(typeEnd(p)))err("INTF exige assinatura de metodo publico");
    methodDeclaration(record,start,true,Access::Public,false,false,{});
    continue;
   }
   const bool visible=is("PUBLIC")||is("PRIVATE")||is("PROTECTED");
   Access access=Access::Public;
   if(visible){
    if(is("PRIVATE"))access=Access::Private;
    if(is("PROTECTED"))access=Access::Protected;
    ++p;
   }
   const bool shared=visible&&is("STATIC")&&!functionToken(p+1)&&t[p+1].s.rfind("$",0)!=0&&take("STATIC");
   const bool constant=visible&&!functionToken(p+2)&&take("CONST");
   if(constant||(shared&&!functionToken(typeEnd(p)))){
    size_t at=p;
    const Ty* later=isType()?nullptr:instanceName();
    Ty ty=later?*later:type();
    if(later)++p;
    if(isStruct(ty)||isFback(ty)||ty==H)errAt(at,{"CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido {0}",{tyName(ty)}});
    string name=typedIdent(ty);
    string key=record.name+"."+name;
    if(classSlots.count(key)||any_of(record.fields.begin(),record.fields.end(),[&](const Field& f){return f.name==name;}))
     errAt(p-1,{texts.repeated,{name}});
    if(classSlots.size()>=8192)err(texts.limit);
    size_t literal=string::npos;
    if(constant||is("=")){
     need("=");
     literal=p;
     if(!numeric(ty)&&ty!=BOOL&&ty!=CHAR&&ty!=S&&!isEnum(ty))
      errAt(at,{"CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido {0}",{tyName(ty)}});
     if(is("+")||is("-"))++p;
     if(is("<EOF>"))err("tipo esperado");
     ++p;
    }
    need(";");
    classSlots.emplace(key,ClassSlot{ty,access,literal,int(classSlots.size()),constant});
    continue;
   }
   const vector<size_t> before=modifierWords(record.name);
   if(is("<EOF>"))classOpen(start);
   if(!before.empty()&&is("PUBLIC"))err({"combinacao invalida de modificadores: {0}",{spelled(before)+" PUBLIC"}});
   const bool result=!t[p+1].literal&&t[p+1].s==record.name&&is("(",2); // a type before the constructor
   const bool constructor=result||(is(record.name)&&is("(",1)),function=constructor||functionToken(typeEnd(p));
   if(!visible&&(function||word(topWords))&&!closedAhead())classOpen(start);
   if(word(topWords))err({"declaracao dentro de CLASS nao e aceita: {0}",{t[p].s}});
   if((isType()||instanceName()||is("Void"))&&!t[p+1].literal&&modifiers.count(t[p+1].s)&&functionToken(p+2))
    errAt(p+1,{"combinacao invalida de modificadores: {0}",{spelled(before)+(before.empty()?"":" ")+t[p].s+" "+t[p+1].s}});
   if(!isType()&&!instanceName())rejectObjectWords();
   if(!before.empty()&&(constructor||(!function&&!functionToken(p))))errAt(before[0],{"{0} apenas em metodo de CLASS",{t[before[0]].s}});
   if(function){
    if(shared&&!before.empty())err({"combinacao invalida de modificadores: {0}",{"STATIC "+spelled(before)}});
    methodDeclaration(record,start,visible,access,constructor,result,before);
    methods.back().shared=shared;
    continue;
   }
   if(!visible)err("atributo de CLASS exige PUBLIC, PRIVATE ou PROTECTED");
   fieldDeclaration(record,false,true,texts);
   if(classSlots.count(record.name+"."+record.fields.back().name))errAt(p-2,{texts.repeated,{record.fields.back().name}});
   record.fields.back().access=access;
  }
  need("::");
  if(contract)need("EINTF");
  else if(!take("ECLASS")){rejectObjectWords();classOpen(start);}
  if(record.fields.empty()&&none_of(classSlots.begin(),classSlots.end(),[&](auto& x){return x.first.rfind(record.name+".",0)==0;})&&!isClass(record.base)&&(methods.empty()||methods.back().start!=start))errAt(start,"CLASS exige ao menos um atributo, metodo ou construtor");
  if(!record.abstract)for(size_t i:record.table)if(methods[i].modifier=="ABSTRACT")
   errAt(start,{"CLASS {0} precisa de OVRD para o metodo ABSTRACT de {1}: {2}",{record.name,methods[i].type,methods[i].name.substr(methods[i].type.size()+1)}});
  const Ty ty=classNames.at(record.name);
  classTypes.emplace(record.name,ty);
  classes[ty-CLASS]=record;
 }

// FBACK Tipo Nome(parametros); with the parameters written as in a function.
auto Compiler::fbackDeclaration() -> void {
  size_t result=p;
  Ty ty=take("Void")?VOID_RETURN:type();
  unique(p);
  if(fbackTypes.count(t[p].s))err({"FBACK duplicado: {0}",{t[p].s}});
  FbackType fback{newName("FBACK"),Func{-1,ty,{},result,{}}};
  set<string> names;
  need("(");
  if(!is(")"))do{
   fback.sign.argAt.push_back(p+is("REF"));
   auto [name,arg]=parameter();
   if(!names.insert(name).second)errAt(p-1,{"parametro de FBACK repetido: {0}",{name}});
   fback.sign.args.push_back(arg);
  }while(take(","));
  need(")");need(";");
  fbackTypes.emplace(fback.name,Ty(FBACK+fbacks.size()));
  fbacks.push_back(fback);
 }
