from pathlib import Path
import json
import subprocess
import sys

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
    print('Metadados conferidos')
