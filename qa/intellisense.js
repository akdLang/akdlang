'use strict';
const catalog=require('./catalog.json');
const types=['Int','Float','Double','Str','File','Matrix','Vector','Complex','BigInt','BigRat','Bool','Byte','Char'];
const words=['DEFINITION','ENUM','CONST','::EENUM','VOID','CALL_LIB','IF','ELSE','FOR','WHILE','DO','SWITCH','CASE','DEFAULT','BREAK','CONTINUE','ret','Psh','Scn','::EFcc','::EIF','::EFOR','::EWHILE','::EDO','::ECASE','::ESWITCH','TRUE','FALSE','NULL','PI','E'];
// Preserve positions, ignoring quoted text and comments. Single-file language.
function mask(text){return text.replace(/"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|\/\/[^\n]*|\/\*[\s\S]*?(?:\*\/|$)/g,s=>s.replace(/[^\r\n]/g,' '));}
function symbols(text,offset){const clean=mask(text);
 const aliases=[],values=[],bases=new Map(types.map(name=>[name,name]));
 const header=/\s*(?:CALL_LIB\s+\w+\s*;|DEFINITION\s+([A-Z]\w*)\s*=\s*([A-Z]\w*)\s*;|ENUM\s+([A-Z]\w*)\s*::([\w\s,]*)::\s*EENUM\b)/y;
 let match;
 while((match=header.exec(clean))){
  const [,name,base,own,list]=match;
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
 const fn=/\b([A-Z]\w*)\s+(Fcc_\w+)\s*\(([^)]*)\)\s*::/g;let m;const functions=[],variables=[];while((m=fn.exec(clean))){if(!bases.has(m[1])&&m[1]!=="VOID")continue;const end=clean.indexOf('::EFcc',fn.lastIndex);const stop=end<0?clean.length:end;functions.push({name:m[2],type:m[1],args:m[3],offset:m.index+m[0].indexOf(m[2])});if(offset>=m.index&&offset<=stop){const region=clean.slice(m.index,Math.min(offset,stop));const v=/\b([A-Z]\w*)\s+(\$(?:VR_|VT_)\w+)/g;let x;while((x=v.exec(region)))if(bases.has(x[1]))variables.push({name:x[2],type:x[1],offset:m.index+x.index+x[0].indexOf(x[2])});}if(end>=0)fn.lastIndex=end+6;}const imports=[...clean.matchAll(/\bCALL_LIB\s+(\w+)\s*;/g)].map(x=>({MATH:'AKMATH',FILE:'AKFILE'}[x[1]]||x[1]));return {functions,variables,imports,aliases,values};}
function register(vscode,context){const selector={language:'akdlang'};const id=/\$(?:VR_|VT_)\w+|Fcc_\w+|[A-Z]\w*/;const word=(doc,pos)=>{const r=doc.getWordRangeAtPosition(pos,id);return r?doc.getText(r):'';};const lookup=(doc,pos)=>symbols(doc.getText(),doc.offsetAt(pos));const libs=[...new Set(catalog.map(x=>x.lib))];const find=(doc,pos)=>{const n=word(doc,pos),s=lookup(doc,pos);return [...s.variables,...s.functions,...s.aliases,...s.values].find(x=>x.name===n)||catalog.find(x=>x.name===n);};
const complete={provideCompletionItems(doc,pos){const s=lookup(doc,pos),prefix=doc.lineAt(pos.line).text.slice(0,pos.character);const fragment=prefix.match(/(?:\$[\w]*|::\w*|[\w]+)$/)?.[0];const range=fragment?new vscode.Range(doc.positionAt(doc.offsetAt(pos)-fragment.length),pos):undefined;const create=(label,kind,detail,insert)=>{const c=new vscode.CompletionItem(label,kind);c.detail=detail;if(range)c.range=range;if(insert)c.insertText=insert;return c;};if(/\bCALL_LIB\s+\w*$/.test(prefix))return libs.map(l=>create(l,vscode.CompletionItemKind.Module,'Biblioteca akdLang'));return [...types.map(x=>create(x,vscode.CompletionItemKind.TypeParameter,'Tipo akdLang')),...s.aliases.map(x=>create(x.name,vscode.CompletionItemKind.TypeParameter,x.type)),...s.values.map(x=>create(x.name,vscode.CompletionItemKind.EnumMember,x.type)),...words.map(x=>create(x,vscode.CompletionItemKind.Keyword,'Sintaxe akdLang')),...s.variables.map(x=>create(x.name,vscode.CompletionItemKind.Variable,x.type)),...s.functions.map(x=>create(x.name,vscode.CompletionItemKind.Function,`${x.type} ${x.name}(${x.args})`)),...catalog.filter(x=>!s.functions.some(f=>f.name===x.name)).map(x=>{const c=create(x.name,vscode.CompletionItemKind.Function,`${x.lib} — ${x.ret} ${x.name}(${x.args.join(', ')})`);c.documentation=x.description||'Biblioteca '+x.lib;if(!s.imports.includes(x.lib)&&!s.imports.includes(x.also)){c.detail+=' (requer importação)';}return c;})];}};
const hover={provideHover(doc,pos){const x=find(doc,pos);if(!x)return;const text=x.lib?`${x.ret} ${x.name}(${x.args.join(', ')})\nCALL_LIB ${x.also&&lookup(doc,pos).imports.includes(x.also)?x.also:x.lib};`:x.args!==undefined?`${x.type} ${x.name}(${x.args})`:`${x.type} ${x.name}`;const m=new vscode.MarkdownString();m.appendCodeblock(text,'akdlang');if(x.description)m.appendText(x.description);return new vscode.Hover(m);}};
const definition={provideDefinition(doc,pos){const x=find(doc,pos);if(!x||x.offset===undefined)return;return new vscode.Location(doc.uri,doc.positionAt(x.offset));}};
const signature={provideSignatureHelp(doc,pos){const txt=mask(doc.getText()).slice(0,doc.offsetAt(pos));let depth=0,commas=0,i=txt.length-1;for(;i>=0;i--){if(txt[i]===')')depth++;else if(txt[i]==='('){if(!depth)break;depth--;}else if(!depth&&txt[i]===',')commas++;}if(i<0)return;const name=txt.slice(0,i).match(/(Fcc_\w+)\s*$/)?.[1];if(!name)return;const s=lookup(doc,pos);const x=s.functions.find(f=>f.name===name)||catalog.find(f=>f.name===name);if(!x)return;const args=Array.isArray(x.args)?x.args:x.args.split(',').map(a=>a.trim()).filter(Boolean);const sig=new vscode.SignatureInformation(`${x.ret||x.type} ${name}(${args.join(', ')})`,x.description||x.lib);sig.parameters=args.map(a=>new vscode.ParameterInformation(a));const h=new vscode.SignatureHelp();h.signatures=[sig];h.activeSignature=0;h.activeParameter=Math.min(commas,Math.max(0,args.length-1));return h;}};
context.subscriptions.push(vscode.languages.registerCompletionItemProvider(selector,complete,'$','_'),vscode.languages.registerHoverProvider(selector,hover),vscode.languages.registerDefinitionProvider(selector,definition),vscode.languages.registerSignatureHelpProvider(selector,signature,'(',','));}
module.exports={register,symbols,mask,catalog};
