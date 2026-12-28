"""Instance callbacks are synchronous and preserve the selected receiver."""
from pathlib import Path

def register(case):
    def test(name, header, body, output='', error=None, rc=0):
        case('CLASS523', name, source=header+'\nInt Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',
             expected=output, err=error, rc=rc, compile_error=rc==1)

    case('CLASS523','escala',source=(Path(__file__).resolve().parents[1]/'examples/oop/callback.akdl').read_text(),expected='42\n')
    base = '''FBACK Int Leitor();
INTF Valor :: Int Fcc_V(); ::EINTF
CLASS A IMPL Valor ::
 PUBLIC Int $VR_N;
 PUBLIC VIRT Int Fcc_V() :: ret this.$VR_N; ::EFcc
 PUBLIC Int Fcc_SELF() :: ret Fcc_LER(this.Fcc_V); ::EFcc
::ECLASS
CLASS B EXTENDS A :: PUBLIC OVRD Int Fcc_V() :: ret 7; ::EFcc ::ECLASS
Int Fcc_LER(Leitor $VR_F) :: ret $VR_F(); ::EFcc
Int Fcc_REPASSAR(Leitor $VR_F, REF A $VR_A) ::
 $VR_A=NULL;
 A $VR_B=NEW B();
 ret Fcc_LER($VR_F);
::EFcc
'''
    test('contrato',base,'Valor $VR_I=NEW B(); Psh >> Fcc_LER($VR_I.Fcc_V);','7')
    test('this',base,'A $VR_I=NEW B(); Psh >> $VR_I.Fcc_SELF();','7')
    test('array',base,'A $VR_I[1]; $VR_I[0]=NEW B(); Psh >> Fcc_LER($VR_I[0].Fcc_V);','7')
    test('raiz',base,'A $VR_A=NEW A(); $VR_A.$VR_N=53; Psh >> Fcc_REPASSAR($VR_A.Fcc_V,REF $VR_A);','53')
    test('nulo',base,'A $VR_A=NULL; Psh >> Fcc_LER($VR_A.Fcc_V);',error='chamada de metodo em objeto NULL',rc=2)
    test('assinatura',base.replace('FBACK Int','FBACK Double').replace('Int Fcc_LER','Double Fcc_LER').replace('ret Fcc_LER($VR_F);','ret 1;').replace('ret Fcc_LER(this.Fcc_V);','ret 1;'),'A $VR_A=NEW A(); Psh >> Fcc_LER($VR_A.Fcc_V);',error='assinatura incompativel',rc=1)
    test('privado',base.replace('PUBLIC Int Fcc_SELF','PRIVATE Int Fcc_SELF'),'A $VR_A=NEW A(); Psh >> Fcc_LER($VR_A.Fcc_SELF);',error='acesso negado',rc=1)
    test('biblioteca','CALL_LIB AKSIGNAL;\nCLASS A :: PUBLIC Double Fcc_F(Double $VR_X) :: ret $VR_X+2; ::EFcc ::ECLASS',
         'A $VR_A=NEW A(); Vector $VT_R[1]; $VT_R=Fcc_SAMPLE($VR_A.Fcc_F,1,4,5); Psh >> $VT_R[4];','4')
    test('numerico','''CALL_LIB AKSOLVER;
FBACK Double Op(Double $VR_X);
CLASS A :: PUBLIC Double Fcc_F(Double $VR_X) :: ret $VR_X-2; ::EFcc ::ECLASS
Double Fcc_RUN(Op $VR_F,Double $VR_X) :: ret $VR_F($VR_X); ::EFcc
Double Fcc_G(Double $VR_X) :: A $VR_A=NEW A(); ret Fcc_RUN($VR_A.Fcc_F,$VR_X); ::EFcc''',
         'Psh >> Fcc_NEWTON("Fcc_G",0,1e-8,10);','2')
