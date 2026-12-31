#include "../compiler.hpp"

// With imports, the runtime also needs the file. R10 and R11 are free here.
auto Compiler::sourceFile() -> void {if(modules.size()>1){a.emit({0x4c,0x8d,0x1d});a.rel(module->source);a.emit({0x49,0xba});a.address(AK_SOURCE);a.emit({0x4d,0x89,0x1a});}}

auto Compiler::point() -> void {currentLine=t[p].line;
  // All live generated operands are in stack slots at statement boundaries.
  // Avoid the runtime call entirely unless the allocation threshold was met.
  a.emit({0x49,0xba});a.address(AK_GC_PENDING);a.emit({0x49,0x83,0x3a,0x00});rarely(0x85,AK_GC_POINT);
  // A stop in an imported file carries its path after the function name.
  if(!debug)return;
  string desc=functionName;
  if(module->imported){
   if(module->path.find('\n')!=string::npos)return; // the protocol is made of lines
   moduleLines.insert({module->path,currentLine});desc+="\t"+module->path;
  }else debugLines.insert(currentLine);
  desc+="\n";for(auto& kv:vars)describe(desc,kv.first,kv.second);strlit(desc);rsi();a.emit({0x48,0x89,0xea});arg(7,currentLine);rt(AK_DEBUG_POINT);}

// The number of a type in the runtime, for the debugger and the collections.
auto Compiler::debugType(Ty ty) -> int {return isMap(ty)?ENUM+6:isList(ty)?ENUM+5:isClass(ty)?ENUM+4:isOpaque(ty)?ENUM+3:isFback(ty)?ENUM+2:isLive(ty)?ENUM+1:min(ty,ENUM);}

// A STRUCT appears in the debugger as its fields. The runtime reads names of
 // up to 255 bytes, so a longer path is left out.
auto Compiler::describe(string& desc,const string& name,const Var& v) -> void {
  if(isStruct(v.ty)){
   for(auto& field:structs[v.ty-STRUCT].fields)if(name.size()+1+field.name.size()<256)
    {Var next{v.off+8*field.offset,field.ty};next.ref=v.ref;describe(desc,name+"."+field.name,next);}
   return;
  }
  desc+=name+" "+to_string(v.ref?v.ref:v.off)+" "+to_string(debugType(v.ty))+" "+to_string(v.dims?-v.dims:v.count)+" "+to_string(v.ref?v.off:-1)+"\n";
 }
