#include "../compiler.hpp"

// Without marks of underflow, the arithmetic is the one of ak_binary: the same
 // instructions, in the same order of operands. The left operand is on the
 // stack and the right one in RAX.
auto Compiler::realBinary(const string& op,Ty l,Ty r,Ty ty) -> Ty {
  convert(r,ty);a.emit({0x66,0x48,0x0f,0x6e,0xc8,0x58});convert(l,ty);a.emit({0x66,0x48,0x0f,0x6e,0xc0}); // xmm1=rax; pop rax; xmm0=rax
  if(int code=op=="+"?0x58:op=="-"?0x5c:op=="*"?0x59:op=="/"?0x5e:0){
   a.emit({0xf2,0x0f,code,0xc1});
   if(ty==F)roundFloat();
   a.emit({0x66,0x48,0x0f,0x7e,0xc0});
   return ty;
  }
  if(op=="=="||op=="!="){ // PF: some operand is NaN
   const bool equal=op=="==";
   a.emit({0x66,0x0f,0x2e,0xc1,0x0f,equal?0x9b:0x9a,0xc1});a.boolean(equal?0x94:0x95);
   a.emit({equal?0x20:0x08,0xc8});
   return BOOL;
  }
  // "Above" is false with NaN, so < and <= exchange the operands.
  a.emit({0x66,0x0f,0x2f,op[0]=='<'?0xc8:0xc1});a.boolean(op.size()==1?0x97:0x93);
  return BOOL;
 }

auto Compiler::toReal(Ty from,Ty to) -> void {
  if(from==F)return; // already a Double inside
  if(from==I)a.emit({0x66,0x0f,0xef,0xc0,0xf2,0x48,0x0f,0x2a,0xc0});
  else a.emit({0x66,0x48,0x0f,0x6e,0xc0});
  if(to==F)roundFloat();
  a.emit({0x66,0x48,0x0f,0x7e,0xc0});
 }

auto Compiler::tyName(Ty ty) -> string {if(isFback(ty))return fbacks[ty-FBACK].name;if(isRef(ty))return "REF "+tyName(Ty(ty-REF));if(isList(ty))return ty==LIST?"List":"List<"+tyName(lists[ty-LIST])+">";if(isMap(ty))return ty==MAP?"Map":"Map<"+tyName(maps[ty-MAP].first)+", "+tyName(maps[ty-MAP].second)+">";if(isArray(ty))return tyName(arrayElement(ty))+(arrayDimensions(ty)==2?"[][]":"[]");if(isStruct(ty)||isInstance(ty))return record(ty).name;if(isOpaque(ty))return opaqueTypes()[ty-OPAQUE].name;if(ty>=ENUM)return enums.at(ty-ENUM);const char* names[]={"Int","Float","Double","Str","File","NULL","Matrix","Vector","Complex","BigInt","BigRat","Bool","Byte","Char","Void"};return names[ty];}

auto Compiler::convert(Ty from,Ty to,size_t start,size_t expectedAt) -> void {if(from==to||derives(from,to)|| (from==N&&(to==H||isInstance(to)||isOpaque(to))))return;if(numeric(to))from=promoted(from);if(from==to)return;if(!numeric(from)||!numeric(to)){
   size_t actualAt=string::npos;
   if(start<p && !t[start].literal){
    auto v=vars.find(t[start].s);
    if(v!=vars.end() && start+1==p)actualAt=v->second.typeAt;
    auto fn=funcs.find(t[start].s);
    if(fn!=funcs.end()){
     // A compound expression has its own canonical type, not the first call's alias.
     int nesting=0;
     for(size_t i=start+1;i<p;++i){
      if(t[i].literal)continue;
      if(t[i].s=="(")++nesting;
      if(t[i].s==")" && --nesting==0){
       if(i+1==p)actualAt=fn->second.returnAt;
       break;
      }
     }
    }
   }
   const Message msg("tipos incompativeis: esperado {0}, recebido {1}",{displayType(to,expectedAt),displayType(from,actualAt)});
   if(start<p){Token at=t.at(start);Token last=t.at(p-1);at.length=last.offset+last.length-at.offset;throw SourceError(at,msg);}err(msg);}if(!tracked&&to!=I){toReal(from,to);return;}rdi();arg(6,from);arg(2,to);numericRt(AK_CONVERT,AK_CONVERT_TAGGED);}

auto Compiler::textout(const string&s) -> void {if(s.empty())return;int l=a.label();a.data.push_back({l,s});a.emit({0x48,0x8d,0x3d});a.rel(l);arg(6,s.size());rt(AK_TEXT);}
