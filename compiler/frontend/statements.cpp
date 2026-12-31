#include "../compiler.hpp"

auto Compiler::matinit(Var v,int r,int c) -> void {arg(7,r);arg(6,c);rt(AK_MATNEW);a.store(v.off);
  if(!take("="))return;need("{");int row=0,col=0;
  auto element=[&](int i,int j){a.load(v.off);rdi();arg(6,i);arg(2,j);rt(AK_MATADDR);a.emit({0x50});size_t exprpos=p;Ty x=expr();convert(x,D,exprpos);writeValue(true,v);};
  if(v.ty==V){if(!is("}")){do{if(row>=r)err("inicializadores excedem dimensao");element(row++,0);}while(take(","));}}
  else if(!is("}")){do{if(row>=r)err("inicializadores excedem linhas");need("{");col=0;if(!is("}")){do{if(col>=c)err("inicializadores excedem colunas");element(row,col++);}while(take(","));}need("}");row++;}while(take(","));}need("}");}

auto Compiler::compoundAssignment(const Var& v,bool cell,bool decl,bool forInit) -> void {
  if(decl)err("atribuicao composta invalida em declaracao");
  if(forInit)err("atribuicao composta invalida na inicializacao de FOR");
  if(!numeric(v.ty))err("atribuicao composta requer alvo numerico Int, Float ou Double");
  string op=t[p++].s.substr(0,1);
  // The checked address stays on the native stack (also an interior GC root).
  // Read once before evaluating a potentially mutating right operand.
  readValue(cell,v);
  a.emit({0x50});
  if(tracked)++depth;
  size_t start=p;
  Ty right=expr();
  merge();
  Ty result=binary(op,v.ty,right);
  convert(result,v.ty,start,v.typeAt);
  writeValue(cell,v);
 }

// Value of a size written as one literal, or -1 for any other expression.
auto Compiler::literalSize() -> int64_t {
  const Token& token=t[p];
  if(token.literal||!is("]",1)||!isdigit((unsigned char)token.s[0]))return -1;
  if(token.radixValue>=0)return token.radixValue;
  int64_t value;
  const char* end=token.s.data()+token.s.size();
  auto result=from_chars(token.s.data(),end,value);
  return result.ec==errc()&&result.ptr==end?value:-1;
 }

// Leaves the size on the native stack.
auto Compiler::arraySize() -> int64_t {
  if(is("]"))err("tamanho de array obrigatorio na declaracao");
  size_t at=p;
  int64_t known=literalSize();
  if(!known)err("tamanho de array deve ser maior que zero");
  if(expr()!=I)errAt(at,"tamanho de array deve ser Int");
  guard();need("]");a.emit({0x50});
  return known;
 }

// Array in the heap: two dimensions, or a size that is not a literal up to
 // 8192. Sizes are evaluated before the name exists.
auto Compiler::arrayDeclaration(const string& s,Ty ty,size_t declAt) -> void {
  int64_t rows=arraySize(),cols=1;
  int dims=1;
  if(take("[")){dims=2;cols=arraySize();}
  else a.emit({0x6a,1});
  if(is("["))err("array aceita no maximo duas dimensoes");
  Var v=declareParameter(s,arrayOf(ty,dims),declAt);
  // Release the array of the previous pass of a loop before the allocation.
  a.imm(0);a.store(v.off);
  a.emit({0x5e,0x5f,0x48,0x89,0xe2,0x48,0x8d,0x8d});a.u32(v.off); // rsi, rdi, rdx=rsp, rcx=descriptor
  a.emit({0x41,0xb8});a.u32(tracked|(isClass(ty)?2:0));rt(AK_ARRAY_NEW);
  if(!take("="))return;
  auto element=[&](int i,int j){
   arg(7,i);arg(6,j);descriptorAddress(v.off);rt(AK_ARRAY_INIT);a.emit({0x50});
   size_t start=p;Ty x=expr();convert(x,ty,start,declAt);writeValue(false,v);
  };
  // Without a literal size, the runtime checks each position.
  auto list=[&](int64_t limit,const char* error,auto item){
   need("{");
   if(!is("}")){int i=0;do{if(limit>=0&&i>=limit)err(error);item(i++);}while(take(","));}
   need("}");
  };
  if(dims==1)list(rows,"inicializadores excedem tamanho do array",[&](int i){element(i,0);});
  else list(rows,"inicializadores excedem linhas",[&](int i){list(cols,"inicializadores excedem colunas",[&](int j){element(i,j);});});
 }

// The rest of an assignment, or the initial value of a declaration.
auto Compiler::store(Var v,bool decl,bool forInit) -> void {
  if(!decl&&itemAhead(v)){itemAssignment(v,forInit);return;}bool cell=aggregate(v.ty)&&is("[");v.ty=address(v);a.emit({0x50});
  if(!t[p].literal && compoundToken(t[p].s)){compoundAssignment(v,cell,decl,forInit);return;}
  if(take("=")){size_t exprpos=p;Ty x=expr();convert(x,v.ty,exprpos,v.typeAt);if(isStruct(v.ty))storeStruct(v);else writeValue(cell,v);}else if(!decl&&(is("++")||is("--"))){if(!numeric(v.ty))err("incremento requer numero");string op=t[p++].s;readValue(cell,v);a.emit({0x50});a.imm(1);binary(op=="++"?"+":"-",v.ty,I);writeValue(cell,v);}else if(decl&&isStruct(v.ty))clearStruct(v);else if(decl){if(isLive(v.ty))newInstance(v.ty);else if(isCollection(v.ty))newCollection(v.ty);else a.imm(0);clean();writeValue(cell,v);}else err("atribuicao esperada");
 }

auto Compiler::assignment(bool forInit,bool allowMultiple) -> void {
  if(!isType())thisSpelling(); // the program may have a type with that name
  if(is("(",1)&&!t[p].literal&&(classTypes.count(t[p].s)||is("SUPER")))rejectObjectWords();
  size_t declAt=p;bool decl=isType();Ty ty=decl?type():I;string s=decl?typedIdent(ty):varIdent();
  if(decl&&aggregate(ty)&&take("[")){int r=dimension(),c=1;if(ty==M){need("[");c=dimension();}if(r*c>8192)err("limite de 8192 elementos Matrix/Vector");Var v=declare(s,ty,0,declAt);matinit(v,r,c);return;}
  if(decl&&take("[")){if(!numeric(ty)&&!isClass(ty))err("array deve ter tipo numerico");int64_t size=literalSize();if(size<1||size>8192||is("[",2)){arrayDeclaration(s,ty,declAt);return;}int count=size;p++;need("]");Var v=declare(s,ty,count,declAt);
   a.emit({0x48,0x8d,0xbd});a.u32(v.off);a.emit({0x31,0xc0,0xb9});a.u32(count);a.emit({0xf3,0x48,0xab});
   if(tracked){
    // A declaration can run again inside a loop. Clear all shadow bytes,
    // including elements omitted from the initializer.
    a.emit({0x48,0x8d,0xbd});locals.emplace_back(a.b.size(),v.off/8);a.u32(0);
    a.emit({0xb9});a.u32(count);a.emit({0xf3,0xaa});
   }
   if(take("=")){need("{");int i=0;if(!is("}")){do{if(i>=count)err("inicializadores excedem tamanho do array");size_t exprpos=p;Ty x=expr();convert(x,ty,exprpos,declAt);directTag(v.off+8*i);a.store(v.off+8*i++);}while(take(","));}need("}");}return;}
  for(;;){
   store(decl?declare(s,ty,0,declAt):field(writable(s)),decl,forInit);
   // Finish this initializer before declaring the next name. Reuse the
   // original type token so aliases and their diagnostics stay identical.
   if(!allowMultiple||!decl||!is(",")||!scalarDeclarator(ty))return;
   ++p;
   s=typedIdent(ty);
  }
 }

auto Compiler::loopBody(int next,int end,const string& close,bool* jumps) -> bool {
  loops.push_back({next,end,false,tries.size()});
  bool returns=block(close);
  if(jumps)*jumps=loops.back().jumps;
  loops.pop_back();
  return returns;
 }

// FOREACH and IN are not reserved. A type of the program named FOREACH would
// have a variable next, never another name with a capital.
auto Compiler::foreachAhead() -> bool {
  if(!is("FOREACH")||t[p+1].literal)return false;
  return namespacePart(p+1)||(t[p+1].s.rfind("$VR_",0)==0&&!isType());
 }

// FOREACH Tipo $VR_X IN colecao :: ... ::EFOREACH. The frame has the four words
// that the runtime uses. The variable belongs to the whole function.
auto Compiler::foreachLoop() -> void {
  const size_t start=p++;
  currentLine=t[start].line;
  if(varToken())err("FOREACH requer Tipo $VR_NOME IN colecao");
  const size_t typeAt=p;
  const Ty ty=type();
  if(aggregate(ty))errAt(typeAt,"FOREACH requer Tipo $VR_NOME IN colecao");
  const string name=ident("$VR_");
  const size_t nameAt=p-1;
  if(!take("IN"))err("FOREACH requer Tipo $VR_NOME IN colecao");
  const size_t from=p;
  const auto array=vars.find(t[p].s);
  if(array!=vars.end()&&array->second.array()&&is("::",1))err({"FOREACH requer List ou Map, recebido {0}",{"array"}});
  const Ty collection=expr();
  if(!isCollection(collection))errAt(from,{"FOREACH requer List ou Map, recebido {0}",{tyName(collection)}});
  const size_t close=p;
  need("::");
  const size_t body=p;
  guard();
  const int state=reserve(4);
  a.store(state);a.imm(0);a.store(state+8);
  const auto known=vars.find(name);
  if(known!=vars.end()&&(!known->second.each||known->second.ty!=ty||walking.count(name)))errAt(nameAt,{"variavel duplicada: {0}",{name}});
  if(known==vars.end()){declare(name,ty,0,typeAt);vars[name].each=true;}
  const Var v=vars[name];
  const int next=a.label(),end=a.label();
  a.mark(next);
  p=start;point();
  a.emit({0x48,0x8d,0xbd});a.u32(state); // rdi=state
  rt(isMap(collection)?AK_MAP_EACH:AK_LIST_EACH);
  a.test();a.jz(end);
  slotAddress(v);a.emit({0x50});
  a.load(state+24);clean();
  p=close;convert(isMap(collection)?maps[collection-MAP].first:lists[collection-LIST],ty,from,typeAt);
  writeValue(false,v);
  p=body;
  walking.insert(name);
  loopBody(next,end,"EFOREACH");
  walking.erase(name);
  a.jmp(next);a.mark(end);
  a.imm(0);a.store(state);a.store(state+24); // the collection and the last item are no longer kept
 }

auto Compiler::loopJump() -> void {
  const string name=t[p].s;
  if(loops.empty())err({"{0} fora de laco",{name}});
  ++p;need(";");
  loops.back().jumps=true;
  leaveTries(loops.back().tries);
  a.jmp(name=="BREAK"?loops.back().end:loops.back().next);
 }

auto Compiler::doLoop() -> bool {
  int start=a.label(),test=a.label(),end=a.label();
  bool jumps=false;
  a.mark(start);
  bool returns=loopBody(test,end,"EDO",&jumps);
  a.mark(test);point();need("WHILE");
  Ty x=expr();need(";");guard();truth(x);
  a.jnz(start);a.mark(end);
  // The body runs at least once, but BREAK or CONTINUE can skip its ret.
  return returns&&!jumps;
 }

// Same condition as IF. The text is composed here, so a passing ASSERT costs
 // only the test. The runtime call records the line of the statement.
auto Compiler::assertion() -> void {
  Ty x=expr();guard();truth(x);
  int ok=a.label();a.jnz(ok);
  string text="ASSERT falhou";
  if(take(",")){
   if(!t[p].literal||t[p].scalar>=0)err("ASSERT requer mensagem em texto literal");
   if(!t[p].s.empty())text+=": "+t[p].s;
   strlit(text);++p;
  }else strlit(text);
  need(";");rdi();rt(AK_ASSERT);a.mark(ok);
 }

// Literal of the exact SWITCH type. The Int sign is an operator, as in
 // expressions, so the magnitude is limited to INT64_MAX.
auto Compiler::caseConstant(Ty ty) -> int64_t {
  size_t at=p;
  if(varToken()){
   auto constant=vars.find(t[p].s);
   if(constant!=vars.end()&&constant->second.constant()&&constant->second.ty==ty){
    p=constant->second.literalAt;
    int64_t value=caseConstant(ty);
    p=at+1;
    return value;
   }
  }
  if(ty>=ENUM){
   const EnumValue* value=findEnumValue();
   if(!value||value->ty!=ty){if(!value)rejectObjectWords();err({"CASE requer valor de ENUM {0}",{tyName(ty)}});}
   ++p;
   return value->ordinal;
  }
  if(ty==CHAR){
   if(t[p].scalar<0){rejectObjectWords();err("CASE requer constante Char");}
   return t[p++].scalar;
  }
  bool negative=take("-");
  if(!negative)take("+");
  const Token& token=t[p];
  int64_t value=token.radixValue;
  if(value<0){
   if(token.literal||token.s.find_first_not_of("0123456789")!=string::npos){rejectObjectWords();errAt(at,"CASE requer constante Int");}
   const char* last=token.s.data()+token.s.size();
   if(from_chars(token.s.data(),last,value).ec!=errc())err("inteiro fora do intervalo");
  }
  ++p;
  return negative?-value:value;
 }

auto Compiler::switchBody() -> bool {
  size_t start=p;
  Ty ty=expr();
  if(ty!=I&&ty!=CHAR&&!isEnum(ty))errAt(start,{"SWITCH requer Int ou Char, recebido {0} (ENUM tambem e aceito)",{tyName(ty)}});
  need("::");guard();
  // The value stays in RAX along the chain of comparisons. A matching body
  // may clobber it because it always leaves through end.
  int end=a.label();
  set<int64_t> seen;
  bool returns=true;
  while(take("CASE")){
   int body=a.label(),next=a.label();
   do{
    size_t at=p;
    int64_t value=caseConstant(ty);
    if(!seen.insert(value).second)errAt(at,"constante CASE repetida");
    arg(1,value);a.emit({0x48,0x39,0xc8});a.jz(body);
   }while(take(","));
   need("::");
   a.jmp(next);a.mark(body);
   if(!block("ECASE"))returns=false;
   a.jmp(end);a.mark(next);
  }
  if(take("DEFAULT")){
   need("::");
   if(!block("ECASE"))returns=false;
   if(is("CASE")||is("DEFAULT"))err("DEFAULT deve ser unico e vir por ultimo");
  }else returns=false;
  if(!is("::"))err("esperado CASE, DEFAULT ou ::ESWITCH");
  need("::");need("ESWITCH");
  a.mark(end);
  return returns;
 }

auto Compiler::compound() -> bool {
  static const set<string> words={"IF","WHILE","FOR","DO","SWITCH"};
  return word(words)||tryAhead()||foreachAhead();
 }

auto Compiler::simple() -> bool {
  static const set<string> words={"Psh","Scn","ret","BREAK","CONTINUE","CONST","ASSERT"};
  return word(words)||throwAhead();
 }

// Parse unreachable statements too. WHILE and FOR may execute zero times.
auto Compiler::sequence() -> bool {
  bool returns=false;
  while(!is("::")&&!is("ELSE")&&!is("<EOF>")){
   if(stmt())returns=true;
  }
  return returns;
 }

// Each ELSE IF is one more turn, not one more level.
auto Compiler::ifbody(int end) -> bool {
  for(bool returns=true;;){
   currentLine=t[p].line;Ty x=expr();need("::");int next=a.label();guard();truth(x);a.jz(next);
   if(!sequence())returns=false;
   if(!take("ELSE")){need("::");need("EIF");a.mark(next);return false;}
   a.jmp(end);a.mark(next);
   if(take("IF"))continue;
   need("::");
   return block("EIF")&&returns;
  }
 }

// startBase() looks ahead, so the statement can find the same error again.
auto Compiler::reported(const SourceError& e) -> bool {return any_of(errors.begin(),errors.end(),[&](const SourceError& x){return x.token.module==e.token.module&&x.token.offset==e.token.offset&&x.detail==e.detail;});}

auto Compiler::stmt() -> bool {if(!recover||compound())return stmtImpl();
  const size_t start=p,names=declared.size();const auto saved=a.checkpoint();const int oldslots=slots;
  try{return stmtImpl();}catch(const SourceError& e){if(!reported(e)){if(errors.size()>=19)throw;errors.push_back(e);}a.rollback(saved);for(;declared.size()>names;declared.pop_back())vars.erase(declared.back());slots=oldslots;
   if(e.detail=="esperado ';'"&&p>start&&t[p].line>t[start].line&&(isType()||varToken()||simple()||compound()))return false;
   p=start;while(!is("<EOF>")&&!is("::")&&!is("ELSE")&&!is(";")){size_t end=functionRefEnd(p);p=end+1;}if(is(";"))p++;if(p==start)throw;return false;
  }}

auto Compiler::rejectDeclaration() -> void {
  static const set<string> words={"IMPORT","IMPORT_LIB","LIB","DEFINITION","ENUM","STRUCT","LIVE","FBACK","NAMESPACE"};
  if(is("CLASS")||classAhead())classErr({"{0} antes das funcoes",{"CLASS"}});
  if(word(words))err({"{0} antes das funcoes",{is("LIVE")?"LIVE STRUCT":t[p].s}});
 }

auto Compiler::stmtImpl() -> bool {const Level level(*this);rejectDeclaration();if(foreachAhead()){foreachLoop();return false;}if(!is("WHILE"))point();if(take("IF")){int end=a.label();bool returns=ifbody(end);a.mark(end);return returns;}
  if(is("WHILE")){int start=a.label(),end=a.label();a.mark(start);point();need("WHILE");Ty x=expr();need("::");guard();truth(x);a.jz(end);loopBody(start,end,"EWHILE");a.jmp(start);a.mark(end);return false;}
  if(take("FOR")){assignment(true);need(";");int test=a.label(),inc=a.label(),body=a.label(),end=a.label();a.mark(test);point();Ty x=expr();need(";");guard();truth(x);a.jz(end);a.jmp(body);a.mark(inc);point();assignment();a.jmp(test);need("::");a.mark(body);loopBody(inc,end,"EFOR");a.jmp(inc);a.mark(end);return false;}
  if(take("DO")){need("::");return doLoop();}
  if(take("SWITCH"))return switchBody();
  if(is("BREAK")||is("CONTINUE")){loopJump();return false;}
  if(take("ASSERT")){assertion();return false;}
  if(tryAhead())return tryBlock();
  if(throwAhead()){throwing();return true;}
  if(take("Psh")){need(">>");do{if(take("\\L"))textout("\n");else{Ty x=promoted(expr());if(x==H||x==N)err("Psh nao imprime File ou NULL");if(isCollection(x))err({isMap(x)?"Psh nao imprime Map: {0}":"Psh nao imprime List: {0}",{tyName(x)}});if(isClass(x))classErr({"Psh nao imprime objeto de CLASS: {0}",{tyName(x)}});if(x>=ENUM)err({isOpaque(x)?"Psh nao imprime objeto de biblioteca: {0}":isLive(x)?"Psh nao imprime LIVE STRUCT: {0}":isStruct(x)?"Psh nao imprime STRUCT: {0}":"Psh nao imprime ENUM: {0}",{tyName(x)}});rdi();arg(6,x);rt(x==CHAR?AK_CHAR_PRINT:x>=C?AK_ADVPRINT:aggregate(x)?AK_MATPRINT:AK_PRINT);}}while(take(">>"));if(take("\\L"))textout("\n");need(";");return false;}
  if(take("Scn")){need("<<");do{thisSpelling();auto v=field(writable(varIdent()));const bool item=itemAhead(v);const Ty owner=v.ty;if(item){itemPlace(v);if(isList(v.ty))itemLoad(v.ty,true);v.ty=itemType(v.ty);if(!numeric(v.ty)&&v.ty!=CHAR)err("Scn requer variavel numerica ou Char");}
   bool cell=!item&&aggregate(v.ty)&&is("[");if(!item){v.ty=address(v);if(!numeric(v.ty)&&v.ty!=CHAR)err("Scn requer variavel numerica ou Char");
   a.emit({0x50});}
   if(v.ty==CHAR)rt(AK_CHAR_INPUT);
   else{arg(7,v.ty);rt(AK_INPUT);}
   clean();if(item)itemStore(owner);else writeValue(cell,v);}while(take("<<"));need(";");return false;}
  if(take("ret")){
   if(retTy==VOID_RETURN){
    if(constructing&&!is(";"))classErr({"construtor de CLASS nao tem retorno: {0}",{tyName(vars.at("this").ty)}});
    if(!take(";"))err("ret em Void exige apenas ';'");
   }else{
    if(is(";"))err("ret sem valor requer funcao Void");
    size_t pos=p;
    Ty x=expr();convert(x,retTy,pos,funcs.at(functionName).returnAt);need(";");if(isStruct(x))returnStruct(x);else getTag();
   }
   leaveTries(0);
   a.emit({0xc9,0xc3});
   return true;
  }
  if(is("Void"))err("Void apenas como retorno de funcao");
  if(take("CONST")){constantDeclaration();need(";");return false;}
  if(varToken()&&is("(",1)){
   auto it=vars.find(t[p].s);
   if(it!=vars.end()&&isFback(it->second.ty)){++p;fbackCall(it->second);need(";");return false;}
  }
  if(is("SUPER")&&is("(",1)&&(derivedConstructor()||!isType())){superCall();need(";");return false;}
  if(superAhead()){++p;superMethod();need(";");return false;}
  if(classAccess()){staticMember(true);need(";");return false;}
  if(methodAhead()){methodCall(field(variable(varIdent())));need(";");return false;}
  if(isType()||varToken()){assignment(false,true);need(";");return false;}
  if(functionToken(p)||functionRefEnd(p)>p){
   const Func* f=findFunction(p);
   if(f&&f->ty==VOID_RETURN){
    p=functionRefEnd(p)+1;need("(");userCall(*f);
   }else{statement=true;primary();}
   need(";");
   return false;
  }
  rejectRef();
  if(is("NEW")){
   const size_t at=p++;
   bool chained=false;
   Ty result=creation(&chained);
   if(chained){need(";");return false;}
   classErrAt(at,{"objeto criado por NEW precisa ser guardado: {0}",{tyName(result)}});
  }
  rejectObjectWords();
  if(is("CATCH"))err("CATCH apenas uma vez, depois de ::ETRY");
  if(blockWord("FINALLY"))err({"{0} ainda nao e aceito nesta versao",{"FINALLY"}});
  err("instrucao nao suportada");
 }
