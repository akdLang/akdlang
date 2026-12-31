'use strict';
const fs = require('fs').promises;
const os = require('os');
const path = require('path');
const {execFile} = require('child_process');
const {say,environment,language}=require('./textos');
const {mask,programFunctions}=require('./intellisense');
const libraries=[...new Set(require('./catalog.json').map(x=>x.lib))];

function parseError(stderr) {
    const record = stderr.split(/\r?\n/).find(l=>l.startsWith('AKD_DIAG '));
    if(record) {
        try {
            const d=JSON.parse(record.slice(9));
            if(Number.isInteger(d.offset)&&d.offset>=0&&Number.isInteger(d.length)&&d.length>=0&&Number.isInteger(d.line)&&d.line>0&&typeof d.message==='string'&&typeof d.token==='string')
                return {...d,line:d.line-1,structured:true};
        } catch(_) { /* fallback to old compiler message */ }
    }
    const match = stderr.match(/^(?:akdLang|Akade): erro: linha (\d+): (.*)$/m);
    if (!match) return null;
    const token = match[2].match(/ \(encontrado: (.*)\)$/);
    return {line:Number(match[1])-1, message:token?match[2].slice(0,token.index):match[2], token:token && token[1],structured:false};
}
function parseAll(stderr){const records=stderr.split(/\r?\n/).filter(l=>l.startsWith('AKD_DIAG ')).map(parseError).filter(Boolean);return records.length?records:[parseError(stderr)].filter(Boolean);}
function tokenSpan(line, token) {
    if (token && !token.startsWith('<')) {
        const start = line.indexOf(token);
        if (start >= 0 && line.indexOf(token,start+token.length) < 0) return [start,start+token.length];
    }
    return [Math.max(0,line.search(/\S/)),line.length];
}
// The error may be in an imported file. The mark then goes to its IMPORT.
function sourceOffsets(text,d) {
    if(d.file)d={...d.import,structured:!!d.import};
    if(!d.structured)return null;
    const bytes=Buffer.from(text,'utf8');
    if(d.offset+d.length>bytes.length)return null;
    return [bytes.subarray(0,d.offset).toString('utf8').length,bytes.subarray(0,d.offset+d.length).toString('utf8').length];
}
function explain(d) {
    const m=d.message; let code='AKD199',category='Compilacao',hint='Revise a instrucao indicada e a sintaxe da akdLang.';
    const expected=m.match(/^esperado '([^']+)'/);
    if(m.startsWith('caractere nao reconhecido')) {code='AKD101';category='Lexico';hint=d.token===':'?'Use :: para abertura/encerramento de blocos; por exemplo, ::EFcc.':'Remova o caractere invalido ou coloque-o dentro de uma string, se for texto.';}
    else if(m.includes('string sem fechamento')) {code='AKD102';category='Lexico';hint='Feche o texto com aspas duplas antes do fim da linha.';}
    else if(m.includes('escape de string')) {code='AKD103';category='Lexico';hint='Escapes permitidos: \\n, \\L, \\t, \\" e \\\\.';}
    else if(m.includes('expoente decimal')) {code='AKD104';category='Lexico';hint='Use um expoente com digitos, por exemplo 1.2e-3.';}
    else if(m.includes('literal inteiro invalido')) {code='AKD105';category='Lexico';hint='Use 0x com digitos hexadecimais ou 0b com 0 e 1, sem separadores nem sufixos.';}
    else if(m.includes('literal inteiro fora do intervalo')) {code='AKD106';category='Lexico';hint='A magnitude maxima do literal Int e 0x7FFFFFFFFFFFFFFF. O sinal e um operador separado.';}
    else if(m.includes('comentario sem fechamento')) {code='AKD107';category='Lexico';hint='Feche o comentario com */. Comentarios de bloco nao aninham.';}
    else if(/^arquivo importado (?:inexistente|ilegivel)|^importacao circular|^arquivo (?:sem|com) LIB|^biblioteca compilada|^bibliotecas compiladas|^IMPORT(?:_LIB)? |; importe (?:com IMPORT_LIB )?"|importa este arquivo$|^nome (?:repetido entre modulos|importado conflita)/.test(m)){code='AKD317';category='Modulos';hint='O caminho e relativo a pasta deste arquivo. Use IMPORT para fonte comum e IMPORT_LIB para arquivo com LIB. Cada arquivo importa diretamente o que usa, sem ciclos nem nomes repetidos.';}
    else if(expected){code='AKD201';category='Sintaxe';hint=({'>>':'Psh deve ser seguido por >>.','<<':'Scn deve ser seguido por <<.',';':'Finalize a instrucao anterior com ponto e virgula.','::':'Use :: para delimitar o bloco.','EFcc':'Feche a funcao com ::EFcc.','EIF':'Feche a condicao com ::EIF.','EFOR':'Feche o laco com ::EFOR.','EWHILE':'Feche o laco com ::EWHILE.','EDO':'Feche o corpo do DO com ::EDO WHILE condicao;.','ECASE':'Feche cada CASE ou DEFAULT com ::ECASE.','ESWITCH':'Feche a selecao com ::ESWITCH.','EENUM':'Separe os valores por virgula e feche com ::EENUM.','ESTRUCT':'Termine cada campo com ponto e virgula e feche com ::ESTRUCT.'})[expected[1]]||say("Verifique a presenca de '{0}' na estrutura atual.",expected[1]);}
    else if(/^(?:Int|Float|Double|Bool|Byte|Char|Str) requer /.test(m)){code='AKD304';category='Tipos';hint='Use Tipo(valor) com um dos tipos de origem indicados. Um valor que ja tem o tipo nao precisa de conversao.';}
    else if(/^REF nao aceita item de List|^item de List |^Psh nao imprime List|^List requer|^Fcc_SORT de |^(?:indice a mais para|metodo inexistente em) List</.test(m)){code='AKD319';category='Semantica';hint='Escreva List<Tipo>, com um tipo de item aceito. Leia ou troque um item por vez; REF aceita a lista, nao o item. Fcc_SORT de objetos, ENUM e Bool recebe o nome de uma funcao Int(Tipo, Tipo).';}
    else if(/^(?:Map|FOREACH) requer|^REF nao aceita item de Map|^item de Map |^Psh nao imprime Map|^(?:indice a mais para|metodo inexistente em) Map</.test(m)){code='AKD321';category='Semantica';hint='Escreva Map<Chave, Valor>, com chave Str, Int, Char, Byte, Bool ou ENUM, e percorra List ou Map com FOREACH Tipo $VR_NOME IN colecao :: ... ::EFOREACH. Num Map, FOREACH da as chaves. REF aceita o mapa, nao o item.';}
    else if(!/^FINALLY /.test(m)&&/^(?!nome de (?!CLASS )).*\b(?:CLASS|NEW)\b|^atributo (?:inexistente|ja existe na base)|^acesso negado a membro|^acesso a atributo|^this |^SUPER |^construtor da base |^metodo |^chamada de metodo| ainda nao e aceito nesta versao$|^grafia invalida: |^OVRD |^FINAL em metodo|^assinatura de OVRD|^combinacao invalida de modificadores/.test(m)){code='AKD318';category='Semantica';hint='Declare CLASS com PUBLIC, PRIVATE ou PROTECTED. O construtor exige PUBLIC. Confira a classe que declarou o membro e use um metodo publico para acesso externo.';}
    else if(/^(?:TRY requer|CATCH apenas|FINALLY ainda)/.test(m)){code='AKD320';category='Sintaxe';hint='Feche TRY com ::ETRY e escreva depois CATCH Error $VR_NOME :: ... ::ECATCH. Use THROW com um texto Str para criar um erro.';}
    else if(m.startsWith('ASSERT requer')){code='AKD314';category='Sintaxe';hint='Use ASSERT condicao; ou ASSERT condicao, "mensagem";. A mensagem e um texto literal entre aspas duplas, sem variavel nem expressao.';}
    else if(m.includes('fora de laco')){code='AKD309';category='Semantica';hint='BREAK e CONTINUE so valem dentro de FOR, WHILE ou DO. Um SWITCH sozinho nao e um laco.';}
    else if(/\b(?:SWITCH|CASE|DEFAULT)\b/.test(m)){code='AKD310';category='Semantica';hint='SWITCH aceita Int, Char ou ENUM. Use constantes do mesmo tipo sem repeticao, e DEFAULT opcional por ultimo.';}
    else if(/\bFBACK\b/.test(m)){code='AKD316';category='Semantica';hint='Declare FBACK Tipo Nome(parametros); antes das funcoes e use Nome so em parametro. Passe o nome de uma funcao de mesma assinatura, sem aspas nem parenteses. O parametro so pode ser chamado ou repassado.';}
    else if(/\bSTRUCT\b|^campo inexistente/.test(m)){code='AKD313';category='Semantica';hint='Declare STRUCT antes das funcoes, com campos Tipo $VR_NOME; de tipos ja declarados. Leia, compare e imprima os campos, nao a estrutura inteira. So LIVE STRUCT aceita ==, NULL, campo do proprio tipo, Matrix e Vector.';}
    else if(/\bCONST\b/.test(m)){code='AKD311';category='Semantica';hint='Declare CONST dentro da funcao, com um literal do proprio tipo, e nao a altere depois.';}
    else if(/\bENUM\b/.test(m)){code='AKD312';category='Semantica';hint='Declare ENUM antes das funcoes, com nomes unicos no arquivo. Os valores so se comparam com == e != dentro do mesmo ENUM.';}
    else if(/\bREF\b/.test(m)){code='AKD315';category='Semantica';hint='Escreva REF no parametro e na chamada: Void Fcc_F(REF Int $VR_X) e Fcc_F(REF $VR_A). O argumento e uma variavel, um campo ou um elemento de array, sem expressao. Array inteiro ja e compartilhado, sem REF.';}
    else if(m.startsWith('nome de funcao')){code='AKD202';category='Sintaxe';hint='O prefixo Fcc_ e exclusivo da linguagem. Escolha outro nome depois dele, por exemplo Fcc_SOMAR.';}
    else if(m.includes('identificador')){code='AKD202';category='Sintaxe';hint='Use $VR_ para escalares/arrays legados, $VT_ (maiusculas) para Matrix/Vector e Fcc_ para funcoes.';}
    else if(m.includes('instrucao nao suportada')||m.includes('expressao numerica esperada')||m.includes('tipo esperado')){code='AKD203';category='Sintaxe';hint='Verifique palavras-chave, operadores e delimitadores; a akdLang diferencia maiusculas e minusculas.';}
    else if(m.includes('variavel nao declarada')){code='AKD301';category='Semantica';hint='Declare a variavel antes do uso e confira sua grafia e seu prefixo.';}
    else if(m.includes('variavel duplicada')||m.includes('funcao duplicada')){code='AKD302';category='Semantica';hint='Use um nome diferente ou remova a declaracao repetida.';}
    else if(m.includes('funcao inexistente')){code='AKD303';category='Semantica';hint=m.includes('importe CALL_LIB')?'Importe a biblioteca indicada no inicio do arquivo.':'Verifique o nome da funcao, sua declaracao ou a biblioteca necessaria.';}
    else if(m.includes('tipos incompativeis')||m.includes('operador incompativel')||m.includes('requer Int')||m.includes('requer numero')||m.includes('requer variavel')||m.includes('indice deve ser Int')||m.startsWith('parametro requer array')){code='AKD304';category='Tipos';hint='Confira os tipos dos operandos, parametros e destino da expressao. Um array vai para a funcao sem indice, com o mesmo tipo e numero de dimensoes.';}
    else if(m.includes('dimensao')||m.includes('duas dimensoes')||m.startsWith('indice a mais')||m.startsWith('parametro array')||m.includes('tamanho de array')||m.includes('inicializadores excedem')||m.includes('8192 elementos')){code='AKD305';category='Dimensoes';hint='Use tamanhos positivos e confira a quantidade de inicializadores. Array aceita expressao Int e ate duas dimensoes. Matrix e Vector exigem literais, ate 8192 elementos. Em parametros, use [] ou [][].';}
    else if(m.includes('biblioteca desconhecida')){code='AKD306';category='Biblioteca';hint=say('Disponiveis: {0} (MATH e FILE sao aliases).',libraries.join(', '));}
    else if(m.includes('Fcc_MAIN')){code='AKD307';category='Semantica';hint='Declare Int Fcc_MAIN () :: ... ::EFcc, sem parametros.';}
    else if(m.includes('fora do intervalo')||m.includes('decimal invalido')){code='AKD308';category='Numerico';hint='Confira o intervalo representavel pelo tipo numerico.';}
    return {code,category:say(category),hint:say(hint)};
}
// Older and current compilers report this signature error at the opening
// parenthesis. Only normalize the exact diagnostic, never guess on other errors.
function declarationDiagnostic(text,d) {
    if(d.file||d.message!=='funcao duplicada ou reservada'||d.token!=='(')return d;
    const span=sourceOffsets(text,d);
    if(!span)return d;
    const match=mask(text.slice(0,span[0])).match(/\b(Fcc_[A-Za-z0-9_]+)\s*$/);
    if(!match)return d;
    return {...d,token:match[1],offset:Buffer.byteLength(text.slice(0,match.index),'utf8'),length:Buffer.byteLength(match[1],'utf8')};
}
function suggestedFix(text,d,file) {
    d=declarationDiagnostic(text,d);
    if(d.file)return null; // the correction belongs to the other file
    const span=sourceOffsets(text,d); if(!span)return null;
    const [start,end]=span, actual=text.slice(start,end);
    if(d.message==='funcao duplicada ou reservada'&&/^Fcc_[A-Za-z0-9_]+$/.test(actual)){
        // Do not guess which call sites belong to a duplicate. The explicit
        // action edits only this declaration and is not a preferred fix.
        const names=programFunctions(text,file);
        let n=2, replacement=actual+'_'+n;
        while(names.has(replacement))replacement=actual+'_'+(++n);
        const fix={start,end,replacement,title:say('Renomear apenas esta declaracao para {0}',replacement),preferred:false};
        // A separate, explicit choice for an apparent misspelling of MAIN.
        // Never offer this inside a namespace, class or library.
        if(actual.startsWith('Fcc_MAIN')&&!names.has('Fcc_MAIN')&&
            !/\b(?:NAMESPACE|CLASS|LIB|IMPORT|IMPORT_LIB)\b/.test(text)&&
            /(?:^|\n)[ \t]*Int[ \t]+$/.test(text.slice(0,start))&&/^\s*\(\s*\)\s*::/.test(text.slice(end)))
            fix.alternatives=[{start,end,replacement:'Fcc_MAIN',title:say('Usar Fcc_MAIN como ponto de entrada'),preferred:false}];
        return fix;
    }
    if(d.message==='parametro REF exige REF tambem na chamada'&&/^\$VR_[A-Za-z0-9_]+$/.test(actual))
        return {start,end:start,replacement:'REF ',title:say('Inserir REF no argumento'),preferred:false,argument:true};
    if(d.message==="esperado ';'"&&start===end)return {start,end,replacement:';',title:say('Inserir ponto e virgula')};
    if(d.message.startsWith('caractere nao reconhecido')&&actual===':'&&/^E(?:Fcc|IF|FOR|FOREACH|WHILE|DO|CASE|SWITCH|TRY|CATCH|ENUM|STRUCT|CLASS)\b/.test(text.slice(end)))return {start,end,replacement:'::',title:say('Corrigir delimitador para ::')};
    if(d.message==="esperado '>>'"&&actual==='>')return {start,end,replacement:'>>',title:say('Corrigir operador Psh >>')};
    if(d.message==="esperado '<<'"&&actual==='<')return {start,end,replacement:'<<',title:say('Corrigir operador Scn <<')};
    const lib=d.message.match(/; importe CALL_LIB (AK[A-Z]+);$/);
    const top=text.charCodeAt(0)===0xfeff?1:0,eol=text.includes('\r\n')?'\r\n':'\n';
    const module=d.message.match(/; importe (com IMPORT_LIB )?"([^"]+)"$/);
    if(module)return {start:top,end:top,replacement:`${module[1]?'IMPORT_LIB':'IMPORT'} "${module[2]}";${eol}`,title:say('Importar {0}',module[2])};
    if(lib&&!new RegExp('^\\s*CALL_LIB\\s+'+lib[1]+'\\s*;','m').test(text))return {start:top,end:top,replacement:'CALL_LIB '+lib[1]+';'+eol,title:say('Importar {0}',lib[1])};
    return null;
}
// REF is not enough for an expression, a CONST, another type or an unknown name.
// The compiler tells: with the correction, the argument must have no error.
async function resolves(compiler,text,file,fix){
    const fixed=text.slice(0,fix.start)+fix.replacement+text.slice(fix.end),clean=mask(fixed);
    let end=fix.start,depth=0;
    for(;end<clean.length;end++){
        const c=clean[end];
        if('([{'.includes(c))depth++;
        else if(')]}'.includes(c)){if(!depth--)break;}
        else if(c===';'||c===','&&!depth)break;
    }
    const {error,diagnostics}=await validate(compiler,fixed,file);
    return (!error||diagnostics.length>0)&&!diagnostics.some(d=>{
        const span=!d.file&&sourceOffsets(fixed,d);
        if(!span||span[0]<fix.start||span[0]>end)return false;
        // At the delimiter, only a wrong number of arguments is another matter.
        return span[0]<end||!/^esperado '[,)]'/.test(d.message);
    });
}
function invoke(compiler,args,dir,input,signal){return new Promise(resolve=>{const child=execFile(compiler,args,{cwd:dir,env:language()==='C'?process.env:environment(),timeout:5000,maxBuffer:256*1024,signal},(error,stdout,stderr)=>resolve({error,stdout,stderr,diagnostic:parseError(stderr),diagnostics:parseAll(stderr)}));child.stdin.on('error',()=>{});child.stdin.end(input||'');});}
const old=result=>result.error&&result.error.code===2&&/Uso: (?:akdlangc|akadec)/.test(result.stderr);
// With the path of the file, the compiler reads the text from stdin and finds
// its imports beside the real file. An older compiler needs a copy.
// signal stops the compiler when the text has changed.
async function validate(compiler, text, file, signal) {
    if(file){
        const result=await invoke(compiler,['--check-editor',file],path.dirname(file),text,signal);
        if(!old(result))return result;
    }
    const dir = await fs.mkdtemp(path.join(os.tmpdir(),'akdlang-check-'));
    try {
        const source = path.join(dir,'check.akdl');
        await fs.writeFile(source,text,'utf8');
        let result=await invoke(compiler,['--check-all',source],dir,'',signal);
        if(old(result)) result=await invoke(compiler,['--check',source],dir,'',signal);
        if(old(result)) result=await invoke(compiler,[source,'-o',path.join(dir,'check.bin')],dir,'',signal);
        return result;
    } finally { await fs.rm(dir,{recursive:true,force:true}); }
}
// Long enough to skip most keys of a word. The check itself takes a few ms.
const DELAY=250;
function register(vscode, context, locateCompiler) {
    const collection = vscode.languages.createDiagnosticCollection('akdlang');
    const output = vscode.window.createOutputChannel('akdLang Diagnostics');
    const states = new Map(); const fixes=new WeakMap();
    let disposed = false;
    const eligible = doc => doc.languageId==='akdlang' && doc.uri.scheme==='file' && vscode.workspace.isTrusted && process.platform==='linux' && process.arch==='x64' && vscode.workspace.getConfiguration('akdlang',doc.uri).get('liveDiagnostics',true);
    function stop(state){clearTimeout(state.timer);state.running.abort();}
    function clear(doc) {
        const key=doc.uri.toString(); const old=states.get(key);
        if(old) stop(old);
        states.delete(key); collection.delete(doc.uri);
    }
    function infrastructure(doc,message){const item=new vscode.Diagnostic(new vscode.Range(0,0,0,0),say('Validacao indisponivel: {0}\nConsulte Output > akdLang Diagnostics.',message),vscode.DiagnosticSeverity.Warning);item.source='akdLang';item.code='AKD900';collection.set(doc.uri,[item]);}
    function schedule(doc) {
        clear(doc);
        if(disposed || !eligible(doc) || !doc.getText().trim()) return;
        const key=doc.uri.toString();
        const state={version:doc.version,running:new AbortController()}; states.set(key,state);
        const current=()=>!disposed && states.get(key)===state && doc.version===state.version && eligible(doc);
        state.timer=setTimeout(async()=>{
            try {
                if(!current()) return;
                const folder=vscode.workspace.getWorkspaceFolder(doc.uri);
                const config=vscode.workspace.getConfiguration('akdlang',doc.uri).get('compilerPath','');
                const compiler=await locateCompiler(doc.uri.fsPath,folder && folder.uri.fsPath,config);
                if(!current()) return;
                const text=doc.getText(), result=await validate(compiler,text,doc.uri.fsPath,state.running.signal);
                if(!current()) return;
                const ds=result.diagnostics||[];
                if(ds.length && result.error && result.error.code===1) {
                    const items=[];state.items=[];for(const raw of ds){
                    const d=declarationDiagnostic(text,raw);
                    const span=sourceOffsets(text,d); let range;
                    if(span)range=new vscode.Range(doc.positionAt(span[0]),doc.positionAt(span[1]));
                    else {const line=Math.max(0,Math.min(d.line,doc.lineCount-1));const [start,end]=tokenSpan(doc.lineAt(line).text,d.token);range=new vscode.Range(line,start,line,end);}
                    const info=explain(d), location=say('Linha {0}, coluna {1}',range.start.line+1,range.start.character+1)+(span?'':say(' (estimada)')),message=d.text||d.message;
                    const place=d.file?'\n'+say('Em {0}, linha {1}',d.file,d.line+1):'';
                    const found=d.token?'\n'+say('Encontrado: {0}',JSON.stringify(d.token)):'';
                    const item=new vscode.Diagnostic(range,`${info.category}: ${message}\n${location}${place}${found}\n${say('Como corrigir: {0}',info.hint)}`,vscode.DiagnosticSeverity.Error);
                    item.source='akdLang';item.code=info.code;
                    if(d.file&&vscode.DiagnosticRelatedInformation)item.relatedInformation=[new vscode.DiagnosticRelatedInformation(new vscode.Location(vscode.Uri.file(d.file),new vscode.Position(d.line,0)),message)];
                    const fix=suggestedFix(text,d,doc.uri.fsPath);if(fix)fixes.set(item,{...fix,version:doc.version});
                    // Store current fix by diagnostic code/range too: VS Code can clone diagnostic objects.
                    state.items.push({fix,code:info.code,range,confirm:()=>resolves(compiler,text,doc.uri.fsPath,fix)});items.push(item);
                    output.appendLine(`${doc.uri.fsPath}:${range.start.line+1}:${range.start.character+1} [${info.code}] ${message}`);
                    }collection.set(doc.uri,items);
                } else if(result.error) {
                    const message=result.stderr.trim() || result.error.message;
                    output.appendLine(doc.uri.fsPath+': '+message);infrastructure(doc,message.slice(0,500));
                }
            } catch(error) {
                if(current()){output.appendLine(doc.uri.fsPath+': '+error.message);infrastructure(doc,error.message);}
            }
        },DELAY);
    }
    // Only the correction of REF needs the compiler again, so it waits for the
    // request of the user and never delays the diagnostics.
    const provider={provideCodeActions(doc,range,ctx){const state=states.get(doc.uri.toString());const stale=()=>state!==states.get(doc.uri.toString())||state.version!==doc.version||!eligible(doc);if(!state||stale())return [];const found=ctx.diagnostics.map(d=>{if(d.source!=='akdLang')return [];const match=(state.items||[]).find(x=>x.code===d.code&&d.range.isEqual(x.range));if(!match)return [];const stored=fixes.get(d);const f=stored?.version===doc.version?stored:match.fix;if(!f)return [];const actions=[f,...(f.alternatives||[])].map(fix=>{const action=new vscode.CodeAction(fix.title,vscode.CodeActionKind.QuickFix);action.diagnostics=[d];action.isPreferred=fix.preferred!==false;action.edit=new vscode.WorkspaceEdit();action.edit.replace(doc.uri,new vscode.Range(doc.positionAt(fix.start),doc.positionAt(fix.end)),fix.replacement);return action;});if(!f.argument)return actions;match.confirmed??=match.confirm();return match.confirmed.then(ok=>ok&&!stale()?actions:[]);});return found.some(x=>x instanceof Promise)?Promise.all(found).then(x=>x.flat()):found.flat();}};
    const refresh=()=>vscode.workspace.textDocuments.forEach(schedule);
    context.subscriptions.push(collection,output,vscode.languages.registerCodeActionsProvider({language:'akdlang',scheme:'file'},provider,{providedCodeActionKinds:[vscode.CodeActionKind.QuickFix]}),
        vscode.workspace.onDidOpenTextDocument(schedule),
        vscode.workspace.onDidChangeTextDocument(event=>schedule(event.document)),
        vscode.workspace.onDidCloseTextDocument(clear),
        // A saved file may be a module of the other open ones.
        ...(vscode.workspace.onDidSaveTextDocument?[vscode.workspace.onDidSaveTextDocument(doc=>{if(doc.languageId==='akdlang')vscode.workspace.textDocuments.filter(other=>other!==doc).forEach(schedule);})]:[]),
        vscode.workspace.onDidChangeConfiguration(event=>{if(event.affectsConfiguration('akdlang')) refresh();}),
        vscode.workspace.onDidGrantWorkspaceTrust(refresh),
        {dispose(){disposed=true; for(const state of states.values()) stop(state); states.clear();}}
    );
    refresh();
    return refresh;
}
module.exports={register,validate,parseError,parseAll,tokenSpan,sourceOffsets,explain,suggestedFix,declarationDiagnostic};
