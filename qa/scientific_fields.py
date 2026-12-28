from pathlib import Path

def register(case):
    source = (Path(__file__).resolve().parents[1]/'examples/oop/ciencia.akdl').read_text()
    case('CLASS516','retorno-cientifico',source=source,
         expected='3 4\n9999999999999999999999 1/3\n5\n')
    case('CLASS516','heranca-cientifica',source=source.replace('Experimento Fcc_CRIAR()', '''CLASS Derivada EXTENDS Experimento ::
 PUBLIC Int $VR_ID;
::ECLASS
Experimento Fcc_CRIAR()''').replace('NEW Experimento();','NEW Derivada();'),
         expected='3 4\n9999999999999999999999 1/3\n5\n')
