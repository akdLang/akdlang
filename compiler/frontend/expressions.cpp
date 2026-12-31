#include "../compiler.hpp"

auto Compiler::primary() -> Ty {const bool statement=this->statement;this->statement=false;clean();rejectRef();
  if(classAccess()){
   size_t start=p;Ty result=staticMember(false);
   if(result==VOID_RETURN)errAt(start,"chamada Void sem valor: use como instrucao");
   return result;
  }
  if(take("NEW")){Ty result=creation();if(result==VOID_RETURN)err("chamada Void sem valor: use como instrucao");return result;}
  if(superAhead()){
   const size_t at=++p+1;
   const Ty ty=superMethod();
   if(ty==VOID_RETURN)errAt(at,"chamada Void sem valor: use como instrucao");
   return ty;
  }
  if(!t[p].literal && aliases.count(t[p].s))err({"alias nao e construtor: {0}",{displayType(aliases.at(t[p].s).base,p)}});
  if(t[p].radixValue>=0){a.imm(t[p++].radixValue);return I;}
  if(t[p].scalar>=0){a.imm(t[p++].scalar);return CHAR;}
  if(is("Char")||is("Int")||is("Str")||is("String")||is("Float")||is("Double")||is("Bool")){
   Ty dest=type();need("(");size_t start=p;
   Ty source=expr();need(")");
   construct(dest,source,start);
   // Same expression slot, including the caller's underflow mark.
   return dest;
  }
  if(take("Byte")){
   need("(");size_t start=p;
   // Check the exact type before any numeric promotion. The range check
   // returns the same word and leaves its shadow byte intact.
   if(expr()!=I)errAt(start,"Byte requer Int");
   need(")");rdi();rt(AK_BYTE);return BYTE;
  }
  if(t[p].literal){strlit(t[p++].s);return S;}if(take("NULL")){a.imm(0);return N;}if(take("(")){Ty x=expr();need(")");objectAccess(x);if((isStruct(x)||isLive(x))&&is("."))err("acesso a campo requer variavel STRUCT");return x;}if(take("TRUE")){a.imm(1);return BOOL;}if(take("FALSE")){a.imm(0);return BOOL;}
  if(math&&(is("PI")||is("E"))){bool pi=take("PI");if(!pi)need("E");a.imm(bits(pi?3.14159265358979323846:2.71828182845904523536));return D;}
  if(!t[p].literal&&!t[p].s.empty()&&(isdigit((unsigned char)t[p].s[0])||t[p].s[0]=='.')){string s=t[p++].s;size_t n=0;if(s.find_first_of(".eE")!=string::npos){double x;try{x=stod(s,&n);}catch(const logic_error&){err("decimal fora do intervalo");}if(n!=s.size()||!isfinite(x))err("decimal invalido");a.imm(bits(x));return D;}long long x;try{x=stoll(s,&n);}catch(const logic_error&){err("inteiro fora do intervalo");}if(n!=s.size())err("inteiro invalido");a.imm(x);return I;}
  if(const EnumValue* value=findEnumValue()){
   ++p;
   a.imm(value->ordinal);
   return value->ty;
  }
  if(varToken()){size_t at=p;Var base=variable(varIdent());
   if(isFback(base.ty)){
    if(fbackCall(base)==VOID_RETURN)errAt(at,"chamada Void sem valor: use como instrucao");
    return fbacks[base.ty-FBACK].sign.ty;
   }
   auto v=field(base);
   if(is(".")){
    at=p+1;
    const Ty ty=methodCall(v);
    if(ty==VOID_RETURN)errAt(at,"chamada Void sem valor: use como instrucao");
    return ty;
   }
   if(v.constant()){
    if(is("["))err("variavel nao e array");
    size_t next=p;p=v.literalAt;constantValue(v);p=next;
    return v.ty;
   }
   if(itemAhead(v)){itemPlace(v);itemLoad(v.ty);return itemType(v.ty);}
   Ty ty=address(v);if(!isStruct(ty))readValue(aggregate(v.ty)&&ty==D,v);else if(v.marks||v.ref)localStruct(v);return ty;}
  if(functionRefEnd(p)>p){
   const size_t at=p,end=functionRefEnd(p);
   const string name=functionRefName(p);
   const Func* f=namedFunction(name,at);
   if(!f)errAt(at,{"funcao inexistente: {0}",{name}});
   p=end;ident("Fcc_");need("(");
   if(f->ty==VOID_RETURN&&!statement)errAt(at,"chamada Void sem valor: use como instrucao");
   userCall(*f);
   Ty result=chain(f->ty);
   if(result==VOID_RETURN&&!statement)errAt(at,"chamada Void sem valor: use como instrucao");
   return result;
  }
  if(!t[p].literal&&t[p].s.rfind("Fcc_",0)==0){size_t fnpos=p;string s=ident("Fcc_");need("(");
   if(const Func* local=scopedFunction(s,fnpos)){
    if(local->ty==VOID_RETURN&&!statement)errAt(fnpos,"chamada Void sem valor: use como instrucao");
    userCall(*local);
   Ty result=chain(local->ty);
   if(result==VOID_RETURN&&!statement)errAt(fnpos,"chamada Void sem valor: use como instrucao");
   return result;
   }
   // Needs no library. With any other argument, or a function of the program
   // with this name, the call follows the usual path.
   if(s=="Fcc_LEN"&&!(funcs.count(s)&&sees(s))&&varToken()&&is(")",1)&&vars.count(t[p].s)&&vars.at(t[p].s).array()){
    const Var& v=vars.at(t[p].s);p+=2;
    if(v.count)a.imm(v.count);
    else{a.emit({0x48,0x8d,0xbd});a.u32(v.off);rt(AK_ARRAY_LEN);} // rdi=rbp+off
    return I;
   }
   if(tableEnabled(s)&&(tableReserved(s)||!(funcs.count(s)&&sees(s)))){
    Ty result=tableCall(*tableFunction(s));
    if(result==VOID_RETURN&&!statement)errAt(fnpos,"chamada Void sem valor: use como instrucao");
    return result;
   }
   if(files&&s=="Fcc_READLINE"){size_t exprpos=p;Ty h=expr();convert(h,H,exprpos);a.emit({0x50});need(",");thisSpelling();auto v=field(writable(is("this")?varIdent():ident("$VR_")));if(itemAhead(v))err({"item de {0} nao e aceito aqui; use uma variavel",{isMap(v.ty)?"Map":"List"}});if(v.ty!=S||v.count)err("READLINE requer variavel Str");address(v);need(")");rsi();a.emit({0x5f});rt(AK_READLINE);return I;}
   if(flux&&(s=="Fcc_INTERPLIN"||s=="Fcc_LAGRANGE"))return interpolationCall(s=="Fcc_LAGRANGE");
   if(flux&&fluxOps.count(s))return numericalCall(fluxOps.at(s),false);
   if(solver&&s=="Fcc_NEWTONSYSTEM")return systemCall();
   if(solver&&s=="Fcc_JACOBI")return iterativeCall(AK_JACOBI);
   if(solver&&s=="Fcc_GAUSSSEIDEL")return iterativeCall(AK_GAUSSSEIDEL);
   if(solver&&solverOps.count(s))return numericalCall(solverOps.at(s),true);
   if(files&&fb.count(s)){auto [op,args]=fb.at(s);size_t exprpos=p;Ty x=expr();convert(x,args[0],exprpos);if(args.size()==2){a.emit({0x50});need(",");size_t exprpos=p;Ty y=expr();convert(y,args[1],exprpos);rsi();a.emit({0x5f});}else{rdi();arg(6,0);}need(")");arg(2,op);rt(AK_FILE);return op==0?H:op==2?S:I;}
   if(matrixEnabled(s)){const auto& f=mb.at(s);size_t exprpos=p;Ty x=expr();convert(x,f.args[0],exprpos);guard();if(f.args.size()==2){a.emit({0x50});need(",");size_t exprpos=p;Ty y=expr();convert(y,f.args[1],exprpos);guard();rsi();a.emit({0x5f});}else{rdi();arg(6,0);}need(")");arg(2,!trix && s=="Fcc_SOLVE" ? 15 : f.op);if(tracked){rt(AK_MAT_TAGGED);putTag();}else rt(f.op>=19?AK_LUOP:AK_MATOP);return f.ret;}
   if(advEnabled(s)){const auto& f=ab.at(s);for(size_t i=0;i<f.args.size();i++){if(i)need(",");size_t exprpos=p;Ty x=expr();convert(x,f.args[i],exprpos);a.emit({0x50});if(tracked)++depth;}need(")");if(f.args.size()==2)a.emit({0x5e});else arg(6,0);a.emit({0x5f});arg(2,f.op);if(tracked)--depth;numericRt(AK_ADV,AK_ADV_TAGGED);merge(f.args.size());return f.ret;}
   if(sciEnabled(s)){const auto& f=sb.at(s);for(size_t i=0;i<f.args.size();i++){if(i)need(",");size_t exprpos=p;Ty x=expr();convert(x,f.args[i],exprpos);checked(f.args[i]);a.emit({0x50});}need(")");if(f.args.size()==3)a.emit({0x5a});else arg(2,0);if(f.args.size()>=2)a.emit({0x5e});else arg(6,0);if(f.args.size()>=1)a.emit({0x5f});else arg(7,0);arg(1,f.op);numericRt(AK_SCI,AK_SCI_TAGGED);return f.ret;}
   if(math&&built.count(s)){auto [op,n]=built.at(s);Ty x=expr();if(op==7&&promoted(x)==I){need(")");rdi();rt(AK_IABS);return I;}convert(x,D);if(n==2){a.emit({0x50});if(tracked)++depth;need(",");size_t exprpos=p;Ty y=expr();convert(y,D,exprpos);rsi();a.emit({0x5f});}else{rdi();arg(6,0);}need(")");arg(2,op);numericRt(AK_MATH,AK_MATH_TAGGED);merge(n);return op>=11?I:D;}
   const Func* f=findFunction(fnpos);if(!f){string lib;if(solverOps.count(s))lib="AKSOLVER";else if(fluxOps.count(s))lib="AKFLUX";else if(built.count(s))lib="AKMATH";else if(fb.count(s)||s=="Fcc_READLINE")lib="AKFILE";else if(mb.count(s))lib=mb.at(s).op>=16?"AKSOLVER":"AKTRIX";else if(ab.count(s))lib=ab.at(s).op<32?"AKCOMPLEX":"AKMAG";else if(sb.count(s))lib=sb.at(s).op<32?"AKSTAT":sb.at(s).op<64?"AKRAND":"AKPROB";else if(tableFunction(s))lib=tableFunction(s)->lib;errAt(fnpos,{lib.empty()?"funcao inexistente: {0}":"funcao inexistente: {0}; importe CALL_LIB {1};",{s,lib}});}
   if(f->ty==VOID_RETURN)errAt(fnpos,"chamada Void sem valor: use como instrucao");
   userCall(*f);
   Ty result=chain(f->ty);
   if(result==VOID_RETURN&&!statement)errAt(fnpos,"chamada Void sem valor: use como instrucao");
   return result;
  }
  rejectObjectWords();
  err("expressao numerica esperada");}

// Objects have a unique immutable descriptor. Test it without dereferencing NULL.
auto Compiler::checkedType(Ty source) -> Ty {
  bool cast=take("as");
  if(!cast)need("is");
  Ty target=type();
  if((source!=N&&!isClass(source))||!isClass(target))err("operador incompativel com tipos");
  int miss=a.label(),match=a.label(),end=a.label();
  a.test();a.jz(miss);
  for(size_t i=0;i<classes.size();i++){
   Ty concrete=Ty(CLASS+i);
   if(classes[i].abstract||!derives(concrete,target))continue;
   int label=descriptorLabel(concrete);
   a.emit({0x48,0x8d,0x0d});a.rel(label);
   a.emit({0x48,0x39,0x08});a.jz(match);
  }
  a.mark(miss);a.imm(0);a.jmp(end);
  a.mark(match);if(!cast)a.imm(1);
  a.mark(end);clean();
  return cast?target:BOOL;
 }

auto Compiler::power() -> Ty {Ty x=primary();while(is("is")||is("as"))x=checkedType(x);if(take("^")){a.emit({0x50});if(tracked)++depth;Ty y=unary();merge();return binary("^",x,y);}return x;}

// One literal of the declared type, with an optional sign for numbers. An Int
 // literal also initializes Float and Double. Leaves the value in RAX.
auto Compiler::constantValue(const Var& v) -> void {
  Ty ty=v.ty;
  size_t at=p;
  bool negative=numeric(ty)&&take("-");
  if(numeric(ty)&&!negative)take("+");
  const Token& token=t[p];
  bool number=!token.literal&&(isdigit((unsigned char)token.s[0])||token.s[0]=='.');
  bool real=number&&token.radixValue<0&&token.s.find_first_of(".eE")!=string::npos;
  bool valid=false;
  if(numeric(ty))valid=number&&!(ty==I&&real);
  else if(ty==BOOL)valid=is("TRUE")||is("FALSE");
  else if(ty==CHAR)valid=token.scalar>=0;
  else if(ty==S)valid=token.literal&&token.scalar<0;
  else{
   const EnumValue* value=findEnumValue();
   valid=value&&value->ty==ty;
  }
  if(!valid)errAt(at,{"CONST exige valor literal {0}",{tyName(ty)}});
  Ty from=primary();
  if(!t[p].literal&&string_view("+-*/%^<>=!&|").find(t[p].s[0])!=string_view::npos)
   errAt(at,"CONST exige valor literal, sem expressao");
  if(negative)negate(from);
  convert(from,ty);
 }

// The slot only serves the debugger. Reads repeat the literal, so the value
 // holds even when the declaration sits in a branch that did not run.
auto Compiler::constantDeclaration() -> void {
  size_t at=p;
  Ty ty=type();
  if(!numeric(ty)&&ty!=BOOL&&ty!=CHAR&&ty!=S&&!isEnum(ty))
   errAt(at,{"CONST requer Int, Float, Double, Bool, Char, Str ou ENUM, recebido {0}",{displayType(ty,at)}});
  string name=typedIdent(ty);
  Var v=declare(name,ty,0,at);
  need("=");
  vars.at(name).literalAt=p;
  constantValue(v);
  directTag(v.off);
  a.store(v.off);
 }

auto Compiler::unary() -> Ty {const Level level(*this);if(take("-")){Ty x=promoted(unary());if(!numeric(x))err("operador unario requer numero");negate(x);return x;}if(take("+")){Ty x=promoted(unary());if(!numeric(x))err("operador unario requer numero");return x;}if(take("!")){Ty x=unary();truth(x);a.boolean(0x94);return BOOL;}return power();}

auto Compiler::binary(const string& op,Ty l,Ty r) -> Ty {l=promoted(l);r=promoted(r);bool cmp=op=="=="||op=="!="||op=="<"||op=="<="||op==">"||op==">=";
  if(cmp&&l==CHAR&&r==CHAR)l=r=I; // ordinal comparisons only
  if((op=="=="||op=="!=")&&isEnum(l)&&l==r)l=r=I; // identity within one ENUM
  auto reference=[&](Ty ty){return isInstance(ty)||isOpaque(ty);};
  if((op=="=="||op=="!=")&&((reference(l)&&(r==l||r==N||derives(l,r)||derives(r,l)))||(l==N&&reference(r)))){
   a.emit({0x48,0x89,0xc1,0x58,0x48,0x39,0xc8});a.boolean(op=="=="?0x94:0x95);return BOOL;}
  Ty ty=max(l,r);
  if(!numeric(l)||!numeric(r)){
   if(l==S&&r==S&&(op=="+"||op=="=="||op=="!=")){rsi();a.emit({0x5f});arg(2,op=="+"?0:op=="=="?1:2);rt(AK_STRING);return op=="+"?S:BOOL;}
   if((l==H||l==N)&&(r==H||r==N)&&(op=="=="||op=="!=")){a.emit({0x48,0x89,0xc1,0x58,0x48,0x39,0xc8});a.boolean(op=="=="?0x94:0x95);return BOOL;}
   err("operador incompativel com tipos");}
  if(ty!=I){if(op=="%")err("operador % requer Int");if(!tracked&&op!="^")return realBinary(op,l,r,ty);convert(r,ty);a.emit({0x50,0x48,0x8b,0x44,0x24,8});convert(l,ty);rdi();a.emit({0x5e,0x48,0x83,0xc4,8});int n=op=="+"?0:op=="-"?1:op=="*"?2:op=="/"?3:op=="^"?4:op=="=="?5:op=="!="?6:op=="<"?7:op=="<="?8:op==">"?9:10;arg(2,n);arg(1,ty);numericRt(AK_BINARY,AK_BINARY_TAGGED);return cmp?BOOL:ty;}
  if(op=="^"){rsi();a.emit({0x5f});rt(AK_IPOW);return I;}
  if(!cmp){
   // The processor calculates. AK_INTOP keeps what is rare: the errors, and
   // the division by -1, which the instruction may refuse.
   const int code=op=="+"?0:op=="-"?1:op=="*"?2:op=="/"?3:4;
   rsi();a.emit({0x5f,0x48,0x89,0xf8}); // rax=rdi
   int rare=0x80; // overflow
   if(code<3)a.emit(code==0?initializer_list<int>{0x48,0x01,0xf0}:code==1?initializer_list<int>{0x48,0x29,0xf0}:initializer_list<int>{0x48,0x0f,0xaf,0xc6});
   else{a.emit({0x48,0x8d,0x56,0x01,0x48,0x83,0xfa,0x01});rare=0x86;} // rsi+1 <= 1, unsigned
   rarely(rare,AK_INTOP,code,[&]{
    if(code>=3)a.emit({0x48,0x99,0x48,0xf7,0xfe}); // cqo; idiv rsi
    if(code==4)a.emit({0x48,0x89,0xd0});
   });
   return I;
  }
  a.emit({0x48,0x89,0xc1,0x58});{a.emit({0x48,0x39,0xc8});int cc=op=="=="?0x94:op=="!="?0x95:op=="<"?0x9c:op=="<="?0x9e:op==">"?0x9f:0x9d;a.boolean(cc);}return BOOL;}

auto Compiler::mul() -> Ty {Ty x=unary();while(is("*")||is("/")||is("%")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=unary();merge();x=binary(op,x,y);}return x;}

auto Compiler::cmp() -> Ty {Ty x=add();while(is("<")||is("<=")||is(">")||is(">=")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=add();merge();x=binary(op,x,y);}return x;}

auto Compiler::eq() -> Ty {Ty x=cmp();while(is("==")||is("!=")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=cmp();merge();x=binary(op,x,y);}return x;}

auto Compiler::land() -> Ty {Ty x=eq();while(take("&&")){int no=a.label(),end=a.label();guard();truth(x);a.jz(no);Ty y=eq();truth(y);a.boolean(0x95);a.jmp(end);a.mark(no);a.imm(0);a.mark(end);x=BOOL;}return x;}

auto Compiler::expr() -> Ty {Ty x=land();while(take("||")){int rhs=a.label(),end=a.label();guard();truth(x);a.jz(rhs);a.imm(1);a.jmp(end);a.mark(rhs);Ty y=land();truth(y);a.boolean(0x95);a.mark(end);x=BOOL;}return x;}

auto Compiler::dimension() -> int {string n=t[p].s;if(t[p].literal||n.empty()||n.find_first_not_of("0123456789")!=string::npos||n.size()>5)err("dimensao deve ser inteiro constante");int k=stoi(n);if(k<1||k>8192)err("dimensao entre 1 e 8192");p++;need("]");return k;}
