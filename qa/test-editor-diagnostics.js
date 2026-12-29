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
const oldHome=process.env.XDG_CONFIG_HOME;
process.env.XDG_CONFIG_HOME=root;
const noop=()=>({dispose(){}});
const event=()=>{const handlers=[];return {on(fn){handlers.push(fn);return noop();},fire(value){for(const fn of handlers)fn(value);}};};
class Range {
 constructor(a,b,c,d){this.start=typeof a==='number'?{line:a,character:b}:a;this.end=typeof a==='number'?{line:c,character:d}:b;}
 isEqual(r){return this.start.line===r.start.line&&this.start.character===r.start.character&&this.end.line===r.end.line&&this.end.character===r.end.character;}
}
const duplicate='Int Fcc_MAINss() ::\n ret 0;\n::EFcc\nInt Fcc_MAINss() ::\n ret 0;\n::EFcc\n';
let source=duplicate,items=[],provider,choice='en-US';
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
  getConfiguration:()=>({get:(key,fallback)=>key==='compilerPath'?compiler:key==='language'?choice:fallback,update:async(key,value)=>{assert.equal(key,'language');choice=value;config.fire({affectsConfiguration:k=>k==='akdlang'||k==='akdlang.language'});}}),
  onDidOpenTextDocument:noop,onDidChangeTextDocument:change.on,onDidCloseTextDocument:noop,onDidChangeConfiguration:config.on,onDidGrantWorkspaceTrust:noop},
 languages:{createDiagnosticCollection:()=>({...noop(),set:(uri,values)=>{items=values;},delete:()=>{items=[];}}),
  registerCodeActionsProvider:(_,p)=>{provider=p;return noop();},registerCompletionItemProvider:noop,registerHoverProvider:noop,registerDefinitionProvider:noop,registerSignatureHelpProvider:noop},
 debug:{registerDebugAdapterDescriptorFactory:noop,registerDebugConfigurationProvider:noop}
};
const context={subscriptions:[]};
const wait=async predicate=>{for(let n=0;n<200;n++){if(predicate())return;await new Promise(r=>setTimeout(r,20));}throw Error('Timed out: '+JSON.stringify(items));};
const setSource=s=>{source=s;doc.version++;change.fire({document:doc});};
const actionList=()=>provider.provideCodeActions(doc,items[0].range,{diagnostics:[{...items[0]}]});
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
  const actions=actionList();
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
 const operator=actionList()[0];assert.ok(operator.isPreferred);
 assert.equal((await validate(compiler,apply(operator),uri.fsPath)).error,null);
 const oldItem=items[0];setSource('Int Fcc_MAIN() ::\n ret 0;\n::EFcc\n');
 assert.deepEqual(provider.provideCodeActions(doc,oldItem.range,{diagnostics:[oldItem]}),[]);
 console.log('PASS: preferred operator repair and stale diagnostics rejected');
 setSource('Void Fcc_F(REF Int $VR_A) :: ::EFcc\nInt Fcc_MAIN() :: Int $VR_X; Fcc_F($VR_X); ret 0; ::EFcc\n');
 await wait(()=>items[0]?.code==='AKD315');
 const ref=actionList()[0];assert.ok(ref&&!ref.isPreferred);
 assert.equal((await validate(compiler,apply(ref),uri.fsPath)).error,null);
 console.log('PASS: REF Quick Fix compiles');
 setSource('Int Fcc_MAIN() :: ret 0; ::EFcc\nInt Fcc_F() :: ret 1; ::EFcc\nInt Fcc_F() :: ret 2; ::EFcc\nInt Fcc_F_2() :: ret 3; ::EFcc\n');
 await wait(()=>items[0]?.code==='AKD302');
 const rename=actionList();assert.equal(rename.length,1);assert.equal(rename[0].edit.replacement,'Fcc_F_3');
 assert.equal((await validate(compiler,apply(rename[0]),uri.fsPath)).error,null);
 console.log('PASS: duplicate rename avoids existing identities');
 // A folder with its own program at the relative path of the settings.
 const tool=path.join(root,'tools/akdlangc'),ran=path.join(root,'ran');
 fs.mkdirSync(path.dirname(tool));
 fs.writeFileSync(tool,`#!/bin/sh\necho "$@" >> '${ran}'\necho ja-JP\n`,{mode:0o755});
 const focused=event(),switched=event(),changed=event(),granted=event();
 const workspace={...mock.workspace,isTrusted:false,onDidChangeConfiguration:changed.on,onDidGrantWorkspaceTrust:granted.on,
  getConfiguration:()=>({get:(key,fallback)=>key==='compilerPath'?'tools/akdlangc':key==='language'?'auto':fallback})};
 const second={subscriptions:[]};
 const folder=activate(second,{...mock,workspace,window:{...mock.window,onDidChangeActiveTextEditor:switched.on,onDidChangeWindowState:focused.on}});
 try{
  assert.equal(await folder.language(),'en-US');
  for(const again of [()=>focused.fire({focused:true}),()=>switched.fire(mock.window.activeTextEditor),()=>changed.fire({affectsConfiguration:()=>true})]){
   again();assert.equal(await folder.language(),'en-US');
  }
  await new Promise(r=>setTimeout(r,1200)); // longer than the delay of the diagnostics
  assert.ok(!fs.existsSync(ran),'ran a program of an untrusted folder');
  workspace.isTrusted=true;granted.fire();
  assert.equal(await folder.language(),'ja-JP');
  assert.match(fs.readFileSync(ran,'utf8'),/^config get language$/m);
 }finally{for(const sub of second.subscriptions)sub?.dispose?.();}
 console.log('PASS: untrusted folder runs nothing until trust is granted');
})().catch(e=>{console.error(e);process.exitCode=1;}).finally(()=>{
 for(const sub of context.subscriptions)sub?.dispose?.();
 if(oldHome===undefined)delete process.env.XDG_CONFIG_HOME;else process.env.XDG_CONFIG_HOME=oldHome;
 fs.rmSync(root,{recursive:true,force:true});
});
