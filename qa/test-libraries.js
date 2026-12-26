'use strict';
// Sprint 09: the libraries of bibliotecas/ in the editor and in the debugger.
const {execFileSync}=require('child_process');
const assert=require('node:assert/strict');
const fs=require('fs').promises;
const path=require('path');
const {validate}=require('./diagnostics');
const {register,catalog}=require('./intellisense');

module.exports=async({compiler,tmp,pass,session})=>{
 const libs=['AKSTR','AKCONVERT','AKFORMAT','AKTIME','AKJSON','AKCSV','AKREGEX','AKDB','AKNET','AKGEOMATH','AKUNIT','AKPHYS','AKASTRO','AKOPT','AKODE','AKFFT','AKSIGNAL','AKPIXEL','AKSYS','AKCRYPTO','AKQUALY'];
 const providers={};
 class Range{constructor(start,end){this.start=start;this.end=end;}}
 class Md{constructor(){this.value='';}appendCodeblock(t){this.value+=t;}appendText(t){this.value+=t;}}
 const keep=name=>(_,provider)=>{providers[name]=provider;return {dispose(){}};};
 register({Range,Position:class{},MarkdownString:Md,Hover:class{constructor(contents){this.contents=contents;}},
  CompletionItem:class{constructor(label){this.label=label;}},CompletionItemKind:{},
  SignatureInformation:class{constructor(label){this.label=label;}},ParameterInformation:class{},SignatureHelp:class{},
  languages:{registerCompletionItemProvider:keep('completion'),registerHoverProvider:keep('hover'),registerDefinitionProvider:keep('definition'),registerSignatureHelpProvider:keep('signature')}},{subscriptions:[]});
 const document=text=>({getText:r=>r?text.slice(r.start.character,r.end.character):text,offsetAt:p=>p.character,positionAt:character=>({line:0,character}),lineAt:()=>({text}),
  getWordRangeAtPosition(p,re){for(const m of text.matchAll(new RegExp(re.source,'g')))if(m.index<=p.character&&p.character<=m.index+m[0].length)return new Range({line:0,character:m.index},{line:0,character:m.index+m[0].length});}});
 const labels=text=>providers.completion.provideCompletionItems(document(text),{line:0,character:text.length}).map(x=>x.label);

 const offered=labels('CALL_LIB ');
 for(const lib of libs){assert.ok(offered.includes(lib),lib);assert.ok(catalog.filter(f=>f.lib===lib).length>5,lib);}
 for(const type of ['Csv','Database','DbResult','HttpResponse','Image','Json','Qualy','Socket','StrList'])assert.ok(labels('').includes(type),type);
 pass('LIBRARIES completion of libraries and types');

 const use='CALL_LIB AKJSON; Json $VR_J=Fcc_JSONGET($VR_X,"a");';
 const at=n=>({line:0,character:use.indexOf('Fcc_JSONGET')+n});
 assert.ok(providers.hover.provideHover(document(use),at(6)).contents.value.includes('Json Fcc_JSONGET(Json Objeto, Str Nome)'));
 assert.equal(providers.signature.provideSignatureHelp(document(use),at(12)).signatures[0].label,'Json Fcc_JSONGET(Json Objeto, Str Nome)');
 pass('LIBRARIES hover and signature');

 // One call of each library, so the catalog and the compiler agree on the names.
 const file=path.join(await fs.realpath(tmp),'bibliotecas.akdl');
 const text=libs.map(l=>`CALL_LIB ${l};\n`).join('')+'Int Fcc_MAIN() ::\n Json $VR_J = Fcc_JSONPARSE("[1,2]");\n Json $VR_N;\n Psh >> Fcc_JSONLEN($VR_J);\n ret 0;\n::EFcc\n';
 await fs.writeFile(file,text);
 let r=await validate(compiler,text,file);
 assert.equal(r.error,null);
 r=await validate(compiler,text.replace('CALL_LIB AKJSON;\n',''),file);
 assert.match(r.diagnostics[0].message,/CALL_LIB AKJSON/);
 pass('LIBRARIES diagnostics');

 // Programs that load components keep running where glibc is 2.35.
 const dynamic=path.join(path.dirname(file),'componente');
 await fs.writeFile(dynamic+'.akdl','CALL_LIB AKREGEX;\nInt Fcc_MAIN() ::\n Psh >> Fcc_REGEXTEST("a","a");\n ret 0;\n::EFcc\n');
 execFileSync(compiler,[dynamic+'.akdl','-o',dynamic]);
 const needed=[...(await fs.readFile(dynamic,'latin1')).matchAll(/GLIBC_2\.(\d+)/g)].map(m=>+m[1]);
 assert.ok(needed.length>5);assert.ok(Math.max(...needed)<=35,`GLIBC_2.${Math.max(...needed)}`);
 pass('LIBRARIES glibc 2.35 is enough');

 const dap=session();
 await dap.launch({program:file,stopOnEntry:false});
 await dap.req('setBreakpoints',{source:{path:file},breakpoints:[{line:libs.length+4}]});
 await dap.stop('configurationDone');
 const vars=(await dap.req('variables',{variablesReference:1})).variables;
 assert.deepEqual(vars.map(v=>[v.name,v.type]),[['$VR_J','Objeto'],['$VR_N','Objeto']]);
 assert.deepEqual(vars.map(v=>v.value),['<referencia>','<nulo>']);
 await dap.close();
 pass('LIBRARIES objects in the debugger');
};
