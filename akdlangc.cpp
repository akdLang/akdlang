// akdLang SE -- standalone x86-64 Linux machine-code compiler.
// Release, sanitizer and coverage builds share this compilation unit.
// The incremental build compiles each implementation separately.
#ifndef AKD_SEPARATE
#include "compiler/backend/calls.cpp"
#include "compiler/backend/conversion.cpp"
#include "compiler/backend/elf.cpp"
#include "compiler/backend/functions.cpp"
#include "compiler/backend/libraries.cpp"
#include "compiler/backend/native.cpp"
#include "compiler/backend/objects.cpp"
#include "compiler/backend/storage.cpp"
#include "compiler/diagnostics/debug.cpp"
#include "compiler/diagnostics/message.cpp"
#include "compiler/frontend/expressions.cpp"
#include "compiler/frontend/lexer.cpp"
#include "compiler/frontend/parser.cpp"
#include "compiler/frontend/errors.cpp"
#include "compiler/frontend/statements.cpp"
#include "compiler/modules/imports.cpp"
#include "compiler/modules/libraries.cpp"
#include "compiler/modules/visibility.cpp"
#include "compiler/pipeline.cpp"
#include "compiler/semantic/declarations.cpp"
#include "compiler/semantic/instances.cpp"
#include "compiler/semantic/lists.cpp"
#include "compiler/semantic/metadata.cpp"
#include "compiler/semantic/resolution.cpp"
#include "compiler/semantic/signatures.cpp"
#include "compiler/semantic/variables.cpp"
#endif

#include "compiler/compiler.hpp"
#include "compiler/backend/elf.hpp"
#include "versao.h"
#include "idioma.h"
#include <spawn.h>
#include <sys/wait.h>
#include <csignal>
#include <sys/stat.h>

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
