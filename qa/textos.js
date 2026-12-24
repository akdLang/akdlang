'use strict';
// The texts of the editor in seven languages. The reference text in the code is
// the key; the identifiers stay in textos.json. Without a language, or without
// a translation, the reference is shown.
const table=require('./textos.json');
const languages=[['en-US','🇺🇸','English'],['pt-BR','🇧🇷','Português (Brasil)'],['es-ES','🇪🇸','Español'],['fr-FR','🇫🇷','Français'],['de-DE','🇩🇪','Deutsch'],['ja-JP','🇯🇵','日本語'],['zh-CN','🇨🇳','简体中文']];
let current='C';
function setLanguage(code){current=languages.some(l=>l[0]===code)?code:'C';}
const language=()=>current;
function say(text,...values){
 const found=table.texts[text]?.[current]||table.texts[text]?.['en-US']||text;
 return (current==='C'?text:found).replace(/\{(\d)\}/g,(_,n)=>String(values[n]));
}
// The description of a library function, such as Fcc_SQRT.
const describe=x=>(current==='C'||current==='pt-BR')?x.description:table.functions[x.name]?.[current]||x.description;
// Compiler and programs show the messages in the language of the editor.
const environment=()=>({...process.env,AKDLANG_LANG:current});
module.exports={say,describe,setLanguage,language,languages,environment};
