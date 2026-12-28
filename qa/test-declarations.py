#!/usr/bin/env python3
"""Multiple local scalar declarators: native execution and exact rejections."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

compiler = str(Path(sys.argv[1]).resolve())
env = dict(os.environ, AKDLANG_LANG="C")
checks = 0

def main(body, prefix=""):
    return prefix + "Int Fcc_MAIN() ::\n" + body + "\nret 0;\n::EFcc\n"

def run(args, **kw):
    return subprocess.run([compiler, *map(str, args)], env=env, capture_output=True,
                          text=True, timeout=30, **kw)

def result(name):
    global checks
    checks += 1
    print("PASS DECL " + name)

def positive(name, source, output="", stdin=""):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "case.akdl"
        target = Path(folder) / "case"
        path.write_text(source)
        for mode in ["--check", "--check-all", "--check-editor"]:
            p = run([mode, path], input=source)
            assert (p.returncode, p.stdout, p.stderr) == (0, "", ""), (name, mode, p)
        p = run([path, "-o", target])
        assert p.returncode == 0 and target.exists(), (name, p.stderr)
        p = subprocess.run([target], input=stdin, env=env, capture_output=True,
                           text=True, timeout=30)
        assert (p.returncode, p.stdout, p.stderr) == (0, output, ""), (name, p)
        p = run(["exec", path], input=stdin)
        assert (p.returncode, p.stdout, p.stderr) == (0, output, ""), (name, p)
    result(name)

def negative(name, source, message):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "case.akdl"
        target = Path(folder) / "case"
        path.write_text(source)
        for args in [[path, "-o", target], ["--check", path],
                     ["--check-all", path], ["--check-editor", path]]:
            p = run(args, input=source)
            assert p.returncode == 1 and p.stdout == "" and not target.exists(), (name, args, p)
            if args[0] in ["--check", "--check-all", "--check-editor"]:
                ds = [json.loads(x[9:]) for x in p.stderr.splitlines() if x.startswith("AKD_DIAG ")]
                assert any(message in d["message"] for d in ds), (name, args, ds)
            else:
                assert message in p.stderr, (name, p.stderr)
    result(name)

# Only the mixed-case spelling is a return type. Test the four front ends.
for kind, declaration in [
    ("function", "VOID Fcc_F() :: ::EFcc"),
    ("callback", "FBACK VOID Action();"),
    ("method", "CLASS Item :: PUBLIC VOID Fcc_F() :: ::EFcc ::ECLASS"),
    ("interface", "INTF Item :: VOID Fcc_F(); ::EINTF"),
]:
    negative("uppercase-void-"+kind, declaration+"\n"+main(""), "use Void")

# User's exact program; only the enclosing file name is supplied by the test.
customer = r"""Int Fcc_MAIN() ::
    Int $VR_A, $VR_B, $VR_AB, $VR_BA, $VR_AABB ;
    Psh >> "Digite o primeiro valor:" \L;
    Scn << $VR_A;
    Psh >> "Digite o segundo valor:" \L;
    Scn << $VR_B;

    $VR_AB = $VR_A + $VR_B;
    $VR_BA = $VR_A - $VR_B;
    $VR_AABB = $VR_A - $VR_B;
    Psh >> $VR_A >> "," >> $VR_B \L;
    ret 0;
::EFcc
"""
expected = "Digite o primeiro valor:\nDigite o segundo valor:\n12,5\n"
positive("programa do usuario", customer, expected, "12\n5\n")
positive("programa com verificacao dos calculos",
         customer.replace("    ret 0;", "    ASSERT $VR_AB == 17 && $VR_BA == 7 && $VR_AABB == 7;\n    ret 0;"),
         expected, "12\n5\n")
positive("inicializacao mista e dependencia anterior", main(r"""
Int $VR_X=1, $VR_Y, $VR_Z=$VR_X+1;
ASSERT $VR_X==1 && $VR_Y==0 && $VR_Z==2;
Psh >> $VR_X >> "," >> $VR_Y >> "," >> $VR_Z \L;
"""), "1,0,2\n")
positive("funcoes e efeitos laterais da esquerda para direita",
         main(r"""
Int $VR_N=10;
Int $VR_A=Fcc_INC(REF $VR_N, 1), $VR_B=Fcc_INC(REF $VR_N, $VR_A), $VR_C=$VR_N;
ASSERT $VR_A==11 && $VR_B==22 && $VR_C==22;
""", "Int Fcc_INC(REF Int $VR_N, Int $VR_D) :: $VR_N += $VR_D; ret $VR_N; ::EFcc\n"))
positive("multilinha e comentarios", main("""
Int $VR_A=1, /* comma, ignored */
    $VR_B=$VR_A+1,
    // another comma,
    $VR_C=$VR_B+1;
ASSERT $VR_C==3;
"""))
positive("Float Double Bool Byte Char Str", main("""
Float $VR_F=1.5, $VR_G=$VR_F+1;
Double $VR_D=2.5, $VR_E=$VR_D+1;
Bool $VR_B=TRUE, $VR_C, $VR_H=$VR_B;
Byte $VR_J=Byte(255), $VR_K=Byte(0);
Char $VR_L='ç', $VR_M=$VR_L;
Str $VR_S="a,b", $VR_T=$VR_S+"c";
ASSERT $VR_G==2.5 && $VR_E==3.5 && $VR_B && !$VR_C && $VR_H;
ASSERT Int($VR_J)==255 && Int($VR_K)==0 && $VR_L==$VR_M && $VR_T=="a,bc";
"""))
positive("enum alias e valores escalares de bibliotecas", main("""
Numero $VR_A=4, $VR_B=$VR_A+3;
Cor $VR_C=VERDE, $VR_D=$VR_C;
BigInt $VR_I=Fcc_BIGINT("7"), $VR_J=$VR_I;
BigRat $VR_R=Fcc_BIGRAT("1/2"), $VR_S=$VR_R;
Complex $VR_X=Fcc_COMPLEX(3,4), $VR_Y=$VR_X;
ASSERT $VR_B==7 && $VR_C==$VR_D;
Psh >> $VR_J >> "," >> Fcc_RATNUM($VR_S) >> "," >> Fcc_REAL($VR_Y);
""", "CALL_LIB AKMAG; CALL_LIB AKCOMPLEX;\nDEFINITION Numero = Int;\nENUM Cor :: VERMELHO, VERDE ::EENUM\n"), "7,1,3")
positive("reinicializacao no laco", main("""
Int $VR_I=0, $VR_S=0;
WHILE $VR_I<4 ::
    Int $VR_A=$VR_I, $VR_B;
    ASSERT $VR_B==0;
    $VR_B=100;
    $VR_S += $VR_A;
    $VR_I++;
::EWHILE
ASSERT $VR_S==6;
"""))
positive("controles legados separados", main("""
CONST Int $VR_K=4;
Int $VR_A[2]={1,2}; Int $VR_B[2]={3,4};
Vector $VT_V[2]={5,6}; Matrix $VT_M[1][1]={{7}};
Ponto $VR_P; Ponto $VR_Q;
No $VR_N; No $VR_O;
$VR_P.$VR_X=$VR_K; $VR_Q.$VR_X=2;
$VR_N.$VR_X=8; $VR_O.$VR_X=9;
ASSERT $VR_A[1]+$VR_B[0]+$VT_V[0]+$VT_M[0][0]+$VR_P.$VR_X+$VR_Q.$VR_X+$VR_N.$VR_X+$VR_O.$VR_X==40;
""", "STRUCT Ponto :: Int $VR_X; ::ESTRUCT\nLIVE STRUCT No :: Int $VR_X; ::ESTRUCT\n"))
for name, src, message in [
    ("virgula sobrando", main("Int $VR_A,;"), "identificador esperado: $VR_"),
    ("virgula dupla", main("Int $VR_A,, $VR_B;"), "identificador esperado: $VR_"),
    ("nome duplicado", main("Int $VR_A, $VR_A;"), "variavel duplicada: $VR_A"),
    ("nome anterior duplicado", main("Int $VR_B; Int $VR_A, $VR_B;"), "variavel duplicada: $VR_B"),
    ("parametro duplicado", main("", "Int Fcc_F(Int $VR_A) :: Int $VR_B,$VR_A; ret 0; ::EFcc\n"), "variavel duplicada: $VR_A"),
    ("referencia futura", main("Int $VR_A=$VR_B, $VR_B=1;"), "variavel nao declarada: $VR_B"),
    ("tipo repetido", main("Int $VR_A, Int $VR_B;"), "identificador esperado: $VR_"),
    ("tipo incompativel", main('Int $VR_A=1, $VR_B="text";'), "tipos incompativeis"),
    ("atribuicao composta", main("Int $VR_A, $VR_B+=1;"), "atribuicao composta invalida em declaracao"),
    ("array primeiro", main("Int $VR_A[2], $VR_B;"), "esperado ';'"),
    ("array segundo", main("Int $VR_A, $VR_B[2];"), "variavel nao e array"),
    ("array dinamico", main("Int $VR_N=2; Int $VR_A[$VR_N], $VR_B;"), "esperado ';'"),
    ("vetor", main("Vector $VT_A[2], $VT_B[2];"), "esperado ';'"),
    ("matriz", main("Matrix $VT_A[1][1], $VT_B[1][1];"), "esperado ';'"),
    ("constante", main("CONST Int $VR_A=1, $VR_B=2;"), "esperado ';'"),
    ("campo STRUCT", main("", "STRUCT P :: Int $VR_A, $VR_B; ::ESTRUCT\n"), "esperado ';'"),
    ("campo LIVE STRUCT", main("", "LIVE STRUCT P :: Int $VR_A, $VR_B; ::ESTRUCT\n"), "esperado ';'"),
    ("instancias STRUCT", main("P $VR_A, $VR_B;", "STRUCT P :: Int $VR_X; ::ESTRUCT\n"), "esperado ';'"),
    ("instancias LIVE STRUCT", main("P $VR_A, $VR_B;", "LIVE STRUCT P :: Int $VR_X; ::ESTRUCT\n"), "esperado ';'"),
    ("File", main("File $VR_A=NULL, $VR_B=NULL;", "CALL_LIB AKFILE;\n"), "esperado ';'"),
    ("Json", main("Json $VR_A=NULL, $VR_B=NULL;", "CALL_LIB AKJSON;\n"), "esperado ';'"),
    ("alias vetor", main("Vec $VT_A[2], $VT_B[2];", "DEFINITION Vec = Vector;\n"), "esperado ';'"),
    ("FOR", main("FOR Int $VR_A=0, $VR_B=0; $VR_A<2; $VR_A++ :: ::EFOR"), "esperado ';'"),
    ("atribuicao sem tipo", main("Int $VR_A,$VR_B; $VR_A=1, $VR_B=2;"), "esperado ';'"),
    ("identificador errado", main("Int $VR_A, $VT_B;"), "identificador esperado: $VR_"),
]:
    negative(name, src, message)

# Check statement recovery does not retain half of an invalid declaration.
source = main("Int $VR_A,;\nPsh >> $VR_A;")
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "case.akdl"
    path.write_text(source)
    p = run(["--check-editor", path], input=source)
    ds = [json.loads(x[9:]) for x in p.stderr.splitlines() if x.startswith("AKD_DIAG ")]
    assert p.returncode == 1 and [d["message"] for d in ds] == [
        "identificador esperado: $VR_", "variavel nao declarada: $VR_A"], ds
result("recuperacao sem simbolos parciais")
print(f"DECLARACOES {checks}/{checks}")
