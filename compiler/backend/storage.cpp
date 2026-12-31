#include "../compiler.hpp"

// Create an instance, zeroed, which is the default of every field. The
 // descriptor lists the size and the words that hold references.
auto Compiler::descriptorLabel(Ty ty) -> int {
  auto known=descriptors.find(ty);
  if(known==descriptors.end()){
   vector<uint64_t> refs;
   references(ty,0,refs);
   refs.insert(refs.begin(),{uint64_t(sizeWords(ty)),refs.size()});
   int l=a.label();
   const string text((const char*)refs.data(),8*refs.size());
   if(record(ty).table.empty())a.data.push_back({l,text});
   else tables.push_back({l,ty,text});
   known=descriptors.emplace(ty,l).first;
  }
  return known->second;
 }

auto Compiler::newInstance(Ty ty) -> void {
  int descriptor=descriptorLabel(ty);
  a.emit({0x48,0x8d,0x3d});a.rel(descriptor); // rdi=descriptor
  rt(isClass(ty)?AK_OBJECT_NEW:AK_LIVE_NEW);
  instanceCollections(ty);
 }

// The runtime adds the marks to the number of words, for a single block. The
 // blocks of an object with bases can need up to 8 bytes less than the result.
auto Compiler::sizeWords(Ty ty) -> int {
  const StructType& type=record(ty);
  if(!isClass(type.base))return type.words;
  const int size=type.start+type.words+(type.words+7)/8;
  int n=size*8/9;
  while(n+(n+7)/8<size)++n;
  return n;
 }

auto Compiler::references(Ty ty,int at,vector<uint64_t>& refs) -> void {
  if(isClass(record(ty).base))references(record(ty).base,at,refs);
  at+=record(ty).start;
  for(auto& f:record(ty).fields){
   if(isStruct(f.ty))references(f.ty,at+f.offset,refs);
   else if(f.ty==S||scientific(f.ty)||isInstance(f.ty)||isOpaque(f.ty)||isCollection(f.ty))refs.push_back(at+f.offset);
  }
 }

auto Compiler::variant(int label) -> int {
  if(!variants.count(label)){variants[label]=a.label();pending.push_back(label);}
  return variants.at(label);
 }

auto Compiler::tagOffset(int n) -> void {
  offsets.emplace_back(a.b.size(),n);a.u32(0);temps=max(temps,n+1);
 }

// A fresh loss belongs to the result, together with dependencies already
 // present in the expression slot. Never replace an inherited mark by zero.
auto Compiler::numericRt(uint64_t plain,uint64_t tagged) -> void {
  rt(tracked?tagged:plain);
  if(tracked){a.emit({0x08,0x95});tagOffset(depth);} // or [rbp+disp],dl
 }

auto Compiler::merge(int count) -> void {
  if(!tracked)return;
  if(!count){clean();return;}
  while(--count){
   getTag();--depth;
   a.emit({0x08,0x95});tagOffset(depth); // or [rbp+disp],dl
  }
 }

auto Compiler::guard() -> void {
  if(!tracked)return;
  int ok=a.label();
  a.emit({0x80,0xbd});tagOffset(depth);a.emit({0});a.jz(ok);
  rt(AK_GUARD);a.mark(ok);
 }

auto Compiler::checked(Ty ty) -> void {
  if(!tracked)return;
  guard();
  if(aggregate(ty)){rdi();rt(AK_CHECKMAT);}
 }

// R11 = (address - RBP) / 8. Address is already bounds checked.
auto Compiler::localTag(bool store) -> void {
  a.emit({0x49,0x89,store?0xcb:0xc3,0x49,0x29,0xeb,0x49,0xc1,0xfb,3});
  a.emit({0x42,store?0x88:0x8a,0x94,0x1d});
  locals.emplace_back(a.b.size(),0);a.u32(0);
 }

// R11 = address of the mark of an array element. The address of the element
 // is in RAX, or in RCX for a store.
auto Compiler::elementMark(const Var& v,bool store) -> void {
  a.emit({0x49,0x89,store?0xcb:0xc3,0x4c,0x2b,0x9d});a.u32(v.off);
  a.emit({0x49,0xc1,0xfb,3,0x4c,0x03,0x9d});a.u32(v.off+24);
 }

auto Compiler::readValue(bool cell,const Var& v) -> void {
  int marks=v.marks;
  if(tracked && cell){rdi();rt(AK_CELL_LOAD);putTag();return;}
  if(tracked && marks){a.emit({0x0f,0xb6,0x90});a.u32(marks);putTag();} // edx=[rax+marks]
  else if(tracked && v.dims){elementMark(v,false);a.emit({0x41,0x8a,0x13});putTag();} // dl=[r11]
  else if(tracked && v.ref){refMark(v);a.emit({0x41,0x8a,0x93});a.u32(v.off/8);putTag();} // dl=[r11+off/8]
  else if(tracked){localTag(false);putTag();}
  deref();
 }

auto Compiler::writeValue(bool cell,const Var& v) -> void {
  int marks=v.marks;
  if(tracked && cell){
   rsi();a.emit({0x5f});getTag();rt(AK_CELL_STORE);return;
  }
  if(tracked && marks){getTag();a.emit({0x59,0x88,0x91});a.u32(marks);a.emit({0x48,0x89,0x01});} // [rcx+marks]=dl
  else if(tracked && v.dims){getTag();a.emit({0x59});elementMark(v,true);a.emit({0x41,0x88,0x13,0x48,0x89,0x01});} // [r11]=dl
  else if(tracked && v.ref){getTag();a.emit({0x59});refMark(v);a.emit({0x41,0x88,0x93});a.u32(v.off/8);a.emit({0x48,0x89,0x01});} // [r11+off/8]=dl
  else if(tracked){getTag();a.emit({0x59});localTag(true);a.emit({0x48,0x89,0x01});}
  else storeptr();
 }

// rsi or rdi = shadow bytes of the local slot whose address is in r8 or r9.
auto Compiler::tagAddress(bool dest) -> void {
  a.emit({0x4c,0x89,dest?0xc8:0xc0,0x48,0x29,0xe8,0x48,0xc1,0xf8,3}); // rax=(address-rbp)/8
  a.emit({0x48,0x8d,dest?0xbc:0xb4,0x05});locals.emplace_back(a.b.size(),0);a.u32(0);
 }

// rsi or rdi = shadow bytes of a local slot with a known offset.
auto Compiler::localTags(bool dest,int off) -> void {
  a.emit({0x48,0x8d,dest?0xbd:0xb5});locals.emplace_back(a.b.size(),off/8);a.u32(0);
 }

// A STRUCT expression leaves in RAX the address of its words, always in the
 // current frame. Every consumer copies them before evaluating anything else.
 // Store it at the address on the native stack.
auto Compiler::storeStruct(const Var& v) -> void {
  int n=words(v.ty);
  rsi();a.emit({0x5f});
  if(tracked)a.emit({0x49,0x89,0xf0,0x49,0x89,0xf9}); // r8=rsi, r9=rdi
  copyWords(n);
  if(tracked){
   tagAddress(false);
   if(v.marks){a.emit({0x49,0x8d,0xb9});a.u32(v.marks);} // rdi=r9+marks
   else if(v.ref){refMark(v);a.emit({0x49,0x8d,0xbb});a.u32(v.off/8);} // rdi=r11+off/8
   else tagAddress(true);
   copyBytes(n);
  }
 }

// A STRUCT inside an instance, or behind a REF, is copied to the frame first.
auto Compiler::localStruct(const Var& v) -> void {
  int n=words(v.ty),off=reserve(n);
  rsi();a.emit({0x48,0x8d,0xbd});a.u32(off);
  if(tracked)a.emit({0x49,0x89,0xf0});
  copyWords(n);
  if(tracked){
   if(v.ref){refMark(v);a.emit({0x49,0x8d,0xb3});a.u32(v.off/8);} // rsi=r11+off/8
   else{a.emit({0x49,0x8d,0xb0});a.u32(v.marks);} // rsi=r8+marks
   localTags(true,off);copyBytes(n);
  }
  a.emit({0x48,0x8d,0x85});a.u32(off);
 }

auto Compiler::clearStruct(const Var& v) -> void {
  int n=words(v.ty);
  a.emit({0x5f,0x31,0xc0,0xb9});a.u32(n);a.emit({0xf3,0x48,0xab});
  if(tracked){localTags(true,v.off);a.emit({0xb9});a.u32(n);a.emit({0xf3,0xaa});}
  vector<pair<int,Ty>> found;
  collectionWords(v.ty,0,found);
  for(auto [at,ty]:found){newCollection(ty);a.store(v.off+8*at);}
 }

// Push the words in ascending order, and their marks in expression slots.
auto Compiler::pushStruct(Ty ty) -> void {
  int n=words(ty);
  rsi();a.emit({0x48,0x81,0xec});a.u32(8*n);a.emit({0x48,0x89,0xe7}); // rdi=rsp
  if(tracked)a.emit({0x49,0x89,0xf0});
  copyWords(n);
  if(tracked){
   tagAddress(false);
   a.emit({0x48,0x8d,0xbd});tagOffset(depth);temps=max(temps,depth+n);
   copyBytes(n);depth+=n;
  }
 }

// The caller passes the result address, and the address of its marks in the
 // tracked variant, above the arguments.
auto Compiler::returnStruct(Ty ty) -> void {
  int n=words(ty),dest=16+8*argWords;
  rsi();a.emit({0x48,0x8b,0xbd});a.u32(dest);
  if(tracked)a.emit({0x49,0x89,0xf0});
  copyWords(n);
  if(tracked){tagAddress(false);a.emit({0x48,0x8b,0xbd});a.u32(dest+8);copyBytes(n);}
 }

auto Compiler::directTag(int off) -> void {
  if(!tracked)return;
  a.emit({0x48,0x8d,0x8d});a.u32(off);getTag();localTag(true);
 }

auto Compiler::finishFrame(int &bytes) -> void {
  if(!tracked)return;
  if(depth)throw runtime_error("pilha de metadados desbalanceada");
  for(auto [at,index]:locals)a.patch(at,-8*slots+index);
  for(auto [at,index]:offsets)a.patch(at,-9*slots-temps+index);
  bytes=(9*slots+temps+15)&~15;
 }

auto Compiler::typedIdent(Ty ty) -> string {if(!aggregate(ty))return ident("$VR_");string s=ident("$VT_");for(char c:s.substr(4))if(c>='a'&&c<='z')errAt(p-1,"identificador $VT_ deve usar maiusculas");return s;}

auto Compiler::address(Var v) -> Ty {if(aggregate(v.ty)&&is("[")){loadSlot(v);a.emit({0x50});need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");if(v.ty==M){a.emit({0x50});need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");a.emit({0x48,0x89,0xc2,0x5e,0x5f});}else{rsi();a.emit({0x5f});arg(2,0);}rt(AK_MATADDR);return D;}if(v.dims)elementAddress(v);else if(v.count){need("[");Ty t=expr();if(promoted(t)!=I)err("indice deve ser Int");guard();need("]");a.emit({0x48,0x3d});a.u32(v.count);rarely(0x83,AK_INDEX);a.emit({0x48,0x8d,0x84,0xc5});a.u32(v.off);}else{if(is("["))err("variavel nao e array");slotAddress(v);}if(v.array()&&is("["))err({"indice a mais para array {0}",{tyName(arrayOf(v.ty,v.dims?v.dims:1))}});return v.ty;}

auto Compiler::elementAddress(const Var& v) -> void {
  for(int i=0;i<v.dims;i++){
   need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");
   if(!i)a.emit({0x50});
  }
  if(v.dims==1)a.emit({0x31,0xc0}); // column 0
  rsi();a.emit({0x5f});descriptorAddress(v.off);rt(AK_ARRAY_AT);
 }

auto Compiler::strlit(const string& s) -> void {if(s.find('\0')!=string::npos)err("Str nao aceita byte NUL");int l=a.label();a.data.push_back({l,s+string(1,'\0')});a.emit({0x48,0x8d,0x05});a.rel(l);}

auto Compiler::rt(uint64_t addr) -> void { // align stack for SysV, restore exact previous stack
  location();alignStack();a.emit({0x49,0xbb});a.address(addr);a.emit({0x41,0xff,0xd3,0x48,0x8b,0x24,0x24});}

// The rare paths share one call sequence: RAX has the line, R11 the function.
auto Compiler::rarePaths() -> void {
  if(a.cold.empty())return;
  const int call=a.label();
  const auto paths=std::move(a.cold);a.cold.clear();
  for(auto& c:paths){
   a.mark(c.from);
   if(c.runtime==AK_GC_POINT)a.emit({0x48,0x89,0xe7}); // rdi=rsp
   else if(c.runtime==AK_INTOP)arg(2,c.operand); // RDI and RSI are ready
   a.emit({0xb8});a.u32(c.line);a.emit({0x49,0xbb});a.address(c.runtime);a.call(call);a.jmp(c.back);
  }
  a.mark(call);
  a.emit({0x41,0x53});sourceFile();a.emit({0x41,0x5b}); // R11 stays
  a.emit({0x49,0xba});a.address(AK_LINE);a.emit({0x49,0x89,0x02});
  alignStack();a.emit({0x41,0xff,0xd3,0x48,0x8b,0x24,0x24,0xc3});
 }
