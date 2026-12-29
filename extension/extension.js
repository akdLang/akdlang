'use strict';
const {execFile}=require('child_process');
const fs=require('fs');
const path=require('path');
const textos=require('./textos');
const {say}=textos;
const diagnostics=require('./diagnostics');
const intellisense=require('./intellisense');
const debug=require('./debugger');

const executable=file=>{try{fs.accessSync(file,fs.constants.X_OK);return fs.statSync(file).isFile();}catch(_){return false;}};
// Only the setting and the PATH. A compiler inside the project is never run
// without being named in the settings of the user.
async function locateCompiler(file,folder,configured){
 const wanted=configured?[path.resolve(folder||path.dirname(file||'/'),configured)]:(process.env.PATH||'').split(path.delimiter).filter(path.isAbsolute).map(d=>path.join(d,'akdlangc'));
 const found=wanted.find(executable);
 if(!found)throw Error(say('Compilador akdlangc não encontrado. Instale o pacote akdlang ou informe akdlang.compilerPath nas configurações.'));
 return found;
}

function activate(context,vscode=require('vscode')){
 const settings=uri=>vscode.workspace.getConfiguration('akdlang',uri);
 const compiler=uri=>locateCompiler(uri?.fsPath,uri&&vscode.workspace.getWorkspaceFolder(uri)?.uri.fsPath,settings(uri).get('compilerPath',''));
 const status=vscode.window.createStatusBarItem?.(vscode.StatusBarAlignment.Right,90);
 function show(){
  if(!status)return;
  const [,flag,name]=textos.languages.find(l=>l[0]===textos.language())||textos.languages[0];
  status.text=`${flag} akdLang`;
  status.tooltip=`${say('Idioma da akdLang')}: ${name}`;
  status.command='akdlang.selectLanguage';
  if(vscode.window.activeTextEditor?.document.languageId==='akdlang')status.show();else status.hide();
 }
 // The choice of the editor, then the one stored by "akdlangc config", then
 // English. The language of the system is never used.
 let generation=0, refreshDiagnostics=()=>{}, source;
 async function chooseLanguage(){
  const request=++generation;
  let code=settings().get('language','auto');
  if(!textos.languages.some(l=>l[0]===code)){
   code='en-US';
   // A relative path of the compiler is a file of the folder. Nothing of a
   // folder runs before the user trusts it, not even to ask the language.
   if(vscode.workspace.isTrusted)try{
    // Without an akdLang file in front, the last one still locates the compiler.
    const doc=vscode.window.activeTextEditor?.document;
    if(doc?.languageId==='akdlang'&&doc.uri.scheme==='file')source=doc.uri;
    const program=await compiler(source);
    const env={...process.env};delete env.AKDLANG_LANG;
    const answer=await new Promise((yes,no)=>execFile(program,['config','get','language'],{timeout:3000,env},(e,out)=>e?no(e):yes(out.trim())));
    if(textos.languages.some(l=>l[0]===answer))code=answer;
   }catch(_){/* no compiler yet: English */}
  }
  if(request!==generation)return;
  const changed=textos.language()!==code;
  textos.setLanguage(code);show();
  if(changed)refreshDiagnostics();
 }
 async function selectLanguage(){
  const auto={label:say('O mesmo do compilador'),code:'auto'};
  const items=[...textos.languages.map(([code,flag,name])=>({label:`${flag} ${name}`,description:code,code})),auto];
  const chosen=await vscode.window.showQuickPick(items,{matchOnDescription:true,title:say('Idioma da akdLang'),placeHolder:say('Idioma das mensagens da akdLang. As palavras da linguagem não mudam.')});
  if(chosen)await settings().update('language',chosen.code,vscode.ConfigurationTarget.Global);
 }
 async function inTerminal(words){
  await ready;
  const doc=vscode.window.activeTextEditor?.document;
  if(!doc||doc.languageId!=='akdlang'||doc.uri.scheme!=='file')return vscode.window.showErrorMessage(say('Abra um arquivo .akdl salvo.'));
  if(!vscode.workspace.isTrusted)return vscode.window.showErrorMessage(say('Executar e compilar requer workspace confiável.'));
  if(doc.isDirty&&!(await doc.save()))return vscode.window.showErrorMessage(say('Não foi possível salvar o fonte.'));
  try{
   const program=await compiler(doc.uri),file=doc.uri.fsPath;
   // Arguments go apart, so a name with spaces or signs is never a command.
   const task=new vscode.Task({type:'akdlang'},vscode.TaskScope.Workspace,path.basename(file),'akdLang',new vscode.ProcessExecution(program,words(file),{cwd:path.dirname(file),env:{AKDLANG_LANG:textos.language()}}),[]);
   await vscode.tasks.executeTask(task);
  }catch(e){vscode.window.showErrorMessage(e.message);}
 }
 context.subscriptions.push(
  vscode.commands.registerCommand('akdlang.selectLanguage',selectLanguage),
  vscode.commands.registerCommand('akdlang.run',()=>inTerminal(file=>['exec',file])),
  vscode.commands.registerCommand('akdlang.build',()=>inTerminal(file=>[file,'-o',file.replace(/\.akdl$/,'')])),
  vscode.window.onDidChangeActiveTextEditor(()=>{show();if(settings().get('language','auto')==='auto')ready=chooseLanguage();}),
  ...(vscode.window.onDidChangeWindowState?[vscode.window.onDidChangeWindowState(state=>{if(state.focused&&settings().get('language','auto')==='auto')ready=chooseLanguage();})]:[]),
  vscode.workspace.onDidChangeConfiguration(e=>{if(e.affectsConfiguration('akdlang.language')||e.affectsConfiguration('akdlang.compilerPath'))ready=chooseLanguage();}),
  vscode.workspace.onDidGrantWorkspaceTrust(()=>{ready=chooseLanguage();}),
  ...(status?[status]:[]));
 let ready=chooseLanguage();
 const located=async(...a)=>{await ready;return locateCompiler(...a);};
 refreshDiagnostics=diagnostics.register(vscode,context,located);
 intellisense.register(vscode,context);
 debug.register(vscode,context,located);
 return {language:async()=>{await ready;return textos.language();}};
}
module.exports={activate,deactivate(){},locateCompiler};
