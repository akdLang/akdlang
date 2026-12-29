#include "../compiler.hpp"

// "symbol" or the C prototype "int symbol(double, int n)", which tells int from
 // int64_t and is checked against the akdLang declaration. Returns the symbol.
auto Compiler::prototype(const string& text,Ty ty,const vector<Ty>& args,vector<bool>& narrow) -> string {
  narrow.assign(args.size()+1,false);
  if(text.find('(')==string::npos)return text;
  static const map<string,Ty> types={{"int",I},{"int32_t",I},{"int64_t",I},{"long",I},{"double",D},{"bool",BOOL},{"_Bool",BOOL},{"uint8_t",BYTE},{"unsigned char",BYTE},{"const char *",S},{"void",VOID_RETURN}};
  vector<string> words;
  for(size_t i=0;i<text.size();){
   size_t n=i;
   while(n<text.size()&&(isalnum((unsigned char)text[n])||text[n]=='_'))++n;
   if(text[i]!=' ')words.push_back(text.substr(i,max(n-i,size_t(1))));
   i=max(n,i+1);
  }
  size_t at=0;
  auto word=[&](const char* x){return at<words.size()&&words[at]==x&&++at;};
  auto name=[&]{return at<words.size()&&(isalpha((unsigned char)words[at][0])||words[at][0]=='_');};
  auto type=[&](Ty wanted,size_t i){
   string s;
   if(name())s=words[at++];
   if(s=="const"||s=="unsigned")if(name())s+=" "+words[at++];
   if(word("*"))s+=" *";
   auto known=types.find(s);
   if(known==types.end())err({"tipo C nao aceito no prototipo: {0}",{(s.empty()?text:s)}});
   if(known->second!=wanted)err({"prototipo C diferente da declaracao: {0} para {1}",{s,(wanted==VOID_RETURN?"Void":tyName(wanted))}});
   narrow[i]=s=="int"||s=="int32_t";
  };
  type(ty,args.size());
  if(!name())err({"prototipo C invalido: {0}",{text}});
  const string symbol=words[at++];
  bool good=word("(");
  if(args.empty())word("void");
  for(size_t i=0;good&&i<args.size();i++){
   if(i&&!(good=word(",")))break;
   type(args[i],i);
   if(name())++at; // name of the parameter
  }
  if(!good||!word(")")||at!=words.size())err({"prototipo C invalido ou com outra quantidade de parametros: {0}",{text}});
  return symbol;
 }

// Type Fcc_NAME(parameters) = "symbol"; inside a LIB.
auto Compiler::nativeSignature(const string& name,Ty ty,const vector<Ty>& args,size_t result,const vector<size_t>& argAt) -> void {
  if(module->library.empty())errAt(p-1,"funcao de biblioteca compilada so vale dentro de LIB");
  auto accept=[&](Ty x,size_t at){
   if(x!=I&&x!=D&&x!=BOOL&&x!=BYTE&&x!=S)errAt(at,{"tipo nao aceito em funcao de biblioteca compilada: {0}",{tyName(x)}});
  };
  if(ty!=VOID_RETURN)accept(ty,result);
  for(size_t i=0;i<args.size();i++)accept(args[i],argAt[i]);
  if(!t[p].literal||t[p].scalar>=0||t[p].s.empty())err("esperado nome da funcao compilada entre aspas");
  if(module->natives.empty())err("LIB sem biblioteca compilada: falta IMPORT_LIB de um arquivo .so");
  vector<bool> narrow;
  const string symbol=prototype(t[p].s,ty,args,narrow);
  Native* owner=nullptr;
  for(size_t i:module->natives)if(natives[i].exported.count(symbol)){
   if(owner)err({"funcao em mais de uma biblioteca compilada: {0} em {1} e {2}",{symbol,owner->name,natives[i].name}});
   owner=&natives[i];
  }
  if(!owner)err({"funcao ausente na biblioteca compilada: {0}",{symbol}});
  owner->used.emplace(symbol,0);
  nativeCalls[name]={owner,symbol,narrow};
  ++p;need(";");
 }

// Runs before Fcc_MAIN, so a missing library never stops a program halfway.
auto Compiler::loadNatives() -> void {
  int count=0;
  currentLine=0;
  for(Native& n:natives){
   strlit(n.path);rsi();strlit(n.name);rdi();rt(AK_NATIVE_OPEN);
   for(auto& f:n.used){f.second=count++;strlit(f.first);rdi();rt(AK_NATIVE_FUNCTION);}
  }
 }

// An ordinary akdLang function whose body is one call in the C convention of
 // x86-64. The arguments arrive on the stack, the last one at rbp+16.
auto Compiler::nativeFunction(const Func& f,size_t start) -> void {
  const auto& [library,symbol,narrow]=nativeCalls.at(functionName);
  p+=2;need(";");
  if(!tracked)starts[f.label]=start;
  currentLine=t[start].line;
  a.mark(tracked?variants.at(f.label):f.label);
  const int n=f.args.size();
  auto at=[&](int i){return 16+8*(n-1-i);};
  vector<int> stack; // arguments beyond the registers
  int whole=0,real=0;
  for(int i=0;i<n;i++)if(f.args[i]==D?real++>=8:whole++>=6)stack.push_back(i);
  a.emit({0x55,0x48,0x89,0xe5,0x48,0x81,0xec});a.u32(16+(8*stack.size()+15&~15)); // rbp-8 holds the mark
  a.emit({0x48,0x83,0xe4,0xf0}); // and rsp,-16
  if(tracked){
   a.emit({0x31,0xd2});
   for(int i=0;i<n;i++){a.emit({0x41,0x0a,0x92});a.u32(i);} // or dl,[r10+i]
   a.emit({0x88,0x55,0xf8});
   rt(AK_NATIVE_BEGIN);
  }else location();
  for(int i=0;i<n;i++)if(f.args[i]==S){ // a Str without value is empty, not NULL
   int ready=a.label();
   a.emit({0x48,0x83,0xbd});a.u32(at(i));a.emit({0});a.jnz(ready);
   strlit("");a.store(at(i));a.mark(ready);
  }
  for(int i=0;i<n;i++)if(narrow[i]){ // the value must fit in a C int
   int fits=a.label();
   a.load(at(i));a.emit({0x48,0x63,0xc8,0x48,0x39,0xc1});a.jz(fits); // movsxd rcx,eax; cmp rcx,rax
   strlit(symbol);rdi();rt(AK_NATIVE_INT);a.mark(fits);
  }
  for(size_t i=0;i<stack.size();i++){a.load(at(stack[i]));a.emit({0x48,0x89,0x84,0x24});a.u32(8*i);}
  static const int registers[6][3]={{0x48,0x8b,0xbd},{0x48,0x8b,0xb5},{0x48,0x8b,0x95},{0x48,0x8b,0x8d},{0x4c,0x8b,0x85},{0x4c,0x8b,0x8d}};
  whole=real=0;
  for(int i=0;i<n;i++){
   if(f.args[i]==D){
    if(real>=8)continue;
    a.emit({0xf3,0x0f,0x7e,0x85+8*real++}); // movq xmm,[rbp+at]
   }else{
    if(whole>=6)continue;
    auto& load=registers[whole++];
    a.emit({load[0],load[1],load[2]});
   }
   a.u32(at(i));
  }
  a.emit({0x49,0xba});a.address(AK_NATIVE_FUNCTIONS);
  a.emit({0x4d,0x8b,0x12,0xb8});a.u32(real); // al = vector registers, for variadic functions
  a.emit({0x41,0xff,0x92});a.u32(8*library->used.at(symbol));
  if(f.ty==D)a.emit({0x66,0x48,0x0f,0x7e,0xc0});
  else if(narrow[n])a.emit({0x48,0x98}); // cdqe
  else if(f.ty==BYTE)a.emit({0x0f,0xb6,0xc0});
  else if(f.ty==BOOL){a.emit({0x84,0xc0});a.boolean(0x95);}
  if(tracked){rdi();rt(AK_NATIVE_END);a.emit({0x08,0x55,0xf8});}
  if(f.ty==S){a.emit({0x50,0x50});strlit(symbol);rsi();a.emit({0x5f,0x5f});rt(AK_NATIVE_STR);}
  if(tracked)a.emit({0x0f,0xb6,0x55,0xf8});
  a.emit({0xc9,0xc3});
 }
