#include "lexer.hpp"
#include "../../char_utf8.h"

vector<Token> lex(const string& src,vector<SourceError>* diagnostics) {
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
