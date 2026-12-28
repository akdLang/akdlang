from pathlib import Path

def register(case):
    src=(Path(__file__).resolve().parents[1]/'examples/poo/cadastro.akdl').read_text()
    case('CLASS522','cadastro-sqlite',source=src,expected="Ana / D'Ávila\n")
