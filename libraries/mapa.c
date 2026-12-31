/* Map<K, V>, of the language itself: it needs no CALL_LIB. The program holds the
   address of the header, so an assignment shares the map.

   The entries stay in the order of insertion, in one block outside the collected
   one. After them comes a table with twice as many places, each with the number
   of an entry plus one, or zero. A removed entry keeps its place, with hash zero,
   until the block is rebuilt, which only the insertion of a new key does. */

static Map*map_open(uint64_t h){
 if(!h)language_error("Map nao inicializado");
 return (Map*)(uintptr_t)h;
}
/* SipHash-1-3 with a key of this process: a program may receive its keys from
   outside, and nobody can choose keys that all fall in the same place. */
#define ROTATE(x,n) ((x)<<(n)|(x)>>(64-(n)))
static void sip_round(uint64_t v[4]){
 v[0]+=v[1];v[1]=ROTATE(v[1],13)^v[0];v[0]=ROTATE(v[0],32);
 v[2]+=v[3];v[3]=ROTATE(v[3],16)^v[2];
 v[0]+=v[3];v[3]=ROTATE(v[3],21)^v[0];
 v[2]+=v[1];v[1]=ROTATE(v[1],17)^v[2];v[2]=ROTATE(v[2],32);
}
static uint64_t sip_hash(const uint64_t seed[2],const void*data,size_t n){
 uint64_t v[4]={seed[0]^0x736f6d6570736575,seed[1]^0x646f72616e646f6d,seed[0]^0x6c7967656e657261,seed[1]^0x7465646279746573};
 const unsigned char*p=data;
 uint64_t word;
 for(size_t left=n;left>=8;left-=8,p+=8){memcpy(&word,p,8);v[3]^=word;sip_round(v);v[0]^=word;}
 word=(uint64_t)n<<56;
 for(size_t i=0;i<n%8;i++)word|=(uint64_t)p[i]<<8*i;
 v[3]^=word;sip_round(v);v[0]^=word;
 v[2]^=0xff;
 for(int i=0;i<3;i++)sip_round(v);
 return v[0]^v[1]^v[2]^v[3];
}
// Never zero, which marks a removed entry.
static uint64_t map_hash(const Map*m,uint64_t key){
 static uint64_t seed[2];
 if(!seed[0])memcpy(seed,(const void*)getauxval(AT_RANDOM),sizeof seed); // 16 bytes of the system
 return (m->key==LIST_STR?sip_hash(seed,str(key),strlen(str(key))):sip_hash(seed,&key,8))|1;
}
static MapEntry*map_find(const Map*m,uint64_t key){
 if(!m->n)return NULL;
 const uint64_t hash=map_hash(m,key),*places=(const uint64_t*)(m->entries+m->cap);
 for(size_t at=hash>>1;;at++){
  const uint64_t place=places[at&(2*m->cap-1)];
  if(!place)return NULL;
  MapEntry*e=&m->entries[place-1];
  if(e->hash==hash&&(m->key==LIST_STR?!strcmp(str(e->key),str(key)):e->key==key))return e;
 }
}
// The key is new and there is room.
static void map_append(Map*m,uint64_t hash,uint64_t key,uint64_t value){
 uint64_t*places=(uint64_t*)(m->entries+m->cap);
 size_t at=hash>>1;
 while(places[at&(2*m->cap-1)])at++;
 m->entries[m->used++]=(MapEntry){hash,key,value};
 places[at&(2*m->cap-1)]=m->used;
}
#define MAP_BYTES (sizeof(MapEntry)+2*sizeof(uint64_t)) // of each entry, with its places
/* Rebuilds the block without the removed entries, with room for n and the next
   ones. low is the end of the stack of the program, as in a List. */
static void map_room(Map*m,size_t n,uintptr_t low){
 size_t cap=m->cap?m->cap:4;
 while(n>cap/4*3)cap*=2;
 size_t more=MAP_BYTES*(cap-m->cap);
 if(more>ARRAY_LIMIT-array_bytes)gc_collect(low);
 // Near the limit, the places of the removed entries still serve.
 if(more>ARRAY_LIMIT-array_bytes&&n<=cap/2){cap/=2;more=MAP_BYTES*(cap-m->cap);}
 if(more>ARRAY_LIMIT-array_bytes)fail("limite de memoria de Map excedido");
 MapEntry*old=m->entries;
 MapEntry*entries=calloc(cap,MAP_BYTES);
 if(!entries)fail("memoria insuficiente");
 const size_t used=m->used;
 m->entries=entries;m->cap=cap;m->used=0;
 for(size_t i=0;i<used;i++)if(old[i].hash)map_append(m,old[i].hash,old[i].key,old[i].value);
 free(old);
 array_bytes+=more;gc_bytes+=more;gc_debt+=more;
 if(gc_bytes>gc_peak)gc_peak=gc_bytes;
 gc_pace();
}
uint64_t ak_map_new(uint64_t key,uint64_t value,uintptr_t low){
 if(sizeof(Map)>ARRAY_LIMIT-array_bytes)gc_collect(low);
 if(sizeof(Map)>ARRAY_LIMIT-array_bytes)fail("limite de memoria de Map excedido");
 Map*m=gc_alloc(sizeof *m,GC_MAP);
 array_bytes+=sizeof *m;m->key=key;m->value=value;
 return (uintptr_t)m;
}
// The message has the key. A long text is cut between two characters.
static _Noreturn void map_absent(const Map*m,uint64_t key){
 char text[256];
 if(m->key==LIST_STR){
  const char*s=str(key);
  size_t n=strlen(s);
  if(n>=sizeof text)for(n=sizeof text-4;((unsigned char)s[n]&0xc0)==0x80;)n--;
  snprintf(text,sizeof text,"%.*s%s",(int)n,s,s[n]?"...":"");
 }else if(m->key==13)snprintf(text,sizeof text,"%s",str(ak_char_str(key)));
 else snprintf(text,sizeof text,"%" PRId64,(int64_t)key);
 language_error_of("chave ausente em Map: %.255s",text);
}
uint64_t ak_map_get(uint64_t h,uint64_t key){
 const Map*m=map_open(h);
 const MapEntry*e=map_find(m,key);
 if(!e)map_absent(m,key);
 return e->value;
}
void ak_map_put(uint64_t h,uint64_t key,uint64_t value,uintptr_t low){
 Map*m=map_open(h);
 MapEntry*e=map_find(m,key);
 if(e){e->value=value;return;}
 if(m->used==m->cap)map_room(m,m->n+1,low);
 map_append(m,map_hash(m,key),key,value);
 m->n++;m->changes++;
}
uint64_t ak_map_has(uint64_t h,uint64_t key){return map_find(map_open(h),key)!=NULL;}
uint64_t ak_map_len(uint64_t h){return map_open(h)->n;}
uint64_t ak_map_remove(uint64_t h,uint64_t key){
 Map*m=map_open(h);
 MapEntry*e=map_find(m,key);
 if(!e)map_absent(m,key);
 const uint64_t value=e->value;
 *e=(MapEntry){0};
 m->n--;m->changes++;
 return value;
}
static void map_free(Map*m){
 const size_t bytes=MAP_BYTES*m->cap;
 array_bytes-=bytes;gc_bytes-=bytes;
 free(m->entries);m->entries=NULL;m->n=m->used=m->cap=0;
}
void ak_map_clear(uint64_t h){Map*m=map_open(h);map_free(m);m->changes++;}
uint64_t ak_map_keys(uint64_t h,uintptr_t low){
 const Map*m=map_open(h);
 // Kept in the stack, since making room may collect.
 volatile uint64_t keys=ak_list_new(m->key,low);
 List*l=(List*)(uintptr_t)keys;
 list_room(l,m->n,(uintptr_t)&keys);
 for(size_t i=0;i<m->used;i++)if(m->entries[i].hash)l->items[l->n++]=m->entries[i].key;
 return keys;
}
uint64_t ak_map_copy(uint64_t h,uintptr_t low){
 const Map*m=map_open(h);
 volatile uint64_t copy=ak_map_new(m->key,m->value,low);
 Map*r=(Map*)(uintptr_t)copy;
 if(m->n)map_room(r,m->n,(uintptr_t)&copy);
 for(size_t i=0;i<m->used;i++)if(m->entries[i].hash)map_append(r,m->entries[i].hash,m->entries[i].key,m->entries[i].value);
 r->n=r->used;
 return copy;
}

/* FOREACH keeps four words in the frame: the collection, the next position, the
   changes of size seen at the start, and the current item, or key of a Map.
   Returns whether there is one. */
static void each_check(uint64_t*r,uint64_t changes){
 if(!r[1])r[2]=changes;
 if(r[2]!=changes)language_error("colecao alterada durante FOREACH");
}
uint64_t ak_list_each(uint64_t*r){
 const List*l=list_open(r[0]);
 each_check(r,l->changes);
 if(r[1]==l->n)return 0;
 r[3]=l->items[r[1]++];
 return 1;
}
uint64_t ak_map_each(uint64_t*r){
 const Map*m=map_open(r[0]);
 each_check(r,m->changes);
 while(r[1]<m->used){
  const MapEntry*e=&m->entries[r[1]++];
  if(e->hash){r[3]=e->key;return 1;}
 }
 return 0;
}
