# Declaração múltipla de variáveis locais

Contrato da alteração de gramática aprovada em 26/12/2026, na akdLang SE.

```akdl
Int $VR_A, $VR_B, $VR_C;
Int $VR_X = 1, $VR_Y, $VR_Z = $VR_X + 1;
```

- Um tipo para todos os nomes. O inicializador é opcional por nome.
- A avaliação ocorre da esquerda para a direita; cada inicializador termina antes da declaração seguinte.
- Nomes duplicados, referência a nome ainda não declarado, tipo incompatível, vírgulas duplicadas e vírgula final são erros.
- Sem inicializador, valem exatamente as regras da declaração individual.
- Escopo: variáveis escalares locais em função, inclusive aliases, ENUM e valores matemáticos Complex/BigInt/BigRat.
- Arrays, Vector, Matrix, CONST, campos e instâncias STRUCT/LIVE STRUCT, recursos File/objetos de biblioteca e cabeçalhos FOR continuam individuais. Parâmetros de função ficam intactos.
- A extensão reconhece os nomes adicionais, seus tipos e posições, sem confundir vírgulas de chamadas ou textos.

## Reproduzir

```bash
./build.sh
python3 qa/test-declarations.py ./akdlangc
AKDLANG_GC_STRESS=1 python3 qa/test-declarations.py ./akdlangc
node qa/test-declarations-editor.js
```

A campanha do GitHub Actions executa esses testes separadamente das suítes históricas, e a medição de cobertura inclui os novos cenários. O resultado efetivo fica nos logs e artefatos da revisão, sem alterar as evidências históricas.
