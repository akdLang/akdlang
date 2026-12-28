"""POO-16. Exercise hidden results, ownership during forwarding and release."""
from pathlib import Path
import os
import subprocess
import tempfile

source = '''STRUCT Par :: Int $VR_X; Int $VR_Y; ::ESTRUCT
FBACK Par Leitor(Int $VR_K);
CLASS No ::
 PUBLIC No $VR_NEXT;
 PUBLIC Int $VR_N;
 PUBLIC Par Fcc_V(Int $VR_K) ::
  Par $VR_P;
  $VR_P.$VR_X=this.$VR_N;
  $VR_P.$VR_Y=$VR_K;
  ret $VR_P;
 ::EFcc
::ECLASS
Par Fcc_LER(Leitor $VR_F) :: ret $VR_F(8); ::EFcc
Int Fcc_DUPLO(Leitor $VR_F, REF No $VR_X) ::
 $VR_X=NULL;
 Par $VR_P=Fcc_LER($VR_F);
 No $VR_LIXO=NEW No();
 Par $VR_Q=$VR_F(3);
 ret $VR_P.$VR_X+$VR_P.$VR_Y+$VR_Q.$VR_X+$VR_Q.$VR_Y;
::EFcc
Int Fcc_MAIN() ::
 No $VR_X=NEW No();
 $VR_X.$VR_N=17;
 $VR_X.$VR_NEXT=$VR_X;
 Psh >> Fcc_DUPLO($VR_X.Fcc_V, REF $VR_X);
 No $VR_A=NEW No();
 No $VR_B=NEW No();
 ret 0;
::EFcc
'''

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'bound.akdl'
        path.write_text(source)
        exe=path.with_suffix('')
        subprocess.run([Path(__file__).resolve().parents[1]/'akdlangc',path,'-o',exe],check=True)
        result=subprocess.run([exe],capture_output=True,text=True,check=True,
                              env=dict(os.environ,AKDLANG_GC_STRESS='1',AKDLANG_GC_STATS='1'))
        print(result.stdout,result.stderr)
        assert result.stdout=='45' and 'allocated=4 reclaimed=2 live=2 ' in result.stderr, result
