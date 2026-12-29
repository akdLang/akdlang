"""Write runtime_blob.h from the static and the dynamic runtime executables.

The compiler emits the addresses of the static runtime. For programs that use
a compiled library, runtime_native_map translates them. Symbols that only the
dynamic runtime has are numbered from 1, never a valid address."""
import subprocess
import sys


def symbols(path):
    table = {}
    for line in subprocess.check_output(['nm', '--defined-only', path], text=True).splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[2].startswith('ak_'):
            table[parts[2]] = int(parts[0], 16)
    return table


def blob(name, path):
    data = open(path, 'rb').read()
    print(f'static const unsigned char {name}[] = {{')
    for i in range(0, len(data), 32):
        print(','.join(map(str, data[i:i+32]))+',')
    print('};')


fixed, native = symbols(sys.argv[1]), symbols(sys.argv[2])
if fixed.keys()-native.keys():
    raise SystemExit('Runtime dinamico incompleto')
ids = {**{name: i for i, name in enumerate(sorted(native.keys()-fixed.keys()), 1)}, **fixed}
print('#ifndef AKD_RUNTIME_SYMBOLS\n#define AKD_RUNTIME_SYMBOLS')
for name, value in ids.items():
    print(f'constexpr uint64_t {name.upper()} = 0x{value:x}ULL;')
print('inline constexpr uint64_t runtime_native_map[][2] = {')
for name, value in ids.items():
    print(f'{{0x{value:x}ULL,0x{native[name]:x}ULL}},')
print('};')
print('#endif\n#ifdef AKD_EMBED_IMAGES')
blob('runtime_blob', sys.argv[1])
blob('runtime_native_blob', sys.argv[2])
print('#endif')
