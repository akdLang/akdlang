"""Check the runtime's supported sonames before expensive sanitizer builds."""
import ctypes
from pathlib import Path
import re
import sys

libraries = Path(__file__).resolve().parents[1] / 'libraries'
components = re.compile(r'static Component \w+=\{\.names="([^"]+)",\.package="([^"]+)"')
missing = []
checked = 0
for source in sorted(libraries.glob('*.c')):
    for names, package in components.findall(source.read_text()):
        checked += 1
        errors = []
        for name in names.split():
            try:
                ctypes.CDLL(name)
                break
            except OSError as error:
                errors.append(str(error))
        else:
            missing.append(f'{source.name} ({package}): ' + ' | '.join(errors))
if not checked:
    sys.exit('No native component declarations found')
if missing:
    print('Missing native dependencies (Ubuntu package names):', *missing, sep='\n', file=sys.stderr)
    sys.exit(2)
print(f'Native dependencies loaded: {checked}')
