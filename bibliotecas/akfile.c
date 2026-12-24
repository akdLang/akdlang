/* AKFILE beyond the original seven functions. A failure of the system returns
   FALSE, -1 or NULL and Fcc_FILEERR has the reason. */
static LibError file_error;
static uint64_t file_result(int ok){if(!ok)lib_error(&file_error,"%s",strerror(errno));return (uint64_t)(ok!=0);}
static uint64_t file_number(int ok,int64_t v){file_result(ok);return ok?(uint64_t)v:UINT64_MAX;}
LIB(file_err){(void)a;return lib_error_text(&file_error);}
LIB(file_size){struct stat s;int ok=!stat(STR(0),&s);if(ok&&!S_ISREG(s.st_mode)){errno=S_ISDIR(s.st_mode)?EISDIR:EINVAL;ok=0;}return file_number(ok,ok?s.st_size:0);}
LIB(file_time){struct stat s;int ok=!stat(STR(0),&s);return file_number(ok,ok?s.st_mtime:0);}
LIB(file_mode){struct stat s;int ok=!stat(STR(0),&s);return file_number(ok,ok?s.st_mode&07777:0);}
LIB(file_isdir){struct stat s;return !stat(STR(0),&s)&&S_ISDIR(s.st_mode);}
LIB(file_chmod){if(A(1)>0777)fail("permissao entre 0 e 511 (0777 em octal)");return file_result(!chmod(STR(0),(mode_t)A(1)));}
LIB(file_can_read){return file_result(!access(STR(0),R_OK));}
LIB(file_can_write){return file_result(!access(STR(0),W_OK));}
static int copy_file(const char*from,const char*to){
 struct stat s,t;
 int in=open(from,O_RDONLY|O_CLOEXEC);
 if(in<0)return 0;
 int error=0,out=-1;
 if(fstat(in,&s))error=errno;
 else if(!S_ISREG(s.st_mode))error=S_ISDIR(s.st_mode)?EISDIR:EINVAL;
 else if(!stat(to,&t)&&s.st_dev==t.st_dev&&s.st_ino==t.st_ino)error=EINVAL; // the same file
 else if((out=open(to,O_WRONLY|O_CREAT|O_TRUNC|O_CLOEXEC,s.st_mode&0777))<0)error=errno;
 char b[65536];
 while(!error){
  ssize_t n=read(in,b,sizeof b);
  if(n<0){if(errno==EINTR)continue;error=errno;}
  if(n<=0)break;
  for(ssize_t at=0;!error&&at<n;){ssize_t k=write(out,b+at,(size_t)(n-at));if(k<0){if(errno!=EINTR)error=errno;}else at+=k;}
 }
 if(out>=0&&close(out)&&!error)error=errno;
 close(in);
 if(error&&out>=0)unlink(to); // no partial copy
 errno=error;
 return !error;
}
LIB(file_copy){return file_result(copy_file(STR(0),STR(1)));}
LIB(file_rename){return file_result(!rename(STR(0),STR(1)));}
// Also between file systems, where rename is not possible.
LIB(file_move){
 if(!rename(STR(0),STR(1)))return 1;
 if(errno!=EXDEV)return file_result(0);
 return file_result(copy_file(STR(0),STR(1))&&!unlink(STR(0)));
}
LIB(file_mkdir){return file_result(!mkdir(STR(0),0777));}
LIB(file_rmdir){return file_result(!rmdir(STR(0)));}
static int item_compare(const void*x,const void*y){return strcmp(*(char*const*)x,*(char*const*)y);}
LIB(file_list){
 DIR*dir=opendir(STR(0));
 if(!dir){file_result(0);return 0;}
 StrList*l=list_new();struct dirent*e;
 while((errno=0,e=readdir(dir)))if(strcmp(e->d_name,".")&&strcmp(e->d_name,".."))list_add(l,e->d_name,strlen(e->d_name));
 int error=errno;
 closedir(dir);
 if(error){errno=error;file_result(0);return 0;}
 if(l->count)qsort(l->item,l->count,sizeof*l->item,item_compare);
 return (uintptr_t)l;
}
static FILE*stream(uint64_t h){return handles[handle(h)].f;}
LIB(file_open){
 const char*mode=STR(1);int i=0;
 static const char*const modes[]={"r","w","a","r+","w+","a+",NULL};
 while(modes[i]&&strcmp(modes[i],mode))i++;
 if(!modes[i])fail("modo de arquivo: r, w, a, r+, w+ ou a+");
 for(i=0;i<256&&handles[i].f;i++);
 if(i==256){errno=EMFILE;file_result(0);return 0;}
 FILE*f=fopen(STR(0),mode);
 struct stat s;
 if(f&&!fstat(fileno(f),&s)&&S_ISDIR(s.st_mode)){fclose(f);f=NULL;errno=EISDIR;}
 if(!f){file_result(0);return 0;}
 handles[i].f=f;handles[i].id=next_id++;
 return handles[i].id;
}
// Between a read and a write on the same stream, C requires a new position.
LIB(file_read_bytes){
 FILE*f=stream(A(0));const uint64_t*x=ARR(1);uint64_t*v=(uint64_t*)(uintptr_t)x[0],n=ak_array_len(x),i=0;
 fseeko(f,0,SEEK_CUR);clearerr(f);
 for(int c;i<n&&(c=fgetc(f))!=EOF;i++)v[i]=(uint64_t)c;
 if(ferror(f)){file_result(0);return UINT64_MAX;}
 return i;
}
LIB(file_write_bytes){
 FILE*f=stream(A(0));const uint64_t*x=ARR(1);const uint64_t*v=(const uint64_t*)(uintptr_t)x[0];uint64_t n=A(5);
 if(n>ak_array_len(x))fail("quantidade de bytes maior que o array");
 for(uint64_t i=0;i<n;i++)if(v[i]>255)fail("Byte fora do intervalo 0..255");
 fseeko(f,0,SEEK_CUR);
 for(uint64_t i=0;i<n;i++)if(fputc((int)v[i],f)==EOF)return file_number(0,0);
 return file_number(!fflush(f),(int64_t)n);
}
LIB(file_seek){FILE*f=stream(A(0));if(INT(1)<0)fail("posicao de arquivo negativa");return file_result(!fseeko(f,INT(1),SEEK_SET));}
LIB(file_tell){off_t at=ftello(stream(A(0)));return file_number(at>=0,at);}
LIB(file_flush){return file_result(!fflush(stream(A(0))));}
