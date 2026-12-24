"""Every program of examples/bibliotecas, with the output written beside it."""
from pathlib import Path

GROUPS = {name: 415+i for i, name in enumerate('akstr akconvert akformat aktime akfile akjson akcsv akregex akdb aknet akcrypto aksys akgeomath akunit akphys akastro akopt akode akfft aksignal akpixel'.split())}


def register(case):
    folder = Path(__file__).resolve().parents[2]/'examples/bibliotecas'
    for file in sorted(folder.glob('*.akdl')):
        case(f'LIB{GROUPS[file.stem]}', 'exemplo', source=file.read_text(), expected=file.with_suffix('.txt').read_text())
