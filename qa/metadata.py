from pathlib import Path
import json
import subprocess
import sys
import tempfile

example=Path(__file__).resolve().parents[1]/'examples/poo/metadados.akdl'

def register(case):
    src=example.read_text()
    case('CLASS521','entidade',source=src,expected='Ana\n')
    for name,marker,error in [('incompleto','%<ID',"esperado '>'"),('nome','%<id>','invalido ou reservado'),
                              ('argumento','%<ID($VR_X)>','CONST exige valor literal'),('repetido','%<ID(A=1,A=2)>','invalido ou reservado')]:
        case('CLASS521',name,source=src.replace('%<ID>',marker),rc=1,compile_error=True,err=error)

if __name__=='__main__':
    data=json.loads(subprocess.check_output([sys.argv[1],'--metadata',str(example)]))
    assert [(x['target'],x['name']) for x in data]==[('Aluno','ENTITY'),('Aluno','TABLE'),('Aluno.$VR_ID','ID'),('Aluno.$VR_NOME','COLUMN'),('Aluno.Fcc_NOME','LABEL')]
    assert data[1]['args']==[dict(key='',type='str',value='ALUNO')]
    assert data[3]['args']==[dict(key='NAME',type='str',value='NOME'),dict(key='SIZE',type='number',value='150'),dict(key='NULLABLE',type='bool',value='FALSE')]
    with tempfile.TemporaryDirectory() as tmp:
        test=Path(tmp)/'fraction.akdl'
        test.write_text('%<SCALE(.5)>\n'+example.read_text())
        scale=json.loads(subprocess.check_output([sys.argv[1],'--metadata',str(test)]))[0]
        assert scale['args']==[dict(key='',type='number',value='.5')]
        # Invalid programs must not emit a partial JSON document.
        for original, replacement, diagnostic in [
            ('PRIVATE Int $VR_ID;', 'PRIVATE Int $VR_ID; PUBLIC STATIC Int $VR_ID;', 'C247'),
            ('PRIVATE Int $VR_ID;', 'PUBLIC CONST Aluno $VR_ID = 1;', 'C099'),
            ('NEW Aluno("Ana");', 'NEW Aluno("Ana";', 'C018'),
        ]:
            test.write_text(example.read_text().replace(original, replacement))
            result = subprocess.run([sys.argv[1], '--lang', 'pt-BR', '--metadata', str(test)], capture_output=True, text=True)
            assert result.returncode == 1 and not result.stdout, result
            assert f'"id":"{diagnostic}"' in result.stderr, result
    print('Metadados conferidos')
