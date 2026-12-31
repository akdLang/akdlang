'use strict';
const assert=require('node:assert/strict');const fs=require('fs').promises;const path=require('path');const os=require('os');const {execFileSync}=require('child_process');const {validate}=require('./diagnostics');const {symbols,catalog,pathFields}=require('./intellisense');const {Adapter}=require('./debugger');
const compiler=path.resolve(process.argv[2]||'./akdlangc');let passed=0;function pass(name){console.log('PASS:',name);passed++;}
(async()=>{const tmp=await fs.mkdtemp(path.join(os.tmpdir(),'akdlang-tools-test-'));try{
 const src=path.join(tmp,'program.akdl');const text='Int Fcc_DOUBLE(Int $VR_ARG) ::\n ret $VR_ARG * 2;\n::EFcc\nInt Fcc_MAIN () ::\n Int $VR_X = 2;\n $VR_X = Fcc_DOUBLE($VR_X);\n Psh >> $VR_X \\L;\n ret 0;\n::EFcc\n';await fs.writeFile(src,text);
 let r=await validate(compiler,'Int Fcc_MAIN () ::\n Psh > 1;\n Int $VR_X = "a";\n Psh >> $VR_Y;\n ret 0;\n::EFcc\n');assert.equal(r.error.code,1);assert.deepEqual(r.diagnostics.map(d=>d.line),[1,2,3]);pass('3 independent compile diagnostics');
 r=await validate(compiler,'Int Fcc_MAIN () ::\n Psh >> 1\n Psh > 2;\n ret 0;\n::EFcc\n');assert.equal(r.diagnostics.length,2);pass('missing semicolon recovery');
 r=await validate(compiler,'Int Fcc_MAIN () ::\n @;\n Psh >> \"abc;\n ret 0;\n:EFcc\n');assert.equal(r.error.code,1);assert.deepEqual(r.diagnostics.map(d=>d.line),[1,2,4]);pass('multiple lexical errors with original offsets');
 r=await validate(compiler,text);assert.equal(r.error,null);pass('valid source no diagnostics');
 const s=symbols(text,text.indexOf('Psh'));assert.deepEqual(s.variables.map(v=>v.name),['$VR_X']);assert.deepEqual(s.functions.map(f=>f.name),['Fcc_DOUBLE','Fcc_MAIN']);checkSolverCatalog();assert.ok(catalog.some(f=>f.name==='Fcc_SECANT'&&f.lib==='AKSOLVER'));pass('scope and native function catalog');
 const t='CALL_LIB AKSTAT;\n// Int $VR_FAKE;\n'+text;assert.deepEqual(symbols(t,t.indexOf('Psh')).imports,['AKSTAT']);assert.ok(!symbols(t,t.indexOf('Psh')).variables.some(v=>v.name==='$VR_FAKE'));pass('comments and imports');
 const providers={};class Range{constructor(start,end){this.start=start;this.end=end;}}class Md{constructor(){this.value='';}appendCodeblock(t){this.value+=t;}appendText(t){this.value+=t;}}const mock={Range,CompletionItem:class{constructor(label,kind){this.label=label;this.kind=kind;}},CompletionItemKind:{Module:1,Function:2,Variable:3,Keyword:4,TypeParameter:5},MarkdownString:Md,Hover:class{constructor(contents){this.contents=contents;}},Location:class{constructor(uri,position){this.uri=uri;this.position=position;}},SignatureInformation:class{constructor(label){this.label=label;}},ParameterInformation:class{constructor(label){this.label=label;}},SignatureHelp:class{},languages:{registerCompletionItemProvider:(_,p)=>{providers.completion=p;},registerHoverProvider:(_,p)=>{providers.hover=p;},registerDefinitionProvider:(_,p)=>{providers.definition=p;},registerSignatureHelpProvider:(_,p)=>{providers.signature=p;}}};require('./intellisense').register(mock,{subscriptions:[]});
 function document(str){const lines=str.split('\n');const pos=o=>{let line=0;while(line<lines.length-1&&o>lines[line].length){o-=lines[line++].length+1;}return {line,character:o};};const off=p=>lines.slice(0,p.line).reduce((n,l)=>n+l.length+1,0)+p.character;return {uri:{},getText:r=>r?str.slice(off(r.start),off(r.end)):str,positionAt:pos,offsetAt:off,lineAt:i=>({text:lines[i]}),getWordRangeAtPosition(p,re){for(const m of str.matchAll(new RegExp(re.source,'g'))){if(off(p)>=m.index&&off(p)<=m.index+m[0].length)return new Range(pos(m.index),pos(m.index+m[0].length));}}};}
 const typed='CALL_LIB AKSTAT;\nInt Fcc_MAIN () ::\n Vector $VT_X[2] = {1,2};\n Psh >> Fcc_MEAN($VT_X);\n ret 0;\n::EFcc\n';let doc=document(typed),pos=doc.positionAt(typed.indexOf('Fcc_MEAN')+4);assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes('AKSTAT'));assert.ok(providers.completion.provideCompletionItems(doc,pos).some(x=>x.label==='$VT_X'));pass('completion and hover providers');
 pos=doc.positionAt(typed.indexOf('$VT_X',typed.indexOf('Fcc_MEAN'))+3);assert.equal(providers.definition.provideDefinition(doc,pos).position.line,2);pos=doc.positionAt(typed.indexOf('Fcc_MEAN(')+9);assert.ok(providers.signature.provideSignatureHelp(doc,pos).signatures[0].label.includes('Vector'));pass('definition and signature providers');
 doc=document('CALL_LIB AK');assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(11)).some(x=>x.label==='AKSTAT'));assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(11)).some(x=>x.label==='AKFLUX'));assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(11)).some(x=>x.label==='AKSOLVER'));pass('library completion provider');
 checkJacobi(providers,document);
 checkGaussSeidel(providers,document);
 checkNewtonSystem(providers,document);
 const errorSrc=path.join(tmp,'error.akdl');await fs.writeFile(errorSrc,'Int Fcc_MAIN () ::\n Int $VR_X = 4;\n Psh >> $VR_X / 0;\n ret 0;\n::EFcc\n');const bin=path.join(tmp,'error');execFileSync(compiler,[errorSrc,'-o',bin]);try{execFileSync(bin,[],{stdio:'pipe'});assert.fail('expected runtime failure');}catch(e){assert.equal(e.status,2);assert.ok(e.stderr.toString().includes(`AKD_RUNTIME ${errorSrc}:3: divisao Int por zero`));}pass('runtime error source line');
 const nested=path.join(tmp,'nested.akdl');await fs.writeFile(nested,'Int Fcc_F() ::\n ret 1 / 0;\n::EFcc\nInt Fcc_MAIN () ::\n Psh >> Fcc_F();\n ret 0;\n::EFcc\n');execFileSync(compiler,[nested,'-o',bin]);try{execFileSync(bin,[],{stdio:'pipe'});assert.fail('expected runtime failure');}catch(e){assert.equal(e.status,2);assert.ok(e.stderr.toString().includes(`AKD_RUNTIME ${nested}:2:`));}pass('runtime error inside called function');
 class Emitter{constructor(){this.listeners=[];this.event=fn=>{this.listeners.push(fn);return {dispose(){}};};}fire(m){for(const f of this.listeners)f(m);}dispose(){}}
 const vscode={EventEmitter:Emitter,Uri:{file:fsPath=>({fsPath})},workspace:{isTrusted:true,getWorkspaceFolder:()=>undefined,openTextDocument:async()=>({isDirty:false}),getConfiguration:()=>({get:()=>''})}};
 let adapter;let seq=1;let messages=[];const waiters=[];const wait=(predicate)=>new Promise((resolve,reject)=>{const old=messages.find(predicate);if(old)return resolve(old);const timer=setTimeout(()=>reject(Error('DAP timeout: '+JSON.stringify(messages.slice(-8)))),5000);waiters.push(m=>{if(predicate(m)){clearTimeout(timer);resolve(m);return true;}return false;});});
 function init(){adapter=new Adapter(vscode,async()=>compiler);messages=[];adapter.onDidSendMessage(m=>{messages.push(m);for(let i=waiters.length-1;i>=0;i--)if(waiters[i](m))waiters.splice(i,1);});}
 async function req(command,args={}){const q={type:'request',seq:seq++,command,arguments:args};await adapter.handleMessage(q);const r=await wait(m=>m.type==='response'&&m.request_seq===q.seq);assert.ok(r.success,r.message);return r.body;}
 async function stoppedAfter(idx){return wait(m=>m.type==='event'&&m.event==='stopped'&&messages.indexOf(m)>=idx);}
 init();await req('initialize');await req('launch',{program:src});const b=await req('setBreakpoints',{source:{path:src},breakpoints:[{line:7},{line:1}]});assert.equal(b.breakpoints[0].verified,true);assert.equal(b.breakpoints[1].verified,false);pass('breakpoint validation');let i=messages.length;await req('configurationDone');await stoppedAfter(i);let st=await req('stackTrace');assert.equal(st.stackFrames[0].line,5);pass('debug stop on entry');
 i=messages.length;await req('next');await stoppedAfter(i);st=await req('stackTrace');assert.equal(st.stackFrames[0].line,6);let vars=await req('variables',{variablesReference:1});assert.equal(vars.variables.find(v=>v.name==='$VR_X').value,'2');pass('step and inspect local');
 i=messages.length;await req('stepIn');await stoppedAfter(i);st=await req('stackTrace');assert.equal(st.stackFrames[0].line,2);vars=await req('variables',{variablesReference:1});assert.equal(vars.variables.find(v=>v.name==='$VR_ARG').value,'2');pass('step into native function');
 i=messages.length;await req('stepOut');await stoppedAfter(i);st=await req('stackTrace');assert.equal(st.stackFrames[0].line,7);assert.equal((await req('evaluate',{expression:'$VR_X',context:'watch'})).result,'4');pass('step out and breakpoint');
 i=messages.length;await req('continue');await wait(m=>m.type==='event'&&m.event==='terminated'&&messages.indexOf(m)>=i);assert.ok(messages.some(m=>m.event==='output'&&m.body.category==='stdout'&&m.body.output.includes('4')));pass('continue native execution and termination');adapter.dispose();
 const input=path.join(tmp,'input.akdl');await fs.writeFile(input,'Int Fcc_MAIN () ::\n Int $VR_X;\n Scn << $VR_X;\n Psh >> $VR_X \\L;\n ret 0;\n::EFcc\n');init();await req('launch',{program:input,stopOnEntry:false});i=messages.length;await req('configurationDone');await req('akdlangInput',{value:'42'});await wait(m=>m.event==='terminated'&&messages.indexOf(m)>=i);assert.ok(messages.some(m=>m.event==='output'&&m.body.category==='stdout'&&m.body.output.includes('42')));pass('debugger program input separate from debug commands');adapter.dispose();
 init();await req('launch',{program:errorSrc,stopOnEntry:false});i=messages.length;await req('configurationDone');await wait(m=>m.event==='terminated'&&messages.indexOf(m)>=i);assert.ok(messages.some(m=>m.event==='output'&&m.body.source?.path===errorSrc&&m.body.line===3));assert.ok(messages.some(m=>m.event==='exited'&&m.body.exitCode===2));pass('debug runtime linked error location');adapter.dispose();
 const aggregates=path.join(tmp,'aggregates.akdl');await fs.writeFile(aggregates,'CALL_LIB AKTRIX;\nInt Fcc_MAIN () ::\n Int $VR_A[3] = {1,2,3};\n Vector $VT_V[2] = {4,5};\n Matrix $VT_M[2][2] = {{1,2},{3,4}};\n Str $VR_S = "hi";\n Psh >> $VT_V \\L;\n ret 0;\n::EFcc\n');init();await req('launch',{program:aggregates,stopOnEntry:false});await req('setBreakpoints',{source:{path:aggregates},breakpoints:[{line:7}]});i=messages.length;await req('configurationDone');await stoppedAfter(i);vars=await req('variables',{variablesReference:1});assert.equal(vars.variables.find(v=>v.name==='$VR_A').value,'[3] {1, 2, 3}');assert.equal(vars.variables.find(v=>v.name==='$VT_V').value,'[2 x 1] {4, 5}');assert.equal(vars.variables.find(v=>v.name==='$VT_M').value,'[2 x 2] {1, 2, 3, 4}');assert.equal(vars.variables.find(v=>v.name==='$VR_S').value,'"hi"');pass('array vector matrix and string previews');await req('disconnect');adapter.dispose();
 init();await req('launch',{program:src,stopOnEntry:false});await req('setBreakpoints',{source:{path:src},breakpoints:[{line:6}]});i=messages.length;await req('configurationDone');await stoppedAfter(i);i=messages.length;await req('next');await stoppedAfter(i);st=await req('stackTrace');assert.equal(st.stackFrames[0].line,7);assert.equal((await req('evaluate',{expression:'$VR_X'})).result,'4');pass('step over native call');await req('disconnect');adapter.dispose();
 const advanced=path.join(tmp,'advanced.akdl');const advText='CALL_LIB AKCOMPLEX;\nCALL_LIB AKMAG;\nInt Fcc_MAIN () ::\n Complex $VR_Z = Fcc_COMPLEX(3,4);\n BigInt $VR_B = Fcc_BIGINT("12345678901234567890");\n BigRat $VR_Q = Fcc_BIGRAT("1/3");\n Psh >> $VR_Q \\L;\n ret 0;\n::EFcc\n';await fs.writeFile(advanced,advText);
 const sym=symbols(advText,advText.indexOf('Psh'));assert.deepEqual(sym.variables.map(v=>v.type),['Complex','BigInt','BigRat']);assert.deepEqual(sym.imports,['AKCOMPLEX','AKMAG']);pass('new type symbols and imports');
 doc=document(advText);pos=doc.positionAt(advText.indexOf('Fcc_BIGINT')+5);assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes('AKMAG'));assert.ok(providers.completion.provideCompletionItems(doc,pos).some(x=>x.label==='Fcc_BIGDECIMAL'));pass('AKMAG documentation and completion');
 init();await req('launch',{program:advanced,stopOnEntry:false});await req('setBreakpoints',{source:{path:advanced},breakpoints:[{line:7}]});i=messages.length;await req('configurationDone');await stoppedAfter(i);vars=await req('variables',{variablesReference:1});assert.equal(vars.variables.find(v=>v.name==='$VR_Z').value,'(3+4i)');assert.equal(vars.variables.find(v=>v.name==='$VR_B').value,'12345678901234567890');assert.equal(vars.variables.find(v=>v.name==='$VR_Q').value,'1/3');assert.equal(vars.variables.find(v=>v.name==='$VR_Q').type,'BigRat');pass('debugger complex and exact number previews');await req('disconnect');adapter.dispose();
 const boolSource='Bool Fcc_ID(Bool $VR_P) :: ret $VR_P; ::EFcc\nInt Fcc_MAIN() ::\n Bool $VR_B=Fcc_ID(TRUE);\n Psh >> $VR_B;\n ret 0;\n::EFcc\n';
 const boolPath=path.join(tmp,'bool.akdl');
 await fs.writeFile(boolPath,boolSource);
 const boolSymbols=symbols(boolSource,boolSource.indexOf('Psh'));
 assert.equal(boolSymbols.functions.find(f=>f.name==='Fcc_ID').type,'Bool');
 assert.equal(boolSymbols.variables.find(v=>v.name==='$VR_B').type,'Bool');
 doc=document(boolSource);
 assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(0)).some(x=>x.label==='Bool'));
 init();
 await req('launch',{program:boolPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:boolPath},breakpoints:[{line:4}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 const boolPreview=vars.variables.find(v=>v.name==='$VR_B');
 assert.equal(boolPreview.type,'Bool');
 assert.equal(boolPreview.value,'1');
 pass('Bool symbols completion and native debug preview');
 await req('disconnect');
 adapter.dispose();
 const byteSource='Byte Fcc_IDB(Byte $VR_P) :: ret $VR_P; ::EFcc\nInt Fcc_MAIN() ::\n Byte $VR_B=Fcc_IDB(Byte(255));\n Psh >> $VR_B;\n ret 0;\n::EFcc\n';
 const bytePath=path.join(tmp,'byte.akdl');
 await fs.writeFile(bytePath,byteSource);
 const byteSymbols=symbols(byteSource,byteSource.indexOf('Psh'));
 assert.equal(byteSymbols.functions.find(f=>f.name==='Fcc_IDB').type,'Byte');
 assert.equal(byteSymbols.variables.find(v=>v.name==='$VR_B').type,'Byte');
 doc=document(byteSource);
 assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(0)).some(x=>x.label==='Byte'));
 init();
 await req('launch',{program:bytePath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:bytePath},breakpoints:[{line:4}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 const bytePreview=vars.variables.find(v=>v.name==='$VR_B');
 assert.equal(bytePreview.type,'Byte');
 assert.equal(bytePreview.value,'255');
 pass('Byte symbols completion and native debug preview');
 await req('disconnect');
 adapter.dispose();
 const charSource='Char Fcc_IDC(Char $VR_P) :: ret $VR_P; ::EFcc\nInt Fcc_MAIN() ::\n Char $VR_B=Fcc_IDC(Char(128512));\n Psh >> $VR_B;\n ret 0;\n::EFcc\n';
 const charPath=path.join(tmp,'char.akdl');
 await fs.writeFile(charPath,charSource);
 const charSymbols=symbols(charSource,charSource.indexOf('Psh'));
 assert.equal(charSymbols.functions.find(f=>f.name==='Fcc_IDC').type,'Char');
 assert.equal(charSymbols.variables.find(v=>v.name==='$VR_B').type,'Char');
 doc=document(charSource);
 assert.ok(providers.completion.provideCompletionItems(doc,doc.positionAt(0)).some(x=>x.label==='Char'));
 init();
 await req('launch',{program:charPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:charPath},breakpoints:[{line:4}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 const charPreview=vars.variables.find(v=>v.name==='$VR_B');
 assert.equal(charPreview.type,'Char');
 assert.equal(charPreview.value,'U+1F600');
 pass('Char symbols completion and native debug preview');
 await req('disconnect');
 adapter.dispose();
 const voidSource='Void Fcc_LOG(Char $VR_C) :: Psh >> $VR_C; ret; ::EFcc';
 const voidSymbols=symbols(voidSource,voidSource.indexOf('Psh'));
 assert.equal(voidSymbols.functions.find(f=>f.name==='Fcc_LOG').type,'Void');
 assert.equal(voidSymbols.variables.find(v=>v.name==='$VR_C').type,'Char');
 const voidDoc=document(voidSource);
 assert.ok(providers.completion.provideCompletionItems(voidDoc,voidDoc.positionAt(0)).some(x=>x.label==='Void'));
 pass('VOID function signature and completion');
 const aliasSource='// DEFINITION Fake = Str;\nDEFINITION Size = Int;\nDEFINITION Count = Size;\nCount Fcc_INC(Size $VR_X) :: Count $VR_Y=$VR_X+1; ret $VR_Y; ::EFcc\nInt Fcc_MAIN() :: Psh >> Fcc_INC(1); ret 0; ::EFcc';
 const where=aliasSource.indexOf('ret $VR_Y');
 const aliasSymbols=symbols(aliasSource,where);
 assert.equal(aliasSymbols.functions.find(f=>f.name==='Fcc_INC').type,'Count');
 assert.equal(aliasSymbols.variables.find(v=>v.name==='$VR_Y').type,'Count');
 const aliasDoc=document(aliasSource);
 const items=providers.completion.provideCompletionItems(aliasDoc,aliasDoc.positionAt(where));
 assert.ok(items.some(x=>x.label==='DEFINITION'));
 assert.ok(items.some(x=>x.label==='Count' && x.detail.includes('Int')));
 assert.ok(!items.some(x=>x.label==='Fake'));
 assert.equal(providers.definition.provideDefinition(aliasDoc,aliasDoc.positionAt(aliasSource.indexOf('Count $VR_Y')+1)).position.line,2);
 pass('DEFINITION canonical completion and navigation');
 const enumSource='/* ENUM Fake :: NADA ::EENUM\n*/ ENUM Cor ::\n VERDE, AZUL\n::EENUM\nDEFINITION Tom = Cor;\nInt Fcc_MAIN() ::\n CONST Int $VR_N = 1;\n Tom $VR_C = AZUL;\n ret 0;\n::EFcc /* $VR_';
 const inside=enumSource.indexOf(' ret 0');
 const enumSymbols=symbols(enumSource,inside);
 assert.deepEqual(enumSymbols.values.map(v=>[v.name,v.type,enumSource.substr(v.offset,v.name.length)]),[['VERDE','Cor','VERDE'],['AZUL','Cor','AZUL']]);
 assert.deepEqual(enumSymbols.aliases.map(v=>[v.name,v.type]),[['Cor','ENUM'],['Tom','Cor']]);
 assert.deepEqual(enumSymbols.variables.map(v=>[v.name,v.type]),[['$VR_N','Int'],['$VR_C','Tom']]);
 const enumDoc=document(enumSource),enumItems=providers.completion.provideCompletionItems(enumDoc,enumDoc.positionAt(inside));
 for(const label of ['CONST','ENUM','::EENUM','Cor','VERDE','AZUL'])assert.ok(enumItems.some(x=>x.label===label),label);
 for(const label of ['Fake','NADA'])assert.ok(!enumItems.some(x=>x.label===label),label);
 assert.equal(providers.definition.provideDefinition(enumDoc,enumDoc.positionAt(enumSource.indexOf('AZUL;')+1)).position.line,2);
 assert.ok(providers.hover.provideHover(enumDoc,enumDoc.positionAt(enumSource.indexOf('AZUL;')+1)).contents.value.includes('Cor AZUL'));
 pass('ENUM CONST and block comment symbols');
 const structSource='STRUCT Aluno ::\n Str $VR_NOME; Int $VR_IDADE;\n::ESTRUCT\nDEFINITION Pessoa = Aluno;\nSTRUCT Casa ::\n Pessoa $VR_DONO;\n::ESTRUCT\nInt Fcc_MAIN() ::\n Casa $VR_C;\n $VR_C.$VR_DONO.$VR_IDADE = 20;\n $VR_C.$VR_DONO.$VR_NOME = "Ana";\n ret 0;\n::EFcc\n';
 const structDoc=document(structSource),at=(text,shift=0)=>structDoc.positionAt(structSource.indexOf(text)+shift);
 const labels=position=>providers.completion.provideCompletionItems(structDoc,position).map(x=>x.label);
 assert.deepEqual(symbols(structSource,structSource.indexOf(' ret 0')).aliases.map(v=>[v.name,v.type]),[['Aluno','STRUCT'],['Pessoa','Aluno'],['Casa','STRUCT']]);
 assert.deepEqual(labels(at('$VR_C.',6)),['$VR_DONO']);
 assert.deepEqual(labels(at('$VR_IDADE =',3)),['$VR_NOME','$VR_IDADE']);
 for(const label of ['STRUCT','::ESTRUCT','Aluno','Pessoa','$VR_C'])assert.ok(labels(at(' ret 0')).includes(label),label);
 assert.ok(!labels(at(' ret 0')).includes('$VR_NOME'));
 assert.equal(providers.definition.provideDefinition(structDoc,at('$VR_IDADE =',5)).position.line,1);
 assert.equal(providers.definition.provideDefinition(structDoc,at('$VR_DONO.',5)).position.line,5);
 assert.ok(providers.hover.provideHover(structDoc,at('$VR_IDADE =',5)).contents.value.includes('Int $VR_IDADE'));
 pass('STRUCT field completion hover and navigation');
 const structPath=path.join(tmp,'struct.akdl');
 await fs.writeFile(structPath,structSource);
 init();
 await req('launch',{program:structPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:structPath},breakpoints:[{line:12}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_C.$VR_DONO.$VR_NOME','Str','"Ana"'],['$VR_C.$VR_DONO.$VR_IDADE','Int','20']]);
 assert.equal((await req('evaluate',{expression:'$VR_C.$VR_DONO.$VR_IDADE'})).result,'20');
 pass('STRUCT fields in native debug preview');
 await req('disconnect');
 adapter.dispose();
 const liveSource='LIVE STRUCT Planeta ::\n Str $VR_NOME; Lua $VR_LUA; Vector $VT_POS;\n::ESTRUCT\nLIVE STRUCT Lua ::\n Planeta $VR_DE;\n::ESTRUCT\nInt Fcc_MAIN() ::\n Planeta $VR_A; Planeta $VR_B = NULL;\n $VR_A.$VR_LUA.$VR_DE.$VR_NOME = "x";\n ret 0;\n::EFcc\n';
 const liveDoc=document(liveSource),liveAt=(text,shift=0)=>liveDoc.positionAt(liveSource.indexOf(text)+shift);
 const liveLabels=position=>providers.completion.provideCompletionItems(liveDoc,position).map(x=>x.label);
 assert.deepEqual(symbols(liveSource,liveSource.indexOf(' ret 0')).aliases.map(v=>[v.name,v.type]),[['Planeta','LIVE STRUCT'],['Lua','LIVE STRUCT']]);
 assert.deepEqual(liveLabels(liveAt('$VR_A.',6)),['$VR_NOME','$VR_LUA','$VT_POS']);
 assert.deepEqual(liveLabels(liveAt('$VR_LUA.',8)),['$VR_DE']);
 assert.deepEqual(liveLabels(liveAt('$VR_DE.',7)),['$VR_NOME','$VR_LUA','$VT_POS']);
 assert.equal(providers.definition.provideDefinition(liveDoc,liveAt('$VR_LUA.',5)).position.line,1);
 pass('LIVE STRUCT field completion and navigation');
 const livePath=path.join(tmp,'live.akdl');
 await fs.writeFile(livePath,liveSource.replace(/ [^\n]*= "x";/,''));
 init();
 await req('launch',{program:livePath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:livePath},breakpoints:[{line:10}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_A','LIVE STRUCT','<referencia>'],['$VR_B','LIVE STRUCT','<nulo>']]);
 pass('LIVE STRUCT reference in native debug preview');
 await req('disconnect');
 adapter.dispose();
 const classSource='/* CLASS Fake :: */ CLASS Pessoa ::\n PUBLIC Str $VR_NOME; PUBLIC Int $VR_IDADE;\n::ECLASS\nSTRUCT Casa :: Int $VR_N; ::ESTRUCT\nCLASS Pessoa :: PUBLIC Int $VR_X; ::ECLASS\nInt Fcc_MAIN() ::\n Casa $VR_C;\n ret 0;\n::EFcc\n';
 const classDoc=document(classSource),classEnd=classDoc.positionAt(classSource.indexOf(' ret 0'));
 assert.deepEqual(symbols(classSource,classSource.indexOf(' ret 0')).aliases.map(v=>[v.name,v.type,classDoc.positionAt(v.offset).line]),[['Pessoa','CLASS',0],['Casa','STRUCT',3]]);
 for(const label of ['CLASS','PUBLIC','::ECLASS','Pessoa','Casa','$VR_C'])assert.ok(providers.completion.provideCompletionItems(classDoc,classEnd).some(x=>x.label===label),label);
 assert.ok(providers.hover.provideHover(classDoc,classDoc.positionAt(classSource.indexOf('Pessoa')+1)).contents.value.includes('CLASS Pessoa'));
 pass('CLASS symbols completion and hover');
 execFileSync('python3',[path.join(__dirname,'../extension/gerar.py'),path.join(tmp,'extension')]);
 const grammar=JSON.parse(await fs.readFile(path.join(tmp,'extension/syntaxes/akdlang.tmLanguage.json'),'utf8')).patterns;
 const scope=text=>grammar.find(x=>x.match&&new RegExp(x.match).test(text)).name;
 assert.deepEqual(['CLASS','PUBLIC','::ECLASS','STRUCT','::ESTRUCT'].map(scope),['storage.modifier.akdlang','storage.modifier.akdlang','keyword.control.block.akdlang','storage.modifier.akdlang','keyword.control.block.akdlang']);
 assert.equal(scope('Void'),'storage.type.akdlang');
 assert.ok(!grammar.some(x=>x.match&&new RegExp(x.match).test('VOID')&&x.name==='storage.type.akdlang'));
 pass('CLASS syntax highlighting');
 assert.equal(scope('NEW'),'storage.modifier.akdlang');
 pass('OBJECT NEW syntax highlighting');
 const objectSource='CLASS Pessoa ::\n PUBLIC Str $VR_NOME; PUBLIC Endereco $VR_CASA; PUBLIC Pessoa $VR_AMIGO;\n::ECLASS\nCLASS Endereco ::\n PUBLIC Int $VR_N;\n::ECLASS\nInt Fcc_MAIN() ::\n Pessoa $VR_A = NEW Pessoa(); Pessoa $VR_B;\n $VR_A.$VR_CASA = NEW Endereco();\n $VR_A.$VR_CASA.$VR_N = 1;\n ret 0;\n::EFcc\n';
 const objectDoc=document(objectSource),objectAt=text=>objectDoc.positionAt(objectSource.indexOf(text)+text.length);
 const members=text=>providers.completion.provideCompletionItems(objectDoc,objectAt(text)).map(x=>[x.label,x.detail]);
 assert.deepEqual(symbols(objectSource,objectSource.indexOf(' ret 0')).aliases.map(v=>[v.name,v.type]),[['Pessoa','CLASS'],['Endereco','CLASS']]);
 assert.deepEqual(members('::\n Pessoa $VR_A = NEW Pessoa(); Pessoa $VR_B;\n $VR_A.'),[['$VR_NOME','Str'],['$VR_CASA','Endereco'],['$VR_AMIGO','Pessoa']]);
 assert.deepEqual(members('$VR_A.$VR_CASA.'),[['$VR_N','Int']]);
 for(const label of ['NEW','Pessoa','Endereco','$VR_A','$VR_B'])assert.ok(providers.completion.provideCompletionItems(objectDoc,objectDoc.positionAt(objectSource.indexOf(' ret 0'))).some(x=>x.label===label),label);
 assert.equal(providers.definition.provideDefinition(objectDoc,objectAt('$VR_A.$VR_CASA.$VR')).position.line,4);
 pass('OBJECT attribute completion and navigation');
 const annotated='%<ENTITY>\nINTF Nome :: Str Fcc_NOME(); ::EINTF\nCLASS Pessoa IMPL Nome :: PRIVATE Str $VR_OCULTO; PROTECTED Int $VR_PROT; PUBLIC Str Fcc_NOME() :: ret this.$VR_OCULTO; ::EFcc ::ECLASS\nInt Fcc_MAIN() :: Pessoa $VR_P; $VR_P.';
 const annotatedDoc=document(annotated);
 assert.deepEqual(providers.completion.provideCompletionItems(annotatedDoc,annotatedDoc.positionAt(annotated.length)).map(x=>x.label),['Fcc_NOME']);
 const objectPath=path.join(tmp,'objeto.akdl');
 await fs.writeFile(objectPath,objectSource);
 init();
 await req('launch',{program:objectPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:objectPath},breakpoints:[{line:11}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_A','CLASS','<referencia>'],['$VR_B','CLASS','<nulo>']]);
 await req('disconnect');
 adapter.dispose();
 pass('OBJECT reference in native debug preview');
 assert.equal(scope('this'),'storage.modifier.akdlang');
 pass('METHOD this syntax highlighting');
 const methodSource='CLASS Conta ::\n PUBLIC Int $VR_N;\n PUBLIC Conta(Int $VR_X) ::\n  this.$VR_N = $VR_X;\n ::EFcc\n PUBLIC Int Fcc_SOMA(Int $VR_Y, Str $VR_S) ::\n  Int $VR_L = this.$VR_N + $VR_Y;\n  ret $VR_L;\n ::EFcc\n PUBLIC Conta $VR_P;\n::ECLASS\nInt Fcc_SOMA() ::\n ret 0;\n::EFcc\nInt Fcc_MAIN() ::\n Conta $VR_C = NEW Conta(1);\n Psh >> $VR_C.Fcc_SOMA(2, "a");\n ret 0;\n::EFcc\n';
 const methodDoc=document(methodSource),methodAt=text=>methodDoc.positionAt(methodSource.indexOf(text)+text.length);
 const conta=[['$VR_N','Int'],['$VR_P','Conta'],['Fcc_SOMA','Int (Int $VR_Y, Str $VR_S)']];
 const offered=text=>providers.completion.provideCompletionItems(methodDoc,methodAt(text)).map(x=>[x.label,x.detail]);
 assert.deepEqual(offered('Psh >> $VR_C.'),conta);
 assert.deepEqual(offered('Int $VR_L = this.'),conta);
 pass('METHOD completion after an object and after this');
 const inMethod=symbols(methodSource,methodSource.indexOf('  ret $VR_L')),inMain=symbols(methodSource,methodSource.indexOf(' Psh'));
 assert.deepEqual(inMethod.variables.map(v=>[v.name,v.type]).sort(),[['$VR_L','Int'],['$VR_S','Str'],['$VR_Y','Int'],['this','Conta']]);
 assert.deepEqual(symbols(methodSource,methodSource.indexOf('  this.')).variables.map(v=>[v.name,v.type]).sort(),[['$VR_X','Int'],['this','Conta']]);
 assert.deepEqual(inMain.variables.map(v=>v.name),['$VR_C']);
 assert.deepEqual(inMain.functions.map(f=>f.name),['Fcc_SOMA','Fcc_MAIN']);
 pass('METHOD scope of this parameters and locals');
 const defined=text=>providers.definition.provideDefinition(methodDoc,methodDoc.positionAt(methodSource.indexOf(text)+text.length-1)).position.line;
 assert.deepEqual([defined('$VR_C.Fcc_SOMA'),defined('PUBLIC Int Fcc_SOMA'),defined('\nInt Fcc_SOMA'),defined('this.$VR_N')],[5,5,11,1]);
 assert.ok(providers.hover.provideHover(methodDoc,methodDoc.positionAt(methodSource.indexOf('$VR_C.Fcc_SOMA')+8)).contents.value.includes('Str $VR_S'));
 pass('METHOD definition and hover');
 const signed=text=>providers.signature.provideSignatureHelp(methodDoc,methodAt(text)).signatures[0].label;
 assert.ok(signed('$VR_C.Fcc_SOMA(').includes('Int $VR_Y, Str $VR_S'));
 assert.ok(signed('NEW Conta(').includes('Int $VR_X'));
 pass('METHOD and constructor signature help');
 const methodPath=path.join(tmp,'metodo.akdl');
 await fs.writeFile(methodPath,methodSource);
 init();
 await req('launch',{program:methodPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:methodPath},breakpoints:[{line:4},{line:8}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 assert.deepEqual((await req('stackTrace')).stackFrames.map(f=>[f.name,f.line]),[['Conta.Conta',4]]);
 i=messages.length;
 await req('continue');
 await stoppedAfter(i);
 assert.deepEqual((await req('stackTrace')).stackFrames.map(f=>[f.name,f.line]),[['Conta.Fcc_SOMA',8]]);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]).sort(),[['$VR_L','Int','3'],['$VR_S','Str','"a"'],['$VR_Y','Int','2'],['this','CLASS','<referencia>']]);
 await req('disconnect');
 adapter.dispose();
 pass('METHOD and this in native debug preview');
 for(const word of ['VIRT','OVRD','ABSTRACT','FINAL'])assert.equal(scope(word),'storage.modifier.akdlang');
 pass('VIRTUAL words syntax highlighting');
 assert.equal(scope('EXTENDS'),'storage.modifier.akdlang');
 assert.equal(scope('SUPER'),'storage.modifier.akdlang');
 pass('INHERIT words syntax highlighting');
 const baseText='CLASS Conta ::\n PUBLIC Int $VR_N;\n PUBLIC Conta(Int $VR_X) ::\n  this.$VR_N = $VR_X;\n ::EFcc\n PUBLIC Int Fcc_SOMA(Int $VR_Y) ::\n  ret this.$VR_N + $VR_Y;\n ::EFcc\n::ECLASS\n';
 const derivedText='CLASS Filha EXTENDS Conta ::\n PUBLIC Str $VR_M;\n PUBLIC Filha(Str $VR_S) ::\n  SUPER(5);\n  this.$VR_M = $VR_S;\n ::EFcc\n::ECLASS\nCLASS Neta EXTENDS Filha ::\n PUBLIC Neta() ::\n  SUPER("n");\n ::EFcc\n PUBLIC Int Fcc_DOIS() ::\n  ret this.Fcc_SOMA(2);\n ::EFcc\n::ECLASS\nInt Fcc_MAIN() ::\n Neta $VR_C = NEW Neta();\n Psh >> $VR_C.Fcc_SOMA(2);\n ret 0;\n::EFcc\n';
 const derivedSource=baseText+derivedText,derivedDoc=document(derivedSource),derivedAt=text=>derivedDoc.positionAt(derivedSource.indexOf(text)+text.length);
 const listed=(doc,at)=>providers.completion.provideCompletionItems(doc,at).map(x=>[x.label,x.detail]);
 const inherited=[['$VR_M','Str'],['$VR_N','Int'],['Fcc_DOIS','Int ()'],['Fcc_SOMA','Int (Int $VR_Y)']];
 assert.deepEqual(listed(derivedDoc,derivedAt('Psh >> $VR_C.')),inherited);
 assert.deepEqual(listed(derivedDoc,derivedAt('Fcc_DOIS() ::\n  ret this.')),inherited);
 assert.deepEqual(listed(derivedDoc,derivedAt('  SUPER(5);\n  this.')),[['$VR_M','Str'],['$VR_N','Int'],['Fcc_SOMA','Int (Int $VR_Y)']]);
 pass('INHERIT completion with the members of the bases');
 const derivedLine=text=>providers.definition.provideDefinition(derivedDoc,derivedDoc.positionAt(derivedSource.indexOf(text)+text.length-1)).position.line;
 assert.deepEqual([derivedLine('$VR_C.Fcc_SOMA'),derivedLine('ret this.Fcc_SOMA'),derivedLine('EXTENDS Conta'),derivedLine('PUBLIC Int Fcc_DOIS')],[5,5,0,20]);
 pass('INHERIT definition in the base');
 const derivedSign=text=>providers.signature.provideSignatureHelp(derivedDoc,derivedAt(text))?.signatures[0].label;
 assert.deepEqual([derivedSign('  SUPER('),derivedSign('  SUPER("n"'),derivedSign('NEW Neta('),derivedSign('$VR_C.Fcc_SOMA(')],['SUPER(Int $VR_X)','SUPER(Str $VR_S)','NEW Neta()','Int Fcc_SOMA(Int $VR_Y)']);
 const namedSuper='CLASS SUPER ::\n PUBLIC Int $VR_N;\n PUBLIC SUPER(Int $VR_X) :: ::EFcc\n::ECLASS\n'+baseText+'CLASS B EXTENDS Conta ::\n PUBLIC B() ::\n  SUPER(5);\n  SUPER $VR_S = NEW SUPER(';
 assert.equal(providers.signature.provideSignatureHelp(document(namedSuper),document(namedSuper).positionAt(namedSuper.length)).signatures[0].label,'NEW SUPER(Int $VR_X)');
 pass('INHERIT signature of SUPER and of inherited methods');
 await fs.writeFile(path.join(tmp,'base.akdl'),baseText);
 const importing='IMPORT "base.akdl";\n'+derivedText,importingDoc={...document(importing),uri:{fsPath:path.join(tmp,'filha.akdl')}};
 assert.deepEqual(listed(importingDoc,importingDoc.positionAt(importing.indexOf('Psh >> $VR_C.')+13)),inherited);
 const away=symbols(importing,-1,importingDoc.uri.fsPath).methodsOf('Neta').find(x=>x.name==='Fcc_SOMA');
 assert.deepEqual([path.basename(away.file),away.text.slice(0,away.offset).split('\n').length],['base.akdl',6]);
 pass('INHERIT members of a base in another file');
 const derivedPath=path.join(tmp,'heranca.akdl');
 await fs.writeFile(derivedPath,derivedSource);
 init();
 await req('launch',{program:derivedPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:derivedPath},breakpoints:[{line:4},{line:7}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 assert.deepEqual((await req('stackTrace')).stackFrames.map(f=>[f.name,f.line]),[['Conta.Conta',4]]);
 i=messages.length;
 await req('continue');
 await stoppedAfter(i);
 assert.deepEqual((await req('stackTrace')).stackFrames.map(f=>[f.name,f.line]),[['Conta.Fcc_SOMA',7]]);
 await req('disconnect');
 adapter.dispose();
 pass('INHERIT methods of the base in native debug preview');
 const virtualText='ABSTRACT CLASS Forma ::\n PUBLIC ABSTRACT Int Fcc_AREA(Int $VR_X);\n PUBLIC Str $VR_S;\n PUBLIC VIRT Str Fcc_NOME() ::\n  ret "forma";\n ::EFcc\n PUBLIC Int Fcc_DOBRO() ::\n  ret this.Fcc_AREA(1)*2;\n ::EFcc\n::ECLASS\nFINAL CLASS Quadrado EXTENDS Forma ::\n PUBLIC OVRD FINAL Int Fcc_AREA(Int $VR_LADO) ::\n  ret $VR_LADO*4;\n ::EFcc\n PUBLIC OVRD Str Fcc_NOME() ::\n  ret "quadrado, "+SUPER.Fcc_NOME();\n ::EFcc\n::ECLASS\nInt Fcc_MAIN() ::\n Forma $VR_F = NEW Quadrado();\n Quadrado $VR_Q = NEW Quadrado();\n Psh >> $VR_F.Fcc_NOME();\n Psh >> $VR_Q.Fcc_NOME();\n Psh >> $VR_F.Fcc_AREA(3);\n Psh >> $VR_Q.Fcc_AREA(3);\n ret 0;\n::EFcc\n';
 const virtualDoc=document(virtualText),virtualAt=text=>virtualDoc.positionAt(virtualText.indexOf(text)+text.length);
 const ofForma=[['$VR_S','Str'],['Fcc_AREA','Int (Int $VR_X)'],['Fcc_NOME','Str ()'],['Fcc_DOBRO','Int ()']];
 assert.deepEqual(listed(virtualDoc,virtualAt('Psh >> $VR_F.')),ofForma);
 assert.deepEqual(listed(virtualDoc,virtualAt('Psh >> $VR_Q.')),[['$VR_S','Str'],['Fcc_AREA','Int (Int $VR_LADO)'],['Fcc_NOME','Str ()'],['Fcc_DOBRO','Int ()']]);
 assert.deepEqual(listed(virtualDoc,virtualAt('ret this.')),ofForma);
 assert.deepEqual(listed(virtualDoc,virtualAt('+SUPER.')),[['Fcc_NOME','Str ()'],['Fcc_DOBRO','Int ()']]);
 assert.deepEqual(listed(virtualDoc,virtualAt('PUBLIC ')).map(x=>x[0]).filter(x=>['VIRT','OVRD','ABSTRACT','FINAL'].includes(x)).sort(),['ABSTRACT','FINAL','OVRD','VIRT']);
 pass('VIRTUAL completion, with one entry for each replaced method');
 const virtualLine=text=>providers.definition.provideDefinition(virtualDoc,virtualDoc.positionAt(virtualText.indexOf(text)+text.length-1)).position.line;
 assert.deepEqual([virtualLine('$VR_F.Fcc_NOME'),virtualLine('$VR_Q.Fcc_NOME'),virtualLine('SUPER.Fcc_NOME'),virtualLine('$VR_F.Fcc_AREA'),virtualLine('$VR_Q.Fcc_AREA'),virtualLine('EXTENDS Forma'),virtualLine('NEW Quadrado')],[3,14,3,1,11,0,10]);
 pass('VIRTUAL definition by the class of the variable');
 const virtualSign=text=>providers.signature.provideSignatureHelp(virtualDoc,virtualAt(text))?.signatures[0].label;
 assert.deepEqual([virtualSign('$VR_F.Fcc_AREA('),virtualSign('$VR_Q.Fcc_AREA('),virtualSign('SUPER.Fcc_NOME(')],['Int Fcc_AREA(Int $VR_X)','Int Fcc_AREA(Int $VR_LADO)','Str Fcc_NOME()']);
 pass('VIRTUAL signature of abstract and replaced methods');
 const virtualPath=path.join(tmp,'polimorfismo.akdl');
 await fs.writeFile(virtualPath,virtualText);
 init();
 await req('launch',{program:virtualPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:virtualPath},breakpoints:[{line:5},{line:16},{line:13}]});
 i=messages.length;
 await req('configurationDone');
 for(const frame of [['Quadrado.Fcc_NOME',16],['Forma.Fcc_NOME',5],['Quadrado.Fcc_NOME',16],['Forma.Fcc_NOME',5],['Quadrado.Fcc_AREA',13]]){
  await stoppedAfter(i);
  assert.deepEqual((await req('stackTrace')).stackFrames.map(f=>[f.name,f.line]),[frame]);
  i=messages.length;
  await req('continue');
 }
 await stoppedAfter(i);
 await req('disconnect');
 adapter.dispose();
 pass('VIRTUAL version of the object in native debug preview');
 const failed=path.join(tmp,'assert.akdl');
 await fs.writeFile(failed,'Int Fcc_MAIN () ::\n ASSERT 1, "a";\n ASSERT 1 == 2, "ação";\n ret 0;\n::EFcc\n');
 execFileSync(compiler,[failed,'-o',bin]);
 assert.throws(()=>execFileSync(bin,[],{stdio:'pipe'}),e=>e.status===2&&e.stderr.toString()===`akdLang runtime: ASSERT falhou: ação\nAKD_RUNTIME ${failed}:3: ASSERT falhou: ação\n`);
 init();
 await req('launch',{program:failed,stopOnEntry:false});
 i=messages.length;
 await req('configurationDone');
 await wait(m=>m.event==='terminated'&&messages.indexOf(m)>=i);
 assert.ok(messages.some(m=>m.event==='output'&&m.body.output==='ASSERT falhou: ação\n'&&m.body.source?.path===failed&&m.body.line===3));
 assert.ok(messages.some(m=>m.event==='exited'&&m.body.exitCode===2));
 pass('ASSERT failure linked in run and debug');
 adapter.dispose();
 const arraySource='Int Fcc_MAIN() ::\n Int $VR_N=2; Int $VR_A[$VR_N]={3,4}; Double $VR_M[3][4]={{0.5}};\n Int $VR_B[2]={5,6};\n Fcc_F($VR_A,$VR_M);\n ret 0;\n::EFcc\nVoid Fcc_F(Int $VR_X[], Double $VR_Y[][]) ::\n Int $VR_Z[1+0];\n $VR_X[0]=1;\n::EFcc\n';
 assert.deepEqual(symbols(arraySource,arraySource.indexOf(' $VR_X[0]')).variables.map(v=>[v.name,v.type]),[['$VR_X','Int'],['$VR_Y','Double'],['$VR_Z','Int']]);
 const arrayPath=path.join(tmp,'array.akdl');
 await fs.writeFile(arrayPath,arraySource);
 init();
 await req('launch',{program:arrayPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:arrayPath},breakpoints:[{line:4},{line:9}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_A','Int','[2] {3, 4}'],['$VR_B','Int','[2] {5, 6}'],['$VR_M','Double','[3 x 4] {0.5, 0, 0, 0, 0, 0, 0, 0, ...}'],['$VR_N','Int','2']]);
 i=messages.length;
 await req('continue');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_X','Int','[2] {3, 4}'],['$VR_Y','Double','[3 x 4] {0.5, 0, 0, 0, 0, 0, 0, 0, ...}'],['$VR_Z','Int','[1] {0}']]);
 pass('ARRAY symbols and native debug preview');
 await req('disconnect');
 adapter.dispose();
 // A List shows its first items. The editor knows its methods and its items.
 const listSource='CLASS P :: PUBLIC Int $VR_N; PUBLIC List<P> $VR_F; PUBLIC STATIC List<P> $VR_G; ::ECLASS\nInt Fcc_MAIN() ::\n List <Int> $VR_L; List<Str> $VR_S; List<Double> $VR_D; List<P> $VR_P; List< Char > $VR_C;\n $VR_L.Fcc_ADD(3); $VR_L.Fcc_ADD(4); $VR_S.Fcc_ADD("a\\"b"); $VR_D.Fcc_ADD(0.5); $VR_P.Fcc_ADD(NEW P()); $VR_P.Fcc_ADD(NULL); $VR_C.Fcc_ADD(\'ç\');\n WHILE $VR_D.Fcc_LEN()<9 :: $VR_D.Fcc_ADD(1); ::EWHILE\n ret 0;\n::EFcc\nList<Str> Fcc_X(List<Int> $VR_A) :: List<Str> $VR_Z; ret $VR_Z; ::EFcc\n';
 let listSymbols=symbols(listSource,listSource.indexOf(' ret 0'));
 assert.deepEqual(listSymbols.variables.map(v=>[v.name,v.type]),[['$VR_L','List<Int>'],['$VR_S','List<Str>'],['$VR_D','List<Double>'],['$VR_P','List<P>'],['$VR_C','List<Char>']]);
 assert.deepEqual(listSymbols.fieldsOf('P').map(v=>[v.name,v.type]),[['$VR_N','Int'],['$VR_F','List<P>'],['$VR_G','List<P>']]);
 assert.deepEqual(listSymbols.functions.map(f=>[f.name,f.type,f.args]).at(-1),['Fcc_X','List<Str>','List<Int> $VR_A']);
 assert.deepEqual(listSymbols.methodsOf('List<Str>').map(m=>[m.name,m.type,m.args]).slice(0,3),[['Fcc_ADD','Void','Str $VR_X'],['Fcc_INSERT','Void','Int $VR_I, Str $VR_X'],['Fcc_REMOVE','Str','Int $VR_I']]);
 for(const [before,names] of [['$VR_L.',['Fcc_ADD','Fcc_INSERT','Fcc_REMOVE','Fcc_CLEAR','Fcc_LEN','Fcc_FIND','Fcc_SORT','Fcc_COPY']],['$VR_P[0].',['$VR_N','$VR_F']],['$VR_P[$VR_L.Fcc_LEN()-1].$VR_F[0].',['$VR_N','$VR_F']],['$VR_P[$VR_L[$VR_L[0]]].',['$VR_N','$VR_F']],['P.$VR_G[0].',['$VR_N','$VR_F']],['P.$VR_G[0].$VR_F[0].',['$VR_N','$VR_F']],['P.$VR_G.',listSymbols.methodsOf('List<P>').map(x=>x.name)]])
  assert.deepEqual(pathFields(listSymbols,before).map(x=>x.name),names);
 // Comments are spaces here. The time cannot grow with the square of their size: it was 4 s.
 const started=Date.now();
 assert.deepEqual(pathFields(listSymbols,' '.repeat(75000)+'$VR_P[0].').map(x=>x.name),['$VR_N','$VR_F']);
 assert(Date.now()-started<1000);
 const listPath=path.join(tmp,'list.akdl');
 await fs.writeFile(listPath,listSource);
 init();
 await req('launch',{program:listPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:listPath},breakpoints:[{line:4},{line:6}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_C','List','[0] {}'],['$VR_D','List','[0] {}'],['$VR_L','List','[0] {}'],['$VR_P','List','[0] {}'],['$VR_S','List','[0] {}']]);
 await req('setBreakpoints',{source:{path:listPath},breakpoints:[{line:6}]});
 i=messages.length;
 await req('continue');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>v.value),['[1] {U+00E7}','[9] {0.5, 1, 1, 1, 1, 1, 1, 1, ...}','[2] {3, 4}','[2] {<referencia>, <nulo>}','[1] {"a\\"b"}']);
 pass('LIST symbols and native debug preview');
 await req('disconnect');
 adapter.dispose();
 // The same for a Map, whose index gives the value. FOREACH declares a variable.
 const mapSource='CLASS P :: PUBLIC Int $VR_N; PUBLIC Map<Str, P> $VR_F; ::ECLASS\nInt Fcc_MAIN() ::\n Map <Str , Int> $VR_M; Map<Int,P> $VR_P; Map<Char, Str> $VR_C; Map<Byte, Double> $VR_D;\n $VR_M["b"]=3; $VR_M["a"]=4; $VR_M.Fcc_REMOVE("b"); $VR_P[7]=NULL; $VR_C[\'ç\']="x"; Int $VR_I; FOR $VR_I=0; $VR_I<9; $VR_I++ :: $VR_D[Byte($VR_I)]=0.5; ::EFOR\n FOREACH Str $VR_K IN $VR_M ::\n  Psh >> $VR_K;\n ::EFOREACH\n ret 0;\n::EFcc\nMap<Str, Int> Fcc_X(Map<Int, Str> $VR_A, Int $VR_B) :: ret NULL; ::EFcc\n';
 const mapSymbols=symbols(mapSource,mapSource.indexOf(' ret 0'));
 assert.deepEqual(mapSymbols.variables.map(v=>[v.name,v.type]),[['$VR_M','Map<Str, Int>'],['$VR_P','Map<Int, P>'],['$VR_C','Map<Char, Str>'],['$VR_D','Map<Byte, Double>'],['$VR_I','Int'],['$VR_K','Str']]);
 assert.deepEqual(mapSymbols.functions.map(f=>[f.name,f.type,f.args]).at(-1),['Fcc_X','Map<Str, Int>','Map<Int, Str> $VR_A, Int $VR_B']);
 assert.deepEqual(mapSymbols.methodsOf('Map<Int, Str>').map(m=>[m.name,m.type,m.args]),[['Fcc_HAS','Bool','Int $VR_K'],['Fcc_REMOVE','Str','Int $VR_K'],['Fcc_CLEAR','Void',''],['Fcc_LEN','Int',''],['Fcc_KEYS','List<Int>',''],['Fcc_COPY','Map<Int, Str>','']]);
 for(const [before,names] of [['$VR_M.',['Fcc_HAS','Fcc_REMOVE','Fcc_CLEAR','Fcc_LEN','Fcc_KEYS','Fcc_COPY']],['$VR_P[7].',['$VR_N','$VR_F']],['$VR_P[$VR_M[   ]].$VR_F[   ].',['$VR_N','$VR_F']]])
  assert.deepEqual(pathFields(mapSymbols,before).map(x=>x.name),names);
 const mapPath=path.join(tmp,'map.akdl');
 await fs.writeFile(mapPath,mapSource.replace('ret NULL','Map<Str, Int> $VR_R; ret $VR_R'));
 init();
 await req('launch',{program:mapPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:mapPath},breakpoints:[{line:6}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_C','Map','[1] {U+00E7: "x"}'],['$VR_D','Map','[9] {0: 0.5, 1: 0.5, 2: 0.5, 3: 0.5, 4: 0.5, 5: 0.5, 6: 0.5, 7: 0.5, ...}'],['$VR_I','Int','9'],['$VR_K','Str','"a"'],['$VR_M','Map','[1] {"a": 4}'],['$VR_P','Map','[1] {7: <nulo>}']]);
 pass('MAP and FOREACH symbols and native debug preview');
 await req('disconnect');
 adapter.dispose();
 // The debugger stops at CATCH with the error, as a STRUCT.
 const trySource='Int Fcc_X() :: ret Int("x"); ::EFcc\nInt Fcc_MAIN() ::\n TRY ::\n  Fcc_X();\n ::ETRY\n CATCH Error $VR_E ::\n  Psh >> 1;\n ::ECATCH\n ret 0;\n::EFcc\n';
 const trySymbols=symbols(trySource,trySource.indexOf('Psh'));
 assert.deepEqual(pathFields(trySymbols,'$VR_E.').map(x=>[x.name,x.type]),[['$VR_MESSAGE','Str'],['$VR_LINE','Int'],['$VR_CODE','Str']]);
 assert.deepEqual(symbols('CLASS Error :: PUBLIC Int $VR_N; ::ECLASS\n'+trySource,99).fieldsOf('Error').map(x=>x.name),['$VR_N']);
 const tryPath=path.join(tmp,'try.akdl');
 await fs.writeFile(tryPath,trySource);
 init();
 await req('launch',{program:tryPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:tryPath},breakpoints:[{line:6}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_E.$VR_MESSAGE','Str','"texto Int invalido"'],['$VR_E.$VR_LINE','Int','1'],['$VR_E.$VR_CODE','Str','"R039"']]);
 pass('TRY symbols and native debug stop at CATCH');
 await req('disconnect');
 adapter.dispose();
 // A REF parameter shows the value of the argument, before and after a change.
 const refSource='STRUCT P :: Int $VR_X; Int $VR_Y; ::ESTRUCT\nInt Fcc_MAIN() ::\n P $VR_P; $VR_P.$VR_Y=4; Str $VR_S="a"; Double $VR_V[2]={0.5,1.5};\n Fcc_F(REF $VR_P, REF $VR_S, REF $VR_V[1]);\n ret 0;\n::EFcc\nVoid Fcc_F(REF P $VR_A, REF Str $VR_B, REF Double $VR_C) ::\n $VR_A.$VR_Y=5; $VR_B="b"; $VR_C=2.5;\n ret;\n::EFcc\n';
 assert.deepEqual(symbols(refSource,refSource.indexOf(' $VR_A.')).variables.map(v=>[v.name,v.type]),[['$VR_A','P'],['$VR_B','Str'],['$VR_C','Double']]);
 const refPath=path.join(tmp,'ref.akdl');
 await fs.writeFile(refPath,refSource);
 init();
 await req('launch',{program:refPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:refPath},breakpoints:[{line:8},{line:9}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_A.$VR_X','Int','0'],['$VR_A.$VR_Y','Int','4'],['$VR_B','Str','"a"'],['$VR_C','Double','1.5']]);
 await req('setBreakpoints',{source:{path:refPath},breakpoints:[{line:9}]});
 i=messages.length;
 await req('continue');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>v.value),['0','5','"b"','2.5']);
 pass('REF symbols and native debug preview');
 await req('disconnect');
 adapter.dispose();
 const fbackSource='ENUM Cor :: AZUL ::EENUM\nFBACK Int Acao(Int $VR_A, REF Int $VR_B);\nDEFINITION Idade = Int;\nInt Fcc_F(Acao $VR_F, Idade $VR_N) ::\n ret $VR_N;\n::EFcc\nInt Fcc_G(Int $VR_A, REF Int $VR_B) :: ret 1; ::EFcc\nInt Fcc_MAIN() ::\n Psh >> Fcc_F(Fcc_G,2);\n ret 0;\n::EFcc\n';
 const fbackSymbols=symbols(fbackSource,fbackSource.indexOf(' ret $VR_N'));
 assert.deepEqual(fbackSymbols.variables.map(v=>[v.name,v.type]),[['$VR_F','Acao'],['$VR_N','Idade']]);
 assert.deepEqual(fbackSymbols.aliases.map(v=>[v.name,v.type,fbackSource.slice(v.offset,v.offset+v.name.length)]),[['Cor','ENUM','Cor'],['Acao','FBACK','Acao'],['Idade','Int','Idade']]);
 const fbackPath=path.join(tmp,'fback.akdl');
 await fs.writeFile(fbackPath,fbackSource);
 init();
 await req('launch',{program:fbackPath,stopOnEntry:false});
 await req('setBreakpoints',{source:{path:fbackPath},breakpoints:[{line:5}]});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 vars=await req('variables',{variablesReference:1});
 assert.deepEqual(vars.variables.map(v=>[v.name,v.type,v.value]),[['$VR_F','FBACK','<referencia>'],['$VR_N','Int','2']]);
 pass('FBACK symbols and native debug preview');
 await req('disconnect');
 adapter.dispose();
 // IMPORT: one PASS per behavior outside the reach of qa/suite.py.
 const importDir=path.join(tmp,'import');
 await fs.mkdir(importDir);
 const importMain=path.join(importDir,'main.akdl'),importUtil=path.join(importDir,'util.akdl'),importBin=path.join(importDir,'main');
 const utilText='Int Fcc_DOBRO(Int $VR_X) ::\n Int $VR_D = 2;\n $VR_D = $VR_D*$VR_X;\n ret $VR_D;\n::EFcc\n';
 await fs.writeFile(importUtil,utilText);
 await fs.writeFile(importMain,'IMPORT "util.akdl";\nInt Fcc_MAIN() ::\n Int $VR_A = 5;\n $VR_A = Fcc_DOBRO($VR_A);\n Psh >> $VR_A;\n ret 0;\n::EFcc\n');
 execFileSync(compiler,['--debug',importMain,'-o',importBin]);
 assert.equal(await fs.readFile(importBin+'.lines','utf8'),'3\n4\n5\n6\n');
 init();
 await req('launch',{program:importMain,stopOnEntry:true});
 i=messages.length;
 await req('configurationDone');
 await stoppedAfter(i);
 const importStops=[];
 for(let step=0;step<4;step++){
  const frame=(await req('stackTrace')).stackFrames[0];
  importStops.push([frame.name,frame.line]);
  if(step===3)break;
  i=messages.length;
  await req('stepIn');
  await stoppedAfter(i);
 }
 assert.deepEqual(importStops,[['Fcc_MAIN',3],['Fcc_MAIN',4],['Fcc_MAIN',5],['Fcc_MAIN',6]]);
 pass('IMPORT debugger stays in the main file');
 await req('disconnect');
 adapter.dispose();
 const failing=(...args)=>{try{execFileSync(compiler,args,{stdio:'pipe'});}catch(e){assert.equal(e.status,1);return e.stderr.toString();}assert.fail('expected a rejection');};
 const importDiags=(...args)=>failing(...args).split('\n').filter(l=>l.startsWith('AKD_DIAG ')).map(l=>JSON.parse(l.slice(9))).map(d=>[d.file,d.line,d.token]);
 const realUtil=await fs.realpath(importUtil);
 await fs.writeFile(importUtil,'Int Fcc_DOBRO(Int $VR_X) ::\n $VR_Y = 1;\n ret $VR_Z;\n::EFcc\n');
 assert.deepEqual(importDiags('--check',importMain),[[realUtil,2,'$VR_Y']]);
 assert.deepEqual(importDiags('--check-all',importMain),[[realUtil,2,'$VR_Y'],[realUtil,3,'$VR_Z']]);
 await fs.writeFile(importUtil,'@\n#\n');
 assert.deepEqual(importDiags('--check-all',importMain),[[realUtil,1,'@'],[realUtil,2,'#']]);
 await fs.writeFile(importUtil,utilText);
 const importWrong=path.join(importDir,'wrong.akdl');
 await fs.writeFile(importWrong,'IMPORT "util.akdl";\nInt Fcc_MAIN() ::\n ret $VR_Z;\n::EFcc\n');
 assert.deepEqual(importDiags('--check',importWrong),[[undefined,3,'$VR_Z']]);
 pass('IMPORT structured diagnostics name the imported file');
 await fs.symlink('util.akdl',path.join(importDir,'link.akdl'));
 for(const target of ['util.akdl','link.akdl'])assert.match(failing(importMain,'-o',path.join(importDir,target)),/saida igual a arquivo importado/);
 assert.equal(await fs.readFile(importUtil,'utf8'),utilText);
 pass('IMPORT output never overwrites an imported file');
 const libUtil=path.join(importDir,'lib.akdl'),libMain=path.join(importDir,'uselib.akdl');
 await fs.writeFile(libUtil,'LIB UTIL ::\nInt Fcc_DOBRO(Int $VR_X) ::\n $VR_Y = 1;\n ret $VR_Z;\n::EFcc\n::ELIB\n');
 await fs.writeFile(libMain,'IMPORT_LIB "lib.akdl";\nInt Fcc_MAIN() ::\n Psh >> Fcc_DOBRO(4);\n ret 0;\n::EFcc\n');
 const realLib=await fs.realpath(libUtil);
 assert.deepEqual(importDiags('--check-all',libMain),[[realLib,3,'$VR_Y'],[realLib,4,'$VR_Z']]);
 assert.deepEqual(importDiags('--check-all',libUtil),[[undefined,3,'$VR_Y'],[undefined,4,'$VR_Z'],[undefined,1,'UTIL']]);
 await fs.writeFile(libUtil,'LIB UTIL ::\nInt Fcc_DOBRO(Int $VR_X) ::\n ret 2*$VR_X;\n::EFcc\n::ELIB\n');
 execFileSync(compiler,['--debug',libMain,'-o',importBin]);
 assert.equal(await fs.readFile(importBin+'.lines','utf8'),'3\n4\n');
 assert.match(failing(libMain,'-o',libUtil),/saida igual a arquivo importado/);
 pass('LIB diagnostics debug lines and output protection');
 const soFile=path.join(importDir,'libn.so'),soLib=path.join(importDir,'nat.akdl'),soMain=path.join(importDir,'usenat.akdl');
 await fs.writeFile(path.join(importDir,'n.c'),'#include <stdint.h>\nint64_t dobro(int64_t x){return 2*x;}\n');
 execFileSync('cc',['-shared','-fPIC',path.join(importDir,'n.c'),'-o',soFile]);
 await fs.writeFile(soLib,'IMPORT_LIB "libn.so";\nLIB NAT ::\nInt Fcc_DOBRO(Int $VR_X) = "dobro";\nInt Fcc_FALTA() = "falta";\n::ELIB\n');
 await fs.writeFile(soMain,'IMPORT_LIB "nat.akdl";\nInt Fcc_MAIN() ::\n Psh >> Fcc_DOBRO(4);\n ret 0;\n::EFcc\n');
 assert.deepEqual(importDiags('--check-all',soMain),[[await fs.realpath(soLib),4,'falta']]);
 await fs.writeFile(soLib,'IMPORT_LIB "libn.so";\nLIB NAT ::\nInt Fcc_DOBRO(Int $VR_X) = "dobro";\n::ELIB\n');
 assert.deepEqual(importDiags('--check-all',soLib),[[undefined,2,'NAT']]);
 execFileSync(compiler,['--debug',soMain,'-o',importBin]);
 assert.equal(await fs.readFile(importBin+'.lines','utf8'),'3\n4\n');
 const soBytes=await fs.readFile(soFile);
 assert.match(failing(soMain,'-o',soFile),/saida igual a arquivo importado/);
 assert.deepEqual(await fs.readFile(soFile),soBytes);
 execFileSync(compiler,[soMain,'-o',importBin]);
 assert.equal(execFileSync(importBin,{cwd:'/',encoding:'utf8'}),'8');
 pass('compiled library diagnostics debug lines and output protection');
 const session=()=>{
  init();
  return {req,launch:args=>req('launch',args),
   async stop(command){const from=messages.length;await req(command);await stoppedAfter(from);},
   async close(){await req('disconnect');adapter.dispose();}};
 };
 await require('./test-modules')({compiler,tmp,pass,session});
 await require('./test-libraries')({compiler,tmp,pass,session});
 console.log(`${passed}/${passed} tooling integration tests passed`);
 }finally{await fs.rm(tmp,{recursive:true,force:true});}})().catch(e=>{console.error(e);process.exit(1);});

function checkSolverCatalog() {
 // The functions of libraries/*.def come after the 119 written by hand.
 execFileSync('python3',[path.join(__dirname,'catalogo.py'),'--check']);
 checkBaseCatalog(catalog.slice(0,119));
}

function checkBaseCatalog(catalog) {
 assert.equal(catalog.length,119);
 assert.deepEqual(catalog.filter(f=>f.name==='Fcc_LAGRANGE').map(f=>[f.lib,f.ret,f.args]),
                  [['AKFLUX','Double',['Vector X','Vector Y','Double XQ']]]);
 checkLinearCatalog(catalog.filter(f=>f.name!=='Fcc_LAGRANGE'));
}

function checkLinearCatalog(catalog) {
 assert.equal(catalog.length,118);
 assert.deepEqual(catalog.filter(f=>f.name==='Fcc_INTERPLIN').map(f=>[f.lib,f.ret,f.args]),
                  [['AKFLUX','Double',['Vector X','Vector Y','Double XQ']]]);
 checkNewtonSystemCatalog(catalog.filter(f=>f.name!=='Fcc_INTERPLIN'));
}

function checkNewtonSystemCatalog(catalog) {
 assert.equal(catalog.length,117);
 assert.deepEqual(catalog.filter(f=>f.name==='Fcc_NEWTONSYSTEM').map(f=>[f.lib,f.ret,f.args]),
                  [['AKSOLVER','Vector',['Str Func','Vector X0','Double Tol','Int MaxIter']]]);
 checkGaussSeidelCatalog(catalog.filter(f=>f.name!=='Fcc_NEWTONSYSTEM'));
}

function checkGaussSeidelCatalog(catalog) {
 assert.equal(catalog.length,116);
 assert.deepEqual(catalog.filter(f=>f.name==='Fcc_GAUSSSEIDEL').map(f=>[f.lib,f.ret,f.args]),
                  [['AKSOLVER','Vector',['Matrix A','Vector B','Vector X0','Double Tol','Int MaxIter']]]);
 checkJacobiCatalog(catalog.filter(f=>f.name!=='Fcc_GAUSSSEIDEL'));
}

function checkJacobiCatalog(catalog) {
 assert.equal(catalog.length,115);
 assert.deepEqual(catalog.filter(f=>f.name==='Fcc_JACOBI').map(f=>[f.lib,f.ret,f.args]),
                  [['AKSOLVER','Vector',['Matrix A','Vector B','Vector X0','Double Tol','Int MaxIter']]]);
 checkPreviousCatalog(catalog.filter(f=>f.name!=='Fcc_JACOBI'));
}

function checkPreviousCatalog(catalog) {
 const expected = new Map([
  ['Fcc_GAUSSJORDAN', ['Vector', ['Matrix','Vector']]],
  ['Fcc_RREF', ['Matrix', ['Matrix']]],
  ['Fcc_RANK', ['Int', ['Matrix']]],
  ['Fcc_LU', ['Matrix', ['Matrix']]],
  ['Fcc_LUSOLVE', ['Vector', ['Matrix','Vector']]],
  ['Fcc_LUDET', ['Double', ['Matrix']]]
 ]);
 assert.equal(catalog.length,114);
 assert.equal(catalog.filter(f=>!f.name.startsWith('Fcc_LU')).length,111);
 assert.equal(catalog.filter(f=>!expected.has(f.name)).length,108);
 for (const [name,[ret,args]] of expected) {
  const matches = catalog.filter(f=>f.name===name);
  assert.equal(matches.length,1);
  assert.equal(matches[0].lib,'AKSOLVER');
  assert.equal(matches[0].ret,ret);
  assert.deepEqual(matches[0].args,args);
 }
}

function checkJacobi(providers,document) {
 const input='CALL_LIB AKSOLVER;\nFcc_JACOBI($VT_A,$VT_B,$VT_X,1e-12,';
 const doc=document(input),end=doc.positionAt(input.length);
 const pos=doc.positionAt(input.indexOf('Fcc_JACOBI')+5);
 const items=providers.completion.provideCompletionItems(doc,pos).filter(x=>x.label==='Fcc_JACOBI');
 assert.equal(items.length,1);
 assert.ok(items[0].documentation.includes('resíduo'));
 const signature='Vector Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)';
 assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes(signature));
 const help=providers.signature.provideSignatureHelp(doc,end);
 assert.equal(help.signatures[0].label,signature);
 assert.equal(help.activeParameter,4);
 pass('Jacobi completion hover and signature');
}

function checkGaussSeidel(providers,document) {
 const input='CALL_LIB AKSOLVER;\nFcc_GAUSSSEIDEL($VT_A,$VT_B,$VT_X,1e-12,';
 const doc=document(input),end=doc.positionAt(input.length);
 const pos=doc.positionAt(input.indexOf('Fcc_GAUSSSEIDEL')+5);
 const items=providers.completion.provideCompletionItems(doc,pos).filter(x=>x.label==='Fcc_GAUSSSEIDEL');
 assert.equal(items.length,1);
 assert.ok(items[0].documentation.includes('resíduo'));
 const signature='Vector Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)';
 assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes(signature));
 const help=providers.signature.provideSignatureHelp(doc,end);
 assert.equal(help.signatures[0].label,signature);
 assert.equal(help.activeParameter,4);
 pass('GaussSeidel completion hover and signature');
}

function checkNewtonSystem(providers,document) {
 const input='CALL_LIB AKSOLVER;\nFcc_NEWTONSYSTEM("Fcc_SYSTEM",$VT_X0,1e-12,';
 const doc=document(input),end=doc.positionAt(input.length);
 const pos=doc.positionAt(input.indexOf('Fcc_NEWTONSYSTEM')+5);
 const items=providers.completion.provideCompletionItems(doc,pos).filter(x=>x.label==='Fcc_NEWTONSYSTEM');
 assert.equal(items.length,1);
 assert.ok(items[0].documentation.includes('Vector(Vector)'));
 const signature='Vector Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)';
 assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes(signature));
 const help=providers.signature.provideSignatureHelp(doc,end);
 assert.equal(help.signatures[0].label,signature);
 assert.equal(help.activeParameter,3);
 pass('NewtonSystem completion hover and signature');
}
