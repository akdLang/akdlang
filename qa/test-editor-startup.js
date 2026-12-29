'use strict';
// Validate the generated extension and compile the default expansion of every
// starter snippet using the official compiler.
const assert=require('node:assert/strict');
const fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {execFileSync}=require('node:child_process');
const compiler=path.resolve(process.argv[2]||'./akdlangc');
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'akd-startup-'));
const generated=path.join(tmp,'extension');
let count=0;
function check(name,fn){fn();count++;console.log('PASS STARTUP '+name);}
function expand(body){
 const values=new Map();
 return body.join('\n').replace(/\$\{(\d+)(?::([^}]+)|\|([^|]+)\|)?\}/g,(_,n,def,choice)=>{
  if(!values.has(n))values.set(n,def??choice?.split(',')[0]??'');
  return values.get(n);
 }).replace(/\$0/g,'').replace(/\\([\\$}])/g,'$1');
}
function source(body){return 'Int Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n';}
function run(text,input=''){
 const file=path.join(tmp,'main.akdl'),bin=path.join(tmp,'main');
 fs.writeFileSync(file,text);
 execFileSync(compiler,[file,'-o',bin],{stdio:'pipe'});
 return execFileSync(bin,{input,encoding:'utf8'});
}
try{
 execFileSync('python3',[path.join(__dirname,'../extension/gerar.py'),generated]);
 const manifest=require(path.join(generated,'package.json'));
 const snippets=require(path.join(generated,'snippets/startup.json'));
 const original=require(path.join(generated,'snippets/akdlang.json'));
 const grammar=require(path.join(generated,'syntaxes/akdlang.tmLanguage.json'));
 check('registered snippet files',()=>{
  assert.deepEqual(manifest.contributes.snippets.map(x=>x.path),['./snippets/akdlang.json','./snippets/startup.json']);
  for(const x of manifest.contributes.snippets)assert.ok(fs.existsSync(path.join(generated,x.path)));
 });
 check('all built-in types share a highlighting scope',()=>{
  for(const word of ['Int','Float','Double','Str','Void']){
   const rule=grammar.patterns.find(x=>x.match&&new RegExp(x.match).test(word));
   assert.equal(rule?.name,'storage.type.akdlang',word);
  }
  assert.ok(!new RegExp(grammar.patterns.find(x=>x.name==='storage.type.akdlang').match).test('VOID'));
 });
 check('main template runs',()=>assert.equal(run(expand(original['akdLang main'].body)),''));
 check('Hello World template runs',()=>assert.equal(run(expand(snippets['akdLang Hello World'].body)).trim(),'Hello, world!'));
 check('Void function template runs',()=>assert.equal(run(expand(snippets['akdLang Void function'].body)+'\n'+source('Fcc_PRINT();')),''));
 check('namespace template runs',()=>assert.equal(run(expand(snippets['akdLang namespace'].body)+'\n'+source('Psh >> STOCK::Fcc_COUNT();')).trim(),'0'));
 check('scalar variable template runs',()=>{
  for(const type of ['Int','Float','Double','Str','Bool']){
   const code=expand(snippets['akdLang scalar variable'].body).replace(/^Int /,type+' ');
   assert.equal(run(source(code)),'');
  }
 });
 check('integer input template runs',()=>assert.equal(run(source(expand(snippets['akdLang read integer'].body)+'\nPsh >> $VR_VALUE;'),'42\n').trim(),'42'));
 // Invoke the exact provider copied into the extension, with VS Code-shaped
 // objects for the replacement range and snippet insertion.
 let provider;
 const vscode={
  Range:class{constructor(start,end){this.start=start;this.end=end;}},
  SnippetString:class{constructor(value){this.value=value;}},
  CompletionItem:class{constructor(label,kind){this.label=label;this.kind=kind;}},
  CompletionItemKind:{Snippet:1,TypeParameter:2,Keyword:3,Function:4,Module:5,Variable:6},
  languages:{registerCompletionItemProvider:(_,p)=>{provider=p;},registerHoverProvider(){},registerDefinitionProvider(){},registerSignatureHelpProvider(){}}
 };
 require(path.join(generated,'intellisense.js')).register(vscode,{subscriptions:[]});
 function complete(text,cursor=text.length){
  const lines=text.split('\n');
  const pos=n=>{let line=0;while(line<lines.length-1&&n>lines[line].length){n-=lines[line++].length+1;}return {line,character:n};};
  const offset=p=>lines.slice(0,p.line).reduce((n,l)=>n+l.length+1,0)+p.character;
  const doc={uri:{},getText:()=>text,offsetAt:offset,positionAt:pos,lineAt:i=>({text:lines[i]})};
  return provider.provideCompletionItems(doc,pos(cursor));
 }
 check('blank source offers executable templates first',()=>{
  for(const text of ['', '   ', '\n\t']){
   const items=complete(text);
   const first=[...items].sort((a,b)=>(a.sortText??a.label)<(b.sortText??b.label)?-1:1).slice(0,2);
   assert.deepEqual(first.map(x=>x.label),['main: executable program','hello: Hello World']);
   assert.ok(first.every(x=>x.kind===vscode.CompletionItemKind.Snippet&&x.insertText instanceof vscode.SnippetString));
   assert.deepEqual(items[0].range.start,items[0].range.end);
  }
 });
 check('blank source keeps the ordinary completions',()=>{
  for(const text of ['','\n\t'])
   for(const label of ['CALL_LIB','IMPORT','CLASS','NAMESPACE','Int','Void'])assert.ok(complete(text).some(x=>x.label===label),label);
 });
 check('partial main signature replaces precisely the typed text',()=>{
  const text='  Int Fcc_M';
  const [item]=complete(text);
  assert.equal(complete(text).length,1);
  assert.equal(item.label,'main: executable program');
  assert.deepEqual(item.range.start,{line:0,character:2});
  assert.deepEqual(item.range.end,{line:0,character:text.length});
  assert.equal(run(expand(item.insertText.value.split('\n'))),'');
 });
 check('existing source is not replaced by startup suggestions',()=>{
  const text=source('Int $VR_X=1;');
  assert.ok(!complete(text).some(x=>x.label==='main: executable program'));
  assert.ok(!complete('Int Fcc_M\n'+text,9).some(x=>x.label==='main: executable program'));
 });
 check('Void completion is classified as a type',()=>{
  const items=complete('Voi');
  assert.equal(items.find(x=>x.label==='Void')?.kind,vscode.CompletionItemKind.TypeParameter);
  assert.ok(!items.some(x=>x.label==='VOID'));
 });
 console.log(count+'/'+count+' startup checks passed');
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
