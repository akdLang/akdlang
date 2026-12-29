"""NS-01: namespaces for functions. Expected results are independent oracles."""
def register(case):
    def fn(name, value, args=''):
        return f'Int Fcc_{name}({args}) :: ret {value}; ::EFcc\n'
    def ns(name, content):
        return f'NAMESPACE {name} ::\n{content}::ENSPACE\n'
    def main(body=''):
        return 'Int Fcc_MAIN() ::\n'+body+'\nret 0;\n::EFcc\n'
    def ok(name, body, expected, declarations='', header='', files=None):
        case('NS01',name,source=header+declarations+main(body),expected=expected,files={k:v.encode() for k,v in (files or {}).items()})
    def bad(name, body, error, declarations='', header='', files=None):
        case('NS01',name,source=header+declarations+main(body),compile_error=True,rc=1,err=error,files={k:v.encode() for k,v in (files or {}).items()})
    stock=ns('STOCK',fn('VALIDATE',1))
    pdv=ns('PDV',fn('VALIDATE',2))
    both=stock+pdv
    ok('homonyms','Psh >> STOCK::Fcc_VALIDATE() >> PDV::Fcc_VALIDATE();','12',both)
    ok('global-homonym','Psh >> STOCK::Fcc_VALIDATE() >> Fcc_VALIDATE();','13',stock+fn('VALIDATE',3))
    ok('same-scope','Psh >> STOCK::Fcc_CALL();','1',ns('STOCK',fn('CALL','Fcc_VALIDATE()')+fn('VALIDATE',1)))
    ok('parent-scope','Psh >> A::B::Fcc_CALL();','3',ns('A',fn('GET',3)+ns('B',fn('CALL','Fcc_GET()'))))
    ok('closest-scope','Psh >> A::B::Fcc_CALL();','4',ns('A',fn('GET',3)+ns('B',fn('GET',4)+fn('CALL','Fcc_GET()'))))
    ok('global-fallback','Psh >> A::Fcc_CALL();','7',ns('A',fn('CALL','Fcc_GET()'))+fn('GET',7))
    ok('absolute-qualification','Psh >> A::B::Fcc_CALL();','2',ns('A',ns('B',fn('CALL','PDV::Fcc_VALIDATE()')))+pdv)
    ok('reopened-namespace','Psh >> STOCK::Fcc_VALIDATE() >> STOCK::Fcc_OTHER();','13',stock+ns('STOCK',fn('OTHER',3)))
    ok('empty-namespace','Psh >> 4;','4',ns('EMPTYGROUP',''))
    ok('forward-and-after-main','Psh >> STOCK::Fcc_VALIDATE();','1',stock)
    case('NS01','namespace-after-main',source=main('Psh >> STOCK::Fcc_VALIDATE();')+stock,expected='1')
    ok('recursion','Psh >> N::Fcc_FACT(5);','120',ns('N','Int Fcc_FACT(Int $VR_N) :: IF $VR_N<=1 :: ret 1; ::EIF ret $VR_N*Fcc_FACT($VR_N-1); ::EFcc\n'))
    ok('qualified-in-condition','IF STOCK::Fcc_VALIDATE()==1 :: PDV::Fcc_VALIDATE(); Psh >> 1; ::EIF','1',both)
    ok('while-block','Int $VR_I=0; WHILE $VR_I<STOCK::Fcc_VALIDATE() :: $VR_I++; ::EWHILE Psh >> $VR_I;','1',stock)
    ok('qualified-void','N::Fcc_PRINT();','yes',ns('N','Void Fcc_PRINT() :: Psh >> "yes"; ::EFcc\n'))
    ok('ref','Int $VR_N=2; N::Fcc_INC(REF $VR_N); Psh >> $VR_N;','3',ns('N','Void Fcc_INC(REF Int $VR_N) :: $VR_N++; ::EFcc\n'))
    ok('fback','Psh >> Fcc_USE(STOCK::Fcc_VALIDATE()) >> Fcc_APPLY(PDV::Fcc_VALIDATE);','12',both+fn('USE','$VR_X','Int $VR_X')+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    ok('scoped-fback','Psh >> N::Fcc_CALL();','9',ns('N',fn('GET',9)+fn('CALL','Fcc_APPLY(Fcc_GET)'))+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    ok('builtin-shadowing','Psh >> N::Fcc_CALL() >> Fcc_ABS(-2);','72',ns('N',fn('ABS',7,'Int $VR_X')+fn('CALL','Fcc_ABS(1)')),header='CALL_LIB AKMATH;\n')
    ok('numerical-callback','Psh >> (Fcc_ABS(Fcc_NEWTON(N::Fcc_Q,3,1e-12,50)-2.0)<1e-8);','1',ns('N','Double Fcc_Q(Double $VR_X) :: ret $VR_X*$VR_X-4; ::EFcc\n'),header='CALL_LIB AKMATH; CALL_LIB AKSOLVER;\n')
    ok('comments-and-strings','Psh >> STOCK::Fcc_VALIDATE() >> "NAMESPACE ::ENSPACE";','1NAMESPACE ::ENSPACE','/* NAMESPACE FAKE :: */\n'+stock)
    ok('whitespace','Psh >> STOCK :: Fcc_VALIDATE ( );','1',stock)
    files={'stock.akdl':'LIB STOCKLIB ::\n'+stock+'::ELIB\n','pdv.akdl':'LIB PDVLIB ::\n'+pdv+'::ELIB\n'}
    ok('two-libraries','Psh >> STOCK::Fcc_VALIDATE() >> PDV::Fcc_VALIDATE();','12',header='IMPORT_LIB "stock.akdl"; IMPORT_LIB "pdv.akdl";\n',files=files)
    bad('duplicate-in-scope','', 'funcao duplicada ou reservada',ns('A',fn('GET',1)+fn('GET',2)))
    bad('duplicate-reopened','', 'funcao duplicada ou reservada',stock+stock)
    bad('unknown-namespace','Psh >> OTHER::Fcc_VALIDATE();','funcao inexistente: OTHER::Fcc_VALIDATE',both)
    bad('unknown-function','Psh >> STOCK::Fcc_MISSING();','funcao inexistente: STOCK::Fcc_MISSING',stock)
    bad('wrong-namespace','Psh >> STOCK::Fcc_OTHER();','funcao inexistente: STOCK::Fcc_OTHER',stock+ns('PDV',fn('OTHER',1)))
    bad('not-global','Psh >> Fcc_VALIDATE();','funcao inexistente: Fcc_VALIDATE',both)
    bad('child-not-visible','Psh >> A::Fcc_CALL();','funcao inexistente: Fcc_GET',ns('A',ns('B',fn('GET',1))+fn('CALL','Fcc_GET()')))
    bad('invalid-name','', 'nome de NAMESPACE invalido ou reservado',ns('stock',fn('GET',1)))
    bad('reserved-name','', 'nome de NAMESPACE invalido ou reservado',ns('CLASS',fn('GET',1)))
    bad('global-type-collision','', 'nome de NAMESPACE invalido ou reservado',ns('A',fn('GET',1)),header='DEFINITION A = Int;\n')
    case('NS01','missing-close',source='NAMESPACE STOCK ::\n'+fn('GET',1),compile_error=True,rc=1,err="esperado '::ENSPACE'")
    # The levels are limited, or a source could exhaust the memory of the compiler.
    deep=lambda n:'NAMESPACE A ::\n'*n+fn('GET',7)+'::ENSPACE\n'*n
    ok('depth-limit','Psh >> '+'A::'*256+'Fcc_GET();','7',deep(256))
    bad('depth-exceeded','', 'aninhamento acima do limite de 256 niveis',deep(257))
    bad('stray-close','', "esperado 'NAMESPACE'",'::ENSPACE\n')
    bad('bad-close','', 'tipo esperado','NAMESPACE STOCK ::\n'+fn('GET',1)+'::ENAMESPACE\n')
    bad('main-in-namespace','', 'Fcc_MAIN nao pode estar em NAMESPACE',ns('A',fn('MAIN',0)))
    bad('nested-type-not-supported','', 'STRUCT antes das funcoes',ns('A','STRUCT T :: Int $VR_A; ::ESTRUCT\n'))
    bad('void-in-expression','Psh >> N::Fcc_PRINT();','chamada Void sem valor',ns('N','Void Fcc_PRINT() :: ::EFcc\n'))
    bad('argument-type','Psh >> N::Fcc_GET("x");','tipos incompativeis',ns('N',fn('GET','$VR_X','Int $VR_X')))
    bad('native-wrapper-not-supported','', 'funcao nativa em NAMESPACE ainda nao suportada',ns('N','Int Fcc_GET() = "get";\n'))
    bad('missing-ref','Int $VR_N=1; N::Fcc_INC($VR_N);','REF',ns('N','Void Fcc_INC(REF Int $VR_N) :: $VR_N++; ::EFcc\n'))
    bad('wrong-callback-signature','Psh >> Fcc_APPLY(N::Fcc_GET);','assinatura incompativel',ns('N',fn('GET',1,'Int $VR_X'))+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    bad('cross-module-duplicate','', 'nome repetido entre modulos',header='IMPORT_LIB "a.akdl"; IMPORT_LIB "b.akdl";\n',files={'a.akdl':'LIB A ::\n'+stock+'::ELIB\n','b.akdl':'LIB B ::\n'+stock+'::ELIB\n'})
    bad('no-transitive-import','Psh >> STOCK::Fcc_VALIDATE();','importe com IMPORT_LIB',header='IMPORT_LIB "outer.akdl";\n',files={'outer.akdl':'IMPORT_LIB "stock.akdl"; LIB OUTER :: Int Fcc_OUT() :: ret STOCK::Fcc_VALIDATE(); ::EFcc ::ELIB','stock.akdl':files['stock.akdl']})
    # Namespace names must not collide with built-in libraries, loaded or not.
    bad('reserved-library-active','', 'nome de NAMESPACE invalido ou reservado',
        ns('AKMATH',fn('GET',1)),header='CALL_LIB AKMATH;\n')
    bad('reserved-library-inactive','', 'nome de NAMESPACE invalido ou reservado',
        ns('AKDB',fn('GET',1)))
    bad('late-type-collision','', 'nome de NAMESPACE invalido ou reservado',
        header='IMPORT_LIB "stock.akdl"; DEFINITION STOCK = Int;\n',files={'stock.akdl':files['stock.akdl']})
    bad('missing-open','', "esperado '::'",'NAMESPACE STOCK\n'+fn('GET',1)+'::ENSPACE\n')
    bad('qualified-incomplete','Psh >> STOCK::;', 'expressao numerica esperada', stock)
    # A lexical match in an inaccessible sibling file must not silently bind
    # to a same-named global function.
    bad('scoped-inaccessible','Psh >> STOCK::Fcc_CALL();','importe com IMPORT_LIB',
        header='IMPORT_LIB "stock.akdl"; IMPORT_LIB "caller.akdl";\n',
        files={'stock.akdl':files['stock.akdl'],'caller.akdl':'LIB CALLER ::\n'+ns('STOCK',fn('CALL','Fcc_VALIDATE()'))+'::ELIB\n'})
    bad('scoped-callback-inaccessible','Psh >> STOCK::Fcc_CALL();','importe com IMPORT_LIB',
        header='IMPORT_LIB "stock.akdl"; IMPORT_LIB "caller.akdl";\n',
        files={'stock.akdl':files['stock.akdl'],'caller.akdl':'LIB CALLER ::\nFBACK Int Callback();\n'+fn('APPLY','$VR_F()','Callback $VR_F')+ns('STOCK',fn('CALL','Fcc_APPLY(Fcc_VALIDATE)'))+'::ELIB\n'})
    ok('scope-native-fallback','Psh >> N::Fcc_CALL();','4',ns('N',fn('CALL','Fcc_ABS(-4)')),header='CALL_LIB AKMATH;\n')
    ok('nested-namespace-callback','Psh >> Fcc_APPLY(A::B::Fcc_GET);','5',ns('A',ns('B',fn('GET',5)))+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    bad('qualified-literal','Psh >> STOCK::"Fcc_VALIDATE";','expressao numerica esperada',stock)
    bad('qualified-missing-callback','Psh >> Fcc_APPLY(STOCK::Fcc_MISSING);','FBACK',
        stock+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    ok('direct-source-import','Psh >> STOCK::Fcc_VALIDATE();','1',
        header='IMPORT "stock.akdl";\n',files={'stock.akdl':stock})
    ok('scope-parent-callback','Psh >> A::B::Fcc_CALL();','8',
        ns('A',fn('GET',8)+ns('B',fn('CALL','Fcc_APPLY(Fcc_GET)')))+fn('APPLY','$VR_F()','Callback $VR_F'),header='FBACK Int Callback();\n')
    for reserved in ('EXTENDS','SUPER','VIRT','OVRD','ABSTRACT','FINAL','MATH','FILE'):
        bad('reserved-'+reserved.lower(),'','nome de NAMESPACE invalido ou reservado',ns(reserved,fn('GET',1)))
    # Exercise local Void calls and error behavior without an explicit qualifier.
    local_void = 'Void Fcc_NOTIFY() :: Psh >> "notice"; ::EFcc\n'
    ok('local-void-statement', 'Psh >> N::Fcc_CALL();', 'notice7',
       ns('N', local_void+'Int Fcc_CALL() :: Fcc_NOTIFY(); ret 7; ::EFcc\n'))
    bad('local-void-as-value', '', 'chamada Void sem valor',
        ns('N', local_void+fn('CALL','Fcc_NOTIFY()')))
    bad('invalid-qualified-separator','Psh >> STOCK "::" Fcc_VALIDATE();',
        'expressao numerica esperada',stock)
    bad('invalid-namespace-symbol','Psh >> STOCK_::Fcc_VALIDATE();',
        'funcao inexistente: STOCK_::Fcc_VALIDATE',stock)
    case('NS01','field-requires-visibility',source='CLASS Item :: Int $VR_ID; ::ECLASS\n'+main(),
         compile_error=True,rc=1,err='atributo de CLASS exige PUBLIC, PRIVATE ou PROTECTED')
    bad('malformed-namespace-reference','Psh >> STOCK$::Fcc_VALIDATE();',
        'expressao numerica esperada',stock)
    bad('malformed-namespace-declaration','', 'nome de NAMESPACE invalido ou reservado',
        ns('STOCK$',fn('GET',1)))

    # A class may call a qualified function, and its methods remain distinct
    # from homonyms inside a namespace.
    obj = '''FBACK Int Op(Int $VR_N);
CLASS Caixa ::
 PUBLIC Int Fcc_V(Int $VR_N) :: ret Ops::Fcc_INC($VR_N); ::EFcc
::ECLASS
'''
    ops = ns('Ops',fn('INC','$VR_N+1','Int $VR_N')+
             fn('APPLY','$VR_F(6)','Op $VR_F')+
             'Caixa Fcc_NEW() :: ret NEW Caixa(); ::EFcc\n'+
             fn('LOCAL','Fcc_NEW().Fcc_V(9)'))
    ok('bound-method','Caixa $VR_C=NEW Caixa(); Psh >> Ops::Fcc_APPLY($VR_C.Fcc_V);','7',ops,obj)
    ok('factory','Psh >> Ops::Fcc_NEW().Fcc_V(2) >> Ops::Fcc_LOCAL();','310',ops,obj)
    bad('class-collision','', 'nome de NAMESPACE invalido ou reservado',ns('Caixa',fn('GET',1)),obj)
