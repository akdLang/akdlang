"""POO-07: explicit conformance and interface calls."""
def register(case):
    contract = 'INTF Valor :: Int Fcc_V(); ::EINTF\n'
    base = 'CLASS A IMPL Valor :: PUBLIC VIRT Int Fcc_V() :: ret 3; ::EFcc ::ECLASS\n'
    child = 'CLASS B EXTENDS A :: PUBLIC OVRD Int Fcc_V() :: ret 7; ::EFcc ::ECLASS\n'
    def test(name, header, body='', error=None, output=''):
        case('CLASS514', name, source=contract+header+'Int Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',
             compile_error=bool(error), err=error, rc=1 if error else 0,
             expected=None if error else output)
    read = 'Psh >> $VR_I.Fcc_V();'
    test('instancia',base,'Valor $VR_I=NEW A(); '+read,output='3')
    test('heranca',base+child,'Valor $VR_I=NEW B(); '+read,output='7')
    test('nulo',base,'Valor $VR_I=NULL; IF $VR_I==NULL :: Psh >> 1; ::EIF',output='1')
    test('retorno',base+child+'Valor Fcc_F() :: ret NEW B(); ::EFcc\n','Valor $VR_I=Fcc_F(); '+read,output='7')
    test('atributo',base+'CLASS Caixa :: PUBLIC Valor $VR_V; ::ECLASS\n','Caixa $VR_C=NEW Caixa(); $VR_C.$VR_V=NEW A(); Psh >> $VR_C.$VR_V.Fcc_V();',output='3')
    multi = 'INTF Extra :: PUBLIC Int Fcc_X(Int $VR_N); ::EINTF\n'
    test('multiplas',multi+base.replace('IMPL Valor','IMPL Valor, Extra').replace('::ECLASS','PUBLIC Int Fcc_X(Int $VR_V) :: ret $VR_V+1; ::EFcc ::ECLASS')+child,
         'B $VR_B=NEW B(); Extra $VR_X=$VR_B; Valor $VR_I=$VR_B; Psh >> $VR_X.Fcc_X($VR_I.Fcc_V());',output='8')
    test('ausente',base.replace('Fcc_V','Fcc_X'),error='exige metodo publico')
    test('privado',base.replace('PUBLIC VIRT','PRIVATE'),error='exige metodo publico')
    test('assinatura',base.replace('Fcc_V()','Fcc_V(Int $VR_X)'),error='assinatura incompativel')
    test('duplicada',base.replace('IMPL Valor','IMPL Valor, Valor'),error='IMPL exige INTF')
    test('tipo',base.replace('IMPL Valor','IMPL Int'),error='IMPL exige INTF')
    test('construcao',base,'Valor $VR_I=NEW Valor();',error='NEW nao aceita INTF')
    test('campo','INTF X :: Int $VR_X; ::EINTF\n',error='INTF exige assinatura')
    test('base',base.replace('IMPL','EXTENDS'),error='EXTENDS requer uma CLASS')
