'use strict';
const assert=require('node:assert/strict');
const {symbols}=require('./intellisense');
 const providers={};class Range{constructor(start,end){this.start=start;this.end=end;}}class Md{constructor(){this.value='';}appendCodeblock(t){this.value+=t;}appendText(t){this.value+=t;}}const mock={Range,CompletionItem:class{constructor(label,kind){this.label=label;this.kind=kind;}},CompletionItemKind:{Module:1,Function:2,Variable:3,Keyword:4,TypeParameter:5},MarkdownString:Md,Hover:class{constructor(contents){this.contents=contents;}},Location:class{constructor(uri,position){this.uri=uri;this.position=position;}},SignatureInformation:class{constructor(label){this.label=label;}},ParameterInformation:class{constructor(label){this.label=label;}},SignatureHelp:class{},languages:{registerCompletionItemProvider:(_,p)=>{providers.completion=p;},registerHoverProvider:(_,p)=>{providers.hover=p;},registerDefinitionProvider:(_,p)=>{providers.definition=p;},registerSignatureHelpProvider:(_,p)=>{providers.signature=p;}}};require('./intellisense').register(mock,{subscriptions:[]});
 function document(str){const lines=str.split('\n');const pos=o=>{let line=0;while(line<lines.length-1&&o>lines[line].length){o-=lines[line++].length+1;}return {line,character:o};};const off=p=>lines.slice(0,p.line).reduce((n,l)=>n+l.length+1,0)+p.character;return {uri:{},getText:r=>r?str.slice(off(r.start),off(r.end)):str,positionAt:pos,offsetAt:off,lineAt:i=>({text:lines[i]}),getWordRangeAtPosition(p,re){for(const m of str.matchAll(new RegExp(re.source,'g'))){if(off(p)>=m.index&&off(p)<=m.index+m[0].length)return new Range(pos(m.index),pos(m.index+m[0].length));}}};}

const text = `NAMESPACE STOCK ::
 Int Fcc_VALIDATE(Int $VR_Q) :: ret $VR_Q; ::EFcc
 NAMESPACE INNER ::
  Int Fcc_TEST() :: ret Fcc_VALIDATE(1); ::EFcc
 ::ENSPACE
::ENSPACE
NAMESPACE PDV ::
 Bool Fcc_VALIDATE(Bool $VR_B) :: ret $VR_B; ::EFcc
::ENSPACE
// NAMESPACE INVALID ::
Int Fcc_MAIN() ::
 Int $VR_A = STOCK::Fcc_VALIDATE(2);
 Bool $VR_B = PDV::Fcc_VALIDATE(TRUE);
 ret 0;
::EFcc
`;
let n=0;
function pass(name){console.log('PASS:',name);n++;}
const s=symbols(text,text.length);
assert.deepEqual(s.functions.map(f=>f.name),['STOCK::Fcc_VALIDATE','STOCK::INNER::Fcc_TEST','PDV::Fcc_VALIDATE','Fcc_MAIN']);pass('namespace symbol identities and comments');
let doc=document(text);
let pos=doc.positionAt(text.lastIndexOf('Fcc_VALIDATE')+5);
assert.ok(providers.hover.provideHover(doc,pos).contents.value.includes('Bool'));pass('qualified hover');
assert.equal(providers.definition.provideDefinition(doc,pos).position.line,7);pass('qualified definition');
pos=doc.positionAt(text.lastIndexOf('Fcc_VALIDATE(')+14);
assert.ok(providers.signature.provideSignatureHelp(doc,pos).signatures[0].label.includes('Bool'));pass('qualified signature');
pos=doc.positionAt(text.indexOf('ret Fcc_VALIDATE')+8);
assert.equal(providers.definition.provideDefinition(doc,pos).position.line,1);pass('lexical definition');
pos=doc.positionAt(text.indexOf('STOCK::Fcc_VALIDATE')+7);
const list=providers.completion.provideCompletionItems(doc,pos);
assert.deepEqual(list.map(x=>x.label),['Fcc_VALIDATE','INNER']);pass('qualified completion only');
assert.ok(list.every(x=>x.range.start.character===pos.character));pass('qualified insertion preserves prefix');
const incomplete='NAMESPACE STOCK ::\nInt Fcc_TEST() :: ret 0; ::EFcc\n';
assert.equal(symbols(incomplete,incomplete.length-1).functions[0].name,'STOCK::Fcc_TEST');pass('incomplete namespace');
console.log('NS-01 editor:', n+'/'+n);
