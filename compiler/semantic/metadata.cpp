#include "../compiler.hpp"

// Whether CLASS follows one or more of the words of modifierWords().
auto Compiler::classAhead() -> bool {
  size_t at=p;
  while(!t[at].literal&&modifiers.count(t[at].s))++at;
  return at>p&&!t[at].literal&&t[at].s=="CLASS";
 }

auto Compiler::annotationsAt() -> size_t {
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

auto Compiler::annotate(size_t first,const string& target) -> void {
  for(size_t i=first;i<annotations.size();++i)annotations[i].target=target;
 }

auto Compiler::metadata()const -> void {
  cout<<"[";
  bool comma=false;
  for(const auto& row:annotations){
   cout<<(comma?",":"")<<"{\"target\":"<<jsonstr(row.target)<<",\"name\":"<<jsonstr(row.name)<<",\"line\":"<<row.line<<",\"args\":[";
   for(size_t i=0;i<row.args.size();++i)cout<<(i?",":"")<<row.args[i];
   cout<<"]}";comma=true;
  }
  cout<<"]\n";
 }

auto Compiler::definitions() -> void {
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
