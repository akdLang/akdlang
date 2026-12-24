#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cc -std=c11 -O2 -static -fno-pie -no-pie runtime.c -lgmp -lm -o "$tmp/runtime"
python3 - "$tmp/runtime" > "$tmp/runtime_blob.h" <<'PY'
import sys,subprocess
p=sys.argv[1]
syms={s.split()[2]:int(s.split()[0],16) for s in subprocess.check_output(['nm','--defined-only',p],text=True).splitlines() if len(s.split())==3 and s.split()[2].startswith('ak_')}
for n,v in syms.items(): print(f'constexpr uint64_t {n.upper()} = 0x{v:x}ULL;')
b=open(p,'rb').read()
print('static const unsigned char runtime_blob[] = {')
for i in range(0,len(b),32): print(','.join(map(str,b[i:i+32]))+',')
print('};')
PY
c++ -std=c++17 -O2 -static -s -I"$tmp" akdlangc.cpp -o akdlangc
