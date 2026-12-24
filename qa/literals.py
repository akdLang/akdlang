"""CORE-004 O4. Python integers provide the independent value oracle."""


def register(case):
    def check(group, name, body, expected='', error=None, rc=0, header='', helper=''):
        source = header + 'Int Fcc_MAIN() ::\n' + body + '\nret 0;\n::EFcc\n' + helper
        case(f'LIT{group}', name, source=source, expected=None if rc == 1 else expected,
             compile_error=rc == 1, rc=rc, err=error)

    for prefix, base in [('0x',16), ('0X',16), ('0b',2), ('0B',2)]:
        for value in [0, 1, 2, 10, 15, 16, 127, 128, 255, 256, 65535, 65536,
                      2**24+1, 2**31, 2**32-1, 2**53+1, 2**62, 2**63-2, 2**63-1]:
            digits = format(value, 'b' if base == 2 else 'X' if prefix == '0x' else 'x')
            check(318, f'{prefix}-{value}', 'Psh >> '+prefix+digits+';', str(value))
        check(318, prefix+'-leading', 'Psh >> '+prefix+'0'*96+'11;', str(base+1))
        for value in (2**63, 2**64-1, 2**128):
            token = prefix+format(value,'b' if base == 2 else 'x')
            check(319, f'{prefix}-overflow-{value}', 'Psh >> '+token+';',
                  error='literal inteiro fora do intervalo', rc=1)

    for i, token in enumerate(['0x','0X','0b','0B','0xG','0x1g','0b2','0B102','0b1_0','0x_FF',
                               '0x1.2','0b1.0','0x1p2','0b1e3','0xFFu','0x0x1','0b10$VR_N',
                               '0x+1','0b-1','0x 10','0b01a','0XDEADZ']):
        check(319,f'invalid-{i:02}', 'Psh >> '+token+';', error='literal inteiro invalido', rc=1)
    check(319,'negative-limit','Psh >> -0x8000000000000000;',error='literal inteiro fora do intervalo',rc=1)

    for key, body, out in [
        ('mixed','Psh >> 0xDeAd;','57005'),
        ('hex-E','Psh >> 0xE+1;','15'),
        ('hex-e','Psh >> 0xe-1;','13'),
        ('hex-digit-b','Psh >> 0xB0B;','2827'),
        ('decimal','Psh >> (0xA + 1e-1);','10.1'),
        ('power','Psh >> -0b10^0x2;','-4'),
        ('minimum','Psh >> (-0x7FFFFFFFFFFFFFFF-0b1);','-9223372036854775808'),
        ('int-div','Psh >> 0xF/0b10;','7'),
        ('mod','Psh >> 0b1101%0x5;','3'),
        ('exact','Psh >> (0x20000000000001==9007199254740993);','1'),
        ('byte','Byte $VR_B=Byte(0xFF); Psh >> $VR_B;','255'),
        ('char','Char $VR_C=Char(0x1F600); Psh >> $VR_C;','😀'),
        ('bool','Bool $VR_B=0b1<0x2; Psh >> $VR_B;','1'),
        ('logical','Psh >> (0b0 && 1/0);','0'),
        ('array','Int $VR_A[2]={0xA,0b11}; $VR_A[0x1]^=0b10; Psh >> $VR_A[1];','9'),
        ('matrix','Matrix $VT_M[1][1]={{0xA}}; $VT_M[0b0][0x0]/=0b100; Psh >> $VT_M[0][0];','2.5'),
        ('for','FOR Int $VR_I=0x0; $VR_I<0b101; $VR_I+=0x2 :: Psh >> $VR_I; ::EFOR','024'),
        ('text','Psh >> "0b2 0xGG" >> 0b11; // 0xZ','0b2 0xGG3'),
        ('adjacent','Psh >> 0xA>>0b10;','102')]:
        check(320,key,body,out)
    check(320,'alias','Valor $VR_X=Fcc_ID(0XFF); Psh >> $VR_X;','255',
          header='DEFINITION Valor = Int;\n',helper='Valor Fcc_ID(Valor $VR_X) :: ret $VR_X; ::EFcc')
    # Rejected until Sprint 06, which accepts any Int expression as the size.
    check(321,'dim-array','Int $VR_A[0x2]; Psh >> Fcc_LEN($VR_A);','2')
    for key, body, message in [
        ('dim-vector','Vector $VT_V[0b10];','dimensao'),
        ('dim-matrix','Matrix $VT_M[2][0X2];','dimensao'),
        ('implicit-byte','Byte $VR_B=0xFF;','esperado Byte, recebido Int'),
        ('implicit-char','Char $VR_C=0x41;','esperado Char, recebido Int'),
        ('implicit-bool','Bool $VR_B=0b1;','esperado Bool, recebido Int')]:
        check(321,key,body,error=message,rc=1)
    for key, body, message in [
        ('runtime-overflow','Psh >> 0x7FFFFFFFFFFFFFFF+0b1;','overflow Int'),
        ('runtime-zero','Psh >> 0b1/0X0;','divisao Int por zero'),
        ('byte-range','Psh >> Byte(0x100);','Byte'),
        ('index-range','Int $VR_A[1]; Psh >> $VR_A[0b1];','fora dos limites')]:
        check(321,key,body,error=message,rc=2)
