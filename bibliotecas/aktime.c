/* AKTIME: an instant is the Int number of seconds since 1970-01-01 UTC,
   without leap seconds. Gregorian calendar, years 1 to 9999. */
#define TIME_MIN (-62135596800LL)
#define TIME_MAX 253402300799LL
static int64_t clock_ns(clockid_t id){
 struct timespec t;
 if(clock_gettime(id,&t))fail("relogio do sistema indisponivel");
 return (int64_t)t.tv_sec*1000000000+t.tv_nsec;
}
LIB(time_now){(void)a;return (uint64_t)(clock_ns(CLOCK_REALTIME)/1000000000);}
LIB(time_now_ms){(void)a;return (uint64_t)(clock_ns(CLOCK_REALTIME)/1000000);}
LIB(time_mono){(void)a;return (uint64_t)clock_ns(CLOCK_MONOTONIC);}
static int leap(int64_t y){return y%4==0&&(y%100||y%400==0);}
static int64_t year_arg(uint64_t v){if(v<1||v>9999)fail("ano entre 1 e 9999");return (int64_t)v;}
static int month_days(int64_t y,int64_t m){static const int days[]={31,28,31,30,31,30,31,31,30,31,30,31};if(m<1||m>12)fail("mes entre 1 e 12");return days[m-1]+(m==2&&leap(y));}
static int64_t instant(uint64_t v){int64_t t=(int64_t)v;if(t<TIME_MIN||t>TIME_MAX)fail("instante fora dos anos 1 a 9999");return t;}
// Days since 1970-01-01.
static int64_t days_from(int64_t y,int64_t m,int64_t day){
 y-=m<=2;
 int64_t era=(y>=0?y:y-399)/400,yoe=y-era*400,doy=(153*(m+(m>2?-3:9))+2)/5+day-1;
 return era*146097+yoe*365+yoe/4-yoe/100+doy-719468;
}
static struct tm parts(uint64_t v,int utc){
 time_t t=(time_t)instant(v);struct tm x;
 if(!(utc?gmtime_r(&t,&x):localtime_r(&t,&x)))fail("data fora do intervalo");
 return x;
}
static int64_t from_fields(int64_t y,int64_t mo,int64_t da,int64_t h,int64_t mi,int64_t s,int utc){
 if(da<1||da>month_days(y,mo))fail("dia invalido para o mes");
 if(h<0||h>23||mi<0||mi>59||s<0||s>59)fail("hora invalida");
 if(utc)return days_from(y,mo,da)*86400+h*3600+mi*60+s;
 struct tm x={.tm_year=(int)y-1900,.tm_mon=(int)mo-1,.tm_mday=(int)da,.tm_hour=(int)h,.tm_min=(int)mi,.tm_sec=(int)s,.tm_isdst=-1};
 struct tm want=x;
 time_t t=mktime(&x);
 // An hour skipped by daylight saving does not exist.
 if(x.tm_hour!=want.tm_hour||x.tm_min!=want.tm_min||x.tm_mday!=want.tm_mday)fail("hora local inexistente");
 return instant((uint64_t)t);
}
LIB(time_utc){return (uint64_t)from_fields(year_arg(A(0)),INT(1),INT(2),INT(3),INT(4),INT(5),1);}
LIB(time_local){return (uint64_t)from_fields(year_arg(A(0)),INT(1),INT(2),INT(3),INT(4),INT(5),0);}
LIB(time_part){
 struct tm x=parts(A(0),A(2)!=0);const char*p=STR(1);
 int64_t v=!strcmp(p,"year")?x.tm_year+1900LL:!strcmp(p,"month")?x.tm_mon+1:!strcmp(p,"day")?x.tm_mday:!strcmp(p,"hour")?x.tm_hour:!strcmp(p,"minute")?x.tm_min:!strcmp(p,"second")?x.tm_sec:!strcmp(p,"weekday")?x.tm_wday:!strcmp(p,"yearday")?x.tm_yday+1:-1;
 if(v<0)fail("parte de data: year, month, day, hour, minute, second, weekday ou yearday");
 return (uint64_t)v;
}
LIB(time_format){
 const char*f=STR(1);struct tm x=parts(A(0),A(2)!=0);Text t={0};
 for(;*f;f++){
  if(*f!='%'){text_char(&t,*f);continue;}
  char b[64];
  switch(*++f){
   case 'Y':snprintf(b,sizeof b,"%04d",x.tm_year+1900);break;
   case 'm':snprintf(b,sizeof b,"%02d",x.tm_mon+1);break;
   case 'd':snprintf(b,sizeof b,"%02d",x.tm_mday);break;
   case 'H':snprintf(b,sizeof b,"%02d",x.tm_hour);break;
   case 'M':snprintf(b,sizeof b,"%02d",x.tm_min);break;
   case 'S':snprintf(b,sizeof b,"%02d",x.tm_sec);break;
   case 'j':snprintf(b,sizeof b,"%03d",x.tm_yday+1);break;
   case 'w':snprintf(b,sizeof b,"%d",x.tm_wday);break;
   case 'z':{long o=x.tm_gmtoff,m=labs(o)/60;snprintf(b,sizeof b,"%c%02ld%02ld",o<0?'-':'+',m/60,m%60);break;}
   case '%':strcpy(b,"%");break;
   default:free(t.p);fail("formato de data aceita %Y %m %d %H %M %S %j %w %z e %%");
  }
  text_str(&t,b);
 }
 return text_done(&t);
}
LIB(time_iso){struct tm x=parts(A(0),1);char b[64];snprintf(b,sizeof b,"%04d-%02d-%02dT%02d:%02d:%02dZ",x.tm_year+1900,x.tm_mon+1,x.tm_mday,x.tm_hour,x.tm_min,x.tm_sec);return str_copy(b,strlen(b));}
// Fields with a fixed number of digits, each at most once. Year, month and day
// are required. %z is an offset such as -0300, -03:00 or Z.
static int time_scan(const char*s,const char*f,int64_t v[7],int*zone){
 int seen=0;
 v[0]=v[1]=v[2]=v[3]=v[4]=v[5]=v[6]=0;*zone=0;
 for(;*f;f++){
  if(*f!='%'){if(*s++!=*f)return 0;continue;}
  f++;
  if(*f=='%'){if(*s++!='%')return 0;continue;}
  if(*f=='z'){
   if(*zone)return 0;
   *zone=1;
   if(*s=='Z'){s++;continue;}
   int sign=*s=='-'?-1:*s=='+'?1:0;
   if(!sign)return 0;
   int k[4],n=0;
   for(s++;n<4;s++){if(n==2&&*s==':')continue;if(*s<'0'||*s>'9')return 0;k[n++]=*s-'0';}
   int h=k[0]*10+k[1],m=k[2]*10+k[3];
   if(h>23||m>59)return 0;
   v[6]=sign*(h*3600+m*60);
   continue;
  }
  const char*at=*f?strchr("YmdHMS",*f):NULL;
  if(!at)fail("leitura de data aceita %Y %m %d %H %M %S %z e %%");
  int i=(int)(at-"YmdHMS"),n=i?2:4;
  if(seen&(1<<i))return 0;
  seen|=1<<i;
  for(;n--;s++){if(*s<'0'||*s>'9')return 0;v[i]=v[i]*10+(*s-'0');}
 }
 return !*s&&(seen&7)==7&&v[0]>=1&&v[1]>=1&&v[1]<=12&&v[2]>=1&&v[2]<=month_days(v[0],v[1])&&v[3]<24&&v[4]<60&&v[5]<60;
}
LIB(time_valid){int64_t v[7];int z;return (uint64_t)time_scan(STR(0),STR(1),v,&z);}
LIB(time_parse){
 int64_t v[7];int z;
 if(!time_scan(STR(0),STR(1),v,&z))fail("data invalida para o formato");
 return (uint64_t)instant((uint64_t)(from_fields(v[0],v[1],v[2],v[3],v[4],v[5],z||A(2)!=0)-v[6]));
}
LIB(time_diff){int64_t r;if(__builtin_sub_overflow(INT(0),INT(1),&r))fail("overflow Int");return (uint64_t)r;}
static int64_t day_of(int64_t t){return t>=0?t/86400:-((-t+86399)/86400);}
LIB(time_days){return (uint64_t)(day_of(instant(A(0)))-day_of(instant(A(1))));}
LIB(time_add_days){int64_t n=INT(1);instant(A(0));if(n>4000000||n< -4000000)fail("instante fora dos anos 1 a 9999");return (uint64_t)instant((uint64_t)(INT(0)+n*86400));}
LIB(time_add_months){
 struct tm x=parts(A(0),1);int64_t n=INT(1);
 if(n>200000||n< -200000)fail("instante fora dos anos 1 a 9999");
 int64_t m=(x.tm_year+1900LL)*12+x.tm_mon+n,y=m>=0?m/12:0;
 if(y<1||y>9999)fail("instante fora dos anos 1 a 9999");
 int64_t mo=m%12+1,last=month_days(y,mo);
 return (uint64_t)from_fields(y,mo,x.tm_mday>last?last:x.tm_mday,x.tm_hour,x.tm_min,x.tm_sec,1);
}
LIB(time_leap){return (uint64_t)leap(year_arg(A(0)));}
LIB(time_month_days){return (uint64_t)month_days(year_arg(A(0)),INT(1));}
LIB(time_offset){return (uint64_t)(int64_t)parts(A(0),0).tm_gmtoff;}
LIB(time_sleep){
 int64_t ms=INT(0);
 if(ms<0)fail("tempo de espera negativo");
 fflush(stdout);
 struct timespec t={ms/1000,(ms%1000)*1000000};
 while(nanosleep(&t,&t)&&errno==EINTR);
 return 0;
}
