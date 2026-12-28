/* AKSYS: information of the system and of the process. No function starts
   another program or changes the machine. */
static LibError sys_error;
static uint64_t text_of(const char*s){return str_copy(s?s:"",s?strlen(s):0);}
static uint64_t sys_failed(void){lib_error(&sys_error,"%s",strerror(errno));return UINT64_MAX;}
LIB(sys_err){(void)a;return lib_error_text(&sys_error);}
LIB(sys_name){(void)a;struct utsname u;uname(&u);return text_of(u.sysname);}
LIB(sys_version){(void)a;struct utsname u;uname(&u);return text_of(u.release);}
LIB(sys_arch){(void)a;struct utsname u;uname(&u);return text_of(u.machine);}
LIB(sys_host){(void)a;struct utsname u;uname(&u);return text_of(u.nodename);}
LIB(sys_has_env){return getenv(STR(0))!=NULL;}
LIB(sys_env){return text_of(getenv(STR(0)));}
LIB(sys_set_env){const char*n=STR(0);if(!*n||strchr(n,'='))fail("nome de variavel de ambiente invalido");if(setenv(n,STR(1),1)){sys_failed();return 0;}return 1;}
LIB(sys_cwd){(void)a;char*s=getcwd(NULL,0);if(!s)sys_failed();uint64_t r=text_of(s);free(s);return r;}
LIB(sys_chdir){if(chdir(STR(0))){sys_failed();return 0;}return 1;}
LIB(sys_cpus){(void)a;return (uint64_t)sysconf(_SC_NPROCESSORS_ONLN);}
LIB(sys_page){(void)a;return (uint64_t)sysconf(_SC_PAGESIZE);}
static uint64_t proc_number(const char*path,const char*key){
 FILE*f=fopen(path,"r");char b[256];uint64_t v=UINT64_MAX;size_t n=strlen(key);
 if(!f)return sys_failed();
 while(fgets(b,sizeof b,f))if(!strncmp(b,key,n)){v=strtoull(b+n,NULL,10)*1024;break;}
 fclose(f);
 return v;
}
LIB(sys_mem_total){(void)a;return proc_number("/proc/meminfo","MemTotal:");}
LIB(sys_mem_free){(void)a;return proc_number("/proc/meminfo","MemAvailable:");}
LIB(sys_mem_used){(void)a;return proc_number("/proc/self/status","VmRSS:");}
LIB(sys_disk_free){struct statvfs s;if(statvfs(STR(0),&s))return sys_failed();return s.f_bavail*s.f_frsize;}
LIB(sys_uptime){(void)a;struct timespec t;clock_gettime(CLOCK_BOOTTIME,&t);return (uint64_t)t.tv_sec;}
LIB(sys_cpu_time){(void)a;struct timespec t;clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t);return bits((double)t.tv_sec+(double)t.tv_nsec*1e-9);}
LIB(sys_pid){(void)a;return (uint64_t)getpid();}
LIB(sys_parent){(void)a;return (uint64_t)getppid();}
LIB(sys_uid){(void)a;return (uint64_t)getuid();}
LIB(sys_program){(void)a;char b[4096];ssize_t n=readlink("/proc/self/exe",b,sizeof b);if(n<0){sys_failed();n=0;}return str_copy(b,(size_t)n);}
// The arguments come from the kernel, so main has no parameters.
static StrList*sys_arguments(void){
 FILE*f=fopen("/proc/self/cmdline","r");StrList*l=list_new();Text t={0};
 if(!f)fail("argumentos do programa indisponiveis");
 for(int c;(c=fgetc(f))!=EOF;){if(c)text_char(&t,(char)c);else{list_add(l,t.n?t.p:"",t.n);t.n=0;}}
 fclose(f);free(t.p);
 return l;
}
LIB(sys_arg_count){(void)a;size_t n=sys_arguments()->count;return n?n-1:0;}
LIB(sys_arg){StrList*l=sys_arguments();if(l->count<2||A(0)>=l->count-1)fail("argumento do programa fora dos limites");return text_of(l->item[A(0)+1]);}
