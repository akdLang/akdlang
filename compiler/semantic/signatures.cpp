#include "../compiler.hpp"

// Tipo $VR_NOME, followed by [] or [][] for an array. REF comes before the type.
auto Compiler::parameter() -> pair<string,Ty> {
  bool ref=take("REF");
  Ty ty=type(true);
  if(ref&&isFback(ty))errAt(p-1,"REF nao se aplica a FBACK");
  string name=typedIdent(ty);
  int dims=0;
  if(ref&&is("["))err("REF nao se aplica a array, que ja e compartilhado");
  while(take("[")){
   if(!numeric(ty)&&!isClass(ty))err("array deve ter tipo numerico");
   if(!take("]"))err("parametro array usa [] sem tamanho");
   if(++dims>2)err("array aceita no maximo duas dimensoes");
  }
  return {name,ref?Ty(REF+ty):dims?arrayOf(ty,dims):ty};
 }

// The prefix belongs to the language, so a name cannot start by repeating it
 // or the end delimiter, in any case or after extra underscores:
 // Fcc_Fcc, Fcc_FCC_X, Fcc_EFcc, Fcc__Fcc.
auto Compiler::newFunctionName() -> string {
  string s=ident("Fcc_"),first;size_t start=s.find_first_not_of('_',4);
  if(start!=string::npos)first=s.substr(start,s.find('_',start)-start);
  for(char& c:first)c=tolower((unsigned char)c);
  if(first=="fcc"||first=="efcc")errAt(p-1,{"nome de funcao nao pode repetir o prefixo Fcc_: {0}",{s}});
  return s;
 }

auto Compiler::libraryFunction(const string& s) -> bool {
  return (solver&&solverOps.count(s))||(flux&&fluxOps.count(s))||(math&&built.count(s))||(files&&(fb.count(s)||s=="Fcc_READLINE"))||matrixEnabled(s)||sciEnabled(s)||advEnabled(s)||tableReserved(s);
 }

// The names of an abstract method have no body where they are declared.
auto Compiler::parameters(vector<Ty>& args,vector<size_t>& argAt,bool abstract) -> void {
  set<string> names;
  need("(");
  if(!is(")"))do{
   argAt.push_back(p+is("REF"));
   const auto [name,ty]=parameter();
   if(abstract&&!names.insert(name).second)err({"variavel duplicada: {0}",{name}});
   args.push_back(ty);
  }while(take(","));
  need(")");
 }

// Bind each contract after all modules have signatures. A common slot for
 // its implementers keeps calls identical to ordinary virtual calls.
auto Compiler::bindContracts() -> void {
  for(size_t i=0;i<classes.size();++i){
   auto& contract=classes[i];
   if(!contract.contract)continue;
   vector<size_t> implementers;
   size_t slot=0;
   for(size_t j=0;j<classes.size();++j)if(classes[j].contracts.count(Ty(CLASS+i))){
    implementers.push_back(j);
    slot=max(slot,classes[j].table.size());
   }
   for(size_t index:contract.table){
    auto& method=methods[index];
    auto& signature=funcs.at(method.name);
    signature.slot=slot;
    string name=method.name.substr(contract.name.size()+1);
    for(size_t j:implementers){
     auto& target=classes[j];
     const Method* impl=declaredMethod(Ty(CLASS+j),name);
     if(!impl||impl->shared||impl->access!=Access::Public)
      classErrAt(origin.at(target.name),{"{0} exige metodo publico para {1}",{target.name,method.name}});
     const Func& f=funcs.at(impl->name);
     if(f.ty!=signature.ty||!equal(f.args.begin()+1,f.args.end(),signature.args.begin()+1,signature.args.end()))
      classErrAt(impl->at,{"assinatura incompativel com {0}",{method.name}});
     target.table.resize(slot,SIZE_MAX);
     target.table.push_back(methodNames.at(impl->name));
    }
    ++slot;
   }
  }
 }

auto Compiler::methodSignatures() -> void {
  for(auto& m:methods)if(t[m.at].module==module){
   p=m.at;
   try{
    const Ty ty=m.constructor||take("Void")?VOID_RETURN:type();
    ++p;
    Func f{a.label(),ty,{classTypes.at(m.type)},m.at,{m.at}};
    if(m.shared){f.args.clear();f.argAt.clear();}
    f.method=!m.shared;f.slot=m.slot;f.abstract=m.modifier=="ABSTRACT";
    parameters(f.args,f.argAt,f.abstract);need(f.abstract?";":"::");
    if(m.modifier=="OVRD"){
     const string name=m.name.substr(m.type.size()+1);
     const Method& above=*declaredMethod(record(f.args[0]).base,name);
     const Func& other=funcs.at(above.name);
     if(f.ty!=other.ty||!equal(f.args.begin()+1,f.args.end(),other.args.begin()+1,other.args.end()))
      errAt(m.at+1,{"assinatura de OVRD diferente da base {0}: {1}",{above.type,name}});
    }
    funcs.emplace(m.name,f);
   }catch(const SourceError& e){throw SourceError(e.token,e.message,true,true);}
  }
  // A CLASS without a constructor cannot give arguments to that of its base.
  for(size_t i=0;i<classes.size();i++){
   const Ty own=Ty(CLASS+i);
   Ty owner=own;
   if(!hasBase(own)||t[origin.at(classes[i].name)].module!=module)continue;
   const Func* f=findConstructor(owner);
   if(f&&owner!=own&&f->args.size()>1)missingSuper(origin.at(classes[i].name),own);
  }
 }

auto Compiler::signatures(Module& owner) -> void {
  const size_t start=p;
  vector<string> scopes;
  string scope;
  while(!atEnd()){
   if(take("NAMESPACE")){
    static const set<string> nsReserved={"STATIC","IMPL","INTF","EINTF"};
    const string& candidate=t[p].s;
    if(!validName()||classWords.count(candidate)||nsReserved.count(candidate)||libraryName(candidate)||tableLibrary(candidate)||candidate=="MATH"||candidate=="FILE")
     err({"nome de {0} invalido ou reservado: {1}",{"NAMESPACE",candidate}});
    if(scopes.size()>=NESTING_LIMIT)tooDeep();
    const string name=t[p].s;
    if(scopes.empty())namespaceRoots.emplace(name,p);
    scopes.push_back(scope);
    scope+=(scope.empty()?"":"::")+name;
    ++p;need("::");continue;
   }
   if(is("::")&&is("ENSPACE",1)){
    if(scopes.empty())err({"esperado '{0}'",{"NAMESPACE"}});
    scope=scopes.back();scopes.pop_back();p+=2;continue;
   }
   const size_t result=p;
   const Ty ty=returnType();
   const string bare=newFunctionName();
   const size_t nameAt=p-1;
   if(bare=="Fcc_MAIN"){
    if(!scope.empty())errAt(nameAt,"Fcc_MAIN nao pode estar em NAMESPACE");
    if(module->imported||!module->library.empty())errAt(nameAt,module->library.empty()?"arquivo importado nao pode ter Fcc_MAIN":"LIB nao pode ter Fcc_MAIN");
    if(aliases.count(t[result].s))errAt(result,"Int Fcc_MAIN sem argumentos obrigatoria");
   }
   const string name=scope.empty()?bare:scope+"::"+bare;
   unique(nameAt,name);
   if(funcs.count(name)||(scope.empty()&&libraryFunction(name)))err("funcao duplicada ou reservada");
   origin.emplace(name,nameAt);
   vector<Ty> args;vector<size_t> argAt;parameters(args,argAt);
   owner.functionStarts.push_back(result);
   functionScopes.emplace(result,scope);
   if(take("=")){
    if(!scope.empty())errAt(nameAt,"funcao nativa em NAMESPACE ainda nao suportada");
    nativeSignature(name,ty,args,result,argAt);
    funcs.emplace(name,Func{a.label(),ty,args,result,argAt});continue;
   }
   need("::");funcs.emplace(name,Func{a.label(),ty,args,result,argAt});
   while(!is("<EOF>")&&!(is("::")&&is("EFcc",1)))p++;
   need("::");need("EFcc");
  }
  if(!scopes.empty())err({"esperado '{0}'",{"::ENSPACE"}});
  if(!module->library.empty()){need("::");need("ELIB");if(!is("<EOF>"))err("nada pode vir depois de ::ELIB");}
  p=start;
 }
