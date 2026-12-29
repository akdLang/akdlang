'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const os=require('node:os');
const {execFileSync}=require('node:child_process');
const compiler=path.resolve(process.argv[2]||'./akdlangc');
const root=fs.mkdtempSync(path.join(os.tmpdir(),'akd-editor-diagnostics-'));
const installed=path.join(root,'extension');
fs.mkdirSync(installed);
fs.copyFileSync(path.join(__dirname,'../extension/extension.js'),path.join(installed,'extension.js'));
for(const name of ['diagnostics.js','textos.js','textos.json','intellisense.js','debugger.js','catalog.json','snippets'])
 fs.cpSync(path.join(__dirname,name),path.join(installed,name),{recursive:true});
const {activate}=require(path.join(installed,'extension.js'));
const {languages}=require(path.join(installed,'textos.js'));
const table=require(path.join(installed,'textos.json')).texts;
const {validate}=require(path.join(installed,'diagnostics.js'));
const {programFunctions}=require(path.join(installed,'intellisense.js'));
const oldHome=process.env.XDG_CONFIG_HOME;
process.env.XDG_CONFIG_HOME=root;
const noop=()=>({dispose(){}});
const event=()=>{const handlers=[];return {on(fn){handlers.push(fn);return noop();},fire(value){for(const fn of handlers)fn(value);}};};
class Range {
 constructor(a,b,c,d){this.start=typeof a==='number'?{line:a,character:b}:a;this.end=typeof a==='number'?{line:c,character:d}:b;}
 isEqual(r){return this.start.line===r.start.line&&this.start.character===r.start.character&&this.end.line===r.end.line&&this.end.character===r.end.character;}
}
const duplicate='Int Fcc_MAINss() ::\n ret 0;\n::EFcc\nInt Fcc_MAINss() ::\n ret 0;\n::EFcc\n';
let program=compiler,source=duplicate,items=[],provider,choice='en-US';
const uri={scheme:'file',fsPath:path.join(root,'test.akdl'),toString(){return this.fsPath;}};
const doc={uri,languageId:'akdlang',version:1,getText:()=>source,get lineCount(){return source.split('\n').length;},
 positionAt(o){const lines=source.slice(0,o).split('\n');return {line:lines.length-1,character:lines.at(-1).length};},
 offsetAt(p){return source.split('\n').slice(0,p.line).reduce((n,l)=>n+l.length+1,0)+p.character;},
 lineAt:line=>({text:source.split('\n')[line]})};
const config=event(),focus=event(),change=event(),active=event(),commands=new Map();
let selected;
const mock={
 Range, Diagnostic:class{constructor(range,message,severity){Object.assign(this,{range,message,severity});}}, DiagnosticSeverity:{Error:0,Warning:1},
 CodeAction:class{constructor(title,kind){Object.assign(this,{title,kind});}},CodeActionKind:{QuickFix:'quickfix'},
 WorkspaceEdit:class{replace(uri,range,replacement){Object.assign(this,{uri,range,replacement});}},
 StatusBarAlignment:{Right:1},ConfigurationTarget:{Global:1},
 commands:{registerCommand:(name,fn)=>{commands.set(name,fn);return noop();}},
 window:{activeTextEditor:{document:doc},createOutputChannel:()=>({...noop(),appendLine(){}}),createStatusBarItem:()=>({...noop(),show(){},hide(){}}),
  onDidChangeActiveTextEditor:active.on,onDidChangeWindowState:focus.on,showQuickPick:async list=>list.find(x=>x.code===selected)},
 workspace:{isTrusted:true,textDocuments:[doc],getWorkspaceFolder:()=>({uri:{fsPath:root}}),
  getConfiguration:()=>({get:(key,fallback)=>key==='compilerPath'?program:key==='language'?choice:fallback,update:async(key,value)=>{assert.equal(key,'language');choice=value;config.fire({affectsConfiguration:k=>k==='akdlang'||k==='akdlang.language'});}}),
  onDidOpenTextDocument:noop,onDidChangeTextDocument:change.on,onDidCloseTextDocument:noop,onDidChangeConfiguration:config.on,onDidGrantWorkspaceTrust:noop},
 languages:{createDiagnosticCollection:()=>({...noop(),set:(uri,values)=>{items=values;},delete:()=>{items=[];}}),
  registerCodeActionsProvider:(_,p)=>{provider=p;return noop();},registerCompletionItemProvider:noop,registerHoverProvider:noop,registerDefinitionProvider:noop,registerSignatureHelpProvider:noop},
 debug:{registerDebugAdapterDescriptorFactory:noop,registerDebugConfigurationProvider:noop}
};
const context={subscriptions:[]};
const wait=async predicate=>{for(let n=0;n<200;n++){if(predicate())return;await new Promise(r=>setTimeout(r,20));}throw Error('Timed out: '+JSON.stringify(items));};
const setSource=s=>{source=s;doc.version++;change.fire({document:doc});};
const actionList=async()=>provider.provideCodeActions(doc,items[0].range,{diagnostics:[{...items[0]}]});
const apply=action=>source.slice(0,doc.offsetAt(action.edit.range.start))+action.edit.replacement+source.slice(doc.offsetAt(action.edit.range.end));
(async()=>{
 const api=activate(context,mock);
 for(const [lang] of languages){
  selected=lang;
  await commands.get('akdlang.selectLanguage')();
  assert.equal(await api.language(),lang);
  const category=table.Semantica[lang],hint=table['Use um nome diferente ou remova a declaracao repetida.'][lang];
  await wait(()=>items[0]?.message.includes(category+':')&&items[0].message.includes(hint));
  const raw=(await validate(compiler,source,uri.fsPath)).diagnostic;
  assert.ok(items[0].message.includes(raw.text));
  assert.equal(items[0].code,'AKD302');
  assert.equal(source.slice(doc.offsetAt(items[0].range.start),doc.offsetAt(items[0].range.end)),'Fcc_MAINss');
  const actions=(await actionList());
  assert.equal(actions.length,2);
  assert.equal(actions[0].title,table['Renomear apenas esta declaracao para {0}'][lang].replace('{0}','Fcc_MAINss_2'));
  assert.equal(actions[1].title,table['Usar Fcc_MAIN como ponto de entrada'][lang]);
  assert.ok(actions.every(x=>!x.isPreferred));
  assert.equal((await validate(compiler,apply(actions[1]),uri.fsPath)).error,null);
  console.log('PASS: locale, duplicate declaration, Quick Fix and compiler validation '+lang);
 }
 selected='auto';execFileSync(compiler,['config','set','language','fr-FR']);
 await commands.get('akdlang.selectLanguage')();assert.equal(await api.language(),'fr-FR');
 await wait(()=>items[0]?.message.includes(table.Semantica['fr-FR']+':'));
 execFileSync(compiler,['config','set','language','en-US']);focus.fire({focused:true});
 await wait(()=>items[0]?.message.includes(table.Semantica['en-US']+':'));
 assert.equal(await api.language(),'en-US');console.log('PASS: auto refresh follows compiler preference on focus');
 setSource('Int Fcc_MAIN() ::\n Psh > 1;\n ret 0;\n::EFcc\n');
 await wait(()=>items[0]?.code==='AKD201');
 const operator=(await actionList())[0];assert.ok(operator.isPreferred);
 assert.equal((await validate(compiler,apply(operator),uri.fsPath)).error,null);
 const oldItem=items[0];setSource('Int Fcc_MAIN() ::\n ret 0;\n::EFcc\n');
 assert.deepEqual(provider.provideCodeActions(doc,oldItem.range,{diagnostics:[oldItem]}),[]);
 console.log('PASS: preferred operator repair and stale diagnostics rejected');
 setSource('Void Fcc_F(REF Int $VR_A) :: ::EFcc\nInt Fcc_MAIN() :: Int $VR_X; Fcc_F($VR_X); ret 0; ::EFcc\n');
 await wait(()=>items[0]?.code==='AKD315');
 const ref=(await actionList())[0];assert.ok(ref&&!ref.isPreferred);
 assert.equal((await validate(compiler,apply(ref),uri.fsPath)).error,null);
 console.log('PASS: REF Quick Fix compiles');
 setSource('Int Fcc_MAIN() :: ret 0; ::EFcc\nInt Fcc_F() :: ret 1; ::EFcc\nInt Fcc_F() :: ret 2; ::EFcc\nInt Fcc_F_2() :: ret 3; ::EFcc\n');
 await wait(()=>items[0]?.code==='AKD302');
 const rename=(await actionList());assert.equal(rename.length,1);assert.equal(rename[0].edit.replacement,'Fcc_F_3');
 assert.equal((await validate(compiler,apply(rename[0]),uri.fsPath)).error,null);
 console.log('PASS: duplicate rename avoids existing identities');
 // The name is the one of the declaration, not one inside a comment.
 for(const [between,name] of [[' // Fcc_G\n ','Fcc_F'],[' /* Fcc_G */ ','Fcc_F'],[' // "Fcc_G\n','Fcc_F']]){
  setSource('Int Fcc_F() :: ret 1; ::EFcc\nInt Fcc_F'+between+'() :: ret 1; ::EFcc\nInt Fcc_MAIN() :: ret 0; ::EFcc\n');
  await wait(()=>items[0]?.code==='AKD302');
  assert.equal(doc.offsetAt(items[0].range.start),source.lastIndexOf(name+between));
  assert.equal(doc.offsetAt(items[0].range.end)-doc.offsetAt(items[0].range.start),name.length);
  const [fix]=(await actionList());assert.equal(fix.edit.replacement,'Fcc_F_2');
  assert.equal((await validate(compiler,apply(fix),uri.fsPath)).error,null);
 }
 console.log('PASS: duplicate name followed by a comment');
 // The names of all the modules of the program, also through another module
 // and with a cycle, which the compiler reports by itself.
 fs.writeFileSync(path.join(root,'mod.akdl'),'IMPORT "lib/fim.akdl";\nInt Fcc_F_2() :: ret 2; ::EFcc\n');
 fs.mkdirSync(path.join(root,'lib'));
 fs.writeFileSync(path.join(root,'lib/fim.akdl'),'Int Fcc_F_3() :: ret 3; ::EFcc\n');
 setSource('IMPORT "mod.akdl";\nInt Fcc_F() :: ret 1; ::EFcc\nInt Fcc_F() :: ret 2; ::EFcc\nInt Fcc_MAIN() :: ret 0; ::EFcc\n');
 await wait(()=>items[0]?.code==='AKD302');
 const free=(await actionList())[0];assert.equal(free.edit.replacement,'Fcc_F_4');
 assert.equal((await validate(compiler,apply(free),uri.fsPath)).error,null);
 fs.writeFileSync(path.join(root,'lib/fim.akdl'),'IMPORT "../mod.akdl";\nIMPORT "ausente.akdl";\nIMPORT "..";\n');
 assert.deepEqual([...programFunctions(source,uri.fsPath)].sort(),['Fcc_F','Fcc_F_2','Fcc_MAIN']);
 console.log('PASS: duplicate rename avoids the names of imported modules');
 // REF is offered only where the argument is then valid.
 const call=(argument,rest='')=>'STRUCT PAR ::\n Int $VR_N;\n::ESTRUCT\nVoid Fcc_F(REF Int $VR_A) :: ::EFcc\nVoid Fcc_G(REF Int $VR_A, REF Int $VR_B) :: ::EFcc\nInt Fcc_MAIN() ::\n Int $VR_X; Double $VR_D; CONST Int $VR_C=1; Int $VR_V[3]; Int $VR_M[2][2]; PAR $VR_P;\n '+(argument.startsWith('Fcc_')?argument:'Fcc_F('+argument+')')+';\n'+rest+' ret 0;\n::EFcc\n';
 for(const [argument,offered] of [['$VR_X',1],['$VR_V[$VR_X+1]',1],['$VR_P.$VR_N',1],['$VR_X /* , + */ ',1],['Fcc_G($VR_X, $VR_X)',1],
  ['Fcc_F($VR_X, 1)',1],['Fcc_G($VR_X)',1],['Fcc_F($VR_X',0],['$VR_M[1]',0],
  ['$VR_X+1',0],['$VR_C',0],['$VR_D',0],['$VR_NADA',0],['$VR_V',0]]){
  setSource(call(argument));
  await wait(()=>items[0]?.code==='AKD315');
  assert.equal((await actionList()).length,offered,argument);
 }
 setSource(call('$VR_X',' Psh >> $VR_NADA;\n')); // another error stays
 await wait(()=>items.length===2);assert.equal((await actionList()).length,1);
 setSource(call('Fcc_G($VR_X, $VR_X)'));await wait(()=>items[0]?.code==='AKD315');
 setSource(apply((await actionList())[0]));await wait(()=>items[0]?.code==='AKD315');
 assert.equal((await validate(compiler,apply((await actionList())[0]),uri.fsPath)).error,null);
 console.log('PASS: REF Quick Fix only where it is enough');
 // The diagnostics do not wait for the check of the corrections, which happens
 // once, when the user asks for them, and is dropped if the text changes.
 const log=path.join(root,'calls'),counted=path.join(root,'counted');
 fs.writeFileSync(counted,`#!/bin/sh\necho x >> '${log}'\nexec '${compiler}' "$@"\n`,{mode:0o755});
 const calls=()=>fs.existsSync(log)?fs.readFileSync(log,'utf8').length/2:0;
 program=counted;
 setSource('Void Fcc_F(REF Int $VR_A) :: ::EFcc\nInt Fcc_MAIN() ::\n Int $VR_X;\n'+' Fcc_F($VR_X);\n'.repeat(15)+' ret 0;\n::EFcc\n');
 await wait(()=>items.length===15);
 assert.equal(calls(),1);
 assert.equal((await actionList()).length,1);assert.equal((await actionList()).length,1);
 assert.equal(calls(),2);
 const late=provider.provideCodeActions(doc,items[1].range,{diagnostics:[items[1]]});
 setSource(source+' ');assert.deepEqual(await late,[]);
 program=compiler;
 console.log('PASS: corrections are checked only on request');
 // The text changes while the compiler runs: that run is stopped, and only the
 // diagnostics of the new text are shown.
 const slow=path.join(root,'slow'),started=path.join(root,'started');
 fs.writeFileSync(slow,`#!/bin/sh\necho $$ > '${started}'\nexec sleep 30\n`,{mode:0o755});
 program=slow;setSource('Int Fcc_MAIN() ::\n ret $VR_NADA;\n::EFcc\n');
 await wait(()=>fs.existsSync(started)&&fs.readFileSync(started,'utf8').endsWith('\n'));
 const running=()=>{try{process.kill(Number(fs.readFileSync(started,'utf8')),0);return true;}catch(_){return false;}};
 assert.ok(running());
 program=compiler;setSource('Int Fcc_MAIN() ::\n Psh > 1;\n ret 0;\n::EFcc\n');
 await wait(()=>!running());
 await wait(()=>items.length===1&&items[0].code==='AKD201');
 console.log('PASS: a change stops the check of the old text');
 // A folder with its own program at the relative path of the settings.
 const tool=path.join(root,'tools/akdlangc'),ran=path.join(root,'ran');
 fs.mkdirSync(path.dirname(tool));
 fs.writeFileSync(tool,`#!/bin/sh\necho "$@" >> '${ran}'\necho ja-JP\n`,{mode:0o755});
 const focused=event(),switched=event(),changed=event(),granted=event();
 const workspace={...mock.workspace,isTrusted:false,onDidChangeConfiguration:changed.on,onDidGrantWorkspaceTrust:granted.on,
  getConfiguration:()=>({get:(key,fallback)=>key==='compilerPath'?'tools/akdlangc':key==='language'?'auto':fallback})};
 const window={...mock.window,onDidChangeActiveTextEditor:switched.on,onDidChangeWindowState:focused.on,showErrorMessage:text=>{errors.push(text);}};
 const tasks=[],errors=[],second={subscriptions:[]};
 const run={TaskScope:{Workspace:1},Task:class{constructor(...a){this.program=a[4].program;}},ProcessExecution:class{constructor(program){this.program=program;}},tasks:{executeTask:async x=>{tasks.push(x);}}};
 const folder=activate(second,{...mock,...run,workspace,window});
 try{
  assert.equal(await folder.language(),'en-US');
  for(const again of [()=>focused.fire({focused:true}),()=>switched.fire(mock.window.activeTextEditor),()=>changed.fire({affectsConfiguration:()=>true})]){
   again();assert.equal(await folder.language(),'en-US');
  }
  for(const name of ['akdlang.run','akdlang.build'])await commands.get(name)();
  assert.equal(tasks.length,0);
  assert.deepEqual(errors,Array(2).fill(table['Executar e compilar requer workspace confiável.']['en-US']));
  await new Promise(r=>setTimeout(r,1200)); // longer than the delay of the diagnostics
  assert.ok(!fs.existsSync(ran),'ran a program of an untrusted folder');
  workspace.isTrusted=true;granted.fire();
  assert.equal(await folder.language(),'ja-JP');
  assert.match(fs.readFileSync(ran,'utf8'),/^config get language$/m);
  for(const name of ['akdlang.run','akdlang.build'])await commands.get(name)();
  assert.deepEqual(tasks.map(x=>x.program),[tool,tool]);
  assert.equal(errors.length,2);
  // Another panel in front, or none, keeps the language of the compiler.
  for(const editor of [undefined,{document:{languageId:'json',uri:{scheme:'untitled',fsPath:'x'}}}]){
   window.activeTextEditor=editor;switched.fire(editor);assert.equal(await folder.language(),'ja-JP');
  }
 }finally{for(const sub of second.subscriptions)sub?.dispose?.();}
 console.log('PASS: untrusted folder runs nothing until trust is granted');
 console.log('PASS: language stays without an akdLang file in front');
})().catch(e=>{console.error(e);process.exitCode=1;}).finally(()=>{
 for(const sub of context.subscriptions)sub?.dispose?.();
 if(oldHome===undefined)delete process.env.XDG_CONFIG_HOME;else process.env.XDG_CONFIG_HOME=oldHome;
 fs.rmSync(root,{recursive:true,force:true});
});
