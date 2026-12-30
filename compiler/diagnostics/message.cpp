#include "../compiler.hpp"
#include "../../idioma.h"
#include "../../locales/compilador-mensagens.h"

Message::Message(const char* format,Arguments args):source(fill(format,args)){
  const CatalogMessage* known=catalog_find(compiler_messages,size(compiler_messages),format);
  if(known)id=known->id;
  if(!known||language()<0){text=source;return;}
  // An argument may be a phrase of the compiler, never a name of the program:
  // only phrases have spaces.
  for(size_t i=0;i<args.count;i++)if(args.value[i].find(' ')!=string::npos)
   if(auto phrase=catalog_find(compiler_messages,size(compiler_messages),args.value[i].c_str()))args.value[i]=catalog_text(phrase,language());
  text=fill(catalog_text(known,language()),args);
 }

string jsonstr(const string& s){string o="\"";const char* hex="0123456789abcdef";for(unsigned char c:s){if(c=='"'||c=='\\'){o+='\\';o+=c;}else if(c<32){o+="\\u00";o+=hex[c>>4];o+=hex[c&15];}else o+=c;}return o+'"';}
// The IMPORT of the main file that leads to a module, as a token. There is
// always one: an imported file joins direct before it is read.
const Token* importOf(const Compiler& c,const Module* target){
 auto next=c.modules.front().direct.begin();
 for(set<const Module*> visited;!Compiler::reaches(next->first,target,visited);visited.clear())++next;
 return &c.t[next->second];
}
void printDiag(const SourceError& e,bool structured,const Compiler* c){
 const Token* from=c&&e.token.imported()?importOf(*c,e.token.module):nullptr;
 cerr<<Message("akdLang: erro: {0}",{e.what()}).text<<"\n";
 if(!structured)return;
 // message is the reference text, for tools. text is what a person reads.
 cerr<<"AKD_DIAG {\"line\":"<<e.token.line<<",\"offset\":"<<e.token.offset<<",\"length\":"<<e.token.length<<",\"token\":"<<jsonstr(e.token.s)<<",\"message\":"<<jsonstr(e.detail)
     <<(language()>=0?",\"id\":"+jsonstr(e.message.id)+",\"text\":"+jsonstr(e.message.text):"")
     <<(e.token.imported()?",\"file\":"+jsonstr(e.token.module->path):"")
     <<(from?",\"import\":{\"line\":"+to_string(from->line)+",\"offset\":"+to_string(from->offset)+",\"length\":"+to_string(from->length)+"}":"")<<"}\n";
}
