/* The choice of the language and the search in the catalogs, without the
   compiler: qa/test-idiomas.py builds it with a global configuration of its own.
   Without arguments: checks the catalogs. With "language": shows the choice. */
#include <inttypes.h>
#include "../language.h"
#include "../localization/compilador-mensagens.h"
#include "../localization/runtime-mensagens.h"
static int failures;
static void check(const char*name,int ok){if(!ok){failures++;printf("FAIL %s\n",name);}}
static size_t catalog(const CatalogMessage*all,size_t count){
 for(size_t i=0;i<count;i++){
  check(all[i].id,catalog_find(all,count,all[i].source)==&all[i]);
  for(int l=0;l<LANGUAGE_COUNT;l++)check(all[i].id,all[i].text[l]&&*all[i].text[l]&&catalog_text(&all[i],l)==all[i].text[l]);
 }
 check("texto desconhecido",!catalog_find(all,count,"")&&!catalog_find(all,count,"zzz")&&!catalog_find(all,count,"akdLang"));
 return count;
}
int main(int argc,char**argv){
 if(argc>1){(void)argv;printf("%d\n",language());return 0;}
 size_t total=catalog(compiler_messages,sizeof compiler_messages/sizeof*compiler_messages)
             +catalog(runtime_messages,sizeof runtime_messages/sizeof*runtime_messages);
 const CatalogMessage partial={"origem","X001",{"english",0,"español",0,0,0,0}};
 check("traducao presente",!strcmp(catalog_text(&partial,2),"español"));
 for(int l=0;l<LANGUAGE_COUNT;l++)if(l!=2)check("falta de traducao usa ingles",!strcmp(catalog_text(&partial,l),"english"));
 const char*valid[]={"en-US","pt_BR","ES-es","fr-FR","de_DE","ja-JP","zh-CN"};
 for(int l=0;l<LANGUAGE_COUNT;l++)check(valid[l],language_parse(valid[l],strlen(valid[l]))==l);
 const char*invalid[]={"","pt","pt-PT","pt-BRA","pt BR","pt-BR ","xx-XX","c","\xff\xff\xff\xff\xff"};
 for(size_t i=0;i<sizeof invalid/sizeof*invalid;i++)check(invalid[i],language_parse(invalid[i],strlen(invalid[i]))==LANGUAGE_UNKNOWN);
 check("texto de referencia",language_parse("C",1)==LANGUAGE_SOURCE);
 printf("%zu\n",total);
 return failures!=0;
}
