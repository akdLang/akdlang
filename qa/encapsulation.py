"""POO-04. Access is checked against the declaring class."""
def register(case):
    base = """CLASS A ::
 PRIVATE Int $VR_X;
 PROTECTED Int $VR_Y;
 PRIVATE Int Fcc_X() :: ret this.$VR_X; ::EFcc
 PROTECTED VIRT Int Fcc_Y() :: ret this.$VR_Y; ::EFcc
 PUBLIC Int Fcc_READ(A $VR_A) :: ret $VR_A.Fcc_X()+this.Fcc_Y(); ::EFcc
::ECLASS
"""
    def test(name, header, body='', error=None, output=''):
        case('POO04', name, source=header+'Int Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',
             compile_error=bool(error), err=error, rc=1 if error else 0,
             expected=None if error else output)

    obj = 'A $VR_A=NEW A(); '
    def denied(member):
        access = 'PRIVATE' if 'X' in member else 'PROTECTED'
        return f'acesso negado a membro {access}: A.{member}'

    for name, expr, member in [
        ('ler','Psh >> $VR_A.$VR_X;', '$VR_X'),
        ('escrever','$VR_A.$VR_Y=2;', '$VR_Y'),
        ('incremento','$VR_A.$VR_X++;', '$VR_X'),
        ('scn','Scn << $VR_A.$VR_Y;', '$VR_Y'),
        ('privado','$VR_A.Fcc_X();','Fcc_X'),
        ('protegido','Psh >> $VR_A.Fcc_Y();','Fcc_Y')]:
        test(name,base,obj+expr,denied(member))
    test('ref',base+'VOID Fcc_F(REF Int $VR_N) :: ::EFcc\n',obj+'Fcc_F(REF $VR_A.$VR_X);',denied('$VR_X'))
    test('cadeia',base+'CLASS B :: PUBLIC A $VR_A; ::ECLASS\n',
         'B $VR_B=NEW B(); $VR_B.$VR_A.$VR_X=2;',denied('$VR_X'))
    child = base+'CLASS B EXTENDS A :: '
    test('super-privado',child+'PUBLIC Int Fcc_Z() :: ret SUPER.Fcc_X(); ::EFcc ::ECLASS\n',error=denied('Fcc_X'))
    test('herdado',child+'PUBLIC Int Fcc_Z() :: ret this.$VR_X; ::EFcc ::ECLASS\n',error=denied('$VR_X'))
    test('virtual',child+'''PUBLIC OVRD Int Fcc_Y() :: this.$VR_Y=7; ret SUPER.Fcc_Y(); ::EFcc
::ECLASS
CLASS C EXTENDS B :: PUBLIC Int Fcc_Z() :: ret this.$VR_Y; ::EFcc ::ECLASS
''',obj+'C $VR_C=NEW C(); Psh >> $VR_C.Fcc_READ($VR_A) >> $VR_C.Fcc_Z();',output='77')
    test('reduzir',child.replace('PROTECTED VIRT','PUBLIC VIRT')+
         'PROTECTED OVRD Int Fcc_Y() :: ret 0; ::EFcc ::ECLASS\n',error='OVRD nao pode reduzir visibilidade')
    test('construtor','CLASS A :: PRIVATE A() :: ::EFcc ::ECLASS\n',error='construtor de CLASS exige PUBLIC')
    test('private-virt',base.replace('PROTECTED VIRT','PRIVATE VIRT'),error='combinacao invalida de modificadores: PRIVATE VIRT')
