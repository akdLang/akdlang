#!/bin/sh
set -eu
export AKDLANG_LANG=C # the tests check the reference texts
# Failure campaign, linked with the instrumented objects of the calling script:
#   qa/test-falhas.sh FOLDER FLAGS...
# FOLDER has runtime.o, runtime_native.o and akdlangc.o, compiled with FLAGS.
# The harnesses are independent and run at the same time, each in its folder.
objects=$(realpath "$1")
shift
flags=$*
# The code under test is measured. The harness itself is not.
plain=$(echo "$flags" | sed 's/--coverage//')
warnings='-Wall -Wextra -Werror -Wno-misleading-indentation -Wno-override-init'
root=$(pwd)
dir=$objects/falhas
rm -rf "$dir"
mkdir "$dir"
start() {
  # WRAP(type,name,...) replaces a function of the system. The others are written by hand.
  wraps=$(sed -nE 's/^WRAP\([^,]*,([a-z0-9_]+),.*/\1/p; s/.*__wrap_([a-z0-9]+)\(.*\)\{.*/\1/p' "qa/$1.c" | sort -u | sed 's/^/,--wrap=/' | tr -d '\n')
  mkdir "$dir/$1"
  (
    cc -std=c11 -g $warnings $plain -fno-pie -c "qa/$1.c" -o "$dir/$1.o"
    cc $flags -fno-pie -no-pie "$dir/$1.o" "$objects/$2" -Wl,--wrap=main"$wraps" -lgmp -lm -ldl -o "$dir/$1.run"
    cd "$dir/$1"
    "../$1.run"
  ) > "$dir/$1.log" 2>&1 &
}
status=0
start test-falhas runtime.o; a=$!
start test-falhas-bibliotecas runtime.o; b=$!
start test-falhas-ciencia runtime.o; c=$!
start test-falhas-nativas runtime_native.o; d=$!
for pid in $a $b $c $d; do wait "$pid" || status=1; done
# The compiler: first as a command, then with each of those sources and the
# examples while the memory ends at every place that allocates.
(
  c++ $flags "$objects/akdlangc.o" -o "$dir/akdlangc" || exit 1
  c++ -std=c++17 -O1 -g -Wall -Wextra -Werror -c qa/test-falhas-compilador.cpp -o "$dir/compilador.o" || exit 1
  c++ $flags "$dir/compilador.o" "$objects/akdlangc.o" -Wl,--wrap=main -o "$dir/compilador" || exit 1
  code=0
  python3 qa/test-comando.py "$dir/akdlangc" "$dir/fontes" || code=1
  python3 qa/test-idiomas.py "$dir/akdlangc" || code=1
  set --
  for source in "$dir"/fontes/*/case.akdl; do
    set -- "$@" "o:$source" "check-all:$source" "check-editor:$source" "debug:$source"
  done
  python3 "$root/qa/classes.py" "$dir/classes"
  python3 "$root/qa/objects.py" "$dir/objects"
  python3 "$root/qa/methods.py" "$dir/methods"
  python3 "$root/qa/inheritance.py" "$dir/inheritance"
  python3 "$root/qa/polymorphism.py" "$dir/polymorphism"
  python3 "$root/qa/listas.py" "$dir/listas"
  python3 "$root/qa/erros.py" "$dir/erros"
  python3 "$root/qa/mapas.py" "$dir/mapas"
  for source in "$root"/examples/*.akdl "$root"/examples/libraries/*.akdl "$root"/examples/oop/*.akdl "$root"/examples/collections/*.akdl "$root"/examples/errors/*.akdl "$dir"/classes/*.akdl "$dir"/objects/*.akdl "$dir"/methods/*.akdl "$dir"/inheritance/*.akdl "$dir"/polymorphism/*.akdl "$dir"/listas/*.akdl "$dir"/erros/*.akdl "$dir"/mapas/*.akdl; do set -- "$@" "o:$source"; done
  for language in C de-DE ja-JP; do
    for words in --help --libs --version '--lang xx' --nada 'config set language pt-BR' 'config set language xx' 'config get language' 'config reset language' "exec $root/examples/primos.akdl" "--check-all $dir/fontes/0001/case.akdl" "$root/examples/libraries/"nada.akdl; do
      if [ $language != C ]; then words="--lang $language $words"; fi
      set -- "$@" "command:$words"
    done
  done
  mkdir "$dir/memoria"
  cd "$dir/memoria"
  ../compilador "$@" || code=1
  exit "$code"
) > "$dir/test-comando.log" 2>&1 || status=1
for name in test-falhas test-falhas-bibliotecas test-falhas-ciencia test-falhas-nativas test-comando; do cat "$dir/$name.log"; done
exit "$status"
