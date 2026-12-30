#include "../compiler.hpp"

// TRY and FINALLY are not reserved: a NAMESPACE may have that name, and then
 // this is the call of one of its functions.
auto Compiler::blockWord(const char* name) -> bool {
  return is(name)&&is("::",1)&&(functionRefEnd(p)==p||!findFunction(p));
 }

// Keeps RAX and RDX, which may have the value of a ret.
auto Compiler::leaveTries(size_t open) -> void {
  if(tries.size()==open)return;
  a.emit({0x4c,0x8b,0x95});a.u32(tries[open]); // r10=outer
  a.emit({0x49,0xbb});a.address(AK_CATCHER);a.emit({0x4d,0x89,0x13});
 }

// TRY :: ... ::ETRY CATCH Error $VR_X :: ... ::ECATCH
auto Compiler::tryBlock() -> bool {
  p+=2;
  const int handler=a.label(),end=a.label(),record=reserve(catchWords);
  a.emit({0x48,0x8d,0xbd});a.u32(record); // rdi=record
  a.emit({0x48,0x8d,0x05});a.rel(handler);a.emit({0x48,0x89,0x47,8,0x48,0x89,0x67,16}); // [rdi+8]=handler, [rdi+16]=rsp
  rt(AK_TRY);
  tries.push_back(record);
  bool returns=block("ETRY");
  leaveTries(tries.size()-1);
  tries.pop_back();
  a.jmp(end);a.mark(handler);
  if(blockWord("FINALLY"))err({"{0} ainda nao e aceito nesta versao",{"FINALLY"}});
  const size_t at=p;
  if(!take("CATCH")||!take("Error"))err("TRY requer CATCH Error $VR_NOME :: depois de ::ETRY");
  const string name=ident("$VR_");
  if(caught.count(name))errAt(p-1,{"variavel duplicada: {0}",{name}});
  caughtError(p-1);
  need("::");
  const size_t body=p;
  p=at;point();p=body; // the debugger stops at CATCH, with the error
  caught.insert(name);
  returns=block("ECATCH")&&returns;
  caught.erase(name);
  a.mark(end);
  if(blockWord("FINALLY"))err({"{0} ainda nao e aceito nesta versao",{"FINALLY"}});
  return returns;
 }

// The variable of CATCH is a STRUCT. Another CATCH of the function may use the
 // same name, since a variable belongs to the whole function.
auto Compiler::caughtError(size_t at) -> void {
  if(!isStruct(errorType)){
   errorType=Ty(STRUCT+structs.size());
   structs.push_back({"Error",{{"$VR_MESSAGE",S,0,string::npos},{"$VR_LINE",I,1,string::npos},{"$VR_CODE",S,2,string::npos}},3});
  }
  const string& name=t[at].s;
  auto known=vars.find(name);
  const Var v=known!=vars.end()&&known->second.ty==errorType?known->second:declare(name,errorType);
  a.emit({0x48,0x8d,0xbd});a.u32(v.off);rt(AK_CAUGHT);
  if(tracked){localTags(true,v.off);a.emit({0x31,0xc0,0xb9});a.u32(3);a.emit({0xf3,0xaa});}
 }

auto Compiler::throwing() -> void {
  const size_t at=++p;
  convert(expr(),S,at);need(";");
  guard();rdi();rt(AK_THROW);
 }
