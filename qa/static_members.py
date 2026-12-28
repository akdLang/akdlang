def register(case):
    head = '''CLASS A ::
 PUBLIC CONST Int $VR_PASSO=2;
 PRIVATE STATIC Int $VR_X=1;
 PUBLIC STATIC A $VR_INST;
 PUBLIC Int $VR_N;
 PUBLIC STATIC Int Fcc_INC(Int $VR_Q) ::
  A.$VR_X=A.$VR_X+$VR_Q;
  ret A.$VR_X;
 ::EFcc
::ECLASS
'''
    def test(name,body,expected='',error=None,header=head):
        case('CLASS517',name,source=header+'Int Fcc_MAIN() :: '+body+' ret 0; ::EFcc\n',
             expected=None if error else expected,compile_error=bool(error),err=error,rc=1 if error else 0)
    test('compartilhado','Psh >> A.Fcc_INC(A.$VR_PASSO) >> A.Fcc_INC(1);','34')
    test('privado','Psh >> A.$VR_X;',error='acesso negado a membro PRIVATE')
    test('imutavel','A.$VR_PASSO=7;',error='CONST nao pode ser alterada')
    test('sem-this','',error='this',header=head.replace('ret A.$VR_X;','ret this.$VR_N;'))
    test('raiz','A.Fcc_INIT(); A $VR_L=NEW A(); A $VR_B=A.$VR_INST; Psh >> $VR_B.$VR_N;','8',
         header=head.replace('::ECLASS','PUBLIC STATIC Void Fcc_INIT() :: A $VR_X=NEW A(); $VR_X.$VR_N=8; A.$VR_INST=$VR_X; ::EFcc ::ECLASS'))
