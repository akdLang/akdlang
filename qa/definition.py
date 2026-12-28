"""CORE-003 T06. Transparent aliases and their canonical controls."""
import json


def main(body):
    return f'Int Fcc_MAIN() ::\n{body}\nret 0;\n::EFcc\n'


def plan():
    rows = []

    def add(name, code, out='', *, rc=0, control=None, **details):
        rows.append(dict(id='T06-'+name, source=code, control=control, rc=rc,
                         stdout=None if rc == 1 else out, **details))

    for ty, value, observation, want in [
        ('Int', '7', 'X', '7'), ('Float', '2.5', 'X', '2.5'),
        ('Double', '2.5', 'X', '2.5'), ('Str', '"a"+"b"', 'X', 'ab'),
        ('File', 'NULL', '(X==NULL)', '1'), ('Bool', 'TRUE', 'X', '1'),
        ('Byte', 'Byte(255)', 'X', '255'), ('Char', "'é'", 'X', 'é'),
        ('Vector', '[1]={3}', 'X[0]', '3'), ('Matrix', '[1][1]={{4}}', 'X[0][0]', '4'),
        ('BigInt', 'Fcc_BIGINT("7")', 'X', '7'),
        ('BigRat', 'Fcc_BIGRAT("1/2")', 'Fcc_RATNUM(X)', '1'),
        ('Complex', 'Fcc_COMPLEX(3,4)', 'Fcc_REAL(X)', '3')
    ]:
        vector = ty in ('Matrix', 'Vector')
        prefix = '$VT_' if vector else '$VR_'
        lib = 'CALL_LIB AKMAG; CALL_LIB AKCOMPLEX;\n'
        x, y, z = [prefix+k for k in 'XYZ']
        body = (f'{ty} {y}'+('' if vector else '=')+value+';\n'
                f'A1 {z}={y}; {ty} {x}=Fcc_ID({z}); Psh >> '+observation.replace('X', x)+';')
        fn = f'A2 Fcc_ID(A1 {y}) :: ret {y}; ::EFcc\n'
        use = main(body)+fn
        add('chain-'+ty, lib+f'DEFINITION A1 = {ty};\nDEFINITION A2 = A1;\n'+use, want,
            control=lib+use.replace('A1', ty).replace('A2', ty))

    for name, target in [('future','B; DEFINITION B = Int'), ('self','A'),
                         ('cycle','B; DEFINITION B = A'), ('array','Int[3]'),
                         ('expression','2+3'), ('void','Void'), ('null','NULL'), ('empty','EMPTY')]:
        add(name,'DEFINITION A = '+target+';\n'+main(''),rc=1)
    for name in ('Int','TRUE','DEFINITION','AKFILE','Fcc_X','lower','État','2A','_A'):
        add('name-'+name,'CALL_LIB AKFILE;\nDEFINITION '+name+' = Int;\n'+main('')+
            'Int Fcc_X() :: ret 1; ::EFcc',rc=1)
    for key, code in [
        ('duplicate','DEFINITION A = Int; DEFINITION A = Int;\n'+main('')),
        ('late',main('')+'DEFINITION A = Int;'),
        ('local',main('DEFINITION A = Int;')),
        ('directive','DEFINITION A = Int; CALL_LIB AKFILE;\n'+main('')),
        ('entry','DEFINITION A = Int;\nA Fcc_MAIN() :: ret 0; ::EFcc'),
        ('constructor','DEFINITION A = Byte;\n'+main('A $VR_B=A(1);')),
        ('bool-int','DEFINITION A = Bool;\n'+main('A $VR_B=1;')),
        ('strong','STRONG DEFINITION A = Int;\n'+main(''))
    ]:
        add(key,code,rc=1)
    for ty in ('Bool','Byte','Char'):
        add('return-'+ty,f'DEFINITION A = {ty};\n'+main('')+'A Fcc_MISSING() :: ::EFcc',rc=1)
    add('scope',main('Local $VR_X=1;'),rc=1,other_source='DEFINITION Local = Int;\n'+main(''),other_rc=0)

    def pair(key, ty, body, out='', lib='', helper='', **details):
        use = main(body)+helper
        add(key,lib+f'DEFINITION Alias = {ty};\n'+use,out,
            control=lib+use.replace('Alias',ty),**details)

    add('case','DEFINITION ALIAS = Double; DEFINITION Alias = Int; '+main('Alias $VR_X=7; Psh >> $VR_X;'),'7',control=main('Int $VR_X=7; Psh >> $VR_X;'))
    pair('default','Char','Alias $VR_C; Psh >> Int($VR_C);','0')
    pair('vector','Vector','Alias $VT_A[1]={3}; Vector $VT_B=$VT_A; $VT_B[0]=8; Psh >> $VT_A[0];','8')
    pair('str','Str','Alias $VR_S=""; FOR Int $VR_I=0; $VR_I<512; $VR_I++ :: $VR_S="a"+"b"; ::EFOR Psh >> $VR_S;','ab')
    pair('file','File','Alias $VR_H=Fcc_OPEN("fixture","r"); File $VR_J=$VR_H; Fcc_CLOSE($VR_H); Fcc_READ($VR_J);',
         lib='CALL_LIB AKFILE;\n',rc=2,diagnostic='File nulo ou fechado',fixture='abc')
    pair('legacy','Int','Psh >> Fcc_ZERO();','0',helper='Alias Fcc_ZERO() :: ::EFcc')
    lib='CALL_LIB AKSOLVER; CALL_LIB AKFLUX; CALL_LIB AKMATH;\n'
    for key, expr, rc in [('marked','$VR_Y',2), ('clean','0',0)]:
        helper='''Alias Fcc_IN(Alias $VR_T) :: ret 1e300*Fcc_EXP($VR_T-800.0)+1e-120; ::EFcc
Alias Fcc_OUT(Alias $VR_X) :: Alias $VR_Y=Fcc_DERIV("Fcc_IN",0,0.25); ret '''+expr+'; ::EFcc'
        pair(key,'Double','Psh >> Fcc_NEWTON("Fcc_OUT",0,1e-8,10);',
             '' if rc else '0',lib,helper,rc=rc,diagnostic='underflow' if rc else '')
    return rows


if __name__ == '__main__':
    rows = plan()
    if len(rows) != len({r['id'] for r in rows}):
        raise ValueError('ID repetido')
    for row in rows:
        print(json.dumps(row,ensure_ascii=False))


def register(case):
    def check(group, name, source, out='', error=None, rc=0, files=None, stdin=''):
        case(f'DEF{group}', name, source=source, rc=rc, expected=None if rc==1 else out,
             compile_error=rc==1, err=error, files=files, stdin=stdin)

    invalid = {
        'duplicate':'alias duplicado', 'late':'DEFINITION antes das funcoes',
        'local':'DEFINITION antes das funcoes', 'directive':'CALL_LIB antes de DEFINITION',
        'entry':'Int Fcc_MAIN', 'constructor':'A (Byte)', 'bool-int':'A (Bool)',
        'strong':'tipo esperado', 'scope':'instrucao nao suportada',
        'array':"esperado ';'", 'name-État':'caractere nao reconhecido',
    }
    for row in plan():
        key = row['id'][4:]
        group = 305 if key.startswith('chain-') else 306 if row['rc']==1 else 307
        err = row.get('diagnostic') or None
        if row['rc']==1:
            err = invalid.get(key,'base de DEFINITION')
            if key.startswith('name-') and key!='name-État':
                err = 'nome de DEFINITION'
            if key.startswith('return-'):
                err = 'A ('+key[7:]+')'
        files = {'fixture':b'abc'} if 'fixture' in row else {}
        if 'other_source' in row:
            files['other.akdl'] = row['other_source'].encode()
            check(306, 'scope-provider', row['other_source'])
        check(group,key,row['source'],row['stdout'],err,row['rc'],files)

    for word in ['IF','EFcc','Psh','NULL','Void','EMPTY','Scn','CALL_LIB','WHILE','EWHILE','Fcc_NEW','A$B']:
        check(306,'reserved-'+('VOID' if word=='Void' else word),'DEFINITION '+word+' = Int;\n'+main(''),error='nome de DEFINITION',rc=1)
    for key,source,msg in [
        ('literal-name','DEFINITION "X" = Int;\n'+main(''),'nome de DEFINITION'),
        ('literal-base','DEFINITION A = "Int";\n'+main(''),'base de DEFINITION'),
        ('no-equal','DEFINITION A Double;\n'+main(''),"esperado '='"),
        ('missing-semicolon','DEFINITION A = Double\n'+main(''),"esperado ';'"),
        ('library','CALL_LIB MATH; DEFINITION AKMATH = Int;\n'+main(''),'nome de DEFINITION'),
        ('constant','CALL_LIB AKMATH; DEFINITION PI = Int;\n'+main(''),'nome de DEFINITION'),
        ('vector-prefix','DEFINITION A = Vector;\n'+main('A $VR_X;'),'$VT_'),
        ('scalar-prefix','DEFINITION A = Int;\n'+main('A $VT_X;'),'$VR_'),
        ('argument','DEFINITION Flag = Bool;\n'+main('Fcc_CHECK(1);')+'Void Fcc_CHECK(Flag $VR_B) :: ret; ::EFcc','Flag (Bool)'),
        ('return-bad','DEFINITION Text = Str;\n'+main('')+'Text Fcc_BAD() :: ret 1; ::EFcc','Text (Str)'),
        ('later-write','DEFINITION Symbol = Char;\n'+main('Symbol $VR_C; $VR_C=1;'),'Symbol (Char)'),
        ('alias-source','DEFINITION Text = Str;\n'+main('Text $VR_S="a"; Int $VR_I=$VR_S;'),'Text (Str)'),
        ('source-call','DEFINITION Text = Str;\n'+main('Int $VR_I=Fcc_TEXT(")");')+
         'Text Fcc_TEXT(Str $VR_S) :: ret $VR_S; ::EFcc','recebido Text (Str)'),
        ('source-expression','DEFINITION Text = Str;\n'+main('Int $VR_I=Fcc_TEXT()+Fcc_TEXT();')+
         'Text Fcc_TEXT() :: ret "a"; ::EFcc','recebido Str'),
        ('alias-both','DEFINITION Label = Str; DEFINITION Flag = Bool;\n'+main('Flag $VR_F; Label $VR_L=$VR_F;'),'Label (Str)'),
        ('callback','CALL_LIB AKFLUX; DEFINITION Number = Int;\n'+main('Fcc_DERIV("Fcc_F",0,0.25);')+
         'Double Fcc_F(Number $VR_X) :: ret $VR_X; ::EFcc','Double(Double)')]:
        check(308,key,source,error=msg,rc=1)

    for key,decl,body,out in [
        ('transparent','DEFINITION M = Double; DEFINITION S = Double;',
         'M $VR_M=3.5; S $VR_S=$VR_M; $VR_M=$VR_S+1; Psh >> $VR_M;', '4.5'),
        ('array-element','DEFINITION Count = Int;','Count $VR_A[2]={5,7}; Psh >> $VR_A[1];','7'),
        ('literal','DEFINITION Item = Char;', 'Psh >> "Item" >> "DEFINITION";','ItemDEFINITION'),
        ('for','DEFINITION I = Int;', 'FOR I $VR_N=0; $VR_N<3; $VR_N++ :: Psh >> $VR_N; ::EFOR','012'),
        ('comments','// DEFINITION X = Str;\nDEFINITION X_2 = Int;', 'X_2 $VR_N=2; Psh >> $VR_N;', '2'),
        ('matrix','DEFINITION Grid = Matrix;', 'Grid $VT_M[1][1]={{2}}; Matrix $VT_N=$VT_M; $VT_N[0][0]=7; Psh >> $VT_M[0][0];','7'),
        ('byte-op','DEFINITION Octet = Byte;', 'Octet $VR_B=Byte(255); Psh >> ($VR_B+1);','256'),
        ('null','DEFINITION Handle = File;', 'Handle $VR_H=NULL; Psh >> (NULL==$VR_H);','1'),
        ('bool-op','DEFINITION Flag = Bool;', 'Flag $VR_F=2<3; IF $VR_F :: Psh >> !$VR_F; ::EIF','0')]:
        check(309,'use-'+key,decl+'\n'+main(body),out)
    check(309,'scan','DEFINITION Symbol = Char;\n'+main('Symbol $VR_C; Scn << $VR_C; Psh >> $VR_C;'),'😀',stdin='😀')
    check(309,'chain-long','DEFINITION T0 = Int;\n'+''.join(f'DEFINITION T{i+1} = T{i};\n' for i in range(64))+
          main('T64 $VR_N=42; Psh >> $VR_N;'),'42')
    check(309,'vector-callback','CALL_LIB AKSOLVER; DEFINITION Point = Vector;\n'+
          main('Point $VT_X[1]={0}; Psh >> Fcc_NEWTONSYSTEM("Fcc_F",$VT_X,1e-8,10);')+
          'Point Fcc_F(Point $VT_X) :: ret $VT_X; ::EFcc','[0]')
