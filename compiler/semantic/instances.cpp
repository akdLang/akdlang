#include "../compiler.hpp"

auto Compiler::need(string s) -> void {if(!take(s)){misplacedExtends();if(s==";"&&p>0){Token at=t.at(p),prev=t.at(p-1);at.offset=prev.offset+prev.length;at.length=0;at.line=prev.line;throw SourceError(at,"esperado ';'");}err({"esperado '{0}'",{s}});}}

auto Compiler::ident(string prefix) -> string {misplacedExtends();if(t[p].literal||t[p].s.rfind(prefix,0)!=0||t[p].s.size()==prefix.size()){err({"identificador esperado: {0}",{prefix}});}string s=t[p++].s;for(char c:s.substr(prefix.size()))if(!isalnum((unsigned char)c)&&c!='_')errAt(p-1,"identificador invalido");return s;}

auto Compiler::scanInstances() -> void {
  for(size_t i=p;i+2<t.size()&&t[i+2].module==module;i++)
   if(!t[i].literal&&(t[i].s=="CLASS"||t[i].s=="INTF")&&!t[i+1].literal){
    // classBody() checks the name, and tells the file in its errors.
    if(classNames.emplace(t[i+1].s,Ty(CLASS+classes.size())).second)classes.push_back({t[i+1].s,{}});
   }else if(!t[i].literal&&t[i].s=="LIVE"&&!t[i+1].literal&&t[i+1].s=="STRUCT"&&!t[i+2].literal){
    unique(i+2);
    if(liveNames.emplace(t[i+2].s,Ty(LIVE+lives.size())).second)lives.push_back({t[i+2].s,{}});
   }
 }
