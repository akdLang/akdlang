/* Language of the messages, shared by the compiler and by the runtime that is
   embedded in every program. The text written in the source code is the
   technical reference: AKDLANG_LANG=C shows it, and the tests check it. The
   translations are in localization/, and localization/generate.py writes them in the
   headers *-mensagens.h. Nothing here changes what a program computes. */
#ifndef AK_IDIOMA_H
#define AK_IDIOMA_H
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
enum { LANGUAGE_UNKNOWN=-2, LANGUAGE_SOURCE=-1, LANGUAGE_COUNT=7 };
static const char*const language_codes[LANGUAGE_COUNT]={"en-US","pt-BR","es-ES","fr-FR","de-DE","ja-JP","zh-CN"};
static const char*const language_names[LANGUAGE_COUNT]={"English","Português (Brasil)","Español","Français","Deutsch","日本語","简体中文"};
typedef struct { const char*source,*id,*text[LANGUAGE_COUNT]; } CatalogMessage;

// Accepts pt-BR and pt_BR, in any case.
static int language_parse(const char*s,size_t n){
 if(n==1&&*s=='C')return LANGUAGE_SOURCE;
 for(int l=0;l<LANGUAGE_COUNT&&n==5;l++){
  size_t i=0;
  while(i<5&&((s[i]|32)==(language_codes[l][i]|32)||(i==2&&s[i]=='_')))i++;
  if(i==5)return l;
 }
 return LANGUAGE_UNKNOWN;
}
// The line language=CODE of a configuration file. No memory is allocated: the
// message being shown may be about the lack of it.
static int language_file(const char*path){
 char b[4096];int fd=open(path,O_RDONLY|O_CLOEXEC|O_NONBLOCK);
 if(fd<0)return LANGUAGE_UNKNOWN;
 ssize_t n=read(fd,b,sizeof b-1);
 close(fd);
 b[n>0?n:0]=0;
 for(char*line=b;*line;){
  size_t size=strcspn(line,"\r\n");
  if(size>9&&!strncmp(line,"language=",9))return language_parse(line+9,size-9);
  line+=size;line+=strspn(line,"\r\n");
 }
 return LANGUAGE_UNKNOWN;
}
// The file of the user, or 0 when there is no home folder.
static int language_user_path(char*path,size_t size){
 const char*home=getenv("XDG_CONFIG_HOME"),*middle="";
 if(!home||*home!='/'){home=getenv("HOME");middle="/.config";}
 if(!home||*home!='/')return 0;
 return (size_t)snprintf(path,size,"%s%s/akdlang/config",home,middle)<size;
}
#ifndef AK_GLOBAL_CONFIG
#define AK_GLOBAL_CONFIG "/etc/akdlang/config"
#endif
// --lang, which reaches programs in AKDLANG_LANG, then the user, then the
// installation, then English. An unknown value is ignored.
static int language_current=LANGUAGE_UNKNOWN;
static int language(void){
 if(language_current!=LANGUAGE_UNKNOWN)return language_current;
 const char*asked=getenv("AKDLANG_LANG");char path[4096];
 int l=asked?language_parse(asked,strlen(asked)):LANGUAGE_UNKNOWN;
 if(l==LANGUAGE_UNKNOWN&&language_user_path(path,sizeof path))l=language_file(path);
 if(l==LANGUAGE_UNKNOWN)l=language_file(AK_GLOBAL_CONFIG);
 return language_current=l==LANGUAGE_UNKNOWN?0:l;
}
// The catalog is in the order of strcmp. A missing translation is in English.
static const CatalogMessage*catalog_find(const CatalogMessage*catalog,size_t count,const char*source){
 size_t low=0,high=count;
 while(low<high){
  size_t middle=(low+high)/2;int order=strcmp(source,catalog[middle].source);
  if(!order)return &catalog[middle];
  if(order<0)high=middle;else low=middle+1;
 }
 return NULL;
}
static const char*catalog_text(const CatalogMessage*m,int l){return m->text[l]?m->text[l]:m->text[0];}
#endif
