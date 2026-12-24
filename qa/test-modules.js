'use strict';
// TECH-006: the editor and the debugger with files that import others.
const assert=require('node:assert/strict');
const fs=require('fs').promises;
const path=require('path');
const {validate,explain,suggestedFix,sourceOffsets}=require('./diagnostics');
const {symbols,register}=require('./intellisense');

module.exports=async({compiler,tmp,pass,session})=>{
 const dir=path.join(await fs.realpath(tmp),'módulos do editor');
 await fs.mkdir(path.join(dir,'lib'),{recursive:true});
 const write=async(name,text)=>{const file=path.join(dir,name);await fs.writeFile(file,text);return file;};
 const util=await write('lib/util.akdl','IMPORT "base.akdl";\nSTRUCT Ponto :: Int $VR_X; Int $VR_Y; ::ESTRUCT\nENUM Cor :: VERDE, AZUL ::EENUM\nInt Fcc_DOBRO(Int $VR_N) ::\n Int $VR_D = Fcc_BASE()*$VR_N;\n ret $VR_D;\n::EFcc\n');
 const base=await write('lib/base.akdl','Int Fcc_BASE() ::\n ret 2;\n::EFcc\n');
 const nat=await write('lib/nat.akdl','LIB NAT ::\nInt Fcc_TRIPLO(Int $VR_N) ::\n ret 3*$VR_N;\n::EFcc\n::ELIB\n');
 const text='IMPORT "lib/util.akdl";\nIMPORT_LIB "lib/nat.akdl";\nInt Fcc_MAIN() ::\n Int $VR_A = 5;\n $VR_A = Fcc_DOBRO($VR_A);\n Psh >> $VR_A >> Fcc_TRIPLO(1);\n ret 0;\n::EFcc\n';
 const main=await write('main.akdl',text);

 let r=await validate(compiler,text,main);
 assert.equal(r.error,null);assert.deepEqual(r.diagnostics,[]);
 r=await validate(compiler,text.replace('$VR_A >>','$VR_Q >>'),main);
 assert.deepEqual(r.diagnostics.map(d=>[d.line,d.token,d.file]),[[5,'$VR_Q',undefined]]);
 assert.equal(await fs.readFile(main,'utf8'),text);
 pass('MODULES relative imports and unsaved text');

 for(const file of [util,base,nat]){
  r=await validate(compiler,await fs.readFile(file,'utf8'),file);
  assert.equal(r.error,null,file);
 }
 r=await validate(compiler,'LIB NAT ::\nInt Fcc_T() ::\n ret $VR_Z;\n::EFcc\n::ELIB\n',nat);
 assert.deepEqual(r.diagnostics.map(d=>[d.line,d.token]),[[2,'$VR_Z']]);
 r=await validate(compiler,'Double Fcc_MAIN() :: ret 0; ::EFcc\n',main);
 assert.match(r.diagnostics[0].message,/Fcc_MAIN sem argumentos obrigatoria/);
 pass('MODULES open module and LIB without Fcc_MAIN');

 await fs.writeFile(base,'Int Fcc_BASE() ::\n\n ret $VR_FALTA;\n::EFcc\n');
 r=await validate(compiler,'// ação\n'+text,main);
 assert.equal(r.diagnostics.length,1);
 let d=r.diagnostics[0];
 assert.deepEqual([d.file,d.line,d.token],[base,2,'$VR_FALTA']);
 const shown='// ação\n'+text,span=sourceOffsets(shown,d);
 assert.equal(shown.slice(...span),'"lib/util.akdl"');
 assert.equal(suggestedFix(shown,d),null);
 await fs.writeFile(base,'Int Fcc_BASE() ::\n ret 2;\n::EFcc\n');
 pass('MODULES error of an indirect module marks the IMPORT');

 const missing='IMPORT "nada.akdl";\n'+text;
 d=(await validate(compiler,missing,main)).diagnostics[0];
 assert.equal(d.message,'arquivo importado inexistente: nada.akdl');assert.equal(d.line,0);assert.equal(explain(d).code,'AKD317');
 const indirect=text.replace('Fcc_DOBRO(','Fcc_BASE()+Fcc_DOBRO(');
 d=(await validate(compiler,indirect,main)).diagnostics[0];
 assert.match(d.message,/importe "lib\/base\.akdl"$/);
 let fix=suggestedFix(indirect,d);
 r=await validate(compiler,indirect.slice(0,fix.start)+fix.replacement+indirect.slice(fix.end),main);
 assert.equal(r.error,null);
 pass('MODULES import errors and quick fix');

 const providers={};
 class Range{constructor(start,end){this.start=start;this.end=end;}}
 class Position{constructor(line,character){this.line=line;this.character=character;}}
 class Md{constructor(){this.value='';}appendCodeblock(t){this.value+=t;}appendText(t){this.value+=t;}}
 const keep=name=>(_,provider)=>{providers[name]=provider;return {dispose(){}};};
 register({Range,Position,MarkdownString:Md,Uri:{file:fsPath=>({fsPath})},Location:class{constructor(uri,position){this.uri=uri;this.position=position;}},Hover:class{constructor(contents){this.contents=contents;}},
  CompletionItem:class{constructor(label,kind){this.label=label;this.kind=kind;}},CompletionItemKind:{Module:1,Function:2,Variable:3,Keyword:4,TypeParameter:5,EnumMember:6,Field:7,File:8,Folder:9},
  SignatureInformation:class{constructor(label){this.label=label;}},ParameterInformation:class{},SignatureHelp:class{},
  languages:{registerCompletionItemProvider:keep('completion'),registerHoverProvider:keep('hover'),registerDefinitionProvider:keep('definition'),registerSignatureHelpProvider:keep('signature')}},{subscriptions:[]});
 const document=(str,file)=>{
  const lines=str.split('\n');
  const positionAt=o=>{let line=0;while(line<lines.length-1&&o>lines[line].length)o-=lines[line++].length+1;return new Position(line,o);};
  const offsetAt=p=>lines.slice(0,p.line).reduce((n,l)=>n+l.length+1,0)+p.character;
  return {uri:{fsPath:file},getText:x=>x?str.slice(offsetAt(x.start),offsetAt(x.end)):str,positionAt,offsetAt,lineAt:i=>({text:lines[i]}),
   getWordRangeAtPosition(p,re){for(const m of lines[p.line].matchAll(new RegExp(re.source,'g')))if(m.index<=p.character&&p.character<=m.index+m[0].length)return new Range(new Position(p.line,m.index),new Position(p.line,m.index+m[0].length));}};
 };
 const labels=(str,at)=>{const doc=document(str,main);return providers.completion.provideCompletionItems(doc,doc.positionAt(at)).map(x=>x.label);};
 const typed=text.replace('Int $VR_A','Ponto $VR_P; Int $VR_A');
 let found=labels(typed,typed.indexOf('Psh'));
 for(const name of ['Fcc_DOBRO','Fcc_TRIPLO','Ponto','Cor','AZUL','IMPORT','IMPORT_LIB'])assert.ok(found.includes(name),name);
 assert.ok(!found.includes('Fcc_BASE'));
 const access=typed.replace('Psh','$VR_P. Psh');
 assert.deepEqual(labels(access,access.indexOf('$VR_P. ')+6),['$VR_X','$VR_Y']);
 pass('MODULES completion of imported names and fields');

 const half='IMPORT "lib/',halfLib='IMPORT_LIB "lib/n';
 assert.deepEqual(labels(half,half.length),['base.akdl','util.akdl']);
 assert.deepEqual(labels(halfLib,halfLib.length),['nat.akdl']);
 assert.deepEqual(labels('IMPORT "',8),['lib/']);
 pass('MODULES completion of paths in IMPORT and IMPORT_LIB');

 const doc=document(text,main),point=(name,shift=2)=>doc.positionAt(text.indexOf(name)+shift);
 let where=providers.definition.provideDefinition(doc,point('Fcc_DOBRO('));
 assert.deepEqual([where.uri.fsPath,where.position.line,where.position.character],[util,3,4]);
 where=providers.definition.provideDefinition(doc,point('lib/nat.akdl'));
 assert.equal(where.uri.fsPath,nat);
 assert.ok(providers.hover.provideHover(doc,point('Fcc_TRIPLO(')).contents.value.includes('Int Fcc_TRIPLO(Int $VR_N)'));
 assert.equal(providers.signature.provideSignatureHelp(doc,point('Fcc_DOBRO(',10)).signatures[0].label,'Int Fcc_DOBRO(Int $VR_N)');
 await fs.writeFile(util,(await fs.readFile(util,'utf8')).replace('Fcc_DOBRO','Fcc_DUPLICA'));
 assert.ok(labels(text,text.indexOf('Psh')).includes('Fcc_DUPLICA'));
 await fs.writeFile(util,(await fs.readFile(util,'utf8')).replace('Fcc_DUPLICA','Fcc_DOBRO'));
 const a=await write('a.akdl','IMPORT "b.akdl";\n');await write('b.akdl','IMPORT "a.akdl";\nInt Fcc_B() :: ret 1; ::EFcc\n');
 assert.deepEqual(symbols('IMPORT "b.akdl";\n',0,a).outer.functions.map(f=>f.name),['Fcc_B']);
 pass('MODULES definition hover signature and refresh');

 const dap=session();
 await dap.launch({program:main,modules:true,stopOnEntry:true});
 let b=await dap.req('setBreakpoints',{source:{path:base},breakpoints:[{line:2},{line:1}]});
 assert.deepEqual(b.breakpoints.map(x=>x.verified),[true,false]);
 const at=async()=>{const f=(await dap.req('stackTrace')).stackFrames[0];return [path.basename(f.source.path),f.name,f.line];};
 await dap.stop('configurationDone');
 assert.deepEqual(await at(),['main.akdl','Fcc_MAIN',4]);
 await dap.stop('continue');
 assert.deepEqual(await at(),['base.akdl','Fcc_BASE',2]);
 await dap.stop('stepOut');
 assert.deepEqual(await at(),['util.akdl','Fcc_DOBRO',6]);
 const vars=(await dap.req('variables',{variablesReference:1})).variables;
 assert.equal(vars.find(v=>v.name==='$VR_D').value,'10');
 await dap.stop('stepOut');
 assert.deepEqual(await at(),['main.akdl','Fcc_MAIN',6]);
 await dap.stop('stepIn');
 assert.deepEqual(await at(),['nat.akdl','Fcc_TRIPLO',3]);
 await dap.close();
 pass('MODULES breakpoints and steps inside imported files');
};
