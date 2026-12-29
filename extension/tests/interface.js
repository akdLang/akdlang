'use strict';
// Drives the real VS Code, by keyboard and screen, with the packaged extension.
// Usage: xvfb-run -a node interface.js PART CODE VSIX AKDLANGC [FOLDER FOR SCREENSHOTS]
// The parts, "editor" and "idiomas", are independent and can run together.
const {spawn,execFileSync}=require('child_process');
const fs=require('fs'),os=require('os'),path=require('path'),net=require('net');
const {chromium}=require('playwright');
const part=process.argv[2];
const [code,vsix,compiler,shots]=process.argv.slice(3).map(x=>path.resolve(x));
const languages=require('../../qa/textos').languages;
const texts=require('../../qa/textos.json');
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'akd-vscode-'));
const at=(...x)=>path.join(tmp,...x);
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let good=0,total=0,page;
async function check(name,action){
 if((/^idioma |^mesmo idioma/.test(name)?'idiomas':'editor')!==part)return;
 total++;
 try{await action();good++;console.log('PASS VSCODE',name);}
 catch(e){console.log('FAIL VSCODE',name+'\n '+String(e.message).split('\n').slice(0,6).join('\n '));await shot(part+'-falha-'+total);await page.keyboard.press('Escape').catch(()=>{});}
}
async function shot(name){if(shots){fs.mkdirSync(shots,{recursive:true});await page.screenshot({path:path.join(shots,name+'.png')});}}
async function until(what,test,ms=12000){
 const end=Date.now()+ms;let last;
 do{try{last=await test();if(last)return last;}catch(e){last=e.message;}await sleep(100);}while(Date.now()<end);
 throw Error(what+' (ultimo: '+JSON.stringify(last)+')');
}
const text=async selector=>(await page.locator(selector).allInnerTexts()).join('\n').replace(/\u00a0/g,' ');
const settings=extra=>fs.writeFileSync(at('user/User/settings.json'),JSON.stringify({'akdlang.compilerPath':compiler,'security.workspace.trust.enabled':false,'telemetry.telemetryLevel':'off','update.mode':'none','workbench.startupEditor':'none','workbench.tips.enabled':false,'chat.disableAIFeatures':true,'editor.minimap.enabled':false,'editor.stickyScroll.enabled':false,'window.commandCenter':false,'editor.accessibilitySupport':'off','extensions.ignoreRecommendations':true,...extra}));
async function open(file,line=1,column=1){
 await page.keyboard.press('Control+P');await page.locator('.quick-input-widget input').first().waitFor({state:'visible'});
 await page.keyboard.type(file);
 await until('busca de '+file,async()=>(await page.locator('.quick-input-list .monaco-list-row.focused').innerText()).includes(file));
 await page.keyboard.type(`:${line}:${column}`);await sleep(250);await page.keyboard.press('Enter');
 await until('aba '+file,async()=>(await text('.tab.active')).includes(file));await sleep(250);
}
async function command(name){
 await page.keyboard.press('Control+Shift+P');await page.locator('.quick-input-widget input').first().waitFor({state:'visible'});
 await page.keyboard.type(name);await until('comando '+name,async()=>(await page.locator('.quick-input-list .monaco-list-row.focused').innerText()).includes(name));await page.keyboard.press('Enter');
}

const GOOD=`CALL_LIB AKMATH;
IMPORT "util.akdl";

// raiz e dobro
Int Fcc_MAIN() ::
    Int $VR_A = 20;
    Int $VR_B = Fcc_DOBRO($VR_A);
    Double $VR_R = Fcc_SQRT(16);
    Psh >> $VR_B + 2 >> " ação 日本" \\L;
    ret 0;
::EFcc
`;
const BAD='Int Fcc_MAIN() ::\n    Psh >> $VR_FALTA;\n    ret 0;\n::EFcc\n';

(async()=>{
 fs.mkdirSync(at('user/User'),{recursive:true});fs.mkdirSync(at('projeto com espaço'));
 const project=at('projeto com espaço');
 fs.writeFileSync(path.join(project,'bom.akdl'),GOOD);
 fs.writeFileSync(path.join(project,'starter.akdl'),'');
 fs.writeFileSync(path.join(project,'type-colors.akdl'),'Void Fcc_NOOP() ::\n::EFcc\nInt Fcc_MAIN() ::\n    Int $VR_I;\n    Float $VR_F;\n    Double $VR_D;\n    Str $VR_S;\n    Fcc_NOOP();\n    ret 0;\n::EFcc\n');
 fs.writeFileSync(path.join(project,'erro.akdl'),BAD);
 fs.writeFileSync(path.join(project,'util.akdl'),'Int Fcc_DOBRO(Int $VR_N) ::\n    Int $VR_D = 2*$VR_N;\n    ret $VR_D;\n::EFcc\n');
 fs.writeFileSync(path.join(project,'conserto.akdl'),'Int Fcc_MAIN() ::\n    Psh >> 1\n    ret 0;\n::EFcc\n');
 fs.writeFileSync(path.join(project,'digitar.akdl'),'CALL_LIB AKMATH;\nInt Fcc_MAIN() ::\n    \n    ret 0;\n::EFcc\n');
 fs.writeFileSync(path.join(project,'classe.akdl'),'STRUCT Casa ::\n    Int $VR_N;\n::ESTRUCT\n\nCLASS Pessoa ::\n    PUBLIC Str $VR_NOME;\n    PUBLIC Int $VR_IDADE;\n    PUBLIC Int Fcc_IDADE() ::\n        ret this.$VR_IDADE;\n    ::EFcc\n::ECLASS\n\nInt Fcc_MAIN() ::\n    Pessoa $VR_P = NEW Pessoa();\n    ret 0;\n::EFcc\n');
 settings({'akdlang.language':'en-US'});
 // The choice stored by the compiler is not the one of who runs the test.
 const env={...process.env,XDG_CONFIG_HOME:at('config'),HOME:at('casa'),DONT_PROMPT_WSL_INSTALL:'1'};
 delete env.AKDLANG_LANG;fs.mkdirSync(at('casa'));
 const base=['--no-sandbox','--user-data-dir',at('user'),'--extensions-dir',at('ext')];
 execFileSync(path.join(path.dirname(code),'bin/code'),[...base,'--install-extension',vsix],{env,stdio:'pipe',timeout:60000});
 const port=await new Promise(r=>{const s=net.createServer().listen(0,'127.0.0.1',()=>{const p=s.address().port;s.close(()=>r(p));});});
 const app=spawn(code,[...base,'--disable-gpu','--disable-workspace-trust','--skip-welcome','--skip-release-notes','--password-store=basic',`--remote-debugging-port=${port}`,project],{env,stdio:'ignore',detached:true});
 let browser;
 try{
  browser=await until('VS Code nao abriu',()=>chromium.connectOverCDP(`http://127.0.0.1:${port}`),40000);
  page=await until('janela',()=>browser.contexts()[0].pages().find(p=>p.url().includes('workbench')),20000);
  await page.locator('.monaco-workbench').waitFor({timeout:30000});
  await page.setViewportSize({width:1280,height:800}).catch(()=>{});
  await sleep(1500);

  await check('destaque da sintaxe',async()=>{
   await open('bom.akdl');
   const color=async t=>page.locator('.view-line span span',{hasText:t}).first().evaluate(e=>getComputedStyle(e).color);
   await until('cores',async()=>new Set([await color('CALL_LIB'),await color('Fcc_SQRT'),await color('// raiz'),await color('$VR_A')]).size===4);
   await shot('destaque');
  });
  await check('consistent type colors',async()=>{
   await open('type-colors.akdl');
   const color=async t=>page.locator('.view-line span span').filter({hasText:new RegExp('^'+t+'$')}).first().evaluate(e=>getComputedStyle(e).color);
   await until('same type colors',async()=>new Set(await Promise.all(['Void','Int','Float','Double','Str'].map(color))).size===1);
   await shot('type-colors');
  });
  await check('empty source starter completion',async()=>{
   await open('starter.akdl');await page.keyboard.press('Control+Space');
   const row=page.locator('.suggest-widget.visible .monaco-list-row',{hasText:'main: executable program'}).first();
   await row.waitFor({state:'visible'});await shot('starter-completion');
   await row.click();if(await page.locator('.suggest-widget.visible').count())await page.keyboard.press('Enter');
   await until('main inserted',async()=>/Int Fcc_MAIN\s*\(\)[\s\S]*ret 0;[\s\S]*::EFcc/.test(await text('.view-lines')));
   await until('starter has no errors',async()=>!(await page.locator('.squiggly-error').count()));
   await shot('starter-program');await command('File: Revert File');
  });
  await check('destaque de CLASS',async()=>{
   await open('classe.akdl');
   const color=async t=>page.locator('.view-line span span',{hasText:t}).first().evaluate(e=>getComputedStyle(e).color);
   await until('cores',async()=>await color('CLASS')===await color('STRUCT')&&await color('PUBLIC')===await color('STRUCT')&&await color('::ECLASS')===await color('::ESTRUCT')&&await color('NEW')===await color('STRUCT')&&await color('this')===await color('STRUCT')&&await color('PUBLIC')!==await color('$VR_NOME'));
   await until('sem erros',async()=>!(await page.locator('.squiggly-error').count()));await shot('classe');await open('bom.akdl');
  });
  await check('icone dos arquivos .akdl',async()=>{
   await until('icone de bom.akdl',()=>page.locator('.explorer-folders-view .monaco-list-row',{hasText:'bom.akdl'}).locator('.monaco-icon-label').first().evaluate(e=>getComputedStyle(e,'::before').backgroundImage.includes('/akade-file.png')));
   await shot('icone-dos-arquivos');
  });
  await check('icone da extensao',async()=>{
   await command('Extensions: Show Installed Extensions');
   const icon=page.locator('.extension-list-item',{hasText:'akdLang'}).locator('img.icon').first();
   await until('imagem',()=>icon.evaluate(e=>e.src.includes('/akade-alpha.png')&&e.complete&&e.naturalWidth===256));
   await shot('icone-da-extensao');await command('View: Show Explorer');
  });
  await check('programa correto sem diagnostico',async()=>{await sleep(1500);if(await page.locator('.squiggly-error').count())throw Error('ha erros');});
  await check('barra de estado com bandeira',()=>until('bandeira',async()=>(await text('.statusbar')).includes('🇺🇸 akdLang')));
  await check('documentacao ao passar o mouse',async()=>{
   await page.locator('.view-line span span',{hasText:'Fcc_SQRT'}).first().hover();
   await until('hover',async()=>/Double Fcc_SQRT\(Number\)[\s\S]*Square root/.test(await text('.monaco-hover')));await shot('hover');
   await page.keyboard.press('Escape');
  });
  await check('ir para a definicao em outro arquivo',async()=>{
   await open('bom.akdl',7,22);await page.keyboard.press('F12');
   await until('util.akdl',async()=>(await text('.tab.active')).includes('util.akdl'));
  });
  await check('autocomplete e importacao',async()=>{
   await open('digitar.akdl',3,5);await page.keyboard.type('Fcc_SQR');await sleep(300);
   if(!(await page.locator('.suggest-widget.visible').count()))await page.keyboard.press('Control+Space');
   await until('lista',async()=>(await text('.suggest-widget .monaco-list-row')).includes('Fcc_SQRT'));await shot('autocomplete');
   await page.keyboard.press('Enter');await page.keyboard.type('(');
   await until('assinatura',async()=>(await text('.parameter-hints-widget')).includes('Double Fcc_SQRT(Number)'));
   await page.keyboard.press('Escape');await page.keyboard.press('Control+Z');
   await command('File: Revert File');
  });
  await check('correcao rapida',async()=>{
   await open('conserto.akdl',2,5);await until('erro',()=>page.locator('.squiggly-error').count());
   await page.keyboard.press('F8');await sleep(400);await page.keyboard.press('Control+.');
   await until('acao',async()=>(await text('.action-widget, .context-view')).includes('Insert a semicolon'));
   await page.keyboard.press('Enter');
   await until('corrigido',async()=>(await text('.view-lines')).includes('Psh >> 1;')||/;\s*ret 0/.test(await text('.view-lines')));
   await until('sem erros',async()=>!(await page.locator('.squiggly-error').count()));await command('File: Revert File');
  });

  await check('breakpoint, variaveis e passo',async()=>{
   await open('bom.akdl',9,1);await page.keyboard.press('F9');
   await until('breakpoint',()=>page.locator('.codicon-debug-breakpoint').count());
   await command('akdLang: Debug File');
   await until('parou na entrada',()=>page.locator('.debug-toolbar').isVisible());
   await until('linha de parada',()=>page.locator('.debug-top-stack-frame-line').count());
   await page.keyboard.press('F5');
   await until('parou no breakpoint',async()=>/Paused on breakpoint/i.test(await text('.debug-call-stack, .debug-pane')));
   const locals=page.locator('.debug-variables .monaco-list-row',{hasText:'Locals'});
   if(await locals.getAttribute('aria-expanded')==='false')await locals.click();
   await until('variaveis',async()=>{const v=await text('.debug-view-content, .debug-variables');return /\$VR_A\s*[=:]?\s*20/.test(v)&&/\$VR_B\s*[=:]?\s*40/.test(v)&&/\$VR_R\s*[=:]?\s*4/.test(v);});
   await shot('depurador');
   await page.keyboard.press('F10');await sleep(500);
   if(!(await page.locator('.debug-top-stack-frame-line').count()))throw Error('nao parou depois do passo');
   await page.keyboard.press('F5');
   await until('fim da sessao',async()=>!(await page.locator('.debug-toolbar').isVisible()));
   await command('Focus on Debug Console View');
   await until('saida',async()=>(await text('.repl')).includes('42 ação 日本'));
  });
  await check('executar pelo comando',async()=>{
   await open('bom.akdl');await command('akdLang: Run File');
   await until('terminal',()=>page.locator('.terminal-wrapper').count());await sleep(1500);await shot('executar');
   const files=fs.readdirSync(project);if(files.includes('bom'))throw Error('deixou o executavel');
  });
  await check('compilar pelo comando',async()=>{
   await open('bom.akdl');await command('akdLang: Compile File');
   await until('executavel',()=>fs.existsSync(path.join(project,'bom')));
   const out=execFileSync(path.join(project,'bom')).toString();if(out!=='42 ação 日本\n')throw Error(out);
  });

  // Each language is chosen in the list, as a person would do.
  for(const [key,flag,name] of [...languages.slice(1),languages[0]])await check(`idioma ${key}`,async()=>{
   await open('erro.akdl');await command('akdLang: Select Message Language');
   await until('lista de idiomas',async()=>{const l=await text('.quick-input-list .monaco-list-row');return languages.every(([,f,n])=>l.includes(`${f} ${n}`));});
   if(key==='pt-BR')await shot('escolha-do-idioma');
   await page.keyboard.type(key);await sleep(300);await page.keyboard.press('Enter');
   await until('bandeira',async()=>(await text('.statusbar')).includes(`${flag} akdLang`));
   const hint=texts.texts['Declare a variavel antes do uso e confira sua grafia e seu prefixo.'][key];
   await command('Problems: Focus on Problems View');
   await until('diagnostico em '+key,async()=>(await text('.markers-panel-container')).includes(hint));
   await shot('idioma-'+key);
   const stored=JSON.parse(fs.readFileSync(at('user/User/settings.json'),'utf8'))['akdlang.language'];if(stored!==key)throw Error('nao gravou: '+stored);
  });
  await check('mesmo idioma do compilador',async()=>{
   execFileSync(compiler,['config','set','language','fr-FR'],{env,stdio:'pipe'});
   await open('erro.akdl');await command('akdLang: Select Message Language');await sleep(300);
   await page.keyboard.type('Same as');await sleep(300);await page.keyboard.press('Enter');
   await until('frances',async()=>(await text('.statusbar')).includes('🇫🇷 akdLang'));
  });
 }catch(e){total++;console.log('FAIL VSCODE',e.message);if(page)await shot('falha').catch(()=>{});}
 finally{
  await browser?.close().catch(()=>{});try{process.kill(-app.pid,'SIGTERM');}catch(_){}
  await sleep(700);try{process.kill(-app.pid,'SIGKILL');}catch(_){}
  fs.rmSync(tmp,{recursive:true,force:true,maxRetries:5});
 }
 console.log(`RESULTADO VSCODE ${good}/${total}`);process.exit(good===total&&total?0:1);
})();

