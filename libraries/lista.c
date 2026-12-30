/* List<T>, of the language itself: it needs no CALL_LIB. The program holds the
   address of the header, so an assignment shares the list. The items are words
   outside the collected block, since they move when the list grows.

   Fcc_SORT works on a copy and may call a function of the program. While busy,
   the list refuses every use, and the collector still sees its n items. The
   length read by the generated code is zero then, so an index ends here. An
   error of that function that TRY catches gives the items back unsorted. */

static List*list_open(uint64_t h){
 if(!h)language_error("List nao inicializada");
 List*l=(List*)(uintptr_t)h;
 if(l->busy)language_error("List nao pode ser usada durante Fcc_SORT");
 return l;
}
// The generated code compares the index and calls this only when it is wrong.
void ak_list_bad(uint64_t h){list_open(h);language_error("indice de List fora dos limites");}

// Room for n items. low is the end of the stack of the program, which holds
// every list and item in use, so that garbage is collected before an error.
static void list_room(List*l,size_t n,uintptr_t low){
 if(n<=l->cap)return;
 size_t more=l->cap>4?l->cap:4;
 if(more<n-l->cap)more=n-l->cap;
 if(more>(ARRAY_LIMIT-array_bytes)/8)gc_collect(low);
 const size_t left=(ARRAY_LIMIT-array_bytes)/8;
 if(more>left/2)more=left/2;
 if(more<n-l->cap)more=n-l->cap;
 if(more>left)fail("limite de memoria de List excedido");
 uint64_t*p=realloc(l->items,8*(l->cap+more));
 if(!p)fail("memoria insuficiente");
 l->items=p;l->cap+=more;
 array_bytes+=8*more;gc_bytes+=8*more;gc_debt+=8*more;
 if(gc_bytes>gc_peak)gc_peak=gc_bytes;
 gc_pace();
}
uint64_t ak_list_new(uint64_t type,uintptr_t low){
 if(sizeof(List)>ARRAY_LIMIT-array_bytes)gc_collect(low);
 if(sizeof(List)>ARRAY_LIMIT-array_bytes)fail("limite de memoria de List excedido");
 List*l=gc_alloc(sizeof *l,GC_LIST);
 array_bytes+=sizeof *l;l->type=type;
 return (uintptr_t)l;
}
uint64_t ak_list_len(uint64_t h){return list_open(h)->n;}
static void list_insert(List*l,size_t at,uint64_t x,uintptr_t low){
 list_room(l,l->n+1,low);
 memmove(l->items+at+1,l->items+at,8*(l->n-at));
 l->items[at]=x;l->n++;l->changes++;
}
void ak_list_add(uint64_t h,uint64_t x,uintptr_t low){List*l=list_open(h);list_insert(l,l->n,x,low);}
// The position after the last item is accepted, as in Fcc_ADD.
void ak_list_insert(uint64_t h,uint64_t at,uint64_t x,uintptr_t low){
 List*l=list_open(h);
 if(at>l->n)language_error("indice de List fora dos limites");
 list_insert(l,at,x,low);
}
uint64_t ak_list_remove(uint64_t h,uint64_t at){
 List*l=list_open(h);
 if(at>=l->n)language_error("indice de List fora dos limites");
 const uint64_t x=l->items[at];
 l->n--;l->changes++;
 memmove(l->items+at,l->items+at+1,8*(l->n-at));
 return x;
}
static void list_free(List*l){
 const size_t bytes=8*l->cap;
 array_bytes-=bytes;gc_bytes-=bytes;
 free(l->items);l->items=NULL;l->n=l->cap=0;
}
void ak_list_clear(uint64_t h){List*l=list_open(h);list_free(l);l->changes++;}
// Equal as in ==: the text of a Str, the value of a number, the same object.
uint64_t ak_list_find(uint64_t h,uint64_t x){
 const List*l=list_open(h);
 for(size_t i=0;i<l->n;i++){
  const uint64_t y=l->items[i];
  if(l->type==LIST_STR?!strcmp(str(x),str(y)):l->type==LIST_FLOAT||l->type==LIST_DOUBLE?d(x)==d(y):x==y)return i;
 }
 return (uint64_t)-1;
}
uint64_t ak_list_copy(uint64_t h,uintptr_t low){
 const List*l=list_open(h);
 // Kept in the stack, since making room may collect.
 volatile uint64_t copy=ak_list_new(l->type,low);
 List*r=(List*)(uintptr_t)copy;
 list_room(r,l->n,(uintptr_t)&copy);
 if(l->n)memcpy(r->items,l->items,8*l->n);
 r->n=l->n;
 return copy;
}

typedef struct { uint64_t type,function; } Order;
// Whether y must come before x. Equal items keep their order. NaN comes last.
static int list_before(const Order*o,uint64_t y,uint64_t x){
 if(o->function){const uint64_t args[2]={y,x};return (int64_t)lib_call(o->function,args,2)<0;}
 if(o->type==LIST_STR)return strcmp(str(y),str(x))<0;
 if(o->type==LIST_FLOAT||o->type==LIST_DOUBLE)return d(y)<d(x)||(isnan(d(x))&&!isnan(d(y)));
 return (int64_t)y<(int64_t)x;
}
// Merges ever longer runs from one block to the other. Returns the last one.
static uint64_t*list_merge(const Order*o,uint64_t*from,uint64_t*to,size_t n){
 for(size_t run=1;run<n;run*=2){
  for(size_t start=0;start<n;start+=2*run){
   const size_t middle=start+run<n?start+run:n,end=start+2*run<n?start+2*run:n;
   size_t a=start,b=middle;
   // Already in order, which is common and costs one comparison.
   if(b==end||!list_before(o,from[b],from[b-1])){memcpy(to+start,from+start,8*(end-start));continue;}
   for(size_t i=start;i<end;i++)to[i]=b<end&&(a==middle||list_before(o,from[b],from[a]))?from[b++]:from[a++];
  }
  uint64_t*swap=from;from=to;to=swap;
 }
 return from;
}
void ak_list_sort(uint64_t h,uint64_t function,uint64_t tracked){
 List*l=list_open(h);
 const size_t n=l->n;
 if(n<2)return;
 uint64_t*work=borrow(16*n);
 memcpy(work,l->items,8*n);
 const Order order={l->type,function};
 const int outer=lib_tracked,marked=lib_mark;
 lib_tracked=tracked!=0;lib_mark=0;
 l->busy=n;l->n=0;borrowed->list=l;
 const uint64_t*sorted=list_merge(&order,work,work+n,n);
 l->n=n;l->busy=0;
 if(lib_mark)ak_guard(); // the order would depend on an underflow
 lib_tracked=outer;lib_mark=marked;
 memcpy(l->items,sorted,8*n);
 give_back(work);
}
