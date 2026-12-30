// Memory exhaustion in the compiler. Each source is compiled once to find its
// allocations, and once more for each place of the compiler that depends on
// one of them, with that allocation refused. Every run must stop with the
// reason and code 1, and must not leave an executable. An empty file can stay
// when the memory ends between creating the output and writing it. With --debug
// the maps are written after the executable, which is then complete.
//   test-falhas-compilador JOB...   JOB = MODE:FILE, MODE = o, check, check-all, check-editor or debug
//                                   or command:WORDS, separated by spaces, in any language
// Linked with the instrumented akdlangc.o and -Wl,--wrap=main.
#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <new>
#include <string>
#include <vector>
#include <cerrno>
#include <dlfcn.h>
#include <execinfo.h>
#include <fcntl.h>
#include <spawn.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

extern "C" int __real_main(int,char**);
extern "C" char __executable_start,etext;

static const size_t KEYS=1<<20,PLACES=1<<16;
struct Shared {
 std::atomic<int> job; std::atomic<long> runs,failures;
 std::atomic<uint64_t> seen[KEYS];
};
static Shared* shared;
static uint32_t* places;                 // of the worker: [0] is how many
static bool recording,hidden,refusing;     // refusing: the system does not start the program
static long allocation,refused;

static bool fresh(uint64_t key){
 for(size_t i=key*0x9e3779b97f4a7c15ull>>44;;i=(i+1)%KEYS){
  uint64_t old=0;
  if(shared->seen[i].compare_exchange_strong(old,key))return true;
  if(old==key)return false;
 }
}
// A place is a call of the compiler together with its caller.
static void record(){
 void* frame[64]; hidden=true; int n=backtrace(frame,64); hidden=false;
 bool found=false; uint64_t inner=0;
 for(int i=2;i<n;i++){
  uint64_t at=(uint64_t)frame[i];
  if(at<(uint64_t)&__executable_start||at>=(uint64_t)&etext)continue;
  at-=(uint64_t)&__executable_start;
  if(inner)found|=fresh(inner<<32|at);
  inner=at;
 }
 if(found&&places[0]+1<PLACES)places[++places[0]]=allocation;
}
void* operator new(size_t n){
 if(!hidden){
  ++allocation;
  if(recording)record();
  if(allocation==refused)throw std::bad_alloc();
 }
 void* p=malloc(n?n:1); if(!p)throw std::bad_alloc();
 return p;
}
// Keep the malloc/free replacement pair opaque to GCC 14 allocation diagnostics.
[[gnu::noinline]] void operator delete(void* p)noexcept{free(p);}
[[gnu::noinline]] void operator delete(void* p,size_t)noexcept{free(p);}

extern "C" int posix_spawn(pid_t* child,const char* path,const posix_spawn_file_actions_t* actions,const posix_spawnattr_t* attributes,char* const argv[],char* const env[])noexcept{
 static const auto real=(decltype(&posix_spawn))dlsym(RTLD_NEXT,"posix_spawn");
 return refusing?EACCES:real(child,path,actions,attributes,argv,env);
}
static std::string text(const std::string& path){
 std::string s; char b[4096]; int fd=open(path.c_str(),O_RDONLY); ssize_t n;
 while(fd>=0&&(n=read(fd,b,sizeof b))>0)s.append(b,n);
 if(fd>=0)close(fd);
 return s;
}
static int compile(const std::string& mode,const std::string& file,const std::string& out,long k){
 pid_t child=fork();
 if(!child){
  std::vector<std::string> words={"akdlangc"};
  if(mode=="command"){
   for(size_t at=0,end;at<=file.size();at=end+1){end=std::min(file.find(' ',at),file.size());words.push_back(file.substr(at,end-at));}
   setenv("HOME",(out+".pasta").c_str(),1);unsetenv("XDG_CONFIG_HOME");
  }else{
   if(mode!="o")words.push_back("--"+mode);
   words.push_back(file);
  }
  if(mode=="o"||mode=="debug"){words.push_back("-o");words.push_back(out);}
  std::vector<char*> argv; for(auto& w:words)argv.push_back(&w[0]);
  int count=argv.size(); argv.push_back(nullptr);
  int in=open(mode=="check-editor"?file.c_str():"/dev/null",O_RDONLY),err=open((out+".err").c_str(),O_WRONLY|O_CREAT|O_TRUNC,0600),null=open("/dev/null",O_WRONLY);
  dup2(in,0);dup2(null,1);dup2(err,2);
  allocation=0;refused=k;recording=!k;hidden=false;
  int rc=__real_main(count,argv.data());
  recording=false;refused=0;
  exit(rc);
 }
 int status; waitpid(child,&status,0);
 return WIFEXITED(status)?WEXITSTATUS(status):-WTERMSIG(status);
}
static void worker(int id,int jobs,char** job){
 const std::string here=getcwd(std::string(4096,0).data(),4096);
 const std::string out=here+"/saida"+std::to_string(id);
 for(int j;(j=shared->job++)<jobs;){
  const std::string mode(job[j],strchr(job[j],':')),file=strchr(job[j],':')+1;
  // The prefix is in the language asked, which any failure of --lang itself precedes.
  const std::string reason=mode=="command"?": std::bad_alloc\n":"akdLang: erro: std::bad_alloc\n";
  places[0]=0;unlink(out.c_str());
  const int normal=compile(mode,file,out,0);
  const bool command=mode=="command";
  const std::string saved=out+".pasta/.config/akdlang/config",kept=text(saved);
  if(normal!=0&&normal!=1&&!(command&&normal==2)){printf("FAIL %s codigo %d sem falha simulada\n",job[j],normal);shared->failures++;}
  struct stat whole; const off_t complete=stat(out.c_str(),&whole)?-1:whole.st_size;
  for(uint32_t i=1;i<=places[0];i++){
   unlink(out.c_str());unlink(saved.c_str());
   const int rc=compile(mode,file,out,places[i]);
   const std::string err=text(out+".err"); struct stat st;
   const bool left=!stat(out.c_str(),&st)&&(st.st_size||st.st_mode&0111)&&!(mode=="debug"&&complete==st.st_size);
   shared->runs++;
   // The C++ library reports some of them as an error of the file, or does without.
   if(command&&((!rc&&err.empty())||(rc==1&&err.find(saved)!=err.npos))&&text(saved)==(rc?"":kept))continue;
   // The memory can also end halfway through the diagnostic of an invalid source.
   if(rc!=1||err.size()<reason.size()||err.compare(err.size()-reason.size(),reason.size(),reason)||(!normal&&!command&&err!=reason)||left){
    shared->failures++;
    printf("FAIL %s alocacao %u codigo %d executavel %ld erro <%.300s>\n",job[j],places[i],rc,left?(long)st.st_size:-1,err.c_str());
   }
  }
  fflush(stdout);
 }
}
extern "C" int __wrap_main(int argc,char** argv){
 void* warm[4]; backtrace(warm,4);       // loads the unwinder
 shared=(Shared*)mmap(nullptr,sizeof(Shared),PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);
 if(shared==MAP_FAILED){perror("mmap");return 2;}
 hidden=true;setvbuf(stdout,nullptr,_IOFBF,1<<16);
 // Such as when the temporary folder does not allow execution.
 for(int j=1;j<argc;j++)if(!strncmp(argv[j],"command:exec ",13)){
  refusing=true;const int rc=compile("command",argv[j]+8,"recusado",-1);refusing=false;
  const std::string err=text("recusado.err");
  if(rc!=1||err!="akdLang: erro: falha ao iniciar o programa\n"){shared->failures++;printf("FAIL %s recusado codigo %d erro <%.300s>\n",argv[j],rc,err.c_str());}
 }
 const int workers=sysconf(_SC_NPROCESSORS_ONLN)<4?2:4;
 for(int i=0;i<workers;i++)if(!fork()){
  places=(uint32_t*)mmap(nullptr,PLACES*sizeof*places,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);
  if(places==MAP_FAILED)_exit(2);
  worker(i,argc-1,argv+1);
  fflush(stdout);_exit(0);
 }
 int status,bad=0; while(wait(&status)>0)bad|=status;
 if(bad||shared->failures||!shared->runs){printf("FAIL FALHAS memoria do compilador: %ld de %ld\n",(long)shared->failures,(long)shared->runs);return 1;}
 // The number depends on the C++ library, so it is not part of the identity.
 printf("PASS FALHAS memoria do compilador\n%ld falhas de memoria simuladas\n",(long)shared->runs);
 return 0;
}
