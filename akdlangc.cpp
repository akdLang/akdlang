// akdLang SE -- standalone x86-64 Linux machine-code compiler.
#include <algorithm>
#include <charconv>
#include <cmath>
#include <limits>
#include <cstdint>
#include "runtime_blob.h"
#include "char_utf8.h"
#include "versao.h"
#include "idioma.h"
#include "locales/compilador-mensagens.h"
#include <cctype>
#include <cstdint>
#include <cstring>
#include <deque>
#include <elf.h>
#include <fstream>
#include <filesystem>
#include <set>
#include <string_view>
#include <iostream>
#include <iterator>
#include <map>
#include <stdexcept>
#include <string>
#include <sys/stat.h>
#include <spawn.h>
#include <sys/wait.h>
#include <csignal>
#include <vector>
using namespace std;
// What the CALL_LIB lines of one file enable.
struct Libraries { bool solver=false,flux=false,math=false,files=false,trix=false,statlib=false,randlib=false,problib=false,complexlib=false,maglib=false; set<string> imports; };
// One source file. Its tokens are a run of the token vector, closed by <EOF>.
struct Module {
 string path;
 bool imported=false; // false for the file given on the command line
 Libraries libs;
 map<const Module*,size_t> direct; // imported file and the token of its path
 size_t body=0,functions=0; // tokens after the header and after the types
 vector<size_t> functionStarts; // top-level and namespace functions, in source order
 int source=-1; // label of the path, for runtime errors
 string library; // name in LIB, empty for a plain source file
 size_t libraryAt=0; // token of that name
 set<size_t> natives; // compiled libraries that the file imports
 size_t nativeAt=0; // token of the path of the first one
};
// A compiled library (.so) and the functions of it that the program declares.
struct Native {
 string name,path; // file name, and the path used to compile
 filesystem::path file; // canonical, the identity of the library
 set<string> exported;
 map<string,int> used; // function and its position in ak_native_functions
};
// A function of the libraries in libraries/. args has one letter per
// argument and ret one for the result, explained in libs.def.
struct LibraryFunction { const char *lib,*name,*ret,*args; int index; bool native; };
static const vector<LibraryFunction>& libraryTable(){
 static const vector<LibraryFunction> table=[]{
  vector<LibraryFunction> all;
  int at=0;
#define AK(lib,name,function,ret,args,...) all.push_back({#lib,"Fcc_" #name,ret,args,at++,native});
  bool native=false;
#include "libraries/libs.def"
  native=true;at=0;
#include "libraries/libs_nativas.def"
#undef AK
  return all;
 }();
 return table;
}
static const LibraryFunction* tableFunction(const string& name){
 static const map<string,const LibraryFunction*> index=[]{
  map<string,const LibraryFunction*> all;
  for(auto& f:libraryTable())all.emplace(f.name,&f);
  return all;
 }();
 auto found=index.find(name);
 return found==index.end()?nullptr:found->second;
}
static bool tableLibrary(const string& name){
 for(auto& f:libraryTable())if(name==f.lib)return true;
 return false;
}
struct Token { string s; int line; bool literal=false; size_t offset=0,length=0; int scalar=-1; int64_t radixValue=-1; const Module* module=nullptr; bool imported()const{return module&&module->imported;} };
// What takes the place of {0}, {1} and {2} in a message.
struct Arguments {
 string value[3]; size_t count;
 Arguments():count(0){}
 Arguments(string a):count(1){value[0].swap(a);}
 Arguments(string a,string b):count(2){value[0].swap(a);value[1].swap(b);}
 Arguments(string a,string b,string c):count(3){value[0].swap(a);value[1].swap(b);value[2].swap(c);}
};
// A message in the language of the user. source is the technical reference,
// which the editor and the compiler itself use to tell messages apart.
struct Message {
 string source,text,id;
 Message(const char* format,Arguments args=Arguments()):source(fill(format,args)){
  const CatalogMessage* known=catalog_find(compiler_messages,size(compiler_messages),format);
  if(known)id=known->id;
  if(!known||language()<0){text=source;return;}
  // An argument may be a phrase of the compiler, never a name of the program:
  // only phrases have spaces.
  for(size_t i=0;i<args.count;i++)if(args.value[i].find(' ')!=string::npos)
   if(auto phrase=catalog_find(compiler_messages,size(compiler_messages),args.value[i].c_str()))args.value[i]=catalog_text(phrase,language());
  text=fill(catalog_text(known,language()),args);
 }
 static string fill(string_view format,const Arguments& args){
  string out;
  for(size_t i=0;i<format.size();i++){
   const size_t n=format[i]=='{'?size_t(format[i+1]-'0'):3; // no text ends in {
   if(n<args.count){out+=args.value[n];i+=2;}
   else out+=format[i];
  }
  return out;
 }
};
struct SourceError: runtime_error {
 Token token; Message message; string detail; // detail is the reference text
 // named also shows the path when the error is in the main file.
 SourceError(Token t,const Message& m,bool found=true,bool named=false):runtime_error(place(t,m,found,named)),token(t),message(m),detail(m.source){}
 static string place(const Token& t,const Message& m,bool found,bool named){
  const string text=Message("linha {0}: {1}",{to_string(t.line),m.text}).text;
  return (t.imported()||named?t.module->path+": ":"")+text+(found?Message(" (encontrado: {0})",{t.s}).text:"");
 }
};
static bool compoundToken(const string& s){
 return s.size()==2 && s[1]=='=' && string_view("+-*/%^").find(s[0])!=string_view::npos;
}
vector<Token> lex(const string& src,vector<SourceError>* diagnostics=nullptr) {
 vector<Token> t; size_t i=0; int line=1;
 auto bad=[&](size_t at,size_t len,const Message& msg){throw SourceError({src.substr(at,len),line,false,at,len},msg,false);};
 while(i<src.size()) { char c=src[i]; if(isspace((unsigned char)c)){if(c=='\n')line++;i++;continue;}
  if(src.compare(i,2,"//")==0){while(i<src.size()&&src[i]!='\n')i++;continue;}
  size_t start=i;try{
  if(src.compare(i,2,"/*")==0){
   size_t close=src.find("*/",i+2);
   if(close==string::npos)bad(i,2,"comentario sem fechamento");
   line+=count(src.begin()+i,src.begin()+close,'\n');
   i=close+2;
   continue;
  }
  if(c=='\''){
   ++i;
   uint32_t cp=0;
   auto invalid=[&](const char* msg){
    // Do not put malformed UTF-8 bytes into the structured JSON diagnostic.
    throw SourceError({"'",line,false,start,i-start},msg,false);
   };
   if(i>=src.size()||src[i]=='\''||src[i]=='\r'||src[i]=='\n'||src[i]==0)
    invalid("literal Char vazio ou invalido");
   if(src[i]=='\\'){
    if(++i==src.size())invalid("escape Char incompleto");
    switch(src[i++]){
     case 'n':cp='\n';break;
     case 't':cp='\t';break;
     case '\'':cp='\'';break;
     case '\\':cp='\\';break;
     default:invalid("escape Char invalido");
    }
   }else{
    int width=char_decode((const unsigned char*)src.data()+i,src.size()-i,&cp);
    if(width<=0)invalid("UTF-8 invalido em Char");
    i+=width;
   }
   if(i>=src.size()||src[i]!='\'')invalid("esperado um unico escalar e fechamento de Char");
   ++i;
   t.push_back({src.substr(start,i-start),line,true,start,i-start,(int)cp});
   continue;
  }
  if(c=='"'){int l=line; string s; i++; bool done=false; while(i<src.size()){c=src[i++];if(c=='"'){done=true;break;}if(c=='\n')bad(start,i-start-1,"string sem fechamento");if(c=='\\'){if(i>=src.size())break;char d=src[i++];if(d=='n'||d=='L')s+='\n';else if(d=='t')s+='\t';else if(d=='"'||d=='\\')s+=d;else bad(i-2,2,"escape de string invalido");}else s+=c;}if(!done)bad(start,i-start,"string sem fechamento");t.push_back({s,l,true,start,i-start});continue;}
  // Keep the spelling for diagnostics and dimension checks. A hex E is a
  // digit, so parse prefixed integers before the decimal/exponent path.
  if(c=='0' && i+1<src.size() && string_view("xXbB").find(src[i+1])!=string_view::npos){
   int base=(src[i+1]=='x' || src[i+1]=='X')?16:2;
   i+=2;
   while(i<src.size() && (isalnum((unsigned char)src[i]) || src[i]=='_' || src[i]=='.' || src[i]=='$'))++i;
   const char* end=src.data()+i;
   int64_t value=0;
   auto result=from_chars(src.data()+start+2,end,value,base);
   if(result.ptr!=end || result.ec==errc::invalid_argument)bad(start,i-start,"literal inteiro invalido");
   if(result.ec==errc::result_out_of_range)bad(start,i-start,"literal inteiro fora do intervalo");
   t.push_back({src.substr(start,i-start),line,false,start,i-start,-1,value});
   continue;
  }
  if(isdigit((unsigned char)c)||(c=='.'&&i+1<src.size()&&isdigit((unsigned char)src[i+1]))){size_t j=i;while(i<src.size()&&isdigit((unsigned char)src[i]))i++;if(i<src.size()&&src[i]=='.'){i++;while(i<src.size()&&isdigit((unsigned char)src[i]))i++;}if(i<src.size()&&(src[i]=='e'||src[i]=='E')){i++;if(i<src.size()&&(src[i]=='+'||src[i]=='-'))i++;size_t k=i;while(i<src.size()&&isdigit((unsigned char)src[i]))i++;if(k==i)bad(j,i-j,"expoente decimal invalido");}t.push_back({src.substr(j,i-j),line,false,j,i-j});continue;}
  if(isalpha((unsigned char)c)||c=='_'||c=='$'){size_t j=i++;while(i<src.size()&&(isalnum((unsigned char)src[i])||src[i]=='_'||src[i]=='$'))i++;t.push_back({src.substr(j,i-j),line,false,j,i-j});continue;}
  string two=src.substr(i,2);if(compoundToken(two)||two=="::"||two==">>"||two=="<<"||two=="=="||two=="!="||two=="<="||two==">="||two=="++"||two=="--"||two=="&&"||two=="||"||two=="\\L"){t.push_back({two,line,false,i,2});i+=2;continue;}
  if(string(";(),=+-*/%<>!^[]{}.").find(c)!=string::npos){t.push_back({string(1,c),line,false,i,1});i++;continue;}
  size_t len=1;while(i+len<src.size()&&((unsigned char)src[i+len]&0xc0)==0x80)len++;
  bad(i,len,{"caractere nao reconhecido: {0}",{src.substr(i,len)}});
 }catch(const SourceError& e){if(!diagnostics)throw;diagnostics->push_back(e);if(diagnostics->size()>=20)break;
  if(src[start]=='"'||src[start]=='\''){i=start;while(i<src.size()&&src[i]!='\n')i++;}
  else if(src.compare(start,2,"/*")==0)i=src.size(); // the rest is comment text
  else i=max(start+1,e.token.offset+e.token.length);
 }
 } t.push_back({"<EOF>",line,false,src.size(),0});return t;
}
struct Asm {
 vector<uint8_t> b; vector<int> labels; struct Fix{int at,id;};vector<Fix> fix;vector<pair<int,string>> data;
 void emit(initializer_list<int> x){for(int v:x)b.push_back(v);}
 vector<int> runtimeAt; // addresses of the static runtime
 // Rare paths of the function being compiled. They follow its last instruction,
 // so that the common path has no jump. Here, and not in Compiler, to go back
 // with the code when a statement has an error.
 struct Cold{int from,back,line;uint64_t runtime;int operand;};
 vector<Cold> cold;
 void address(uint64_t x){runtimeAt.push_back(b.size());u64(x);}
 // A program with a compiled library runs on the dynamic runtime.
 void nativeRuntime(){
  for(int at:runtimeAt){
   uint64_t x;memcpy(&x,&b[at],8);
   for(auto& pair:runtime_native_map)if(pair[0]==x){memcpy(&b[at],&pair[1],8);break;}
  }
 }
 void u32(uint32_t x){for(int i=0;i<4;i++)b.push_back(x>>(8*i));}
 void jcc(int cc,int l){emit({0x0f,cc});rel(l);}
 void u64(uint64_t x){for(int i=0;i<8;i++)b.push_back(x>>(8*i));}
 int label(){labels.push_back(-1);return labels.size()-1;} void mark(int l){if(labels[l]!=-1)throw runtime_error("rotulo duplicado");labels[l]=b.size();}
 void patch(int p,int32_t x){for(int i=0;i<4;i++)b[p+i]=uint32_t(x)>>(i*8);}
 void rel(int l){fix.push_back({(int)b.size(),l});u32(0);} void jmp(int l){emit({0xe9});rel(l);}void jz(int l){emit({0x0f,0x84});rel(l);}void jnz(int l){emit({0x0f,0x85});rel(l);}void call(int l){emit({0xe8});rel(l);}
 void imm(int64_t x){emit({0x48,0xb8});u64(x);}void load(int d){emit({0x48,0x8b,0x85});u32(d);}void store(int d){emit({0x48,0x89,0x85});u32(d);}
 void test(){emit({0x48,0x85,0xc0});}void boolean(int cc){emit({0x0f,cc,0xc0,0x48,0x0f,0xb6,0xc0});}
 void write(const string& s){if(s.empty())return;int l=label();data.push_back({l,s});emit({0xb8,1,0,0,0,0xbf,1,0,0,0,0x48,0x8d,0x35});rel(l);emit({0xba});u32(s.size());emit({0x0f,0x05});}
 void finish(){for(auto& d:data){mark(d.first);b.insert(b.end(),d.second.begin(),d.second.end());}for(auto f:fix){if(labels[f.id]<0)throw runtime_error("rotulo nao resolvido");patch(f.at,labels[f.id]-f.at-4);}}
};
string jsonstr(const string&);
struct Compiler: Libraries {
 // Each ENUM of the program is the type ENUM+k, each STRUCT is STRUCT+k, each
 // LIVE STRUCT is LIVE+k and each CLASS is CLASS+k, in declaration order.
 // ARRAY+k is only the type of a parameter: the element type, plus 3 for two dimensions. REF+k is only
 // the type of a parameter that receives the address of a k. FBACK+k is the
 // type of a parameter that receives a function with that signature.
 enum Ty:int{I,F,D,S,H,N,M,V,C,B,Q,BOOL,BYTE,CHAR,VOID_RETURN,ENUM,OPAQUE=(1<<24)-64,STRUCT=1<<24,LIVE=1<<25,CLASS=3<<24,ARRAY=1<<26,REF=1<<27,FBACK=1<<28};
 static bool isEnum(Ty ty){return ty>=ENUM&&ty<OPAQUE;}
 // A type of a library: one word, the address of a collected object, or 0.
 // Its name exists only in a file that imports one of the libraries.
 static bool isOpaque(Ty ty){return ty>=OPAQUE&&ty<STRUCT;}
 struct OpaqueType { const char *name,*libs; char letter; };
 static const vector<OpaqueType>& opaqueTypes(){
  static const vector<OpaqueType> types={
#define OBJETO(name,letter,libs) {#name,libs,letter},
#include "libraries/tipos.def"
#undef OBJETO
  };
  return types;
 }
 static bool isStruct(Ty ty){return ty>=STRUCT&&ty<LIVE;}
 static bool isLive(Ty ty){return ty>=LIVE&&ty<CLASS;}
 static bool isClass(Ty ty){return ty>=CLASS&&ty<ARRAY;}
 // One word, the address of a collected instance with fields, or 0.
 static bool isInstance(Ty ty){return isLive(ty)||isClass(ty);}
 static bool isArray(Ty ty){return ty>=ARRAY&&ty<REF;}
 static bool isRef(Ty ty){return ty>=REF&&ty<FBACK;}
 static bool isFback(Ty ty){return ty>=FBACK;}
 static Ty arrayOf(Ty element,int dims){
  if(isClass(element))return Ty(ARRAY+8+2*(element-CLASS)+dims-1);
  return Ty(ARRAY+3*(dims-1)+element);
 }
 static Ty arrayElement(Ty ty){return ty>=ARRAY+8?Ty(CLASS+(ty-ARRAY-8)/2):Ty((ty-ARRAY)%3);}
 static int arrayDimensions(Ty ty){return 1+(ty>=ARRAY+8?(ty-ARRAY-8)%2:(ty-ARRAY)/3);}
 struct Var{int off;Ty ty;int count=0;size_t typeAt=string::npos;size_t literalAt=string::npos;bool constant()const{return literalAt!=string::npos;}
  // For a field of an instance, off counts from the instance in RAX, and marks
  // is the distance from the field to its underflow mark. Zero for a local.
  int marks=0;
  // Dimensions of an array reached through a descriptor of four words at off:
  // elements, rows, columns and marks. Zero for any other variable, including
  // an array of literal size, which has its elements in the frame and count.
  int dims=0;
  // A REF parameter, or a field reached through one, lies outside this frame.
  // ref is the offset of two words, the address of the argument and the address
  // of its underflow mark, and off counts from that address. Zero otherwise.
  int ref=0;
  bool array()const{return count||dims;}};struct Func{int label;Ty ty;vector<Ty> args;size_t returnAt;vector<size_t> argAt;bool defined=false;
  // For a method, args[0] is the object, which the call takes from the left of the dot.
  bool method=false;
  // The position of a virtual method in the table of its CLASS, or -1.
  int slot=-1;bool abstract=false;};
 vector<Token> t;size_t p=0;Asm a;map<string,Var> vars;map<string,Func> funcs;int slots=0,frame=0;Ty retTy=I;
 bool recover=false,debug=false; int currentLine=1; string sourceName,functionName; vector<SourceError> errors; set<int> debugLines; set<pair<string,int>> moduleLines;
 bool editor=false; // the text of an open file, which may be a module or a LIB
 Compiler(string s,bool recovery=false,bool debugging=false,string source=""):recover(recovery),debug(debugging),sourceName(source){
  Module& main=modules.emplace_back();
  error_code ec;
  main.path=filesystem::canonical(source,ec).string();
  if(ec)main.path=source;
  append(main,s);
 }
 // With imports, the runtime also needs the file. R10 and R11 are free here.
 void sourceFile(){if(modules.size()>1){a.emit({0x4c,0x8d,0x1d});a.rel(module->source);a.emit({0x49,0xba});a.address(AK_SOURCE);a.emit({0x4d,0x89,0x1a});}}
 void location(){sourceFile();a.emit({0x49,0xba});a.address(AK_LINE);a.emit({0x49,0xc7,0x02});a.u32(currentLine);}
 void point(){currentLine=t[p].line;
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

 // A STRUCT appears in the debugger as its fields. The runtime reads names of
 // up to 255 bytes, so a longer path is left out.
 void describe(string& desc,const string& name,const Var& v){
  if(isStruct(v.ty)){
   for(auto& field:structs[v.ty-STRUCT].fields)if(name.size()+1+field.name.size()<256)
    {Var next{v.off+8*field.offset,field.ty};next.ref=v.ref;describe(desc,name+"."+field.name,next);}
   return;
  }
  desc+=name+" "+to_string(v.ref?v.ref:v.off)+" "+to_string(isClass(v.ty)?ENUM+4:isOpaque(v.ty)?ENUM+3:isFback(v.ty)?ENUM+2:isLive(v.ty)?ENUM+1:min(v.ty,ENUM))+" "+to_string(v.dims?-v.dims:v.count)+" "+to_string(v.ref?v.off:-1)+"\n";
 }

 bool is(string_view s,int off=0){return p+off<t.size()&&!t[p+off].literal&&t[p+off].s==s;}bool take(string_view s){if(is(s)){p++;return true;}return false;}
 [[noreturn]] void errAt(size_t pos,const Message& s){throw SourceError(t.at(min(pos,t.size()-1)),s);}
 [[noreturn]] void err(const Message& s){errAt(p,s);}
 void need(string s){if(!take(s)){misplacedExtends();if(s==";"&&p>0){Token at=t.at(p),prev=t.at(p-1);at.offset=prev.offset+prev.length;at.length=0;at.line=prev.line;throw SourceError(at,"esperado ';'");}err({"esperado '{0}'",{s}});}}string ident(string prefix){misplacedExtends();if(t[p].literal||t[p].s.rfind(prefix,0)!=0||t[p].s.size()==prefix.size()){err({"identificador esperado: {0}",{prefix}});}string s=t[p++].s;for(char c:s.substr(prefix.size()))if(!isalnum((unsigned char)c)&&c!='_')errAt(p-1,"identificador invalido");return s;}
 struct Alias { Ty base; size_t declaration; };
 map<string,Alias> aliases;
 vector<string> enums;
 struct EnumValue { Ty ty; int64_t ordinal; };
 map<string,EnumValue> enumValues;
 map<string,Ty> enumTypes;
 // A STRUCT value is a run of consecutive words, with nested ones in line.
 enum class Access { Private, Protected, Public };
 struct ClassSlot {Ty ty; Access access; size_t literal; int index; bool constant;};
 map<string,ClassSlot> classSlots;
 Ty lexicalClass=I;
 struct Field { string name; Ty ty; int offset; size_t typeAt; Access access=Access::Public; };
 // In a CLASS, fields and words are only its own. The block of the base comes
 // before start, which counts 8 bytes at a time from the end of the descriptor
 // address. above is the number of words of every base.
 // table has, for each virtual method, the index in methods of the version that
 // an object of the CLASS runs. Those of the base come first, in the same order.
 struct StructType { string name; vector<Field> fields; int words=0; Ty base=I; int start=0,above=0; bool abstract=false,final=false; vector<size_t> table{}; bool contract=false; set<Ty> contracts{}; };
 static constexpr int maxStructWords=8192;
 vector<StructType> structs;
 map<string,Ty> structTypes;
 // A LIVE STRUCT value is one word: the address of a collected instance, or 0.
 // Names are known before the declarations, so types can refer to each other.
 vector<StructType> lives;
 map<string,Ty> liveNames;
 map<int,int> descriptors;
 // The descriptor of a CLASS with virtual methods comes after its table, which
 // is only known when every tracked entry is.
 struct Table { int label; Ty ty; string text; };
 vector<Table> tables;
 // An object is an instance too, but only NEW creates it. classTypes has the
 // declarations already read, and classNames also has those further ahead.
 vector<StructType> classes;
 map<string,Ty> classTypes,classNames;
 const StructType& record(Ty ty){return isClass(ty)?classes[ty-CLASS]:isLive(ty)?lives[ty-LIVE]:structs[ty-STRUCT];}
 // The names of the parameters only document the signature. A parameter of an
 // FBACK type is one word, the address of the function: the normal entry in
 // normal code, the tracked entry in tracked code. It never crosses from one to
 // the other, since numerical callbacks only receive Double or Vector.
 struct FbackType { string name; Func sign; };
 vector<FbackType> fbacks;
 map<string,Ty> fbackTypes;
 void scanInstances(){
  for(size_t i=p;i+2<t.size()&&t[i+2].module==module;i++)
   if(!t[i].literal&&(t[i].s=="CLASS"||t[i].s=="INTF")&&!t[i+1].literal){
    // classBody() checks the name, and tells the file in its errors.
    if(classNames.emplace(t[i+1].s,Ty(CLASS+classes.size())).second)classes.push_back({t[i+1].s,{}});
   }else if(!t[i].literal&&t[i].s=="LIVE"&&!t[i+1].literal&&t[i+1].s=="STRUCT"&&!t[i+2].literal){
    unique(i+2);
    if(liveNames.emplace(t[i+2].s,Ty(LIVE+lives.size())).second)lives.push_back({t[i+2].s,{}});
   }
 }
 // Every name declared at the top of a file, with the token that declares it.
 // The program has one namespace. A file sees its own names and those of the
 // files that it imports directly.
 deque<Module> modules; // the main file comes first
 deque<Native> natives; // compiled libraries of the program
 struct NativeCall { const Native* library; string symbol; vector<bool> narrow; }; // C int in each argument, then in the result
 map<string,NativeCall> nativeCalls; // by akdLang function
 vector<Module*> order,loading; // dependencies first; files whose header is open
 const Module* module=nullptr; // file being compiled
 map<string,size_t> origin;
 map<size_t,string> functionScopes; // declaration start -> namespace path
 map<string,size_t> namespaceRoots;
 string currentNamespace;
 void append(Module& m,const string& text){
  vector<SourceError> found;
  vector<Token> tokens;
  // An error in the main file leaves the constructor, and its module is gone by then.
  auto own=[&](const SourceError& e){Token at=e.token;at.module=m.imported?&m:nullptr;return SourceError(at,e.message,false);};
  try{tokens=lex(text,recover?&found:nullptr);}catch(const SourceError& e){throw own(e);}
  for(auto& e:found)errors.push_back(own(e));
  for(auto& token:tokens){token.module=&m;t.push_back(std::move(token));}
 }
 void enter(const Module& m){module=&m;static_cast<Libraries&>(*this)=m.libs;}
 static string relative(const Module& m,const Module& from){
  return filesystem::path(m.path).lexically_relative(filesystem::path(from.path).parent_path()).string();
 }
 string place(size_t at){return relative(*t[at].module,modules.front())+":"+to_string(t[at].line);}
 void unique(size_t at){unique(at,t[at].s);}
 void unique(size_t at,const string& name){
  auto first=origin.find(name);
  if(!t[at].literal&&first!=origin.end()&&t[first->second].module!=t[at].module)
   errAt(at,{"nome repetido entre modulos: {0} em {1} e {2}",{name,place(first->second),place(at)}});
 }
 static bool reaches(const Module* from,const Module* to,set<const Module*>& visited){
  if(from==to)return true;
  if(!visited.insert(from).second)return false;
  for(auto& next:from->direct)if(reaches(next.first,to,visited))return true;
  return false;
 }
 [[noreturn]] void unseen(const Module& owner,size_t at){
  set<const Module*> visited;
  const string where=relative(owner,modules.front());
  if(reaches(&owner,module,visited))errAt(at,{"{0} esta em {1}, que importa este arquivo",{t[at].s,where}});
  errAt(at,{owner.library.empty()?"{0} esta em {1}; importe \"{2}\"":"{0} esta em {1}; importe com IMPORT_LIB \"{2}\"",{t[at].s,where,relative(owner,*module)}});
 }
 bool sees(const Module* owner){return owner==module||module->direct.count(owner);}
 bool sees(const string& name){auto at=origin.find(name);return at==origin.end()||sees(t[at->second].module);}
 // For a name already found: reject it if this file does not import its owner.
 void require(size_t at){if(!sees(t[at].s))unseen(*t[origin.at(t[at].s)].module,at);}
 // A type not found may belong to a file that was not reached yet.
 void typeElsewhere(){
  if(t[p].literal)return;
  for(size_t i=2;i<t.size();i++)
   if(!t[i].literal&&!t[i-1].literal&&t[i].s==t[p].s&&!sees(t[i].module)&&
      (t[i-1].s=="DEFINITION"||t[i-1].s=="ENUM"||t[i-1].s=="STRUCT"||t[i-1].s=="CLASS"||t[i-2].s=="FBACK"))unseen(*t[i].module,p);
 }
 // A qualified function uses the existing block token :: between each segment.
 // Only a path ending in Fcc_... is a function reference. Do not consume
 // the block delimiter of IF/WHILE or an ordinary enum-valued expression.
 bool namespacePart(size_t at)const{
  if(at>=t.size()||t[at].literal||t[at].s.empty())return false;
  const string& name=t[at].s;
  return name[0]>='A'&&name[0]<='Z'&&name.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_")==string::npos;
 }
 bool functionToken(size_t at){return at<t.size()&&!t[at].literal&&t[at].s.rfind("Fcc_",0)==0;}
 size_t functionRefEnd(size_t at){
  if(at>=t.size()||t[at].literal)return at;
  size_t next=at;
  while(namespacePart(next)&&!functionToken(next)&&next+2<t.size()&&t[next+1].module==t[at].module&&!t[next+1].literal&&t[next+1].s=="::"){
   next+=2;
   if(functionToken(next))return next;
  }
  return at;
 }
 string functionRefName(size_t at){
  string name=t[at].s;
  const size_t end=functionRefEnd(at);
  for(size_t i=at+2;i<=end;i+=2)name+="::"+t[i].s;
  return name;
 }
 const Func* namedFunction(const string& name,size_t at){
  auto it=funcs.find(name);
  if(it==funcs.end())return nullptr;
  if(!sees(name))unseen(*t[origin.at(name)].module,at);
  return &it->second;
 }
 const Func* scopedFunction(const string& name,size_t at){
  for(string scope=currentNamespace;!scope.empty();){
   if(const Func* f=namedFunction(scope+"::"+name,at))return f;
   const size_t parent=scope.rfind("::");
   scope=parent==string::npos?string():scope.substr(0,parent);
  }
  return nullptr;
 }
 const Func* findFunction(size_t at){
  const string name=functionRefName(at);
  if(name.find("::")==string::npos)if(const Func* f=scopedFunction(name,at))return f;
  return namedFunction(name,at);
 }
 const EnumValue* findEnumValue(){
  auto it=enumValues.find(t[p].s);
  if(t[p].literal||it==enumValues.end())return nullptr;
  require(p);
  return &it->second;
 }
 static constexpr int descriptor=4;
 int words(Ty ty){return isStruct(ty)?structs[ty-STRUCT].words:isArray(ty)?descriptor:isRef(ty)?2:1;}
 const Ty* resolveType(){
  static const map<string,Ty> types={{"Char",CHAR},{"Byte",BYTE},{"Bool",BOOL},{"Int",I},{"Float",F},{"Double",D},{"Str",S},{"String",S},{"File",H},{"Matrix",M},{"Vector",V},{"Complex",C},{"BigInt",B},{"BigRat",Q}};
  if(t[p].literal)return nullptr;
  const string& name=t[p].s;
  static const map<string,Ty> objects=[]{
   map<string,Ty> all;
   for(auto& o:opaqueTypes())all.emplace(o.name,Ty(OPAQUE+all.size()));
   return all;
  }();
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
 bool isType(){return resolveType()!=nullptr;}
 void rejectRef(){if(is("REF"))err("REF apenas em parametro e no argumento correspondente");}
 // Every error of CLASS tells the file and the line.
 [[noreturn]] void classErrAt(size_t pos,const Message& s){throw SourceError(t.at(pos),s,true,true);}
 [[noreturn]] void classErr(const Message& s){classErrAt(p,s);}
 // Whether the program declares the name at hand after one of these words, even
 // further ahead. The name of an FBACK comes after its result.
 bool declares(const set<string>& kinds,bool fback){
  for(size_t i=1;i<t.size();i++)
   if(!t[i].literal&&t[i].s==t[p].s&&((!t[i-1].literal&&kinds.count(t[i-1].s))||(fback&&i>1&&!t[i-2].literal&&t[i-2].s=="FBACK")))return true;
  return false;
 }
 bool hasBase(Ty ty){return isClass(record(ty).base);}
 // Whether a CLASS is the other or derives from it.
 bool derives(Ty from,Ty to){
  if(!isClass(from)||!isClass(to))return false;
  if(record(to).contract)return from==to||record(from).contracts.count(to);
  while(from!=to&&hasBase(from))from=record(from).base;
  return from==to;
 }
 // The attribute, method or constructor of a CLASS or of its nearest base.
 const Field* findField(Ty& ty,const string& name){
  for(;;ty=record(ty).base){
   for(auto& f:record(ty).fields)if(f.name==name)return &f;
   if(!isClass(ty)||!hasBase(ty))return nullptr;
  }
 }
 // Check the lexical caller against the declaring class before generating code.
 void checkAccess(Ty owner,Access access,const string& name,size_t at){
  if(access==Access::Public)return;
  if(lexicalClass==owner||(access==Access::Protected&&derives(lexicalClass,owner)))return;
  classErrAt(at,{"acesso negado a membro {0}: {1}.{2}",
    {access==Access::Private?"PRIVATE":"PROTECTED",record(owner).name,name}});
 }
 // Count top-level arguments only. Normal parsing still checks every type.
 size_t arity(size_t open){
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
 string overload(const string& key,size_t count){
  auto choice=key+"#"+to_string(count);
  return methodNames.count(choice)?choice:key;
 }
 const Func* findMethod(Ty ty,const string& name,size_t at,size_t count=SIZE_MAX){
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
 const Func* findConstructor(Ty& ty,size_t count=0){
  for(;;ty=record(ty).base){
   auto found=funcs.find(overload(record(ty).name+"."+record(ty).name,count));
   if(found!=funcs.end())return &found->second;
   if(!hasBase(ty))return nullptr;
  }
 }
 // Object orientation arrives in parts. The words of the next ones are not
 // reserved yet, so this runs only where the program is already wrong, and
 // never refuses a word that the program declared as a type or ENUM value.
 inline static const set<string> laterWords={"STATIC","CONSTRUCTOR","IMPLEMENTS","INTERFACE"};
 inline static const set<string> classWords={"PRIVATE","PROTECTED","CLASS","ECLASS","PUBLIC","NEW","EXTENDS","SUPER","VIRT","OVRD","ABSTRACT","FINAL"},modifiers={"VIRT","OVRD","ABSTRACT","FINAL"},topWords={"CLASS","STRUCT","LIVE","ENUM","DEFINITION","FBACK"};
 static constexpr const char* thisOutside="this apenas em metodo ou construtor de CLASS";
 static constexpr const char* superOutside="SUPER apenas em construtor de CLASS com EXTENDS";
 static constexpr const char* superLate="SUPER precisa ser a primeira instrucao do construtor";
 void thisSpelling(){
  if((is("This")||is("THIS"))&&!enumValues.count(t[p].s)&&!declares({"DEFINITION","ENUM","STRUCT","CLASS"},true))
   classErr({"grafia invalida: {0}; use {1}",{t[p].s,"this"}});
 }
 void misplacedExtends(){
  if(is("EXTENDS")&&!enumValues.count(t[p].s)&&!declares({"DEFINITION","ENUM","STRUCT","CLASS"},true))classErr("EXTENDS apenas depois do nome de uma CLASS");
 }
 static string capitals(string s){for(char& c:s)c=toupper((unsigned char)c);return s;}
 // ABSTRACT, FINAL and CLASS, where any of them is not in capital letters.
 void misspelledClass(){
  size_t at=p;
  while(!t[at].literal&&modifiers.count(capitals(t[at].s)))++at;
  if(at==p||t[at].literal||capitals(t[at].s)!="CLASS")return;
  for(size_t i=p;i<=at;i++)if(t[i].s!=capitals(t[i].s))classErrAt(i,{"grafia invalida: {0}; use {1}",{t[i].s,capitals(t[i].s)}});
 }
 void rejectObjectWords(){
  if(is("SUPER")&&is("(",1)&&derivedConstructor())classErr(superLate); // even if a type has this name
  if(enumValues.count(t[p].s)||declares({"DEFINITION","ENUM","STRUCT"},true))return;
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
 Ty type(bool fback=false){
  if(is("VOID"))err({"grafia invalida: {0}; use {1}",{"VOID","Void"}});
  if(is("Void"))err("Void apenas como retorno de funcao");
  rejectRef();
  const Ty* ty=resolveType();
  if(!ty){typeElsewhere();rejectObjectWords();err("tipo esperado");}
  require(p);
  if(isFback(*ty)&&!fback)err("FBACK apenas como tipo de parametro");
  ++p;
  return *ty;
 }
 bool libraryName(const string& name){
  return imports.count(name) || (math && (name=="MATH"||name=="AKMATH"||name=="PI"||name=="E")) || (files && (name=="FILE"||name=="AKFILE"));
 }
 // The spelling shared by types, ENUM values and libraries.
 bool validName(){
  static const set<string> reserved={"CONST","ENUM","EENUM","STRUCT","ESTRUCT","LIVE","CLASS","ECLASS","PUBLIC","NEW","Void","VOID","NULL","TRUE","FALSE","EMPTY","IF","ELSE","EIF","FOR","EFOR","WHILE","EWHILE","DO","EDO","SWITCH","ESWITCH","CASE","ECASE","DEFAULT","BREAK","CONTINUE","ASSERT","REF","FBACK","Psh","Scn","CALL_LIB","IMPORT","IMPORT_LIB","LIB","ELIB","EFcc","DEFINITION","NAMESPACE","ENSPACE"};
  const string& name=t[p].s;
  return !t[p].literal && name[0]>='A' && name[0]<='Z' &&
    name.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_")==string::npos && !isType() && !reserved.count(name) && name.rfind("Fcc_",0)!=0;
 }
 // Shared by DEFINITION, ENUM, STRUCT, CLASS and the ENUM values: one namespace, one spelling.
 string newName(const string& kind){
  const string& name=t[p].s;
  if(!validName() || enumValues.count(name) || libraryName(name))
   err({"nome de {0} invalido ou reservado: {1}",{kind,name}});
  origin.emplace(name,p++);
  return name;
 }
 void definition(){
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
 void enumeration(){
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
 // One field, from its type to the semicolon, for STRUCT and CLASS.
 struct FieldTexts{const char *type,*repeated,*array,*initial,*limit;};
 // A LIVE STRUCT or CLASS of this file, declared before or after this point.
 const Ty* instanceName(){
  if(t[p].literal)return nullptr;
  for(auto* names:{&liveNames,&classNames}){
   auto found=names->find(t[p].s);
   if(found!=names->end())return &found->second;
  }
  return nullptr;
 }
 bool scientific(Ty ty){return aggregate(ty)||ty==C||ty==B||ty==Q;}
 void fieldDeclaration(StructType& record,bool live,bool object,const FieldTexts& texts){
  size_t at=p;
  const Ty* later=isType()?nullptr:instanceName();
  Ty ty;
  if(later){ty=*later;++p;}
  else ty=type();
  if(!isLive(ty)&&!(object&&(isClass(ty)||scientific(ty)||isOpaque(ty)))&&!(live&&(aggregate(ty)||isOpaque(ty)))&&!numeric(ty)&&ty!=S&&ty!=BOOL&&ty!=BYTE&&ty!=CHAR&&!isEnum(ty)&&!isStruct(ty))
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
 void structure(bool live){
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
 // A method or constructor, in the order of the program. It is a function whose
 // name in funcs is Classe.Fcc_NOME, or Classe.Classe for the constructor. Its
 // types are read after every declaration, so they can come later in the file.
 // modifier is VIRT, OVRD, ABSTRACT or empty.
 struct Method { size_t start,at; string name,type; bool constructor; string modifier; bool final; int slot; Access access; bool shared=false; }; // start is that of the CLASS
 vector<Method> methods;
 map<size_t,size_t> methodAt; // by its first token
 map<string,size_t> methodNames;
 // The method with this name in the CLASS or in its nearest base.
 const Method* declaredMethod(Ty ty,const string& name){
  for(;isClass(ty);ty=record(ty).base){
   auto found=methodNames.find(record(ty).name+"."+name);
   if(found!=methodNames.end())return &methods[found->second];
  }
  return nullptr;
 }
 // VIRT, OVRD, ABSTRACT and FINAL, before a method or CLASS. They are not
 // reserved: before a name, one of them can still be a type of the program.
 vector<size_t> modifierWords(const string& owner){
  vector<size_t> found;
  while(word(modifiers)&&!(is(owner)&&is("(",1))&&!((isType()||instanceName())&&!t[p+1].literal&&(functionToken(p+1)||t[p+1].s[0]=='$')))found.push_back(p++);
  return found;
 }
 string spelled(const vector<size_t>& at){string s;for(size_t i:at)s+=(s.empty()?"":" ")+t[i].s;return s;}
 // Checks the name and skips the rest, up to ::EFcc.
 void methodDeclaration(StructType& record,size_t start,bool visible,Access access,bool constructor,bool result,const vector<size_t>& words){
  const size_t at=p;
  const string& owner=record.name;
  const Ty base=record.base;
  if(result)errAt(p+1,{"construtor de CLASS nao tem retorno: {0}",{owner}});
  if(!constructor)++p;
  if(!visible)err({"metodo de CLASS exige PUBLIC, PRIVATE ou PROTECTED: {0}",{t[p].s}});
  string name=owner+"."+(constructor?t[p++].s:newFunctionName());
  if(name==owner+".Fcc_MAIN")errAt(p-1,"Fcc_MAIN nao pode ser metodo de CLASS");
  if(methodNames.count(name)){
   const auto& first=methods[methodNames.at(name)];
   if(words.empty()&&first.slot<0&&!record.contract&&arity(first.at+(constructor?1:2))!=arity(p))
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
 void classDeclaration(const vector<size_t>& words={},bool contract=false){
  try{classBody(words,contract);}catch(const SourceError& e){throw SourceError(e.token,e.message,true,true);}
 }
 // Whether there is an ::ECLASS ahead besides those of other CLASSes. If not, the
 // declaration at hand is of the file, and the CLASS was left open.
 bool closedAhead(){
  int others=0;
  for(size_t i=p;t[i].s!="<EOF>";i++)if(!t[i].literal){
   if(t[i].s=="ECLASS"&&!others--)return true;
   if(t[i].s=="CLASS")++others;
  }
  return false;
 }
 [[noreturn]] void classOpen(size_t start){errAt(start,{"CLASS sem fechamento: {0}; esperado ::ECLASS",{t[start].s}});}
 // The base of a CLASS, after EXTENDS. It is already declared, so there are no
 // cycles, and the position of each attribute is known at once.
 void baseClass(StructType& derived){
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
 void classWordsAhead(StructType& record,const vector<size_t>& words){
  for(size_t at:words)if(t[at].s=="VIRT"||t[at].s=="OVRD")errAt(at,{"{0} apenas em metodo de CLASS",{t[at].s}});
  if(words.size()>1)errAt(words[1],{"combinacao invalida de modificadores: {0}",{spelled(words)}});
  if(!words.empty())(t[words[0]].s=="FINAL"?record.final:record.abstract)=true;
 }
 void classBody(const vector<size_t>& words,bool contract){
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
    if(t[i+1].s!="(")++i;
    annotate(first,record.name+"."+t[i].s);
   }
   if(contract){
    take("PUBLIC");
    if(is("<EOF>")||!functionToken(p+1))err("INTF exige assinatura de metodo publico");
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
   if(constant||(shared&&!functionToken(p+1))){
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
   const bool constructor=result||(is(record.name)&&is("(",1)),function=constructor||functionToken(p+1);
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
 void fbackDeclaration(){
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
 // Whether CLASS follows one or more of the words of modifierWords().
 bool classAhead(){
  size_t at=p;
  while(!t[at].literal&&modifiers.count(t[at].s))++at;
  return at>p&&!t[at].literal&&t[at].s=="CLASS";
 }
 struct Annotation { string target,name; int line; vector<string> args; };
 vector<Annotation> annotations;
 size_t annotationsAt(){
  const size_t first=annotations.size();
  while(is("%")&&is("<",1)){
   p+=2;
   auto identifier=[&](){
    if(t[p].literal||t[p].s.empty()||!isupper((unsigned char)t[p].s[0])||
       t[p].s.find_first_not_of("ABCDEFGHIJKLMNOPQRSTUVWXYZ_0123456789")!=string::npos)
     err({"nome de {0} invalido ou reservado: {1}",{"%",t[p].s}});
    return t[p++].s;
   };
   int line=t[p].line;
   string name=identifier();
   Annotation item{"",name,line,{}};
   set<string> keys;
   if(take("(")){
    if(!is(")"))do{
     string key;
     if(is("=",1)){
      key=identifier();need("=");
      if(!keys.insert(key).second)errAt(p-2,{"nome de {0} invalido ou reservado: {1}",{"%",key}});
     }
     const auto& value=t[p];
     bool numericLiteral=!value.literal&&!value.s.empty()&&
       (isdigit((unsigned char)value.s[0])||(value.s[0]=='.'&&value.s.size()>1));
     if(!value.literal&&!numericLiteral&&!is("TRUE")&&!is("FALSE"))
      err({"CONST exige valor literal {0}",{name}});
     string kind=value.literal?(value.scalar>=0?"char":"str"):numericLiteral?"number":"bool";
     item.args.push_back("{\"key\":"+jsonstr(key)+",\"type\":"+jsonstr(kind)+",\"value\":"+jsonstr(value.s)+"}");
     ++p;
    }while(take(","));
    need(")");
   }
   need(">");
   annotations.push_back(item);
  }
  return first;
 }
 void annotate(size_t first,const string& target){
  for(size_t i=first;i<annotations.size();++i)annotations[i].target=target;
 }
 void metadata()const{
  cout<<"[";
  bool comma=false;
  for(const auto& row:annotations){
   cout<<(comma?",":"")<<"{\"target\":"<<jsonstr(row.target)<<",\"name\":"<<jsonstr(row.name)<<",\"line\":"<<row.line<<",\"args\":[";
   for(size_t i=0;i<row.args.size();++i)cout<<(i?",":"")<<row.args[i];
   cout<<"]}";comma=true;
  }
  cout<<"]\n";
 }
 void definitions(){
  for(;;){
   size_t first=annotationsAt();
   if(first!=annotations.size()){
    size_t i=p;
    while(i<t.size()&&!t[i].literal&&modifiers.count(t[i].s))++i;
    if(i+1>=t.size()||t[i].literal||(t[i].s!="CLASS"&&t[i].s!="INTF"))need("CLASS");
    annotate(first,t[i+1].s);
   }
   if(take("DEFINITION"))definition();
   else if(take("ENUM"))enumeration();
   else if(take("STRUCT"))structure(false);
   else if(take("LIVE")){need("STRUCT");structure(true);}
   else if(take("INTF"))classDeclaration({},true);
   else if(take("CLASS"))classDeclaration();
   else if(classAhead()){const vector<size_t> words=modifierWords("");++p;classDeclaration(words);}
   else if(take("FBACK"))fbackDeclaration();
   else break;
  }
  static const set<string> headers={"CALL_LIB","IMPORT","IMPORT_LIB"};
  if(!module->library.empty()&&word(headers))err({"{0} antes de LIB",{t[p].s}});
  if(is("LIB"))err("LIB unica no arquivo, depois de CALL_LIB, IMPORT e IMPORT_LIB e antes de qualquer declaracao");
  if(is("CALL_LIB"))err("CALL_LIB antes de DEFINITION e ENUM ou STRUCT");
  if(word(headers))err({"{0} antes de DEFINITION, ENUM, STRUCT, FBACK e funcoes",{t[p].s}});
 }
 string displayType(Ty ty,size_t at){
  if(at<t.size()){
   auto it=aliases.find(t[at].s);
   if(it!=aliases.end() && it->second.base==ty)return t[it->second.declaration].s+" ("+tyName(ty)+")";
  }
  return tyName(ty);
 }

 Var variable(string s){auto i=vars.find(s);if(i==vars.end()&&s=="this")classErrAt(p-1,thisOutside);if(i==vars.end())errAt(p?p-1:0,{"variavel nao declarada: {0}",{s}});return i->second;}
 Var writable(string s){Var v=variable(s);if(s=="this"&&!is("."))classErrAt(p-1,"this nao pode ser alterado");if(v.constant())errAt(p-1,{"CONST nao pode ser alterada: {0}",{s}});if(isFback(v.ty))errAt(p-1,{"parametro FBACK so pode ser chamado ou repassado: {0}",{s}});return v;}
 int reserve(int size){if(slots+size>16384)err("limite de memoria local excedido");slots+=size;return -8*slots;}
 Var declare(string s,Ty ty,int count=0,size_t at=string::npos){if(vars.count(s))err({"variavel duplicada: {0}",{s}});int off=reserve(count?count:words(ty));return vars[s]={off,ty,count,at};}
 // The type of an array becomes its element type and dims in the variable.
 Var declareParameter(string s,Ty ty,size_t at){
  Var v=declare(s,ty,0,at);
  if(isArray(ty)){v.ty=arrayElement(ty);v.dims=arrayDimensions(ty);vars[s]=v;}
  if(isRef(ty)){v.ty=Ty(ty-REF);v.ref=v.off;v.off=0;vars[s]=v;}
  return v;
 }
 // Follow .campo from a variable. The offset is known at compile time, except
 // that each instance on the way is loaded and checked, and stays in RAX.
 // Skip complete indices only for lookahead. address() still parses and
 // bounds-checks each index once before the object is dereferenced.
 size_t afterIndices(size_t at){
  while(at<t.size()&&!t[at].literal&&t[at].s=="["){
   int depth=1;
   while(depth&&++at<t.size())if(!t[at].literal){
    if(t[at].s=="[")++depth;
    if(t[at].s=="]")--depth;
   }
   if(depth)return t.size()-1;
   ++at;
  }
  return min(at,t.size()-1);
 }
 Var field(Var v){
  if(isClass(v.ty)&&v.array()){
   if(is("."))need("[");
   if(is("[")&&t[afterIndices(p)].s=="."){
    address(v);
    deref();
    int off=reserve(1);
    a.store(off);
    v=Var{off,v.ty,0,v.typeAt};
   }
  }
  while(is(".")&&!functionToken(p+1)){
   if(!isStruct(v.ty)&&!isInstance(v.ty))err({"acesso a campo requer STRUCT, recebido {0}",{(v.array()?"array":tyName(v.ty))}});
   ++p;
   if(isClass(v.ty)&&!t[p].literal&&classTypes.count(t[p].s))rejectObjectWords();
   string name=varToken()?varIdent():ident("$VR_");
   Ty owner=v.ty;
   const Field* found=findField(owner,name);
   if(!found&&isClass(v.ty))classErrAt(p-1,{"atributo inexistente em {0}: {1}",{tyName(v.ty),name}});
   if(!found)errAt(p-1,{"campo inexistente em {0}: {1}",{tyName(v.ty),name}});
   checkAccess(owner,found->access,name,p-1);
   const StructType& type=record(owner);
   Var next{v.off+8*found->offset,found->ty,0,found->typeAt};
   if(isInstance(v.ty)){
    loadSlot(v);
    int ok=a.label();
    a.test();a.jnz(ok);
    strlit(name);rdi();rt(isClass(v.ty)?AK_OBJECT_NULL:AK_LIVE_NULL);
    a.mark(ok);
    // Descriptor, words, then one mark byte per word. In an object, the marks
    // are completed up to a multiple of 8, and the block of a derived CLASS follows.
    next.off=8+8*(type.start+found->offset);
    next.marks=8*type.words-7*found->offset;
   }else{
    if(v.marks)next.marks=v.marks-7*found->offset;
    next.ref=v.ref;
   }
   v=next;
  }
  return v;
 }
 void loadSlot(const Var& v){if(v.ref)a.load(v.ref);if(v.marks||v.ref){a.emit({0x48,0x8b,0x80});a.u32(v.off);}else a.load(v.off);}
 void slotAddress(const Var& v){if(v.ref)a.load(v.ref);a.emit({0x48,0x8d,v.marks||v.ref?0x80:0x85});a.u32(v.off);}
 // Create an instance, zeroed, which is the default of every field. The
 // descriptor lists the size and the words that hold references.
 int descriptorLabel(Ty ty){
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
 void newInstance(Ty ty){
  int descriptor=descriptorLabel(ty);
  a.emit({0x48,0x8d,0x3d});a.rel(descriptor); // rdi=descriptor
  rt(isClass(ty)?AK_OBJECT_NEW:AK_LIVE_NEW);
 }
 // The runtime adds the marks to the number of words, for a single block. The
 // blocks of an object with bases can need up to 8 bytes less than the result.
 int sizeWords(Ty ty){
  const StructType& type=record(ty);
  if(!isClass(type.base))return type.words;
  const int size=type.start+type.words+(type.words+7)/8;
  int n=size*8/9;
  while(n+(n+7)/8<size)++n;
  return n;
 }
 void references(Ty ty,int at,vector<uint64_t>& refs){
  if(isClass(record(ty).base))references(record(ty).base,at,refs);
  at+=record(ty).start;
  for(auto& f:record(ty).fields){
   if(isStruct(f.ty))references(f.ty,at+f.offset,refs);
   else if(f.ty==S||scientific(f.ty)||isInstance(f.ty)||isOpaque(f.ty))refs.push_back(at+f.offset);
  }
 }
 // Emit a second entry only for functions reachable from a numerical
 // callback. The normal function still uses the original stack convention.
 bool tracked=false;
 map<int,int> variants;
 map<int,size_t> starts;
 vector<int> pending;
 int variant(int label){
  if(!variants.count(label)){variants[label]=a.label();pending.push_back(label);}
  return variants.at(label);
 }
 // Below the original locals: one byte per local slot, then one per
 // simultaneously live expression. Displacements are fixed at frame close.
 int depth=0,temps=0;
 int argWords=0; // of the function being compiled
 vector<pair<int,int>> offsets;
 vector<pair<int,int>> locals;
 void tagOffset(int n){
  offsets.emplace_back(a.b.size(),n);a.u32(0);temps=max(temps,n+1);
 }
 void clean(){if(tracked){a.emit({0xc6,0x85});tagOffset(depth);a.emit({0});}}
 void getTag(){if(tracked){a.emit({0x0f,0xb6,0x95});tagOffset(depth);}}
 void putTag(){if(tracked){a.emit({0x88,0x95});tagOffset(depth);}}
 // A fresh loss belongs to the result, together with dependencies already
 // present in the expression slot. Never replace an inherited mark by zero.
 void numericRt(uint64_t plain,uint64_t tagged){
  rt(tracked?tagged:plain);
  if(tracked){a.emit({0x08,0x95});tagOffset(depth);} // or [rbp+disp],dl
 }
 void merge(int count=2){
  if(!tracked)return;
  if(!count){clean();return;}
  while(--count){
   getTag();--depth;
   a.emit({0x08,0x95});tagOffset(depth); // or [rbp+disp],dl
  }
 }
 void guard(){
  if(!tracked)return;
  int ok=a.label();
  a.emit({0x80,0xbd});tagOffset(depth);a.emit({0});a.jz(ok);
  rt(AK_GUARD);a.mark(ok);
 }
 void checked(Ty ty){
  if(!tracked)return;
  guard();
  if(aggregate(ty)){rdi();rt(AK_CHECKMAT);}
 }
 // R11 = (address - RBP) / 8. Address is already bounds checked.
 void localTag(bool store){
  a.emit({0x49,0x89,store?0xcb:0xc3,0x49,0x29,0xeb,0x49,0xc1,0xfb,3});
  a.emit({0x42,store?0x88:0x8a,0x94,0x1d});
  locals.emplace_back(a.b.size(),0);a.u32(0);
 }
 // R11 = address of the mark of an array element. The address of the element
 // is in RAX, or in RCX for a store.
 void elementMark(const Var& v,bool store){
  a.emit({0x49,0x89,store?0xcb:0xc3,0x4c,0x2b,0x9d});a.u32(v.off);
  a.emit({0x49,0xc1,0xfb,3,0x4c,0x03,0x9d});a.u32(v.off+24);
 }
 // R11 = address of the mark of the REF argument. Its bytes follow the words.
 void refMark(const Var& v){a.emit({0x4c,0x8b,0x9d});a.u32(v.ref+8);}
 void readValue(bool cell,const Var& v){
  int marks=v.marks;
  if(tracked && cell){rdi();rt(AK_CELL_LOAD);putTag();return;}
  if(tracked && marks){a.emit({0x0f,0xb6,0x90});a.u32(marks);putTag();} // edx=[rax+marks]
  else if(tracked && v.dims){elementMark(v,false);a.emit({0x41,0x8a,0x13});putTag();} // dl=[r11]
  else if(tracked && v.ref){refMark(v);a.emit({0x41,0x8a,0x93});a.u32(v.off/8);putTag();} // dl=[r11+off/8]
  else if(tracked){localTag(false);putTag();}
  deref();
 }
 void writeValue(bool cell,const Var& v){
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
 void tagAddress(bool dest){
  a.emit({0x4c,0x89,dest?0xc8:0xc0,0x48,0x29,0xe8,0x48,0xc1,0xf8,3}); // rax=(address-rbp)/8
  a.emit({0x48,0x8d,dest?0xbc:0xb4,0x05});locals.emplace_back(a.b.size(),0);a.u32(0);
 }
 // rsi or rdi = shadow bytes of a local slot with a known offset.
 void localTags(bool dest,int off){
  a.emit({0x48,0x8d,dest?0xbd:0xb5});locals.emplace_back(a.b.size(),off/8);a.u32(0);
 }
 void copyWords(int n){a.emit({0xb9});a.u32(n);a.emit({0xf3,0x48,0xa5});}
 void copyBytes(int n){a.emit({0xb9});a.u32(n);a.emit({0xf3,0xa4});}
 // A STRUCT expression leaves in RAX the address of its words, always in the
 // current frame. Every consumer copies them before evaluating anything else.
 // Store it at the address on the native stack.
 void storeStruct(const Var& v){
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
 void localStruct(const Var& v){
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
 void clearStruct(const Var& v){
  int n=words(v.ty);
  a.emit({0x5f,0x31,0xc0,0xb9});a.u32(n);a.emit({0xf3,0x48,0xab});
  if(tracked){localTags(true,v.off);a.emit({0xb9});a.u32(n);a.emit({0xf3,0xaa});}
 }
 // Push the words in ascending order, and their marks in expression slots.
 void pushStruct(Ty ty){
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
 void returnStruct(Ty ty){
  int n=words(ty),dest=16+8*argWords;
  rsi();a.emit({0x48,0x8b,0xbd});a.u32(dest);
  if(tracked)a.emit({0x49,0x89,0xf0});
  copyWords(n);
  if(tracked){tagAddress(false);a.emit({0x48,0x8b,0xbd});a.u32(dest+8);copyBytes(n);}
 }
 void directTag(int off){
  if(!tracked)return;
  a.emit({0x48,0x8d,0x8d});a.u32(off);getTag();localTag(true);
 }
 void finishFrame(int &bytes){
  if(!tracked)return;
  if(depth)throw runtime_error("pilha de metadados desbalanceada");
  for(auto [at,index]:locals)a.patch(at,-8*slots+index);
  for(auto [at,index]:offsets)a.patch(at,-9*slots-temps+index);
  bytes=(9*slots+temps+15)&~15;
 }
 // Bool and Byte have distinct storage types. Only numeric consumers promote it.
 static Ty promoted(Ty t){return (t==BOOL||t==BYTE)?I:t;}
 bool numeric(Ty t){return t<=D;}
 bool aggregate(Ty ty){return ty==M||ty==V;}
 // this is a variable of the methods, declared by function().
 bool varToken(){return !t[p].literal&&(t[p].s=="this"||t[p].s.rfind("$VR_",0)==0||t[p].s.rfind("$VT_",0)==0);}
 string varIdent(){if(take("this"))return "this";return ident(t[p].s.rfind("$VT_",0)==0?"$VT_":"$VR_");}
 string typedIdent(Ty ty){if(!aggregate(ty))return ident("$VR_");string s=ident("$VT_");for(char c:s.substr(4))if(c>='a'&&c<='z')errAt(p-1,"identificador $VT_ deve usar maiusculas");return s;}
 Ty address(Var v){if(aggregate(v.ty)&&is("[")){loadSlot(v);a.emit({0x50});need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");if(v.ty==M){a.emit({0x50});need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");a.emit({0x48,0x89,0xc2,0x5e,0x5f});}else{rsi();a.emit({0x5f});arg(2,0);}rt(AK_MATADDR);return D;}if(v.dims)elementAddress(v);else if(v.count){need("[");Ty t=expr();if(promoted(t)!=I)err("indice deve ser Int");guard();need("]");a.emit({0x48,0x3d});a.u32(v.count);rarely(0x83,AK_INDEX);a.emit({0x48,0x8d,0x84,0xc5});a.u32(v.off);}else{if(is("["))err("variavel nao e array");slotAddress(v);}if(v.array()&&is("["))err({"indice a mais para array {0}",{tyName(arrayOf(v.ty,v.dims?v.dims:1))}});return v.ty;}
 void descriptorAddress(int off){a.emit({0x48,0x8d,0x95});a.u32(off);} // rdx=rbp+off
 void elementAddress(const Var& v){
  for(int i=0;i<v.dims;i++){
   need("[");if(promoted(expr())!=I)err("indice deve ser Int");guard();need("]");
   if(!i)a.emit({0x50});
  }
  if(v.dims==1)a.emit({0x31,0xc0}); // column 0
  rsi();a.emit({0x5f});descriptorAddress(v.off);rt(AK_ARRAY_AT);
 }
 void deref(){a.emit({0x48,0x8b,0x00});}
 void storeptr(){a.emit({0x59,0x48,0x89,0x01});}
 void strlit(const string& s){if(s.find('\0')!=string::npos)err("Str nao aceita byte NUL");int l=a.label();a.data.push_back({l,s+string(1,'\0')});a.emit({0x48,0x8d,0x05});a.rel(l);}

 static uint64_t bits(double x){uint64_t b;memcpy(&b,&x,8);return b;}
 void arg(int reg,uint64_t v){a.emit({0x48,0xb8+reg});a.u64(v);} // rdi=7, rsi=6, rdx=2, rcx=1
 void rdi(){a.emit({0x48,0x89,0xc7});}void rsi(){a.emit({0x48,0x89,0xc6});}
 void alignStack(){a.emit({0x49,0x89,0xe2,0x48,0x83,0xe4,0xf0,0x48,0x83,0xec,0x10,0x4c,0x89,0x14,0x24});}
 void rt(uint64_t addr){ // align stack for SysV, restore exact previous stack
  location();alignStack();a.emit({0x49,0xbb});a.address(addr);a.emit({0x41,0xff,0xd3,0x48,0x8b,0x24,0x24});}
 // Calls the runtime only when the condition holds, with the same effect of an
 // rt() in place of what is common.
 template<class Common> void rarely(int cc,uint64_t addr,int operand,Common common){
  int from=a.label(),back=a.label();
  a.jcc(cc,from);common();a.mark(back);
  a.cold.push_back({from,back,currentLine,addr,operand});
 }
 void rarely(int cc,uint64_t addr,int operand=0){rarely(cc,addr,operand,[]{});}
 // The rare paths share one call sequence: RAX has the line, R11 the function.
 void rarePaths(){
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
 // Without marks of underflow, the arithmetic is the one of ak_binary: the same
 // instructions, in the same order of operands. The left operand is on the
 // stack and the right one in RAX.
 Ty realBinary(const string& op,Ty l,Ty r,Ty ty){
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
 void roundFloat(){a.emit({0xf2,0x0f,0x5a,0xc0,0xf3,0x0f,0x5a,0xc0});} // xmm0=(double)(float)xmm0
 void toReal(Ty from,Ty to){
  if(from==F)return; // already a Double inside
  if(from==I)a.emit({0x66,0x0f,0xef,0xc0,0xf2,0x48,0x0f,0x2a,0xc0});
  else a.emit({0x66,0x48,0x0f,0x6e,0xc0});
  if(to==F)roundFloat();
  a.emit({0x66,0x48,0x0f,0x7e,0xc0});
 }
 string tyName(Ty ty){if(isFback(ty))return fbacks[ty-FBACK].name;if(isRef(ty))return "REF "+tyName(Ty(ty-REF));if(isArray(ty))return tyName(arrayElement(ty))+(arrayDimensions(ty)==2?"[][]":"[]");if(isStruct(ty)||isInstance(ty))return record(ty).name;if(isOpaque(ty))return opaqueTypes()[ty-OPAQUE].name;if(ty>=ENUM)return enums.at(ty-ENUM);const char* names[]={"Int","Float","Double","Str","File","NULL","Matrix","Vector","Complex","BigInt","BigRat","Bool","Byte","Char","Void"};return names[ty];}
 void convert(Ty from,Ty to,size_t start=size_t(-1),size_t expectedAt=string::npos){if(from==to||derives(from,to)|| (from==N&&(to==H||isInstance(to)||isOpaque(to))))return;if(numeric(to))from=promoted(from);if(from==to)return;if(!numeric(from)||!numeric(to)){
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
 void truth(Ty ty){ty=promoted(ty);if(!numeric(ty))err("condicao numerica esperada");if(ty!=I){rdi();arg(6,ty);rt(AK_TRUTH);}a.test();}
 void textout(const string&s){if(s.empty())return;int l=a.label();a.data.push_back({l,s});a.emit({0x48,0x8d,0x3d});a.rel(l);arg(6,s.size());rt(AK_TEXT);}
 const map<string,pair<int,int>> built={{"Fcc_SQRT",{0,1}},{"Fcc_SIN",{1,1}},{"Fcc_COS",{2,1}},{"Fcc_TAN",{3,1}},{"Fcc_LN",{4,1}},{"Fcc_LOG",{5,1}},{"Fcc_LOG10",{5,1}},{"Fcc_EXP",{6,1}},{"Fcc_ABS",{7,1}},{"Fcc_POW",{8,2}},{"Fcc_FLOOR",{9,1}},{"Fcc_CEIL",{10,1}},{"Fcc_ISFINITE",{11,1}},{"Fcc_ISNAN",{12,1}}};
 const map<string,pair<int,vector<Ty>>> fb={{"Fcc_OPEN",{0,{S,S}}},{"Fcc_CLOSE",{1,{H}}},{"Fcc_READ",{2,{H}}},{"Fcc_WRITE",{3,{H,S}}},{"Fcc_EOF",{4,{H}}},{"Fcc_DELETE",{5,{S}}},{"Fcc_EXISTS",{6,{S}}}};
 struct MatFn{int op;Ty ret;vector<Ty> args;};
 const map<string,MatFn> mb={{"Fcc_MATMUL",{0,M,{M,M}}},{"Fcc_MATADD",{1,M,{M,M}}},{"Fcc_MATSUB",{2,M,{M,M}}},{"Fcc_DET",{3,D,{M}}},{"Fcc_INV",{4,M,{M}}},{"Fcc_TRANSPOSE",{5,M,{M}}},{"Fcc_IDENTITY",{6,M,{I}}},{"Fcc_TRACE",{7,D,{M}}},{"Fcc_SOLVE",{8,V,{M,V}}},{"Fcc_DOT",{9,D,{V,V}}},{"Fcc_CROSS",{10,V,{V,V}}},{"Fcc_NORM",{11,D,{V}}},{"Fcc_ROWS",{12,I,{M}}},{"Fcc_COLS",{13,I,{M}}},{"Fcc_LEN",{14,I,{V}}},
 {"Fcc_GAUSSJORDAN",{16,V,{M,V}}},{"Fcc_RREF",{17,M,{M}}},{"Fcc_RANK",{18,I,{M}}},
 {"Fcc_LU",{19,M,{M}}},{"Fcc_LUSOLVE",{20,V,{M,V}}},{"Fcc_LUDET",{21,D,{M}}}};
 const map<string,MatFn> sb={{"Fcc_MEAN",{0,D,{V}}},{"Fcc_MEDIAN",{1,D,{V}}},{"Fcc_MODE",{2,D,{V}}},{"Fcc_VARIANCE",{3,D,{V}}},{"Fcc_STDDEV",{4,D,{V}}},{"Fcc_MIN",{5,D,{V}}},{"Fcc_MAX",{6,D,{V}}},{"Fcc_SUM",{7,D,{V}}},{"Fcc_PERCENTILE",{8,D,{V,D}}},{"Fcc_COVARIANCE",{9,D,{V,V}}},{"Fcc_CORRELATION",{10,D,{V,V}}},{"Fcc_REGRESSION",{11,V,{V,V}}},{"Fcc_GEOMEAN",{12,D,{V}}},{"Fcc_HARMEAN",{13,D,{V}}},{"Fcc_QUARTILE",{14,D,{V,I}}},{"Fcc_SAMPLEVAR",{15,D,{V}}},{"Fcc_SAMPLESTD",{16,D,{V}}},{"Fcc_SEED",{32,I,{I}}},{"Fcc_RANDOM",{33,D,{}}},{"Fcc_RANDINT",{34,I,{I,I}}},{"Fcc_UNIFORM",{35,D,{D,D}}},{"Fcc_NORMAL",{36,D,{D,D}}},{"Fcc_SHUFFLE",{37,V,{V}}},{"Fcc_FACTORIAL",{64,I,{I}}},{"Fcc_COMBINATION",{65,I,{I,I}}},{"Fcc_PERMUTATION",{66,I,{I,I}}},{"Fcc_BINOMIAL",{67,D,{I,I,D}}},{"Fcc_POISSON",{68,D,{D,I}}},{"Fcc_GAUSSIAN",{69,D,{D,D,D}}}};
 const map<string,MatFn> ab={{"Fcc_COMPLEX",{0,C,{D,D}}},{"Fcc_REAL",{1,D,{C}}},{"Fcc_IMAG",{2,D,{C}}},{"Fcc_CABS",{3,D,{C}}},{"Fcc_CARG",{4,D,{C}}},{"Fcc_CONJ",{5,C,{C}}},{"Fcc_CADD",{6,C,{C,C}}},{"Fcc_CSUB",{7,C,{C,C}}},{"Fcc_CMUL",{8,C,{C,C}}},{"Fcc_CDIV",{9,C,{C,C}}},{"Fcc_CSQRT",{10,C,{C}}},{"Fcc_CEXP",{11,C,{C}}},{"Fcc_CLOG",{12,C,{C}}},{"Fcc_CSIN",{13,C,{C}}},{"Fcc_CCOS",{14,C,{C}}},{"Fcc_CPOW",{15,C,{C,C}}},{"Fcc_BIGINT",{32,B,{S}}},{"Fcc_BIGADD",{33,B,{B,B}}},{"Fcc_BIGSUB",{34,B,{B,B}}},{"Fcc_BIGMUL",{35,B,{B,B}}},{"Fcc_BIGQUOT",{36,B,{B,B}}},{"Fcc_BIGMOD",{37,B,{B,B}}},{"Fcc_BIGPOW",{38,B,{B,I}}},{"Fcc_BIGGCD",{39,B,{B,B}}},{"Fcc_BIGCMP",{40,I,{B,B}}},{"Fcc_BIGFACT",{41,B,{I}}},{"Fcc_BIGRAT",{48,Q,{S}}},{"Fcc_RATFROM",{49,Q,{B,B}}},{"Fcc_RATADD",{50,Q,{Q,Q}}},{"Fcc_RATSUB",{51,Q,{Q,Q}}},{"Fcc_RATMUL",{52,Q,{Q,Q}}},{"Fcc_RATDIV",{53,Q,{Q,Q}}},{"Fcc_RATCMP",{54,I,{Q,Q}}},{"Fcc_BIGDECIMAL",{55,S,{Q,I}}},{"Fcc_RATNUM",{56,B,{Q}}},{"Fcc_RATDEN",{57,B,{Q}}}};
 bool matrixEnabled(const string& s){
  auto it=mb.find(s);
  if(it!=mb.end() && it->second.op>=16)return solver;
  return (trix && it!=mb.end()) || (solver && s=="Fcc_SOLVE");
 }
 bool advEnabled(const string& s){auto it=ab.find(s);return it!=ab.end()&&(it->second.op<32?complexlib:maglib);}
 bool sciEnabled(const string& s){auto it=sb.find(s);if(it==sb.end())return false;int op=it->second.op;return op<32?statlib:op<64?randlib:problib;}
 const map<string,int> fluxOps={{"Fcc_INTERPLIN",3},{"Fcc_LAGRANGE",4},{"Fcc_DERIV",0},{"Fcc_SIMPSON",1},{"Fcc_TRAPEZOID",2}};
 const map<string,int> solverOps={{"Fcc_NEWTON",0},{"Fcc_BISECTION",1},{"Fcc_SECANT",2},{"Fcc_JACOBI",3},{"Fcc_GAUSSSEIDEL",4},{"Fcc_NEWTONSYSTEM",5}};
 Ty iterativeCall(uint64_t target){
  // Keep earlier operands rooted on the generated stack during nested calls.
  for(Ty expected:{M,V,V,D}){
   size_t start=p;Ty actual=expr();convert(actual,expected,start);checked(expected);
   a.emit({0x50});need(",");
  }
  if(promoted(expr())!=I)err("AKSOLVER requer Int para MaxIter");guard();
  need(")");
  a.emit({0x49,0x89,0xc0,0x59,0x5a,0x5e,0x5f}); // r8=limit, pop rcx,rdx,rsi,rdi
  rt(target);clean();return V;
 }
 int callbackBridge(int target,bool solving=true){
  int bridge=a.label(),resume=a.label();
  a.jmp(resume);a.mark(bridge);
  // SysV uint64_t(uint64_t) -> akdLang stack argument, bits returned in RAX.
  if(tracked || (solving && !recover)){
   // R10 points at clean argument metadata. Return bits in RAX,
   // provenance in RDX. Publish only to the current invocation.
   a.emit({0x6a,0,0x49,0x89,0xe2,0x57});a.call(variant(target));
   a.emit({0x48,0x83,0xc4,16,0x48,0x89,0xd6});rdi();rt(AK_PUBLISH);a.emit({0xc3});
  }else{
   a.emit({0x57});a.call(target);
   if(modules.size()>1)location(); // the callback may be in another file
   a.emit({0x59,0xc3});
  }
  a.mark(resume);
  return bridge;
 }
 Ty interpolationCall(bool lagrange){
  for(Ty expected:{V,V}){
   size_t start=p;Ty actual=expr();convert(actual,expected,start);guard();
   a.emit({0x50});need(",");
  }
  size_t start=p;Ty actual=expr();convert(actual,D,start);guard();need(")");
  a.emit({0x48,0x89,0xc2,0x5e,0x5f}); // rdx=q, rsi=Y, rdi=X
  if(tracked){rt(lagrange?AK_LAGRANGE_TAGGED:AK_INTERPLIN_TAGGED);putTag();}
  else rt(lagrange?AK_LAGRANGE:AK_INTERPLIN);
  return D;
 }
 Ty systemCall(){
  const Func* fn=findFunction(p);
  if(!fn || fn->ty!=V || fn->args.size()!=1 || fn->args.front()!=V)
   err("AKSOLVER requer nome literal de funcao Vector(Vector)");
  p=functionRefEnd(p)+1;
  for(Ty expected:{V,D}){
   need(",");size_t start=p;Ty actual=expr();convert(actual,expected,start);checked(expected);
   a.emit({0x50});
  }
  need(",");if(promoted(expr())!=I)err("AKSOLVER requer Int para MaxIter");guard();
  need(")");
  int bridge=callbackBridge(fn->label);
  // rcx=limit, rdx=tolerance, rsi=initial vector, rdi=callback.
  a.emit({0x48,0x89,0xc1,0x5a,0x5e,0x48,0x8d,0x3d});a.rel(bridge);
  rt(AK_NEWTONSYSTEM);clean();return V;
 }
 Ty numericalCall(int op,bool solving){
  bool third=solving && op;
  // Resolve the name, quoted or not, at compile time. No runtime symbol lookup.
  const Func* fn=findFunction(p);
  if(!fn || fn->ty!=D || fn->args.size()!=1 || fn->args.front()!=D)
   err({"{0} requer nome literal de funcao Double(Double)",{solving?"AKSOLVER":"AKFLUX"}});
  p=functionRefEnd(p)+1;
  for(int i=0;i<(third?3:2);i++){
   need(",");size_t start=p;Ty x=expr();convert(x,D,start);if(solving)guard();else if(tracked)++depth;a.emit({0x50});
  }
  if(solving||op){
   need(",");if(promoted(expr())!=I)err(solving?"AKSOLVER requer Int para iteracoes":"AKFLUX requer Int para subdivisoes");guard();
   a.emit({0x48,0x89,0xc1}); // rcx = n
  }else arg(1,0);
  need(")");
  int bridge=callbackBridge(fn->label,solving);
  if(third)a.emit({0x41,0x59}); // pop r9 (tolerance)
  a.emit({0x5a,0x5e,0x48,0x8d,0x3d});a.rel(bridge); // rdx, rsi, rdi
  a.emit({0x41,0xb8});a.u32(op);
  if(tracked && !solving){rt(AK_FLUX_TAGGED);putTag();merge(3);}
  else{rt(solving?AK_SOLVER:AK_FLUX);clean();}
  return D;
 }
 // The caller consumes the name and opening parenthesis. Arguments use
 // the existing ABI. A procedure has no result slot or shadow byte.
 // The whole array, without index. The function receives a descriptor, never a
 // copy of the elements. Arrays cannot be returned or stored, so one in the
 // frame of the caller outlives every use of its address.
 void pushArray(Ty expected){
  size_t start=p;
  Var v{0,I};
  if(varToken())v=variable(varIdent());
  if(!v.array()||is("["))errAt(start,{"parametro requer array {0}, sem indice",{tyName(expected)}});
  Ty actual=arrayOf(v.ty,v.dims?v.dims:1);
  if(actual!=expected)errAt(start,{"tipos incompativeis: esperado {0}, recebido {1}",{tyName(expected),tyName(actual)}});
  if(v.dims)for(int i=descriptor;i--;){a.emit({0xff,0xb5});a.u32(v.off+8*i);} // push [rbp+off+8*i]
  else{
   if(tracked){a.emit({0x48,0x8d,0x85});locals.emplace_back(a.b.size(),v.off/8);a.u32(0);a.emit({0x50});}
   else a.emit({0x6a,0});
   a.emit({0x6a,1,0x68});a.u32(v.count);
   a.emit({0x48,0x8d,0x85});a.u32(v.off);a.emit({0x50});
  }
  if(tracked){depth+=descriptor;temps=max(temps,depth);} // the descriptor has no marks of its own
 }
 // REF followed by a variable, a field or an element of an array, of exactly the
 // type of the parameter. The function receives the address and never stores it
 // elsewhere. The frame of the caller, or the address itself for an instance or
 // an array in the heap, keeps the target alive during the call.
 void pushReference(Ty expected,size_t expectedAt){
  if(!take("REF"))err("parametro REF exige REF tambem na chamada");
  const char* accepted="REF requer variavel, campo ou elemento de array, sem expressao";
  size_t start=p;
  if(!varToken()){rejectObjectWords();err(accepted);}
  Var v=field(writable(varIdent()));
  if(aggregate(v.ty)&&is("["))err("REF nao aceita elemento de Matrix ou Vector");
  if(v.array()&&!is("["))errAt(start,"REF requer elemento do array. O array inteiro ja e compartilhado");
  Ty actual=address(v);
  if(!is(",")&&!is(")"))err(accepted);
  if(actual!=expected)errAt(start,{"tipos incompativeis: esperado {0}, recebido {1}",{displayType(expected,expectedAt),displayType(actual,v.typeAt)}});
  if(tracked){
   if(v.marks){a.emit({0x4c,0x8d,0x98});a.u32(v.marks);} // r11=rax+marks
   else if(v.dims)elementMark(v,false);
   else if(v.ref){refMark(v);a.emit({0x4d,0x8d,0x9b});a.u32(v.off/8);} // r11+=off/8
   else{
    a.emit({0x49,0x89,0xc3,0x49,0x29,0xeb,0x49,0xc1,0xfb,3}); // r11=(rax-rbp)/8
    a.emit({0x4e,0x8d,0x9c,0x1d});locals.emplace_back(a.b.size(),0);a.u32(0); // r11=rbp+r11+marks
   }
   a.emit({0x41,0x53});
  }else a.emit({0x6a,0});
  a.emit({0x50});
  if(tracked){depth+=words(REF);temps=max(temps,depth);} // the address has no marks of its own
 }
 string signature(const Func& f){
  string s=tyName(f.ty)+"(";
  for(size_t i=0;i<f.args.size();i++)s+=(i?", ":"")+tyName(f.args[i]);
  return s+")";
 }
 // Two FBACK types with the same signature are interchangeable. A type only
 // refers to earlier ones, so the recursion ends.
 bool sameSignature(const Func& x,const Func& y){
  return x.ty==y.ty&&x.args.size()==y.args.size()&&equal(x.args.begin(),x.args.end(),y.args.begin(),[&](Ty a,Ty b){
   return a==b||(isFback(a)&&isFback(b)&&sameSignature(fbacks[a-FBACK].sign,fbacks[b-FBACK].sign));});
 }
 // The name of a function of the program, or a parameter passed on.
 void pushFunction(Ty expected,vector<int>& roots){pushFunction(roots,fbacks[expected-FBACK].sign,"FBACK "+tyName(expected));}
 void pushFunction(vector<int>& roots,const Func& want,const string& kind){
  const char* accepted="FBACK requer nome de funcao do programa ou parametro FBACK, sem parenteses";
  size_t start=p;
  const Func* f=nullptr;
  Var v{0,I};
  if(classAccess()){
   Ty owner=type();need(".");
   size_t at=p;string name=ident("Fcc_");
   string key=overload(record(owner).name+"."+name,want.args.size());
   auto it=methodNames.find(key);
   if(it==methodNames.end()||!methods[it->second].shared)errAt(start,accepted);
   checkAccess(owner,methods[it->second].access,name,at);
   f=&funcs.at(key);
  }else if(varToken()){
   if(const size_t at=methodAhead()){
    Var receiver=field(variable(varIdent()));
    string name=t[at].s;
    if(!isClass(receiver.ty)||p+1!=at||t[at+1].s=="(")
     classErrAt(at,{"FBACK requer metodo sem parenteses: {0}",{name}});
    auto target=findMethod(receiver.ty,name,at,want.args.size());
    if(!target)classErrAt(at,{"metodo inexistente em {0}: {1}",{record(receiver.ty).name,name}});
    Func sign=*target;
    sign.args.erase(sign.args.begin());
    sign.method=false;
    if(!sameSignature(sign,want))errAt(at,{"assinatura incompativel com {0}: esperado {1}, recebido {2}",{kind,signature(want),signature(sign)}});
    p=at+1;
    loadSlot(receiver);
    int ok=a.label();
    a.test();a.jnz(ok);strlit(name);rdi();rt(AK_METHOD_NULL);a.mark(ok);
    // FBACK cannot escape. Keep [entry, receiver] in the caller's GC-scanned
    // frame. Complement its address to distinguish it from user code pointers.
    int pair=reserve(2);
    a.store(pair+8);
    roots.push_back(pair+8);
    if(target->slot>=0){
     a.emit({0x48,0x89,0xc1});virtualEntry(*target);
     a.emit({0x4c,0x89,0xd8});
    }else{a.emit({0x48,0x8d,0x05});a.rel(tracked?variant(target->label):target->label);}
    a.store(pair);
    a.emit({0x48,0x8d,0x85});a.u32(pair);
    a.emit({0x48,0xf7,0xd0,0x50});
    clean();if(tracked)++depth;
    return;
   }
   v=variable(varIdent());
   if(isFback(v.ty))f=&fbacks[v.ty-FBACK].sign;
  }else if(!t[p].literal&&t[p].s!="Fcc_MAIN"){
   f=findFunction(p);
   if(f)p=functionRefEnd(p)+1;
  }
  if(!f||(!is(",")&&!is(")")))errAt(start,accepted);
  if(!sameSignature(*f,want))errAt(start,{"assinatura incompativel com {0}: esperado {1}, recebido {2}",{kind,signature(want),signature(*f)}});
  clean();
  if(isFback(v.ty)){a.emit({0xff,0xb5});a.u32(v.off);} // push [rbp+off]
  else{a.emit({0x48,0x8d,0x05});a.rel(tracked?variant(f->label):f->label);a.emit({0x50});} // lea rax,[function]
  if(tracked)++depth;
 }
 // Drop only receivers created by this call. Forwarded callbacks belong
 // to an outer frame and can be invoked repeatedly until its call returns.
 void releaseReceivers(const vector<int>& roots){
  for(int off:roots){a.emit({0x48,0xc7,0x85});a.u32(off);a.u32(0);}
 }
 static Ty libraryType(char letter){
  static const string letters="I-DSHNMVCBQbycv";
  size_t at=letters.find(letter);
  if(at!=string::npos)return Ty(at);
  for(at=0;opaqueTypes().at(at).letter!=letter;)++at;
  return Ty(OPAQUE+at);
 }
 // Functions that a library can call. The letters are those of libs.def.
 static const Func* libraryCallback(char letter){
  static const map<char,Func> kinds={{'1',{-1,D,{D},0,{}}},{'2',{-1,D,{D,D},0,{}}},{'3',{-1,D,{V},0,{}}},{'4',{-1,V,{V},0,{}}},{'5',{-1,V,{D,V},0,{}}},{'6',{-1,BOOL,{},0,{}}}};
  auto found=kinds.find(letter);
  return found==kinds.end()?nullptr:&found->second;
 }
 bool usesNative=false; // some library needs the dynamic runtime
 // The new functions of AKFILE and AKMATH do not reserve their names: a
 // program written before them may have its own.
 static bool grown(const LibraryFunction& f){return !strcmp(f.lib,"AKFILE")||!strcmp(f.lib,"AKMATH");}
 bool tableEnabled(const string& s){
  const LibraryFunction* f=tableFunction(s);
  return f&&(imports.count(f->lib)||(files&&!strcmp(f->lib,"AKFILE"))||(math&&!strcmp(f->lib,"AKMATH")));
 }
 bool tableReserved(const string& s){return tableEnabled(s)&&!grown(*tableFunction(s));}
 // The caller consumes the name and the opening parenthesis. The arguments stay
 // on the stack, the first one at the highest address, and the runtime receives
 // the address of the first and the position in the table.
 Ty tableCall(const LibraryFunction& f){
  const int first=depth;
  int size=0;
  bool opaque=isOpaque(libraryType(*f.ret));
  vector<int> scalars,roots;
  for(const char* arg=f.args;*arg;arg++){
   if(arg!=f.args)need(",");
   if(is("REF"))err("REF na chamada exige parametro REF");
   if(const Func* want=libraryCallback(*arg)){pushFunction(roots,*want,f.name);++size;continue;}
   if(*arg=='i'||*arg=='d'){pushArray(arrayOf(*arg=='i'?I:D,1));size+=descriptor;continue;}
   const Ty want=libraryType(*arg);
   size_t start=p;
   convert(expr(),want,start);
   if(aggregate(want))checked(want);
   else if(isOpaque(want))opaque=true;
   a.emit({0x50});++size;
   if(tracked)scalars.push_back(depth++);
  }
  need(")");
  if(tracked){ // the result depends on every scalar argument
   a.emit({0x31,0xd2});
   for(int slot:scalars){a.emit({0x0a,0x95});tagOffset(slot);} // or dl,[rbp+slot]
   depth=first;putTag();
   if(opaque)guard(); // an object of a library does not keep marks
  }
  a.emit({0x48,0x8d,0xbc,0x24});a.u32(8*(size-1)); // rdi = first argument
  arg(6,f.index);
  if(f.native){usesNative=true;numericRt(AK_NATIVE_LIB,AK_NATIVE_LIB_TAGGED);}
  else numericRt(AK_LIB,AK_LIB_TAGGED);
  if(size){a.emit({0x48,0x81,0xc4});a.u32(8*size);}
  releaseReceivers(roots);
  return libraryType(*f.ret);
 }
 // The caller consumes the name of the parameter.
 Ty fbackCall(const Var& v){
  if(!take("("))errAt(p-1,{"parametro FBACK so pode ser chamado ou repassado: {0}",{t[p-1].s}});
  const Func& f=fbacks[v.ty-FBACK].sign;
  userCall(f,v.off);
  return f.ty;
 }
 // slot is the offset of the FBACK parameter to call, or zero for f itself.
 void callFunction(const Func& f,int slot){
  if(slot){
   int plain=a.label(),done=a.label();
   a.load(slot);a.test();a.emit({0x0f,0x89});a.rel(plain); // jns
   a.emit({0x48,0xf7,0xd0,0xff,0x10,0x48,0x83,0xc4,8}); // call [~slot], discard extra word
   a.jmp(done);a.mark(plain);
   if(tracked)a.emit({0x49,0xff,0xc2}); // skip receiver mark
   a.emit({0xff,0xd0});a.mark(done);
  }
  else a.call(tracked?variant(f.label):f.label);
 }
 // Two words of 4 bytes for each method, going back from the descriptor: the
 // distance from the end of the word to the normal entry, and to the tracked
 // one. The object is the first argument, size words above the top.
 void virtualEntry(const Func& f){
  const int at=-8*(f.slot+1)+4*tracked;
  if(tracked)for(size_t i=0;i<classes.size();i++)if(!classes[i].contract&&derives(Ty(CLASS+i),f.args[0])){
   const Func& version=funcs.at(methods[classes[i].table[f.slot]].name);
   if(!version.abstract)variant(version.label);
  }

  a.emit({0x48,0x8b,0x09});                      // rcx=descriptor
  a.emit({0x4c,0x63,0x99});a.u32(at);            // r11=distance
  a.emit({0x4d,0x8d,0x9c,0x0b});a.u32(at+4);     // r11=entry
 }
 void callVirtual(const Func& f,int size){
  a.emit({0x48,0x8b,0x8c,0x24});a.u32(8*(size-1)); // rcx=object
  virtualEntry(f);
  a.emit({0x41,0xff,0xd3});
 }
 void emitTables(){
  for(auto& table:tables){
   const vector<size_t>& versions=record(table.ty).table;
   for(size_t i=versions.size();i--;){
    if(versions[i]==SIZE_MAX){a.u32(0);a.u32(0);continue;}
    const int label=funcs.at(methods[versions[i]].name).label;
    a.rel(label);
    if(variants.count(label))a.rel(variants.at(label));else a.u32(0);
   }
   a.mark(table.label);
   a.b.insert(a.b.end(),table.text.begin(),table.text.end());
  }
 }
 bool constructing=false; // the function being compiled is a constructor
 // The object of a method is in RAX, already checked.
 // Without arguments in the source, there are no parentheses to read.
 void userCall(const Func& f,int slot=0,bool written=true,bool direct=false){
  const auto call=[&](int size){if(f.slot<0||direct)callFunction(f,slot);else callVirtual(f,size);};
  vector<int> roots;
  int size=0,result=0,hidden=0;
  const size_t first=f.method;
  for(Ty ty:f.args)size+=words(ty);
  if(isStruct(f.ty)){
   if(f.method)a.emit({0x48,0x89,0xc1}); // rcx=rax
   // One result area per call in the source, so nested calls never share it.
   result=reserve(words(f.ty));
   if(tracked){localTags(true,result);a.emit({0x57});++hidden;}
   a.emit({0x48,0x8d,0x85});a.u32(result);a.emit({0x50});++hidden;
   if(f.method)a.emit({0x48,0x89,0xc8}); // rax=rcx
  }
  if(slot){
   int plain=a.label();
   a.load(slot);a.test();a.emit({0x0f,0x89});a.rel(plain);
   a.emit({0x48,0xf7,0xd0,0xff,0x70,8}); // push receiver before explicit arguments
   a.mark(plain);clean();if(tracked)++depth;
  }
  if(f.method){clean();a.emit({0x50});if(tracked)++depth;}
  for(size_t i=first;i<f.args.size();i++){
   if(i>first)need(",");
   if(isRef(f.args[i])){pushReference(Ty(f.args[i]-REF),f.argAt[i]);continue;}
   if(is("REF"))err("REF na chamada exige parametro REF");
   if(isFback(f.args[i])){pushFunction(f.args[i],roots);continue;}
   if(isArray(f.args[i])){pushArray(f.args[i]);continue;}
   size_t pos=p;
   Ty x=expr();
   convert(x,f.args[i],pos,f.argAt[i]);
   if(isStruct(x)){pushStruct(x);continue;}
   a.emit({0x50});
   if(tracked)++depth;
  }
  if(written)need(")");
  if(tracked){
   depth-=size+(slot!=0);
   if(slot||!f.args.empty()||f.ty!=VOID_RETURN){
    a.emit({0x4c,0x8d,0x95});tagOffset(depth);
   }
   call(size);
   if(isStruct(f.ty))clean(); // the marks are in the result area
   else if(f.ty!=VOID_RETURN)putTag();
  }else call(size);
  releaseReceivers(roots);
  if(size+hidden){
   a.emit({0x48,0x81,0xc4});
   a.u32(8*(size+hidden));
  }
  if(isStruct(f.ty)){a.emit({0x48,0x8d,0x85});a.u32(result);}
  if(!is(".")||!functionToken(p+1))objectAccess(f.ty);
  if((isStruct(f.ty)||isLive(f.ty))&&is("."))err("acesso a campo do retorno requer variavel STRUCT");
 }
 // The position of Fcc_NOME in $VR_A.$VR_B.Fcc_NOME, from the variable at
 // hand, or zero.
 size_t methodAhead(){
  if(!varToken())return 0;
  size_t at=afterIndices(p+1);
  while(t[at].s=="."&&!t[at].literal&&!functionToken(at+1)&&t[at+1].s!="<EOF>")at+=2;
  return t[at].s=="."&&!t[at].literal&&functionToken(at+1)?at+1:0;
 }
 // After the path to the object, at the dot. The object is checked before the
 // arguments are evaluated, and stays on the stack during the call.
 Ty chain(Ty ty){
  if(isClass(ty)&&is(".")&&functionToken(p+1)){
   int off=reserve(1);
   a.store(off);
   return methodCall(Var{off,ty});
  }
  return ty;
 }
 Ty methodCall(const Var& v){
  const Level level(*this);
  const bool self=t[p-1].s=="this";
  ++p;
  const string name=t[p].s;
  if(!isClass(v.ty))classErr({"chamada de metodo requer objeto de CLASS, recebido {0}",{v.array()?"array":tyName(v.ty)}});
  const Func* found=findMethod(v.ty,name,p);
  if(!found)classErr({"metodo inexistente em {0}: {1}",{record(v.ty).name,name}});
  ++p;need("(");
  loadSlot(v);
  if(!self){
   int ok=a.label();
   a.test();a.jnz(ok);
   strlit(name);rdi();rt(AK_METHOD_NULL);
   a.mark(ok);
  }
  userCall(*found);
  return chain(found->ty);
 }
 // SUPER.Fcc_NOME(...), after SUPER. Always the version above this CLASS.
 Ty superMethod(){
  const auto self=vars.find("this");
  if(self==vars.end()||!hasBase(self->second.ty))classErrAt(p-1,"SUPER.Fcc_ apenas em CLASS com EXTENDS");
  need(".");
  if(varToken())classErr("SUPER nao da acesso a atributo; use this");
  const Ty base=record(self->second.ty).base;
  const string name=ident("Fcc_");
  const Func* found=findMethod(base,name,p-1);
  if(!found)classErrAt(p-1,{"metodo inexistente em {0}: {1}",{record(base).name,name}});
  if(found->abstract)classErrAt(p-1,{"metodo ABSTRACT nao pode ser chamado com SUPER: {0}",{name}});
  need("(");
  loadSlot(self->second);
  userCall(*found,0,true,true);
  return chain(found->ty);
 }
 bool superAhead(){return is("SUPER")&&is(".",1);}
 // The constructor of the base, on the object of the one being compiled. The
 // nearest base that has one starts those before it.
 size_t superAt=0; // where SUPER(...) is accepted, or zero
 const Func* baseConstructor(size_t count=0){
  Ty base=record(vars.at("this").ty).base;
  return isClass(base)?findConstructor(base,count):nullptr;
 }
 bool derivedConstructor(){return constructing&&hasBase(vars.at("this").ty);}
 void startBase(){
  superAt=0;
  if(!derivedConstructor())return;
  superAt=p;
  if(is("SUPER")&&is("(",1))return;
  const Func* f=baseConstructor();
  if(!f)return;
  if(f->args.size()>1){
   // One in the wrong place or with the wrong spelling explains more.
   const size_t start=p;
   for(;!is("EFcc")&&!is("<EOF>");++p)
    if(is("(",1)&&(t[p-1].literal||t[p-1].s!="NEW")){
     if(is("SUPER"))classErr(superLate);
     if(is("Super")||is("super"))rejectObjectWords();
    }
   p=start;
   missingSuper(vars.at("this").typeAt,vars.at("this").ty);
  }
  loadSlot(vars.at("this"));
  userCall(*f,0,false);
 }
 [[noreturn]] void missingSuper(size_t at,Ty derived){
  Ty base=record(derived).base;
  findConstructor(base);
  classErrAt(at,{"construtor da base {0} exige argumentos: use SUPER(...) no construtor de {1}",{tyName(base),tyName(derived)}});
 }
 void superCall(){
  if(!derivedConstructor())classErr(superOutside);
  if(p!=superAt)classErr(superLate);
  p+=2;
  const Func* f=baseConstructor(arity(p-1));
  if(!f){need(")");return;}
  loadSlot(vars.at("this"));
  userCall(*f);
 }
 // An attribute is reached only from a variable, as the field of a STRUCT.
 void objectAccess(Ty ty){if(isClass(ty)&&is(".")&&functionToken(p+1))classErr("chamada de metodo requer variavel ou this");if(isClass(ty)&&is("."))classErr("acesso a atributo requer variavel");}
 // NEW Nome(), after NEW. The object is in RAX, with the default of each
 // attribute. While it waits as an operand, the machine stack is its root.
 Ty creation(bool* chained=nullptr){
  const size_t at=p;
  const Ty* known=resolveType();
  if(!known)typeElsewhere();
  if(!known||!isClass(*known))classErr({"NEW requer uma CLASS, recebido {0}",{known?displayType(*known,p):t[p].s}});
  if(record(*known).contract)classErr({"NEW nao aceita INTF: {0}",{record(*known).name}});
  if(record(*known).abstract)classErr({"CLASS ABSTRACT nao aceita NEW: {0}",{record(*known).name}});
  require(p++);
  if(!take("("))classErrAt(at,{"NEW requer parenteses: NEW {0}()",{t[at].s}});
  newInstance(*known);
  Ty owner=*known;
  const Func* constructor=findConstructor(owner,arity(p-1));
  if(!constructor)need(")");
  else{
   a.emit({0x50}); // the result, and a root during the call
   userCall(*constructor);
   a.emit({0x58});
  }
  clean();
  if(is(".")&&functionToken(p+1)){if(chained)*chained=true;return chain(*known);}
  objectAccess(*known);
  return *known;
 }
 // Explicit Tipo(valor). The operand is already in RAX and was evaluated once.
 void construct(Ty dest,Ty source,size_t start){
  auto reject=[&](const string& accepted){
   errAt(start,{"{0} requer {1}, recebido {2}",{tyName(dest),accepted,tyName(source)}});
  };
  bool number=numeric(promoted(source));
  if(dest==CHAR){
   if(source!=I)errAt(start,"Char requer Int");
   rdi();rt(AK_CHAR);
  }else if(dest==BOOL){
   if(!number||source==BOOL)reject("Int, Float, Double ou Byte");
   truth(source);a.boolean(0x95);
  }else if(dest==S){
   if(source==CHAR){rdi();rt(AK_CHAR_STR);}
   else if(number){rdi();arg(6,promoted(source));rt(AK_NUM_STR);}
   else if(isEnum(source))enumName(source);
   else reject("Char, Int, Float, Double, Bool, Byte ou ENUM");
  }else if(source==S){
   rdi();arg(6,dest);rt(AK_STR_NUM);
  }else if(dest==I){
   if(source==I||!(number||source==CHAR||isEnum(source)))reject("Char, Float, Double, Bool, Byte, Str ou ENUM");
   if(number)convert(source,I); // Char and ENUM already hold the ordinal
  }else{
   if(!number)reject("Int, Float, Double, Bool, Byte ou Str");
   convert(source,dest);
  }
 }
 // Names in ordinal order, each one closed by NUL.
 void enumName(Ty ty){
  vector<string> names;
  for(auto& value:enumValues)if(value.second.ty==ty){
   if(names.size()<=size_t(value.second.ordinal))names.resize(value.second.ordinal+1);
   names[value.second.ordinal]=value.first;
  }
  string table;
  for(auto& name:names)table+=name+'\0';
  int l=a.label();a.data.push_back({l,table});
  rdi();a.emit({0x48,0x8d,0x35});a.rel(l); // rsi=table
  rt(AK_ENUM_STR);
 }
 bool classAccess(){return !t[p].literal&&classTypes.count(t[p].s)&&is(".",1);}
 void staticAddress(int i){a.emit({0x48,0xb8});a.address(AK_CLASS_STATICS);a.emit({0x48,0x05});a.u32(8*i);}
 Ty staticMember(bool instruction){
  const Ty owner=type();
  need(".");
  const size_t at=p;
  const string name=t[p].s,key=record(owner).name+"."+name;
  if(functionToken(p)){
   const string choice=overload(key,arity(p+1));
   const auto m=methodNames.find(choice);
   if(m==methodNames.end()||!methods[m->second].shared)classErr({"metodo inexistente em {0}: {1}",{record(owner).name,name}});
   checkAccess(owner,methods[m->second].access,name,at);
   const Func& f=funcs.at(choice);
   if(!instruction&&f.ty==VOID_RETURN)err("chamada Void sem valor: use como instrucao");
   ++p;need("(");userCall(f);return chain(f.ty);
  }
  auto it=classSlots.find(key);
  if(it==classSlots.end()||t[p].literal)classErr({"atributo inexistente em {0}: {1}",{record(owner).name,name}});
  const ClassSlot& slot=it->second;
  checkAccess(owner,slot.access,name,p++);
  if(instruction){
   if(slot.constant)errAt(at,{"CONST nao pode ser alterada: {0}",{name}});
   need("=");size_t start=p;Ty from=expr();convert(from,slot.ty,start);
   a.emit({0x50});staticAddress(slot.index);a.emit({0x59,0x48,0x89,0x08});
   // A store from an ordinary function also clears a previous numerical tag.
   a.emit({0x48,0xb9});a.address(AK_STATIC_TAGS);
   if(tracked){getTag();a.emit({0x88,0x91});a.u32(slot.index);}
   else{a.emit({0xc6,0x81});a.u32(slot.index);a.emit({0});}
  }else{
   staticAddress(slot.index);deref();
   if(tracked){
    a.emit({0x48,0xb9});a.address(AK_STATIC_TAGS);
    a.emit({0x0f,0xb6,0x91});a.u32(slot.index);putTag();
   }
  }
  return slot.ty;
 }
 void initializeStatics(){
  if(classSlots.empty())return;
  a.emit({0x48,0xb8});a.address(AK_STATIC_COUNT);a.emit({0x48,0xc7,0x00});a.u32(classSlots.size());
  for(auto& pair:classSlots){
   const auto& slot=pair.second;
   if(slot.literal==string::npos)continue;
   size_t saved=p;p=slot.literal;
   constantValue(Var{0,slot.ty});
   p=saved;
   a.emit({0x50});staticAddress(slot.index);a.emit({0x59,0x48,0x89,0x08});
  }
 }
 bool statement=false; // the call being compiled is a whole statement
 // The parser is recursive. Without a limit, a source with too many levels of
 // blocks, parentheses, operators or chained calls would exhaust the stack.
 static constexpr int NESTING_LIMIT=256;
 int nesting=0;
 struct Level{
  Compiler& c;
  explicit Level(Compiler& owner):c(owner){if(c.nesting>=NESTING_LIMIT)c.err({"aninhamento acima do limite de {0} niveis",{to_string(NESTING_LIMIT)}});++c.nesting;}
  ~Level(){--c.nesting;}
  Level(const Level&)=delete;Level& operator=(const Level&)=delete;
 };
 Ty primary(){const bool statement=this->statement;this->statement=false;clean();rejectRef();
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
   if(files&&s=="Fcc_READLINE"){size_t exprpos=p;Ty h=expr();convert(h,H,exprpos);a.emit({0x50});need(",");thisSpelling();auto v=field(writable(is("this")?varIdent():ident("$VR_")));if(v.ty!=S||v.count)err("READLINE requer variavel Str");address(v);need(")");rsi();a.emit({0x5f});rt(AK_READLINE);return I;}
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
 Ty checkedType(Ty source){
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
 Ty power(){Ty x=primary();while(is("is")||is("as"))x=checkedType(x);if(take("^")){a.emit({0x50});if(tracked)++depth;Ty y=unary();merge();return binary("^",x,y);}return x;}
 void negate(Ty x){if(x==I){rdi();rt(AK_INEG);}else{a.emit({0x48,0xb9});a.u64(1ULL<<63);a.emit({0x48,0x31,0xc8});}}
 // One literal of the declared type, with an optional sign for numbers. An Int
 // literal also initializes Float and Double. Leaves the value in RAX.
 void constantValue(const Var& v){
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
 void constantDeclaration(){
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
 Ty unary(){const Level level(*this);if(take("-")){Ty x=promoted(unary());if(!numeric(x))err("operador unario requer numero");negate(x);return x;}if(take("+")){Ty x=promoted(unary());if(!numeric(x))err("operador unario requer numero");return x;}if(take("!")){Ty x=unary();truth(x);a.boolean(0x94);return BOOL;}return power();}
 Ty binary(const string& op,Ty l,Ty r){l=promoted(l);r=promoted(r);bool cmp=op=="=="||op=="!="||op=="<"||op=="<="||op==">"||op==">=";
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
 Ty mul(){Ty x=unary();while(is("*")||is("/")||is("%")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=unary();merge();x=binary(op,x,y);}return x;}
 Ty add(){Ty x=mul();while(is("+")||is("-")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=mul();merge();x=binary(op,x,y);}return x;}
 Ty cmp(){Ty x=add();while(is("<")||is("<=")||is(">")||is(">=")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=add();merge();x=binary(op,x,y);}return x;}
 Ty eq(){Ty x=cmp();while(is("==")||is("!=")){string op=t[p++].s;a.emit({0x50});if(tracked)++depth;Ty y=cmp();merge();x=binary(op,x,y);}return x;}
 Ty land(){Ty x=eq();while(take("&&")){int no=a.label(),end=a.label();guard();truth(x);a.jz(no);Ty y=eq();truth(y);a.boolean(0x95);a.jmp(end);a.mark(no);a.imm(0);a.mark(end);x=BOOL;}return x;}
 Ty expr(){Ty x=land();while(take("||")){int rhs=a.label(),end=a.label();guard();truth(x);a.jz(rhs);a.imm(1);a.jmp(end);a.mark(rhs);Ty y=land();truth(y);a.boolean(0x95);a.mark(end);x=BOOL;}return x;}
 int dimension(){string n=t[p].s;if(t[p].literal||n.empty()||n.find_first_not_of("0123456789")!=string::npos||n.size()>5)err("dimensao deve ser inteiro constante");int k=stoi(n);if(k<1||k>8192)err("dimensao entre 1 e 8192");p++;need("]");return k;}
 void matinit(Var v,int r,int c){arg(7,r);arg(6,c);rt(AK_MATNEW);a.store(v.off);
  if(!take("="))return;need("{");int row=0,col=0;
  auto element=[&](int i,int j){a.load(v.off);rdi();arg(6,i);arg(2,j);rt(AK_MATADDR);a.emit({0x50});size_t exprpos=p;Ty x=expr();convert(x,D,exprpos);writeValue(true,v);};
  if(v.ty==V){if(!is("}")){do{if(row>=r)err("inicializadores excedem dimensao");element(row++,0);}while(take(","));}}
  else if(!is("}")){do{if(row>=r)err("inicializadores excedem linhas");need("{");col=0;if(!is("}")){do{if(col>=c)err("inicializadores excedem colunas");element(row,col++);}while(take(","));}need("}");row++;}while(take(","));}need("}");}
 void compoundAssignment(const Var& v,bool cell,bool decl,bool forInit){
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
 int64_t literalSize(){
  const Token& token=t[p];
  if(token.literal||!is("]",1)||!isdigit((unsigned char)token.s[0]))return -1;
  if(token.radixValue>=0)return token.radixValue;
  int64_t value;
  const char* end=token.s.data()+token.s.size();
  auto result=from_chars(token.s.data(),end,value);
  return result.ec==errc()&&result.ptr==end?value:-1;
 }
 // Leaves the size on the native stack.
 int64_t arraySize(){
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
 void arrayDeclaration(const string& s,Ty ty,size_t declAt){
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
 // Comma-separated declarations are limited to local scalar values, not
 // arrays, matrices, records, file/connection handles or FOR clauses.
 bool scalarDeclarator(Ty ty){return ty<=S||(ty>=C&&ty<=CHAR)||isEnum(ty);}
 void assignment(bool forInit=false,bool allowMultiple=false){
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
   Var v=decl?declare(s,ty,0,declAt):field(writable(s));bool cell=aggregate(v.ty)&&is("[");v.ty=address(v);a.emit({0x50});
   if(!t[p].literal && compoundToken(t[p].s)){compoundAssignment(v,cell,decl,forInit);return;}
   if(take("=")){size_t exprpos=p;Ty x=expr();convert(x,v.ty,exprpos,v.typeAt);if(isStruct(v.ty))storeStruct(v);else writeValue(cell,v);}else if(!decl&&(is("++")||is("--"))){if(!numeric(v.ty))err("incremento requer numero");string op=t[p++].s;readValue(cell,v);a.emit({0x50});a.imm(1);binary(op=="++"?"+":"-",v.ty,I);writeValue(cell,v);}else if(decl&&isStruct(v.ty))clearStruct(v);else if(decl){if(isLive(v.ty))newInstance(v.ty);else a.imm(0);clean();writeValue(cell,v);}else err("atribuicao esperada");
   // Finish this initializer before declaring the next name. Reuse the
   // original type token so aliases and their diagnostics stay identical.
   if(!allowMultiple||!decl||!is(",")||!scalarDeclarator(ty))return;
   ++p;
   s=typedIdent(ty);
  }
 }
 // Innermost loop last. SWITCH does not add an entry, so BREAK inside a CASE
 // leaves the enclosing loop. Statements keep the native stack balanced, so a
 // plain jump is enough.
 struct Loop{int next,end;bool jumps=false;};
 vector<Loop> loops;
 bool loopBody(int next,int end,const string& close,bool* jumps=nullptr){
  loops.push_back({next,end});
  bool returns=block(close);
  if(jumps)*jumps=loops.back().jumps;
  loops.pop_back();
  return returns;
 }
 void loopJump(){
  const string name=t[p].s;
  if(loops.empty())err({"{0} fora de laco",{name}});
  ++p;need(";");
  loops.back().jumps=true;
  a.jmp(name=="BREAK"?loops.back().end:loops.back().next);
 }
 bool doLoop(){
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
 void assertion(){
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
 int64_t caseConstant(Ty ty){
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
 bool switchBody(){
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
 bool word(const set<string>& words){return !t[p].literal&&words.count(t[p].s);}
 bool compound(){
  static const set<string> words={"IF","WHILE","FOR","DO","SWITCH"};
  return word(words);
 }
 bool simple(){
  static const set<string> words={"Psh","Scn","ret","BREAK","CONTINUE","CONST","ASSERT"};
  return word(words);
 }
 // Parse unreachable statements too. WHILE and FOR may execute zero times.
 bool sequence(){
  bool returns=false;
  while(!is("::")&&!is("ELSE")&&!is("<EOF>")){
   if(stmt())returns=true;
  }
  return returns;
 }
 bool block(string end){bool returns=sequence();need("::");need(end);return returns;}
 // Each ELSE IF is one more turn, not one more level.
 bool ifbody(int end){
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
 bool reported(const SourceError& e){return any_of(errors.begin(),errors.end(),[&](const SourceError& x){return x.token.module==e.token.module&&x.token.offset==e.token.offset&&x.detail==e.detail;});}
 bool stmt(){if(!recover||compound())return stmtImpl();
  size_t start=p;auto saved=a;auto oldvars=vars;int oldslots=slots;
  try{return stmtImpl();}catch(const SourceError& e){if(!reported(e)){if(errors.size()>=19)throw;errors.push_back(e);}a=std::move(saved);vars=std::move(oldvars);slots=oldslots;
   if(e.detail=="esperado ';'"&&p>start&&t[p].line>t[start].line&&(isType()||varToken()||simple()||compound()))return false;
   p=start;while(!is("<EOF>")&&!is("::")&&!is("ELSE")&&!is(";")){size_t end=functionRefEnd(p);p=end+1;}if(is(";"))p++;if(p==start)throw;return false;
  }}
 void rejectDeclaration(){
  static const set<string> words={"IMPORT","IMPORT_LIB","LIB","DEFINITION","ENUM","STRUCT","LIVE","FBACK","NAMESPACE"};
  if(is("CLASS")||classAhead())classErr({"{0} antes das funcoes",{"CLASS"}});
  if(word(words))err({"{0} antes das funcoes",{is("LIVE")?"LIVE STRUCT":t[p].s}});
 }
 bool stmtImpl(){const Level level(*this);rejectDeclaration();if(!is("WHILE"))point();if(take("IF")){int end=a.label();bool returns=ifbody(end);a.mark(end);return returns;}
  if(is("WHILE")){int start=a.label(),end=a.label();a.mark(start);point();need("WHILE");Ty x=expr();need("::");guard();truth(x);a.jz(end);loopBody(start,end,"EWHILE");a.jmp(start);a.mark(end);return false;}
  if(take("FOR")){assignment(true);need(";");int test=a.label(),inc=a.label(),body=a.label(),end=a.label();a.mark(test);point();Ty x=expr();need(";");guard();truth(x);a.jz(end);a.jmp(body);a.mark(inc);point();assignment();a.jmp(test);need("::");a.mark(body);loopBody(inc,end,"EFOR");a.jmp(inc);a.mark(end);return false;}
  if(take("DO")){need("::");return doLoop();}
  if(take("SWITCH"))return switchBody();
  if(is("BREAK")||is("CONTINUE")){loopJump();return false;}
  if(take("ASSERT")){assertion();return false;}
  if(take("Psh")){need(">>");do{if(take("\\L"))textout("\n");else{Ty x=promoted(expr());if(x==H||x==N)err("Psh nao imprime File ou NULL");if(isClass(x))classErr({"Psh nao imprime objeto de CLASS: {0}",{tyName(x)}});if(x>=ENUM)err({isOpaque(x)?"Psh nao imprime objeto de biblioteca: {0}":isLive(x)?"Psh nao imprime LIVE STRUCT: {0}":isStruct(x)?"Psh nao imprime STRUCT: {0}":"Psh nao imprime ENUM: {0}",{tyName(x)}});rdi();arg(6,x);rt(x==CHAR?AK_CHAR_PRINT:x>=C?AK_ADVPRINT:aggregate(x)?AK_MATPRINT:AK_PRINT);}}while(take(">>"));if(take("\\L"))textout("\n");need(";");return false;}
  if(take("Scn")){need("<<");do{thisSpelling();auto v=field(writable(varIdent()));bool cell=aggregate(v.ty)&&is("[");v.ty=address(v);if(!numeric(v.ty)&&v.ty!=CHAR)err("Scn requer variavel numerica ou Char");
   a.emit({0x50});
   if(v.ty==CHAR)rt(AK_CHAR_INPUT);
   else{arg(7,v.ty);rt(AK_INPUT);}
   clean();writeValue(cell,v);}while(take("<<"));need(";");return false;}
  if(take("ret")){
   if(retTy==VOID_RETURN){
    if(constructing&&!is(";"))classErr({"construtor de CLASS nao tem retorno: {0}",{tyName(vars.at("this").ty)}});
    if(!take(";"))err("ret em Void exige apenas ';'");
   }else{
    if(is(";"))err("ret sem valor requer funcao Void");
    size_t pos=p;
    Ty x=expr();convert(x,retTy,pos,funcs.at(functionName).returnAt);need(";");if(isStruct(x))returnStruct(x);else getTag();
   }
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
  err("instrucao nao suportada");
 }
 Ty returnType(){rejectDeclaration();if(is("CONST"))err("CONST apenas dentro de funcao");return take("Void")?VOID_RETURN:type();}
 // Tipo $VR_NOME, followed by [] or [][] for an array. REF comes before the type.
 pair<string,Ty> parameter(){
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
 string newFunctionName(){
  string s=ident("Fcc_"),first;size_t start=s.find_first_not_of('_',4);
  if(start!=string::npos)first=s.substr(start,s.find('_',start)-start);
  for(char& c:first)c=tolower((unsigned char)c);
  if(first=="fcc"||first=="efcc")errAt(p-1,{"nome de funcao nao pode repetir o prefixo Fcc_: {0}",{s}});
  return s;
 }
 bool libraryFunction(const string& s){
  return (solver&&solverOps.count(s))||(flux&&fluxOps.count(s))||(math&&built.count(s))||(files&&(fb.count(s)||s=="Fcc_READLINE"))||matrixEnabled(s)||sciEnabled(s)||advEnabled(s)||tableReserved(s);
 }
 // A library ends in ::ELIB, any other file in <EOF>.
 bool atEnd(){return is("<EOF>")||(!module->library.empty()&&is("::")&&is("ELIB",1));}
 // The names of an abstract method have no body where they are declared.
 void parameters(vector<Ty>& args,vector<size_t>& argAt,bool abstract=false){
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
 void bindContracts(){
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
 void methodSignatures(){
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
 void signatures(Module& owner){
  const size_t start=p;
  vector<string> scopes;
  string scope;
  while(!atEnd()){
   if(take("NAMESPACE")){
    static const set<string> nsReserved={"STATIC","IMPL","INTF","EINTF"};
    const string& candidate=t[p].s;
    if(!validName()||classWords.count(candidate)||nsReserved.count(candidate)||libraryName(candidate)||tableLibrary(candidate)||candidate=="MATH"||candidate=="FILE")
     err({"nome de {0} invalido ou reservado: {1}",{"NAMESPACE",candidate}});
    if(scopes.size()>=NESTING_LIMIT)err({"aninhamento acima do limite de {0} niveis",{to_string(NESTING_LIMIT)}});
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
 // "symbol" or the C prototype "int symbol(double, int n)", which tells int from
 // int64_t and is checked against the akdLang declaration. Returns the symbol.
 string prototype(const string& text,Ty ty,const vector<Ty>& args,vector<bool>& narrow){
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
 void nativeSignature(const string& name,Ty ty,const vector<Ty>& args,size_t result,const vector<size_t>& argAt){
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
 void loadNatives(){
  int count=0;
  currentLine=0;
  for(Native& n:natives){
   strlit(n.path);rsi();strlit(n.name);rdi();rt(AK_NATIVE_OPEN);
   for(auto& f:n.used){f.second=count++;strlit(f.first);rdi();rt(AK_NATIVE_FUNCTION);}
  }
 }
 // An ordinary akdLang function whose body is one call in the C convention of
 // x86-64. The arguments arrive on the stack, the last one at rbp+16.
 void nativeFunction(const Func& f,size_t start){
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
 void function(){size_t start=p;enter(*t[p].module);temps=depth=0;offsets.clear();locals.clear();
  const auto method=methodAt.find(p);const Method* m=method==methodAt.end()?nullptr:&methods[method->second];
  currentNamespace=m?"":functionScopes.at(start);
  constructing=m&&m->constructor;
  retTy=constructing?VOID_RETURN:returnType();const string s=t[p++].s;functionName=m?m->name:(currentNamespace.empty()?s:currentNamespace+"::"+s);auto& f=funcs.at(functionName);f.defined=true;vars.clear();slots=argWords=0;vector<Var> params;need("(");
  lexicalClass=m?classTypes.at(m->type):I;
  if(m&&!m->shared)params.push_back(declareParameter("this",f.args[0],m->at));
  if(!is(")")){do{auto [name,ty]=parameter();params.push_back(declareParameter(name,ty,f.argAt[params.size()]));}while(take(","));}need(")");if(is("=")){nativeFunction(f,start);return;}need("::");if(!tracked)starts[f.label]=start;a.mark(tracked?variants.at(f.label):f.label);a.emit({0x55,0x48,0x89,0xe5,0x48,0x81,0xec});frame=a.b.size();a.u32(0);a.emit({0x48,0x89,0xe7,0x31,0xc0,0xb9});int zeroCount=a.b.size();a.u32(0);a.emit({0xf3,0x48,0xab});for(Ty ty:f.args)argWords+=words(ty);
  int at=0; // word of the argument, counted from the first one
  for(size_t i=0;i<params.size();at+=words(f.args[i++])){
   int n=words(f.args[i]),from=16+8*(argWords-at-n);
   if(params[i].ref||isStruct(params[i].ty)||params[i].dims){
    a.emit({0x48,0x8d,0xb5});a.u32(from);a.emit({0x48,0x8d,0xbd});a.u32(params[i].ref?params[i].ref:params[i].off);copyWords(n);
    if(tracked&&!params[i].dims&&!params[i].ref){a.emit({0x49,0x8d,0xb2});a.u32(at);localTags(true,params[i].off);copyBytes(n);} // rsi=R10+at
    continue;
   }
   a.load(from);a.store(params[i].off);
   if(tracked){
    a.emit({0x41,0x8a,0x92});a.u32(at); // dl = R10[at]
    a.emit({0x48,0x8d,0x8d});a.u32(params[i].off);localTag(true);
   }}
  const size_t body=p;
  try{startBase();}catch(const SourceError& e){if(!recover||errors.size()>=19)throw;errors.push_back(e);p=body;}
  bool returns=block("EFcc");
  if((retTy==BOOL||retTy==BYTE||retTy==CHAR||retTy>=ENUM)&&!returns)errAt(start,{"retorno {0} obrigatorio em todos os caminhos",{displayType(retTy,start)}});
  if(retTy!=VOID_RETURN){a.imm(0);if(tracked)a.emit({0x31,0xd2});}
  a.emit({0xc9,0xc3});int bytes=(slots*8+15)&~15;finishFrame(bytes);a.patch(frame,bytes);a.patch(zeroCount,bytes/8);rarePaths();}
 // LIB Nome :: declarations and functions ::ELIB. The names of libraries are
 // apart from those of types, but unique in the program.
 void library(Module& m){
  static const set<string> native={"MATH","AKMATH","FILE","AKFILE","AKTRIX","AKSOLVER","AKFLUX","AKSTAT","AKRAND","AKPROB","AKCOMPLEX","AKMAG"};
  if(!validName()||native.count(t[p].s)||tableLibrary(t[p].s))err({"nome de LIB invalido ou reservado: {0}",{t[p].s}});
  for(auto& other:modules)if(other.library==t[p].s)
   err({"LIB repetida: {0} em {1} e {2}",{t[p].s,place(other.libraryAt),place(p)}});
  m.libraryAt=p;m.library=t[p++].s;
  need("::");
 }
 // CALL_LIB, IMPORT and IMPORT_LIB, in any order. An imported file is read here, so the
 // files end up in order with every one after those that it imports.
 void header(Module& m){
  loading.push_back(&m);
  for(;;){
   if(take("CALL_LIB")){
    imports.insert(t[p].s);if(take("MATH")||take("AKMATH"))math=true;else if(take("FILE")||take("AKFILE"))files=true;else if(take("AKTRIX"))trix=true;else if(take("AKSOLVER"))solver=true;else if(take("AKFLUX"))flux=true;else if(take("AKSTAT"))statlib=true;else if(take("AKRAND"))randlib=true;else if(take("AKPROB"))problib=true;else if(take("AKCOMPLEX"))complexlib=true;else if(take("AKMAG"))maglib=true;else if(!t[p].literal&&tableLibrary(t[p].s))++p;else err("biblioteca desconhecida");
    need(";");
   }else if(is("IMPORT")||is("IMPORT_LIB"))importFile(m);
   else break;
  }
  if(take("LIB"))library(m);
  loading.pop_back();
  m.libs=*this;m.body=p;
  order.push_back(&m);
 }
 // The functions that a compiled library offers, read without loading it.
 static void exportedFunctions(const string& file,set<string>& names){
  auto get=[&](uint64_t at,auto& value){
   if(at>file.size()||file.size()-at<sizeof value)return false;
   memcpy(&value,file.data()+at,sizeof value);return true;
  };
  Elf64_Ehdr h;
  if(!get(0,h)||memcmp(h.e_ident,ELFMAG,SELFMAG)||h.e_ident[EI_CLASS]!=ELFCLASS64||h.e_machine!=EM_X86_64||h.e_type!=ET_DYN)return;
  for(int i=0;i<h.e_shnum;i++){
   Elf64_Shdr table,text;Elf64_Sym symbol;
   if(!get(h.e_shoff+uint64_t(i)*sizeof table,table)||table.sh_type!=SHT_DYNSYM)continue;
   if(!get(h.e_shoff+uint64_t(table.sh_link)*sizeof text,text))continue;
   for(uint64_t at=0;at+sizeof symbol<=table.sh_size&&get(table.sh_offset+at,symbol);at+=sizeof symbol){
    const int type=ELF64_ST_TYPE(symbol.st_info);
    const uint64_t name=text.sh_offset+symbol.st_name;
    if(symbol.st_shndx!=SHN_UNDEF&&(type==STT_FUNC||type==STT_GNU_IFUNC)&&name<file.size())
     names.insert(file.substr(name,file.find('\0',name)-name));
   }
  }
 }
 void importNative(Module& from,size_t at){
  const string written=t[at].s;
  Native n;
  const filesystem::path path=(filesystem::path(from.path).parent_path()/written).lexically_normal();
  n.path=path.string();n.name=path.filename().string();
  error_code ec;
  n.file=filesystem::canonical(path,ec);
  if(ec==errc::no_such_file_or_directory)errAt(at,{"biblioteca compilada inexistente: {0}",{written}});
  if(from.natives.empty())from.nativeAt=at;
  for(size_t i=0;i<natives.size();i++){
   if(natives[i].file==n.file){from.natives.insert(i);return;}
   // Both would be looked up by the same name beside the executable.
   if(natives[i].name==n.name)errAt(at,{"bibliotecas compiladas com o mesmo nome: {0} e {1}",{natives[i].path,n.path}});
  }
  ifstream input;
  if(!ec&&filesystem::is_regular_file(n.file,ec))input.open(n.file,ios::binary);
  if(!input.is_open())errAt(at,{"biblioteca compilada ilegivel: {0}",{written}});
  exportedFunctions(string((istreambuf_iterator<char>(input)),{}),n.exported);
  if(n.exported.empty())errAt(at,{"biblioteca compilada invalida ou sem funcoes para Linux x86-64: {0}",{written}});
  from.natives.insert(natives.size());
  natives.push_back(n);
 }
 void importFile(Module& from){
  const string command=t[p++].s;
  const bool library=command=="IMPORT_LIB";
  size_t at=p;
  const string written=t[p].s;
  if(!t[p].literal||t[p].scalar>=0||written.empty()||filesystem::path(written).is_absolute())err({"{0} requer caminho relativo entre aspas",{command}});
  ++p;need(";");
  const string name=filesystem::path(written).filename().string();
  if(filesystem::path(name).extension()==".so"||name.find(".so.")!=string::npos){
   if(!library)errAt(at,{"biblioteca compilada: use IMPORT_LIB \"{0}\" em um arquivo com LIB",{written}});
   importNative(from,at);
   return;
  }
  // Each command has its own kind of file.
  auto check=[&](const Module& m){
   // A misplaced LIB or ELIB has a better message of its own, further on.
   auto misplaced=[&](const Token& x){return x.module==&m&&!x.literal&&(x.s=="LIB"||x.s=="ELIB");};
   if(library&&m.library.empty()&&none_of(t.begin(),t.end(),misplaced))errAt(at,{"arquivo sem LIB: use IMPORT \"{0}\"",{written}});
   if(!library&&!m.library.empty())errAt(at,{"arquivo com LIB {0}: use IMPORT_LIB \"{1}\"",{m.library,written}});
  };
  error_code ec;
  const auto file=filesystem::canonical(filesystem::path(from.path).parent_path()/written,ec);
  if(ec==errc::no_such_file_or_directory)errAt(at,{"arquivo importado inexistente: {0}",{written}});
  ifstream input;
  if(!ec&&filesystem::is_regular_file(file,ec))input.open(file,ios::binary);
  if(!input.is_open())errAt(at,{"arquivo importado ilegivel: {0}",{written}});
  if(filesystem::path(name).extension()!=".akdl")errAt(at,{"arquivo fonte deve usar a extensao .akdl: {0}",{written}});
  auto known=find_if(modules.begin(),modules.end(),[&](const Module& m){return m.path==file.string();});
  auto open=find_if(loading.begin(),loading.end(),[&](const Module* m){return m->path==file.string();});
  if(open!=loading.end()){
   string chain;
   for(auto m=open;m!=loading.end();++m)chain+=relative(**m,modules.front())+" -> ";
   errAt(at,{"importacao circular: {0}{1}",{chain,relative(**open,modules.front())}});
  }
  if(known!=modules.end()){check(*known);from.direct.emplace(&*known,at);return;}
  Module& m=modules.emplace_back();
  m.path=file.string();m.imported=true;
  from.direct.emplace(&m,at);
  const size_t next=p;
  const Libraries mine=*this;
  static_cast<Libraries&>(*this)={};
  p=t.size();
  append(m,string((istreambuf_iterator<char>(input)),{}));
  header(m);
  static_cast<Libraries&>(*this)=mine;
  p=next;
  check(m);
 }
 // A library must not silently win over an imported declaration.
 void libraryConflicts(){
  for(auto& name:origin){
   auto used=module->direct.find(t[name.second].module);
   if(used!=module->direct.end()&&(libraryName(name.first)||libraryFunction(name.first)))
    errAt(used->second,{"nome importado conflita com CALL_LIB deste arquivo: {0} em {1}",{name.first,place(name.second)}});
  }
 }
 bool dynamic(){return usesNative||!natives.empty();}
 vector<uint8_t> compile(){
  if(!errors.empty())return {};
  header(modules.front());
  if(!errors.empty())return {};
  for(Module* m:order){
   enter(*m);p=m->body;
   libraryConflicts();
   scanInstances();definitions();
   if(m->library.empty()&&!m->natives.empty())errAt(m->nativeAt,"IMPORT_LIB de biblioteca compilada so vale em arquivo com LIB");
   m->functions=p;
   methodSignatures();p=m->functions;
   signatures(*m);
  }
  bindContracts();
  for(const auto& root:namespaceRoots)if(origin.count(root.first))errAt(root.second,{"nome de {0} invalido ou reservado: {1}",{"NAMESPACE",root.first}});
  // A library given on the command line is checked in full, then rejected.
  const Module& main=modules.front();
  const bool program=main.library.empty();
  if(program&&!(editor&&!funcs.count("Fcc_MAIN"))&&(!funcs.count("Fcc_MAIN")||funcs.at("Fcc_MAIN").ty!=I||!funcs.at("Fcc_MAIN").args.empty()))err("Int Fcc_MAIN sem argumentos obrigatoria");
  if(modules.size()>1)for(Module& m:modules){
   m.source=a.label();
   a.data.push_back({m.source,(m.imported?m.path:sourceName)+'\0'});
  }
  if(program&&funcs.count("Fcc_MAIN")){strlit(sourceName);a.emit({0x49,0xba});a.address(AK_SOURCE);a.emit({0x49,0x89,0x02});a.emit({0x49,0xba});a.address(AK_STACK_TOP);a.emit({0x49,0x89,0x22});loadNatives();initializeStatics();a.jmp(funcs.at("Fcc_MAIN").label);}
  for(Module* m:order){enter(*m);for(auto& own:methods)if(t[own.at].module==m&&own.modifier!="ABSTRACT"){p=own.at;function();}for(size_t at:m->functionStarts){p=at;function();}}
  if(!program&&!editor)errAt(main.libraryAt,"LIB nao e um programa: use IMPORT_LIB em um arquivo com Fcc_MAIN");
  // A statement with an error took back the labels of its descriptors.
  if(!errors.empty())return {};
  tracked=true;
  for(size_t i=0;i<pending.size();i++){p=starts.at(pending[i]);function();}
  emitTables();a.finish();if(dynamic())a.nativeRuntime();return a.b;}
};
void elf(const string& out,const vector<uint8_t>& code,bool native){vector<uint8_t> b(runtime_blob,runtime_blob+sizeof(runtime_blob));if(native)b.assign(runtime_native_blob,runtime_native_blob+sizeof(runtime_native_blob));Elf64_Ehdr h;memcpy(&h,b.data(),sizeof h);size_t off=(b.size()+4095)&~size_t(4095);bool found=false;for(int i=0;i<h.e_phnum;i++){size_t pos=h.e_phoff+i*h.e_phentsize;Elf64_Phdr ph;memcpy(&ph,b.data()+pos,sizeof ph);if(ph.p_type==PT_NOTE){ph={};ph.p_type=PT_LOAD;ph.p_flags=PF_R|PF_X;ph.p_offset=off;ph.p_vaddr=ph.p_paddr=0x10000000;ph.p_filesz=ph.p_memsz=code.size();ph.p_align=4096;memcpy(b.data()+pos,&ph,sizeof ph);found=true;break;}}if(!found)throw runtime_error("runtime ELF sem segmento disponivel");b.resize(off);b.insert(b.end(),code.begin(),code.end());ofstream f(out,ios::binary|ios::trunc);if(!f)throw runtime_error("nao foi possivel criar executavel");f.write((const char*)b.data(),b.size());f.close();if(!f||chmod(out.c_str(),0755))throw runtime_error("falha ao gravar ou tornar executavel");}
string jsonstr(const string& s){string o="\"";const char* hex="0123456789abcdef";for(unsigned char c:s){if(c=='"'||c=='\\'){o+='\\';o+=c;}else if(c<32){o+="\\u00";o+=hex[c>>4];o+=hex[c&15];}else o+=c;}return o+'"';}
// The IMPORT of the main file that leads to a module, as a token. There is
// always one: an imported file joins direct before it is read.
const Token* importOf(const Compiler& c,const Module* target){
 auto next=c.modules.front().direct.begin();
 for(set<const Module*> visited;!Compiler::reaches(next->first,target,visited);visited.clear())++next;
 return &c.t[next->second];
}
void printDiag(const SourceError& e,bool structured,const Compiler* c=nullptr){
 const Token* from=c&&e.token.imported()?importOf(*c,e.token.module):nullptr;
 cerr<<Message("akdLang: erro: {0}",{e.what()}).text<<"\n";
 if(!structured)return;
 // message is the reference text, for tools. text is what a person reads.
 cerr<<"AKD_DIAG {\"line\":"<<e.token.line<<",\"offset\":"<<e.token.offset<<",\"length\":"<<e.token.length<<",\"token\":"<<jsonstr(e.token.s)<<",\"message\":"<<jsonstr(e.detail)
     <<(language()>=0?",\"id\":"+jsonstr(e.message.id)+",\"text\":"+jsonstr(e.message.text):"")
     <<(e.token.imported()?",\"file\":"+jsonstr(e.token.module->path):"")
     <<(from?",\"import\":{\"line\":"+to_string(from->line)+",\"offset\":"+to_string(from->offset)+",\"length\":"+to_string(from->length)+"}":"")<<"}\n";
}
struct LibraryNote { const char *name,*text; };
static const LibraryNote libraryNotes[]={
 {"AKASTRO","astronomia: órbitas, coordenadas e distâncias"},{"AKCOMPLEX","números complexos"},{"AKCONVERT","conversões, bases numéricas e bits"},{"AKCRYPTO","hash, HMAC, derivação de chave e AES"},
 {"AKCSV","leitura e escrita de CSV"},{"AKDB","SQLite, PostgreSQL, MySQL, MariaDB, MongoDB e Redis"},{"AKFFT","transformada de Fourier"},{"AKFILE","arquivos e pastas"},{"AKFLUX","derivada, integral e interpolação"},
 {"AKFORMAT","formatação de números, dinheiro e texto"},{"AKGEOMATH","geometria, coordenadas e rotações"},{"AKJSON","leitura, escrita e edição de JSON"},{"AKMAG","inteiros e frações exatos"},{"AKMATH","funções matemáticas elementares"},
 {"AKNET","TCP, UDP, DNS, HTTP e HTTPS"},{"AKODE","equações diferenciais ordinárias"},{"AKOPT","otimização"},{"AKPHYS","fórmulas e constantes físicas"},{"AKPIXEL","processamento de imagens"},{"AKPROB","probabilidade e combinatória"},
 {"AKQUALY","testes e relatorios de qualidade"},{"AKRAND","números aleatórios"},{"AKREGEX","expressões regulares"},{"AKSIGNAL","sinais, janelas e filtros"},{"AKSOLVER","raízes e sistemas de equações"},{"AKSTAT","estatística"},{"AKSTR","texto Unicode e listas de texto"},
 {"AKSYS","informações do sistema e do processo"},{"AKTIME","datas, horas e fusos"},{"AKTRIX","matrizes e vetores"},{"AKUNIT","unidades de medida"}};
static string say(const char* format,const Arguments& args=Arguments()){return Message(format,args).text;}
static int failed(const string& why,int status=1){cerr<<say("akdLang: erro: {0}",{why})<<"\n";return status;}
static int usage(){
 cerr<<say("Uso: akdlang arquivo.akdl -o executavel | akdlang exec arquivo.akdl | akdlang --check arquivo.akdl | akdlang --debug arquivo.akdl -o executavel | akdlang --help")<<"\n";
 return 2;
}
static int unknownLanguage(const string& asked){
 string codes;
 for(auto code:language_codes)codes+=string(" ")+code;
 cerr<<say("akdLang: erro: {0}",{say("idioma desconhecido: {0}; aceitos:{1}",{asked,codes})})<<"\n";
 return 2;
}
static int help(){
 const pair<const char*,const char*> lines[]={
  {"akdlang prog.akdl [-o prog]","compila e grava o executável"},
  {"akdlang exec prog.akdl [...]","compila e executa, sem deixar arquivos"},
  {"akdlang --check prog.akdl","verifica até o primeiro erro, sem gravar"},
  {"akdlang --check-all prog.akdl","verifica e mostra até 20 erros"},
  {"akdlang --check-editor prog.akdl","o mesmo, com o texto na entrada padrão"},
  {"akdlang --debug prog.akdl -o prog","compila para o depurador do VS Code"},
  {"akdlang --libs","lista as bibliotecas"},
  {"akdlang --version","mostra a versão"},
  {"akdlang --help","mostra esta ajuda"},
  {"akdlang config set language pt-BR","guarda o idioma das mensagens"},
  {"akdlang config get language","mostra o idioma guardado"},
  {"akdlang config reset language","volta ao idioma da instalação"},
  {"akdlang --lang pt-BR ...","usa o idioma só neste comando"}};
 cout<<"akdLang SE " AKDLANG_VERSION "\n\n"<<say("Comandos:")<<"\n";
 for(auto& [command,text]:lines)cout<<"  "<<command<<string(38-strlen(command),' ')<<say(text)<<"\n";
 cout<<"\n"<<say("Idiomas:")<<"\n";
 for(int l=0;l<LANGUAGE_COUNT;l++)cout<<"  "<<language_codes[l]<<"  "<<language_names[l]<<"\n";
 cout<<"\n"<<say("Códigos de saída: 0 sucesso, 1 erro de compilação ou de arquivo, 2 comando inválido.")<<"\n"
     <<say("Com exec, vale o código do programa, ou 128 mais o número do sinal que o encerrou.")<<"\n";
 return 0;
}
static int listLibraries(){
 for(auto& x:libraryNotes)cout<<x.name<<string(12-strlen(x.name),' ')<<say(x.text)<<"\n";
 return 0;
}
// The preference of the user. Other lines of the file stay as they are.
static int configure(const vector<string>& words){
 const string action=words[1];
 if(words.size()!=(action=="set"?4u:3u)||words[2]!="language"||(action!="set"&&action!="get"&&action!="reset"))return usage();
 char path[4096];
 const bool home=language_user_path(path,sizeof path);
 if(action=="get"){
  int l=home?language_file(path):LANGUAGE_UNKNOWN;
  if(l<0)l=language_file(AK_GLOBAL_CONFIG);
  cout<<language_codes[max(l,0)]<<"\n";
  return 0;
 }
 int l=LANGUAGE_UNKNOWN;
 if(action=="set"&&(l=language_parse(words[3].data(),words[3].size()))<0)return unknownLanguage(words[3]);
 if(!home)return failed(say("pasta pessoal desconhecida: defina HOME"));
 string kept,line;
 if(ifstream old(path);old){
  while(getline(old,line))if(line.rfind("language=",0)!=0)kept+=line+"\n";
  if(old.bad())return failed(say("falha ao gravar configuracao: {0}",{path})); // never lose what was there
 }
 if(l>=0)kept+="language="+string(language_codes[l])+"\n";
 const string target=path,fresh=target+"."+to_string(getpid());
 error_code ec;
 if(!filesystem::exists(target,ec)&&l<0)return 0;
 filesystem::create_directories(filesystem::path(target).parent_path(),ec);
 ofstream file(fresh);file<<kept;file.close();
 if(file)filesystem::rename(fresh,target,ec);
 if(!file||ec){filesystem::remove(fresh,ec);return failed(say("falha ao gravar configuracao: {0}",{target}));}
 return 0;
}
enum class Mode { metadata, build, check, checkAll, editor, debug };
// Compiles src. Without out, only verifies.
static bool sourceName(const string& name,const char* extension=".akdl"){return filesystem::path(name).extension()==extension;}
static int badSourceName(const string& name){return failed(say("arquivo fonte deve usar a extensao .akdl: {0}",{name}),2);}
static int compile(const string& src,const string& out,Mode mode){
 const bool editor=mode==Mode::editor,all=editor||mode==Mode::checkAll,debug=mode==Mode::debug,check=all||mode==Mode::check||mode==Mode::metadata;
 string s;
 if(editor)s.assign(istreambuf_iterator<char>(cin),{}); // the text on screen, which may not be saved
 else{ifstream f(src,ios::binary);if(!f)throw runtime_error("nao foi possivel abrir arquivo fonte");s.assign(istreambuf_iterator<char>(f),{});}
 if(!check&&filesystem::absolute(src).lexically_normal()==filesystem::absolute(out).lexically_normal())throw runtime_error("saida igual ao fonte");
 Compiler c(s,all,debug,filesystem::absolute(src).lexically_normal().string());vector<uint8_t> code;c.editor=editor;const Compiler* where=editor?&c:nullptr;
 try{code=c.compile();}catch(const SourceError& e){for(auto& d:c.errors)printDiag(d,check,where);if(c.errors.empty()||c.errors.back().token.offset!=e.token.offset||c.errors.back().detail!=e.detail)printDiag(e,check,where);return 1;}
 if(!c.errors.empty()){for(auto& d:c.errors)printDiag(d,check,where);return 1;}
 if(mode==Mode::metadata)c.metadata();
 if(check)return 0;
 error_code ec;const string target=filesystem::weakly_canonical(out,ec).string();
 for(auto& m:c.modules)if(m.imported&&m.path==target)throw runtime_error("saida igual a arquivo importado");
 for(auto& n:c.natives)if(n.file==target)throw runtime_error("saida igual a arquivo importado");
 elf(out,code,c.dynamic());
 if(debug){
  ofstream map(out+".lines");for(int l:c.debugLines)map<<l<<"\n";map.close();if(!map)throw runtime_error("falha ao gravar mapa de debug");
  ofstream others(out+".modules");for(auto& m:c.moduleLines)others<<m.second<<"\t"<<m.first<<"\n";others.close();if(!others)throw runtime_error("falha ao gravar mapa de debug");
 }
 return 0;
}
static int guarded(const string& src,const string& out,Mode mode){
 if(!sourceName(src))return badSourceName(src);
 const bool check=mode!=Mode::build&&mode!=Mode::debug;
 try{return compile(src,out,mode);}
 catch(const SourceError& e){printDiag(e,check);return 1;}
 catch(const exception& e){return failed(say(e.what()));}
}
static volatile pid_t running;
static void forward(int signal){if(running>0)kill(running,signal);}
// The program is written in a folder of its own, which is always removed.
// Ctrl+C reaches the program directly. A request to end is passed on to it.
static int execute(char** argv,int argc){
 error_code ec;
 string folder=filesystem::temp_directory_path(ec).string();
 if(ec)folder="/tmp";
 folder+="/akdlang-exec-XXXXXX";
 if(!mkdtemp(folder.data()))return failed(say("falha ao criar pasta temporaria"));
 // Nothing here may need memory, which may be what ended.
 struct Cleanup{const string&folder;string program;~Cleanup(){if(!program.empty())unlink(program.c_str());rmdir(folder.c_str());}} cleanup{folder,""};
 sigset_t ending,before;sigemptyset(&ending);
 for(int s:{SIGINT,SIGQUIT,SIGTERM,SIGHUP})sigaddset(&ending,s);
 sigprocmask(SIG_BLOCK,&ending,&before);
 cleanup.program=folder+"/"+filesystem::path(argv[0]).stem().string();
 const string& program=cleanup.program;
 if(int rc=guarded(argv[0],program,Mode::build))return rc;
 cout.flush();
 vector<char*> words(argv,argv+argc);words.push_back(nullptr);
 // It says when the program cannot start, such as in a folder without permission to execute.
 posix_spawnattr_t attributes;posix_spawnattr_init(&attributes);
 posix_spawnattr_setsigmask(&attributes,&before);posix_spawnattr_setflags(&attributes,POSIX_SPAWN_SETSIGMASK);
 pid_t child;
 const int problem=posix_spawn(&child,program.c_str(),nullptr,&attributes,words.data(),environ);
 posix_spawnattr_destroy(&attributes);
 if(problem)return failed(say("falha ao iniciar o programa"));
 running=child;
 struct sigaction action{};
 action.sa_handler=forward;sigaction(SIGTERM,&action,nullptr);sigaction(SIGHUP,&action,nullptr);
 action.sa_handler=SIG_IGN;sigaction(SIGINT,&action,nullptr);sigaction(SIGQUIT,&action,nullptr);
 sigprocmask(SIG_SETMASK,&before,nullptr);
 int status=0;
 while(waitpid(child,&status,0)<0&&errno==EINTR);
 return WIFSIGNALED(status)?128+WTERMSIG(status):WEXITSTATUS(status);
}
static int command(int argc,char** argv){
 // --lang comes first. Programs started from here receive it too.
 if(argc>1&&(!strcmp(argv[1],"--lang")||!strncmp(argv[1],"--lang=",7))){
  const bool joined=argv[1][6]=='=';
  if(!joined&&argc<3)return usage();
  const string asked=joined?argv[1]+7:argv[2];
  const int l=language_parse(asked.data(),asked.size());
  if(l<0)return unknownLanguage(asked);
  setenv("AKDLANG_LANG",language_codes[l],1);
  argv+=joined?1:2;argc-=joined?1:2;
 }
 const vector<string> words(argv+1,argv+argc);
 const size_t n=words.size();
 const string first=n?words[0]:"";
 if(n==1&&first=="--version"){
  const bool colour=isatty(STDOUT_FILENO)&&!getenv("NO_COLOR");
  if(colour)cout<<"\033[1;38;5;93m";
  cout<<"akdLang SE " AKDLANG_VERSION;
  if(colour)cout<<"\033[0m\n\033[38;5;250m";else cout<<"\n";
  cout<<"Standard Edition";
  if(colour)cout<<"\033[0m";
  cout<<"\nAcademic Knowledge Development Language\nTarget: x86_64-linux\n";return 0;
 }
 if(n==1&&(first=="--help"||first=="-h"))return help();
 if(n==1&&first=="--libs")return listLibraries();
 if(n>1&&first=="config")return configure(words);
 if(n>1&&first=="exec"){if(!sourceName(words[1]))return badSourceName(words[1]);return execute(argv+2,argc-2);}
 if(n==2&&first=="--metadata")return guarded(words[1],"",Mode::metadata);
 if(n==2&&first=="--check")return guarded(words[1],"",Mode::check);
 if(n==2&&first=="--check-all")return guarded(words[1],"",Mode::checkAll);
 if(n==2&&first=="--check-editor")return guarded(words[1],"",Mode::editor);
 const bool debug=n==4&&first=="--debug";
 string src,out;
 if(debug&&words[2]=="-o"){src=words[1];out=words[3];}
 else if(n==3&&words[1]=="-o"){src=first;out=words[2];}
 else if(n==1&&sourceName(first)){src=first;out=filesystem::path(first).stem().string();}
 else if(n==1&&sourceName(first,".akd")&&first[0]!='-')return badSourceName(first);
 else return usage();
 const string done=say("akdLang: compilado para {0}",{out}); // before the file exists
 const int rc=guarded(src,out,debug?Mode::debug:Mode::build);
 if(!rc)cout<<done<<"\n";
 return rc;
}
int main(int argc,char** argv){
 try{return command(argc,argv);}
 catch(const exception& e){return failed(say(e.what()));} // the end of the memory
}
