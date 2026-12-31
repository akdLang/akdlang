'use strict';
const fs=require('fs'),path=require('path');
const catalog=require('./catalog.json');
const mainSnippet=require('./snippets/akdlang.json')['akdLang main'];
const helloSnippet=require('./snippets/startup.json')['akdLang Hello World'];
const {say,describe}=require('./textos');
const types=['Int','Float','Double','Str','String','File','Matrix','Vector','Complex','BigInt','BigRat','Bool','Byte','Char','List','Map'];
// Types that only a library creates, such as Json.
for(const {ret} of catalog)if(/^[A-Z][a-z]\w*$/.test(ret)&&!types.includes(ret))types.push(ret);
const words=['DEFINITION','ENUM','CONST','::EENUM','STRUCT','LIVE STRUCT','::ESTRUCT','CLASS','EXTENDS','ABSTRACT','FINAL','PUBLIC','PRIVATE','PROTECTED','STATIC','IMPL','INTF','::EINTF','is','as','VIRT','OVRD','::ECLASS','NEW','SUPER','this','Void','CALL_LIB','IMPORT','IMPORT_LIB','LIB','::ELIB','NAMESPACE','::ENSPACE','IF','ELSE','FOR','FOREACH','IN','WHILE','DO','SWITCH','CASE','DEFAULT','BREAK','CONTINUE','ASSERT','TRY','CATCH Error','THROW','REF','FBACK','ret','Psh','Scn','::EFcc','::EIF','::EFOR','::EFOREACH','::EWHILE','::EDO','::ECASE','::ESWITCH','::ETRY','::ECATCH','TRUE','FALSE','NULL','PI','E'];
// Preserve positions, ignoring quoted text and comments.
function mask(text){return text.replace(/"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\/\/[^\n]*|\/\*[\s\S]*?(?:\*\/|$)/g,s=>s.replace(/[^\r\n]/g,' '));}
// Namespace blocks are independent of function blocks. Masked text keeps
// ranges stable even when comments and literals contain delimiters.
function namespaceRegions(clean){
 const stack=[],regions=[];
 for(const m of clean.matchAll(/\bNAMESPACE\s+([A-Z]\w*)\s*::|::\s*ENSPACE\b/g)){
  if(m[1])stack.push({name:[...stack.map(x=>x.part),m[1]].join('::'),part:m[1],start:m.index+m[0].length});
  else if(stack.length){const x=stack.pop();regions.push({...x,end:m.index});}
 }
 for(const x of stack)regions.push({...x,end:clean.length});
 return regions;
}
function namespaceAt(regions,offset){return regions.filter(x=>offset>=x.start&&offset<x.end).sort((a,b)=>b.start-a.start)[0]?.name||'';}
function functionList(s){return [...s.functions,...s.outer.functions];}
function lookupFunction(s,name,qualifier=''){
 const funcs=functionList(s);
 if(qualifier)return funcs.find(x=>x.name===qualifier+'::'+name);
 for(let scope=s.namespace;scope;scope=scope.includes('::')?scope.slice(0,scope.lastIndexOf('::')):''){
  const f=funcs.find(x=>x.name===scope+'::'+name);if(f)return f;
 }
 return funcs.find(x=>x.name===name)||catalog.find(x=>x.name===name);
}
function namespaceQualifier(before){return before.match(/(?:^|[^\w$])((?:[A-Z]\w*[ \t]*::[ \t]*)+)$/)?.[1].replace(/\s/g,'').slice(0,-2)||'';}
// The files named by IMPORT and IMPORT_LIB. A path is relative to its file.
function importPaths(text,file){
 const clean=mask(text),found=[];
 if(file)for(const m of clean.matchAll(/\bIMPORT(?:_LIB)?\b/g)){
  const quoted=/^\s*"((?:\\.|[^"\\\n])*)"/.exec(text.slice(m.index+m[0].length));
  if(quoted)found.push({file:path.resolve(path.dirname(file),quoted[1]),start:m.index+m[0].length+quoted[0].indexOf('"')+1,length:quoted[1].length});
 }
 return found;
}
// The function names written in the file and in every module of the program,
// which must all be different. A module that cannot be read has none.
function programFunctions(text,file){
 const names=new Set(),seen=new Set(),pending=[{text,file}];
 while(pending.length){
  const {text,file}=pending.pop();
  for(const name of text.match(/\bFcc_\w+/g)||[])names.add(name);
  for(const {file:module} of importPaths(text,file))try{
   const real=fs.realpathSync(module),stat=fs.statSync(real);
   if(seen.has(real)||!stat.isFile()||stat.size>4*1024*1024||!/\.akdl$/.test(real))continue;
   seen.add(real);pending.push({text:fs.readFileSync(real,'utf8'),file:real});
  }catch(_){/* the compiler reports it */}
 }
 return names;
}
// A file sees the names of those that it imports directly. Each one is read
// again only after it changes. An open file that was not saved is not seen.
const cache=new Map();
function moduleSymbols(file,open){
 let real,stat;
 try{real=fs.realpathSync(file);stat=fs.statSync(real);}catch(_){return null;}
 if(!stat.isFile()||stat.size>4*1024*1024||!/\.akdl$/.test(real)||open.has(real))return null;
 let known=cache.get(real);
 if(!known||known.time!==stat.mtimeMs||known.size!==stat.size){
  known={time:stat.mtimeMs,size:stat.size,text:fs.readFileSync(real,'utf8')};
  cache.set(real,known);
 }
 return {...symbols(known.text,-1,real,open),file:real,text:known.text};
}
// Names after a scalar declarator. Ignore commas nested in calls, subscripts
// and literals (mask has already hidden quoted text and comments).
const scalarTypes=new Set(['Int','Float','Double','Str','String','Complex','BigInt','BigRat','Bool','Byte','Char']);
function moreDeclarators(region,start){
 const found=[];let depth=0;
 if(/^\s*\[/.test(region.slice(start)))return found;
 for(let i=start;i<region.length;i++){
  const ch=region[i];
  if('([{'.includes(ch)){depth++;continue;}
  if(')]}'.includes(ch)){if(!depth)break;depth--;continue;}
  if(depth)continue;
  if(ch===';'||region.startsWith('::',i))break;
  if(ch!==',')continue;
  const next=/^\s*(\$VR_\w+)/.exec(region.slice(i+1));
  if(!next)break;
  const offset=i+1+next[0].indexOf('$'),end=offset+next[1].length;
  if(/^\s*\[/.test(region.slice(end)))break;
  found.push({name:next[1],offset});
  i=end-1;
 }
 return found;
}
// Methods and constructor in the body of a CLASS. The text of each one is
// blanked, so that only the attributes are left.
function memberFlags(text,at,owner){
 const prefix=text.slice(0,at).match(/\b(PUBLIC|PRIVATE|PROTECTED)\s+((?:(?:STATIC|CONST|VIRT|ABSTRACT|OVRD|FINAL)\s+)*)$/);
 return {owner,access:prefix?.[1]||'PUBLIC',shared:/STATIC|CONST/.test(prefix?.[2]||'')};
}
function classMembers(name,body,from){
 const methods=[];
 const attributes=body.replace(/\b(?:([A-Z]\w*)\s+)?(Fcc_\w+|[A-Z]\w*)\s*\(([^)]*)\)\s*(?:;|::[\s\S]*?(?:::\s*EFcc\b|$))/g,(all,type,id,args,at)=>{
  const constructor=id===name;
  if(constructor||(type&&id.startsWith('Fcc_')))
   methods.push({name:id,type:constructor?'':type,args,...memberFlags(body,at,name),abstract:/\bABSTRACT\s+$/.test(body.slice(0,at)),offset:from+at+all.lastIndexOf(id,all.indexOf('(')-1)});
  return all.replace(/[^\n]/g,' ');
 });
 return {methods,attributes};
}
const listMethods=[['Fcc_ADD','Void','T $VR_X'],['Fcc_INSERT','Void','Int $VR_I, T $VR_X'],['Fcc_REMOVE','T','Int $VR_I'],['Fcc_CLEAR','Void',''],['Fcc_LEN','Int',''],['Fcc_FIND','Int','T $VR_X'],['Fcc_SORT','Void','Int(T, T) Fcc_X'],['Fcc_COPY','List<T>','']];
const mapMethods=[['Fcc_HAS','Bool','K $VR_K'],['Fcc_REMOVE','T','K $VR_K'],['Fcc_CLEAR','Void',''],['Fcc_LEN','Int',''],['Fcc_KEYS','List<K>',''],['Fcc_COPY','Map<K, T>','']];
// The type of the key, only in a Map, and that of the item.
const collection=type=>/^(?:List<|Map<(\w+), )(\w+)>$/.exec(type||'');
function symbols(text,offset,file,open=new Set()){
 // List<Str> and Map<Str, Int> are read as one name of the same length, and shown as written.
 const lists=new Map();
 const clean=mask(text).replace(/%\s*<[^>]*>/g,m=>m.replace(/[^\n]/g,' ')).replace(/\b(?:List\s*<|Map\s*<\s*([A-Z]\w*)\s*,)\s*([A-Z]\w*)\s*>/g,(all,key,item)=>{const name=all.replace(/\W/g,'_');lists.set(name,key?`Map<${key}, ${item}>`:`List<${item}>`);return name;});
 const written=s=>s.replace(/\b(?:List|Map)_\w+/g,x=>lists.get(x)||x);
 const shown=list=>list.map(x=>({...x,type:written(x.type),...(x.args===undefined?{}:{args:written(x.args)})}));
 const regions=namespaceRegions(clean);
 const aliases=[],values=[],structs=new Map(),methods=new Map(),classes=[],parents=new Map(),bases=new Map([...types.map(name=>[name,name]),...[...lists].flatMap(([name,list])=>[[name,list],[list,list]])]);
 const outer=[];
 const inside=new Set([...open,file]);
 for(const next of importPaths(text,file)){
  const m=moduleSymbols(next.file,inside);
  if(!m||outer.some(x=>x.file===m.file))continue;
  outer.push(m);
  for(const x of m.aliases){bases.set(x.name,m.baseOf(x.name));const from=y=>({file:m.file,text:m.text,...y});if(m.fieldsOf(x.name).length)structs.set(m.baseOf(x.name),m.fieldsOf(x.name).map(from));if(m.methodsOf(x.name).length)methods.set(m.baseOf(x.name),m.methodsOf(x.name).map(from));}
 }
 const header=/\s*(?:CALL_LIB\s+\w+\s*;|IMPORT(?:_LIB)?\s*;|LIB\s+\w+\s*::|DEFINITION\s+([A-Z]\w*)\s*=\s*([A-Z]\w*)\s*;|ENUM\s+([A-Z]\w*)\s*::([\w\s,]*)::\s*EENUM\b|(LIVE\s+)?STRUCT\s+([A-Z]\w*)\s*::([\w\s$;]*)::\s*ESTRUCT\b|(?:(?:ABSTRACT|FINAL)\s+)?(?:CLASS|INTF)\s+([A-Z]\w*)(?:\s+EXTENDS\s+([A-Z]\w*))?(?:\s+IMPL\s+\w+(?:\s*,\s*\w+)*)?\s*::((?:(?!\bCLASS\b)[\s\S])*?)::\s*E(?:CLASS|INTF)\b|FBACK\s+[A-Z]\w*\s+([A-Z]\w*)\s*\([^()]*\)\s*;)/y;
 // Fields may use a LIVE STRUCT or CLASS that is declared later.
 const live=new Set([...clean.matchAll(/\b(?:LIVE\s+STRUCT|CLASS)\s+([A-Z]\w*)/g)].map(x=>x[1]));
 let match;
 while((match=header.exec(clean))){
  const [,name,base,own,list,shared,struct,inner,object,parent,attributes,fback]=match,record=struct||object;
  if(fback){
   if(bases.has(fback))continue;
   bases.set(fback,fback);
   aliases.push({name:fback,type:'FBACK',offset:match.index+match[0].lastIndexOf(fback,match[0].indexOf('('))});
   continue;
  }
  if(record){
   if(bases.has(record))continue;
   const from=match.index+match[0].indexOf('::')+2,fields=[],above=bases.get(parent);
   let body=inner;
   if(object){
    const members=classMembers(object,attributes,from);
    body=members.attributes;
    // Those of the base come after its own, without the replaced ones.
    methods.set(object,[...members.methods,...(methods.get(above)||[]).filter(x=>!x.type||!members.methods.some(y=>y.name===x.name))]);
    if(above)parents.set(object,above);
    classes.push({name:object,start:from,end:from+attributes.length});
   }
   for(const x of body.matchAll(/([A-Z]\w*)\s+(\$(?:VR_|VT_)\w+)\s*;/g))if(bases.has(x[1])||live.has(x[1]))
    fields.push({name:x[2],type:x[1],...(object?memberFlags(body,x.index,object):{}),offset:from+x.index+x[0].indexOf('$')});
   bases.set(record,record);
   structs.set(record,[...fields,...(structs.get(above)||[])]);
   const word=object?(/::\s*EINTF$/.test(match[0])?'INTF':'CLASS'):'STRUCT';
   aliases.push({name:record,type:shared?'LIVE STRUCT':word,offset:match.index+match[0].indexOf(record,match[0].indexOf(word)+word.length)});
   continue;
  }
  if(own){
   if(bases.has(own))continue;
   bases.set(own,own);
   aliases.push({name:own,type:'ENUM',offset:match.index+match[0].indexOf(own,match[0].indexOf('ENUM')+4)});
   const from=match.index+match[0].indexOf('::')+2;
   for(const x of list.matchAll(/\w+/g))values.push({name:x[0],type:own,offset:from+x.index});
   continue;
  }
  if(!name||bases.has(name)||!bases.has(base))continue;
  const start=match[0].indexOf('DEFINITION')+10;
  bases.set(name,bases.get(base));
  aliases.push({name,type:bases.get(base),offset:match.index+match[0].indexOf(name,start)});
 }
 // The variable of CATCH, unless the program has a type with that name.
 if(!bases.has('Error')){bases.set('Error','Error');structs.set('Error',[['$VR_MESSAGE','Str'],['$VR_LINE','Int'],['$VR_CODE','Str']].map(([name,type])=>({name,type})));}
 const fn=/\b([A-Z]\w*)\s+(Fcc_\w+|[A-Z]\w*)\s*\(([^)]*)\)\s*(::|=)/g;let m;const functions=[],variables=[];while((m=fn.exec(clean))){const owner=classes.find(c=>m.index>=c.start&&m.index<c.end)?.name;if(owner&&m[1]==="PUBLIC"?m[2]!==owner:(!m[2].startsWith("Fcc_")||(!bases.has(m[1])&&m[1]!=="Void")))continue;const end=m[4]==='='?clean.indexOf(';',fn.lastIndex):clean.indexOf('::EFcc',fn.lastIndex);const stop=end<0?clean.length:end;const ns=namespaceAt(regions,m.index);if(!owner)functions.push({name:ns?ns+"::"+m[2]:m[2],type:m[1],args:m[3],offset:m.index+m[0].indexOf(m[2])});if(offset>=m.index&&offset<=stop){if(owner&&!memberFlags(clean,m.index,owner).shared)variables.push({name:'this',type:owner,offset:aliases.find(a=>a.name===owner).offset});const region=clean.slice(m.index,Math.min(offset,stop));const v=/\b([A-Z]\w*)\s+(\$(?:VR_|VT_)\w+)/g;let x;
 while((x=v.exec(region)))if(bases.has(x[1])){
  variables.push({name:x[2],type:x[1],offset:m.index+x.index+x[0].indexOf(x[2])});
  const base=bases.get(x[1]),isEnum=[...aliases,...outer.flatMap(o=>o.aliases)].some(a=>a.name===base&&a.type==='ENUM');
  if(m[4]!=='::'||m.index+x.index<fn.lastIndex||(!scalarTypes.has(base)&&!isEnum)||/\b(?:CONST|FOR)\s*$/.test(region.slice(0,x.index)))continue;
  for(const n of moreDeclarators(region,v.lastIndex))variables.push({name:n.name,type:x[1],offset:m.index+n.offset});
 }}if(end>=0)fn.lastIndex=end+(m[4]==='='?1:6);}const imports=[...clean.matchAll(/\bCALL_LIB\s+(\w+)\s*;/g)].map(x=>({MATH:'AKMATH',FILE:'AKFILE'}[x[1]]||x[1]));const visible=key=>outer.flatMap(m=>m[key].map(x=>({...x,file:m.file,text:m.text})));
 return {functions:shown(functions),variables:shown(variables),imports,aliases:shown(aliases),values,namespace:namespaceAt(regions,offset),outer:{functions:visible('functions'),aliases:visible('aliases'),values:visible('values')},baseOf:type=>bases.get(type),parentOf:type=>parents.get(type),fieldsOf:type=>shown(structs.get(bases.get(type))||[]),methodsOf:type=>{const base=collection(type)?type:bases.get(type),found=collection(base);if(found){const [,key,item]=found,fill=s=>s.replace(/\b[KT]\b/g,x=>x==='K'?key:item);return (key?mapMethods:listMethods).map(([name,result,args])=>({name,type:fill(result),args:fill(args)}));}return shown(methods.get(base)||[]);}};}
// Files that an IMPORT can name, for the part of the path already written.
function importEntries(file,written,library){
 const dir=path.resolve(path.dirname(file),written.slice(0,written.lastIndexOf('/')+1)||'.');
 let entries;
 try{entries=fs.readdirSync(dir,{withFileTypes:true});}catch(_){return [];}
 return entries.filter(x=>!x.name.startsWith('.')).filter(x=>{
  const full=path.join(dir,x.name);
  if(x.isDirectory())return true;
  if(library&&/\.so(?:\.|$)/.test(x.name))return true;
  if(!/\.akdl$/.test(x.name)||full===file)return false;
  try{return /(?:^|[;\s])LIB\s+[A-Z]\w*\s*::/.test(mask(fs.readFileSync(full,'utf8')))===library;}catch(_){return false;}
 }).map(x=>x.name+(x.isDirectory()?'/':'')).sort();
}
// Fields and methods reachable through the path that ends at the text before the cursor,
// or null when that text is not a field access.
function pathFields(s,before){
 const caller=s.variables.find(v=>v.name==='this')?.type;
 const allowed=x=>{
  if(!x.access||x.access==='PUBLIC'||x.owner===caller)return true;
  if(x.access==='PROTECTED')for(let base=s.parentOf(caller);base;base=s.parentOf(base))if(base===x.owner)return true;
  return false;
 };
 const qualifier=before.match(/(?:^|[^\w$])([A-Z]\w*)\s*\.\s*$/)?.[1];
 if(qualifier&&qualifier!=='SUPER'&&s.baseOf(qualifier))
  return [...s.fieldsOf(qualifier),...s.methodsOf(qualifier)].filter(x=>x.shared&&x.owner===qualifier&&allowed(x));
 // SUPER. reaches the methods of the base that have a body.
 if(/\bSUPER\s*\.\s*$/.test(before))return s.methodsOf(s.parentOf(s.variables.find(v=>v.name==='this')?.type)).filter(x=>x.type&&!x.abstract&&!x.shared&&allowed(x));
 // Each index becomes #, from the inside out, since it can have others.
 // Comments are spaces here: each run of them is read only once.
 let plain=before;
 for(let next;(next=plain.replace(/(?<!\s)\s*\[[^[\]]*\]/g,'#'))!==plain;)plain=next;
 const [,owner,chain]=plain.match(/(?:(?<![\w$])([A-Z]\w*)\s*\.\s*)?((?:\$VR_\w+|\bthis)#*\s*\.\s*(?:\$VR_\w+#*\s*\.\s*)*)$/)||[];
 if(!chain)return null;
 const path=chain.match(/\$VR_\w+#*|this/g);
 // An index reaches the item of a List or Map.
 const step=(part,from)=>{const name=part.replace(/\W+$/,''),type=from.find(x=>x.name===name)?.type;return part.endsWith('#')?collection(s.baseOf(type)||type)?.[2]:type;};
 let type=step(path[0],owner?s.fieldsOf(owner).filter(x=>x.shared&&x.owner===owner&&allowed(x)):[...s.variables].reverse());
 for(const part of path.slice(1))type=step(part,s.fieldsOf(type));
 return [...s.fieldsOf(type),...s.methodsOf(type).filter(x=>x.type)].filter(x=>!x.shared&&allowed(x));
}
function register(vscode,context){const selector={language:'akdlang'};const id=/\$(?:VR_|VT_)\w+|Fcc_\w+|[A-Z]\w*|\bthis\b/;const word=(doc,pos)=>{const r=doc.getWordRangeAtPosition(pos,id);return r?doc.getText(r):'';};const lookup=(doc,pos)=>symbols(doc.getText(),doc.offsetAt(pos),doc.uri?.fsPath);const libs=[...new Set(catalog.map(x=>x.lib))];const find=(doc,pos)=>{const n=word(doc,pos),s=lookup(doc,pos);const r=doc.getWordRangeAtPosition(pos,id),fields=r&&pathFields(s,mask(doc.getText()).slice(0,doc.offsetAt(r.start)));if(fields)return fields.find(x=>x.name===n);const own=r&&s.aliases.flatMap(x=>s.methodsOf(x.name)).find(x=>x.type&&!x.file&&x.offset===doc.offsetAt(r.start));if(own)return own;if(n.startsWith('Fcc_')){const at=r&&doc.offsetAt(r.start),prefix=r?namespaceQualifier(mask(doc.getText()).slice(0,at)):'';return s.functions.find(x=>x.offset===at)||lookupFunction(s,n,prefix);}return [...s.variables,...s.aliases,...s.values,...s.outer.aliases,...s.outer.values].find(x=>x.name===n);};
const complete={provideCompletionItems(doc,pos){const s=lookup(doc,pos),prefix=doc.lineAt(pos.line).text.slice(0,pos.character);let fragment=prefix.match(/(?:\$[\w]*|::\w*|[\w]+)$/)?.[0];const qualified=prefix.match(/(?:^|[^\w$])((?:[A-Z]\w*\s*::\s*)+)(\w*)$/);if(qualified)fragment=qualified[2];const range=(fragment||qualified)?new vscode.Range(doc.positionAt(doc.offsetAt(pos)-fragment.length),pos):undefined;const create=(label,kind,detail,insert)=>{const c=new vscode.CompletionItem(label,kind);c.detail=detail;if(range)c.range=range;if(insert)c.insertText=insert;return c;};// Offer executable program templates at the start of a blank source, or
// when the user begins typing the canonical main signature. Never write
// anything automatically and never replace existing code.
const whole=doc.getText(),before=whole.slice(0,doc.offsetAt(pos)),after=whole.slice(doc.offsetAt(pos));
let starters=[];const blank=!whole.trim(),mainStart=/^[ \t]*Int[ \t]+Fcc_(?:M(?:A(?:I(?:N)?)?)?)?$/.test(prefix)&&!before.slice(0,before.length-prefix.length).trim()&&!after.trim();
if(vscode.SnippetString&&(blank||mainStart)){
 const start=mainStart?prefix.search(/\S/):pos.character;
 const starter=(label,snippet,order)=>{
  const item=new vscode.CompletionItem(label,vscode.CompletionItemKind.Snippet);
  item.detail=snippet.description;
  item.insertText=new vscode.SnippetString(snippet.body.join('\n'));
  item.range=new vscode.Range(doc.positionAt(doc.offsetAt(pos)-pos.character+start),pos);
  item.sortText='000'+order;
  if(mainStart)item.filterText='Int Fcc_MAIN';
  return item;
 };
 starters=[starter('main: executable program',mainSnippet,0),...(blank?[starter('hello: Hello World',helloSnippet,1)]:[])];
 if(mainStart)return starters;
}
if(qualified){const ns=qualified[1].replace(/\s/g,'');const candidates=functionList(s).filter(x=>x.name.startsWith(ns));if(candidates.length){const items=new Map();for(const x of candidates){const name=x.name.slice(ns.length).split('::')[0];if(!items.has(name))items.set(name,create(name,x.name===ns+name?vscode.CompletionItemKind.Function:vscode.CompletionItemKind.Module,x.name));}return [...items.values()];}}const fields=pathFields(s,mask(doc.getText()).slice(0,doc.offsetAt(pos)-(fragment?.length||0)));if(fields)return fields.map(x=>create(x.name,vscode.CompletionItemKind[x.args===undefined?'Field':'Method'],x.args===undefined?x.type:`${x.type} (${x.args})`));const written=doc.uri?.fsPath&&prefix.match(/\bIMPORT(_LIB)?\s+"([^"]*)$/);if(written)return importEntries(doc.uri.fsPath,written[2],!!written[1]).map(name=>{const c=new vscode.CompletionItem(name,vscode.CompletionItemKind[name.endsWith('/')?'Folder':'File']);c.detail=written[1]?say('Biblioteca do projeto'):say('Módulo do projeto');c.range=new vscode.Range(doc.positionAt(doc.offsetAt(pos)-written[2].slice(written[2].lastIndexOf('/')+1).length),pos);return c;});const from=x=>x.file?' — '+path.basename(x.file):'';if(/\bCALL_LIB\s+\w*$/.test(prefix))return libs.map(l=>create(l,vscode.CompletionItemKind.Module,say('Biblioteca akdLang')));return [...starters,...types.map(x=>create(x,vscode.CompletionItemKind.TypeParameter,say('Tipo akdLang'))),...[...s.aliases,...s.outer.aliases].map(x=>create(x.name,vscode.CompletionItemKind.TypeParameter,x.type+from(x))),...[...s.values,...s.outer.values].map(x=>create(x.name,vscode.CompletionItemKind.EnumMember,x.type+from(x))),...words.map(x=>create(x,x==='Void'?vscode.CompletionItemKind.TypeParameter:vscode.CompletionItemKind.Keyword,say(x==='Void'?'Tipo akdLang':'Sintaxe akdLang'))),...s.variables.map(x=>create(x.name,vscode.CompletionItemKind.Variable,x.type)),...[...s.functions,...s.outer.functions].map(x=>create(x.name,vscode.CompletionItemKind.Function,`${x.type} ${x.name}(${x.args})${from(x)}`)),...catalog.filter(x=>![...s.functions,...s.outer.functions].some(f=>f.name===x.name)).map(x=>{const c=create(x.name,vscode.CompletionItemKind.Function,`${x.lib} — ${x.ret} ${x.name}(${x.args.join(', ')})`);c.documentation=describe(x)||x.lib;if(!s.imports.includes(x.lib)&&!s.imports.includes(x.also)){c.detail+=say(' (requer importação)');}return c;})];}};
const hover={provideHover(doc,pos){const x=find(doc,pos);if(!x)return;const text=x.lib?`${x.ret} ${x.name}(${x.args.join(', ')})\nCALL_LIB ${x.also&&lookup(doc,pos).imports.includes(x.also)?x.also:x.lib};`:x.args!==undefined?(`${x.type} ${x.name}(${x.args})`):`${x.type} ${x.name}`;const m=new vscode.MarkdownString();m.appendCodeblock(text,'akdlang');if(x.description)m.appendText(describe(x));if(x.file)m.appendText(say('Importado de {0}',path.basename(x.file)));return new vscode.Hover(m);}};
const definition={provideDefinition(doc,pos){const file=doc.uri?.fsPath,at=doc.offsetAt(pos);const named=importPaths(doc.getText(),file).find(x=>at>=x.start&&at<=x.start+x.length);if(named)return new vscode.Location(vscode.Uri.file(named.file),new vscode.Position(0,0));const x=find(doc,pos);if(!x||x.offset===undefined)return;if(x.file){const lines=x.text.slice(0,x.offset).split('\n');return new vscode.Location(vscode.Uri.file(x.file),new vscode.Position(lines.length-1,lines.at(-1).length));}return new vscode.Location(doc.uri,doc.positionAt(x.offset));}};
const signature={provideSignatureHelp(doc,pos){const txt=mask(doc.getText()).slice(0,doc.offsetAt(pos));let depth=0,commas=0,i=txt.length-1;for(;i>=0;i--){if(txt[i]===')')depth++;else if(txt[i]==='('){if(!depth)break;depth--;}else if(!depth&&txt[i]===',')commas++;}if(i<0)return;const call=txt.slice(0,i),above=/\bSUPER\s*$/.test(call)&&!/\bNEW\s+SUPER\s*$/.test(call),name=call.match(/\bNEW\s+([A-Z]\w*)\s*$/)?.[1]||call.match(/(Fcc_\w+|\bSUPER)\s*$/)?.[1];if(!name)return;const s=lookup(doc,pos);const created=above?s.parentOf(s.variables.find(v=>v.name==='this')?.type):name.startsWith('Fcc_')?undefined:name;if(above&&!created)return;const members=created?s.methodsOf(created).filter(f=>!f.type):pathFields(s,call.replace(/Fcc_\w+\s*$/,''));const x=members?members.find(f=>created||f.name===name):lookupFunction(s,name,namespaceQualifier(call.replace(/Fcc_\w+\s*$/,'')));if(!x||x.args===undefined)return;const args=Array.isArray(x.args)?x.args:x.args.split(/,(?![^<]*>)/).map(a=>a.trim()).filter(Boolean);const sig=new vscode.SignatureInformation(`${x.ret||x.type||(above?'':'NEW')} ${name}(${args.join(', ')})`.trim(),describe(x)||x.lib);sig.parameters=args.map(a=>new vscode.ParameterInformation(a));const h=new vscode.SignatureHelp();h.signatures=[sig];h.activeSignature=0;h.activeParameter=Math.min(commas,Math.max(0,args.length-1));return h;}};
context.subscriptions.push(vscode.languages.registerCompletionItemProvider(selector,complete,'$','_','.','"','/',':'),vscode.languages.registerHoverProvider(selector,hover),vscode.languages.registerDefinitionProvider(selector,definition),vscode.languages.registerSignatureHelpProvider(selector,signature,'(',','));}
module.exports={register,symbols,pathFields,mask,programFunctions,catalog,importEntries};

