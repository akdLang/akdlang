# akdLang Standard Edition 0.1-alpha.6.1 — gerenciamento de memória

**akdLang — Academic Knowledge Development Language** · Antes chamada Akade. [O que mudou no nome](docs/RENOMEACAO.md) · [CORE-003 · Byte](docs/CORE-003-BYTE.md). Após reconstruir com `./build.sh`, use `Byte $VR_B = Byte(255);`. A promoção aritmética produz Int e a construção verifica o intervalo 0 a 255. [Exemplo executável](examples/byte-default.akdl) · [Matriz de compatibilidade](docs/testes/byte-matriz.tsv).

[CORE-003 · Char](docs/CORE-003-CHAR.md) · [Exemplo de leitura UTF-8 nativa](examples/char-eco.akdl) · [Evidências](docs/testes/char.md)

[CORE-003 · VOID](docs/CORE-003-VOID.md) · [Exemplo de procedimento](examples/void-echo.akdl) · [Validação](docs/testes/void.md)\n

[Sprint 02 · Comentários de bloco, CONST e ENUM](docs/SPRINT-02.md) · [Exemplo](examples/const-enum.akdl) · [Validação](docs/testes/constenum.md)

[Sprint 02 · Conversões explícitas](docs/SPRINT-02.md#conversões) · [Exemplo](examples/conversoes.akdl) · [Validação](docs/testes/conversions.md)

[STRUCT](docs/STRUCT.md) · [Exemplo](examples/struct.akdl) · [Validação](docs/testes/struct.md) · [LIVE STRUCT](docs/LIVE-STRUCT.md) · [Exemplo](examples/live-struct.akdl) · [Validação](docs/testes/live-struct.md)

[Sprint 03 · DO/WHILE, SWITCH, BREAK e CONTINUE](docs/SPRINT-03.md) · [Exemplo](examples/controle-fluxo.akdl) · [Validação](docs/testes/controlflow.md)

[Sprint 04 · ASSERT](docs/SPRINT-04.md) · [Exemplo](examples/assert.akdl) · [Validação](docs/testes/assert.md)

[Sprint 06 · Arrays dinâmicos e de duas dimensões](docs/SPRINT-06.md) · [Exemplo](examples/arrays-dinamicos.akdl) · [Validação](docs/testes/arrays.md)

[Sprint 07 · REF](docs/SPRINT-07.md) · [Exemplo](examples/ref.akdl) · [Validação](docs/testes/ref.md) · [FBACK](docs/SPRINT-07.md#fback) · [Exemplo](examples/fback.akdl) · [Validação](docs/testes/fback.md)

[Sprint 08 · IMPORT](docs/SPRINT-08.md) · [Exemplo](examples/import.akdl) · [Validação](docs/testes/import.md) · [LIB e IMPORT_LIB](docs/SPRINT-08.md#lib-e-import_lib) · [Exemplo](examples/biblioteca.akdl) · [Validação](docs/testes/lib.md) · [Bibliotecas .so](docs/SPRINT-08.md#bibliotecas-compiladas) · [Exemplo](examples/nativa.akdl) · [Validação](docs/testes/nativa.md)

[Sprint 09 · Expansão do ecossistema](docs/SPRINT-09.md) · [30 bibliotecas, com contrato, funções e exemplo](docs/bibliotecas/README.md)

[CORE-004 · Literais hexadecimais e binários](docs/CORE-004-O4.md) · [Exemplo](examples/literals.akdl) · [Validação](docs/testes/literals.md)

[CORE-004 · Atribuições compostas](docs/CORE-004-O3.md) · [Exemplo](examples/compound.akdl) · [Validação](docs/testes/compound.md)

[CORE-003 · DEFINITION](docs/CORE-003-DEFINITION.md) · [Exemplo de aliases](examples/definition.akdl) · [Validação](docs/testes/definition.md)

[CORE-003 · NULL](docs/CORE-003-NULL.md) · [Exemplo com File](examples/null-file.akdl) · [Validação](docs/testes/null.md)


Versão experimental para Linux x86-64. Compilador AOT, código de máquina próprio, runtime estático. Não há dependência de Python, GCC, GDB ou GMP instalado para compilar/executar programas com o binário distribuído. Não use em produção.
Desenvolvimento da Alpha 7 — [AKFLUX, API e relatório de validação](AKFLUX.md).
Use `Fcc_INTERPLIN(X,Y,XQ)` com `CALL_LIB AKFLUX;` para [interpolação linear sem extrapolação](AKFLUX.md#interpolação-linear). [Exemplo](examples/interplin.akd) · [Validação](docs/testes/interplin.md).

Use `Fcc_LAGRANGE(X,Y,XQ)` com `CALL_LIB AKFLUX;` para [interpolação polinomial](AKFLUX.md#interpolação-polinomial-de-lagrange). [Exemplo](examples/lagrange.akd) · [Validação](docs/testes/lagrange.md).
Veja também [AKSOLVER — Newton-Raphson, bisseção, secante, Gauss, Gauss-Jordan, decomposição LU, Jacobi e Gauss-Seidel](AKSOLVER.md).
Para resolver F(X) = 0, consulte [Fcc_NEWTONSYSTEM e o contrato Vector(Vector)](AKSOLVER.md#sistemas-não-lineares), o [programa executável](examples/nonlinear-system.akd) e o [relatório com medições](docs/testes/newton-system.md).
Para resolver sistemas iterativamente, veja [Fcc_JACOBI e os critérios de convergência](AKSOLVER.md#jacobi), o [exemplo](examples/jacobi.akd) e o [benchmark](docs/testes/jacobi.md).
Para usar imediatamente os valores recém-calculados, consulte [Fcc_GAUSSSEIDEL](AKSOLVER.md#gauss-seidel), o [exemplo sequencial](examples/gauss-seidel.akd) e a [comparação dos seis métodos](docs/testes/gauss-seidel.md).
Com `CALL_LIB AKSOLVER;`, use `Fcc_GAUSSJORDAN(A,b)` para solução única, `Fcc_RREF(A)` para forma reduzida e `Fcc_RANK(A)` para posto numérico. [Exemplo executável](examples/gauss-jordan.akd) · [Precisão e desempenho](docs/testes/gauss-jordan.md).
Para vários vetores com a mesma matriz, use `Fcc_LU` uma vez, reutilize os fatores em `Fcc_LUSOLVE` e consulte `Fcc_LUDET`. [Contrato da LU](AKSOLVER.md#decomposição-lu) · [Exemplo](examples/lu.akd) · [Medições](docs/testes/lu.md).
Use `Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100)` com duas estimativas distintas. Veja o [exemplo executável](examples/secant.akd).

[Política de contribuição e garantia de qualidade](CONTRIBUTING.md)

[Catálogo de testes por cenário](docs/testes/README.md) · [Critérios de aceite para novas funcionalidades](docs/testes/aceite.md)

## Uso

```sh
chmod +x akdlangc *.sh
./akdlangc --version
./akdlangc examples/precisao.akd -o precisao
./precisao
./akdlangc examples/complexos.akd -o complexos
./complexos
./testar-completo.sh
./testar-ferramentas.sh
./testar-memoria.sh
```

Extensão VS Code 0.1.13: mantém o ícone alfa roxo PNG, diagnósticos, snippets, autocomplete e debug. Novos tipos e 36 funções disponíveis no catálogo (102 no total). Instalação: `code --install-extension Akade-VSCode-0.1.13.vsix --force`. Interface real do VS Code ainda não validada. **Essa versão foi feita para o nome anterior.** Leia [Extensão do VS Code](docs/RENOMEACAO.md#extensão-do-vs-code) antes de usá-la com o `akdlangc`.

## Gerenciamento automático de memória — alpha.6.1

O compilador insere pontos seguros entre instruções. O runtime usa um coletor conservador de marcação e varredura, não móvel, de uma única thread. São rastreados Str dinâmicos, Matrix, Vector, Complex, BigInt e BigRat. A coleta examina somente as palavras de 64 bits nos frames ativos gerados pela akdLang, inclusive argumentos e operandos temporários empilhados. Um ponteiro interno também protege o objeto; os objetos atuais não contêm outras referências akdLang. GMP libera seus membros por `mpz_clear` e `mpq_clear`. No retorno normal de MAIN, os objetos restantes e os metadados são liberados.

A coleta fica pendente após 256 alocações ou 1 MiB de payload rastreado desde a última coleta; o próximo ponto seguro executa a coleta. O caminho sem alocações evita chamar o coletor. Os limites de 64 MiB para Str, 64 MiB para agregados e 8192 objetos AKMAG/AKCOMPLEX permanecem como limites de alocação simultânea, não cumulativa. Uma instrução enorme ou muitos objetos referenciados simultaneamente ainda podem alcançar esses limites. Não há coleta no meio de uma operação C do runtime. A coleta conservadora pode reter objetos por coincidência de bits com endereços. O desenho deve ser revisto se forem acrescentados objetos com referências internas, threads, FFI ou mudanças na convenção de chamadas. Não há garantia de que o alocador devolva imediatamente páginas ao SO; payload não equivale a RSS nem inclui limbs GMP, metadados, pilha ou buffers temporários. `File` continua exigindo `Fcc_CLOSE`. Arrays numéricos de tamanho literal até 8192 ficam na pilha; os demais ficam no heap, com limite próprio de 64 MiB. Não há garantia de tempo real nem proteção completa contra estouro de pilha. Em falhas fatais o SO recupera a memória do processo; não se promete finalização de todos os temporários C.

```sh
./akdlangc examples/memoria.akd -o memoria
AKDLANG_GC_STATS=1 ./memoria
./testar-memoria.sh
# Opcional: modo QA, solicita coleta no próximo ponto seguro após qualquer alocação.
AKDLANG_GC_STRESS=1 ./memoria
# Requer compilador C, headers GMP e sanitizers instalados; apenas QA.
./testar-memoria-sanitizada.sh
```

`AKDLANG_GC_STATS=1` escreve em stderr, antes da limpeza final: ciclos, alocações, objetos recolhidos, objetos ainda registrados, payload atual e pico. Sem a variável, não há saída adicional. A extensão 0.1.13 é mantida sem alterações. Recompile os arquivos `.akd`: executáveis antigos incorporam o runtime antigo. Nenhuma mudança de gramática ou biblioteca nesta atualização.

## AKMAG — números exatos

```text
CALL_LIB AKMAG;
Int Fcc_MAIN () ::
    BigInt $VR_N = Fcc_BIGPOW(Fcc_BIGINT("2"), 256);
    BigRat $VR_A = Fcc_BIGRAT("0.1");
    BigRat $VR_B = Fcc_BIGRAT("0.2");
    Psh >> $VR_N \L;
    Psh >> Fcc_BIGDECIMAL(Fcc_RATADD($VR_A, $VR_B), 40) \L;
    ret 0;
::EFcc
```

BigInt é inteiro exato com sinal; BigRat é uma fração exata reduzida (numerador e denominador BigInt), adotado para evitar arredondamentos intermediários. Não é BigFloat. Construtores aceitam texto decimal com ponto ou fração `a/b` (sem expoente); BigInt aceita apenas inteiro decimal. Entrada textual evita perda de precisão na interpretação de literais Double. `Fcc_BIGDECIMAL` retorna Str com 0–4096 casas decimais e arredondamento meio para par; zero arredondado não mantém sinal negativo. Psh imprime BigInt em base 10, BigRat como fração reduzida ou inteiro.

## AKCOMPLEX — números complexos

```text
CALL_LIB AKCOMPLEX;
Int Fcc_MAIN () ::
    Complex $VR_Z = Fcc_CSQRT(Fcc_COMPLEX(-1, 0));
    Psh >> $VR_Z \L;
    ret 0;
::EFcc
```

Complex tem duas componentes Double (IEEE 754), não precisão arbitrária. Logaritmo, raiz e potência usam ramos principais de libm. Rejeita valores complexos não finitos, divisão por zero e log de zero. Underflow e arredondamentos Double continuam possíveis.

## Regras de sintaxe e recursos

Preservados `CALL_LIB`, `Fcc_`, `$VR_` para escalares e `$VT_` para Matrix/Vector, `::`, `::EFcc`, `ret`, `Psh`, `Scn`. Os novos tipos são escalares e exigem `$VR_`. Operações via funções explícitas, sem novos operadores ou delimitadores; sem conversões implícitas entre esses tipos e Int/Double/Str. Suportam declaração, atribuição, parâmetros, retorno de função, Psh e visualização no debug. Não suportam Scn direto, arrays desses tipos, operadores aritméticos nativos. Valores são imutáveis e compartilhados por referência; objetos dinâmicos não referenciados podem ser coletados. Limite provisório de 8192 objetos AKMAG/AKCOMPLEX alocados simultaneamente, 16384 bits por inteiro/numerador/denominador (até 4933 dígitos decimais, dependendo do valor), 4096 casas formatadas. Fatorial aceita 0 a 2000, mas o limite de bits também se aplica. Não há trigonometria de precisão arbitrária nem BigFloat nesta versão.

## Catálogo de funções

| Função | Parâmetros | Retorno | Finalidade |
| --- | --- | --- | --- |
| `Fcc_COMPLEX` | Double, Double | Complex | Cria numero complexo |
| `Fcc_REAL` | Complex | Double | Parte real |
| `Fcc_IMAG` | Complex | Double | Parte imaginaria |
| `Fcc_CABS` | Complex | Double | Modulo complexo |
| `Fcc_CARG` | Complex | Double | Argumento em radianos |
| `Fcc_CONJ` | Complex | Complex | Conjugado |
| `Fcc_CADD` | Complex, Complex | Complex | Soma complexa |
| `Fcc_CSUB` | Complex, Complex | Complex | Subtracao complexa |
| `Fcc_CMUL` | Complex, Complex | Complex | Multiplicacao complexa |
| `Fcc_CDIV` | Complex, Complex | Complex | Divisao complexa |
| `Fcc_CSQRT` | Complex | Complex | Raiz complexa principal |
| `Fcc_CEXP` | Complex | Complex | Exponencial complexa |
| `Fcc_CLOG` | Complex | Complex | Logaritmo complexo principal |
| `Fcc_CSIN` | Complex | Complex | Seno complexo |
| `Fcc_CCOS` | Complex | Complex | Cosseno complexo |
| `Fcc_CPOW` | Complex, Complex | Complex | Potencia complexa |
| `Fcc_BIGINT` | Str | BigInt | Inteiro exato a partir de texto |
| `Fcc_BIGADD` | BigInt, BigInt | BigInt | Soma inteira exata |
| `Fcc_BIGSUB` | BigInt, BigInt | BigInt | Subtracao inteira exata |
| `Fcc_BIGMUL` | BigInt, BigInt | BigInt | Multiplicacao inteira exata |
| `Fcc_BIGQUOT` | BigInt, BigInt | BigInt | Quociente inteiro truncado |
| `Fcc_BIGMOD` | BigInt, BigInt | BigInt | Resto inteiro |
| `Fcc_BIGPOW` | BigInt, Int | BigInt | Potencia inteira nao negativa |
| `Fcc_BIGGCD` | BigInt, BigInt | BigInt | Maximo divisor comum |
| `Fcc_BIGCMP` | BigInt, BigInt | Int | Comparacao inteira -1, 0, 1 |
| `Fcc_BIGFACT` | Int | BigInt | Fatorial exato |
| `Fcc_BIGRAT` | Str | BigRat | Racional exato a partir de decimal ou fracao textual |
| `Fcc_RATFROM` | BigInt, BigInt | BigRat | Racional a partir de dois BigInt |
| `Fcc_RATADD` | BigRat, BigRat | BigRat | Soma racional exata |
| `Fcc_RATSUB` | BigRat, BigRat | BigRat | Subtracao racional exata |
| `Fcc_RATMUL` | BigRat, BigRat | BigRat | Multiplicacao racional exata |
| `Fcc_RATDIV` | BigRat, BigRat | BigRat | Divisao racional exata |
| `Fcc_RATCMP` | BigRat, BigRat | Int | Comparacao racional -1, 0, 1 |
| `Fcc_BIGDECIMAL` | BigRat, Int | Str | Decimal com casas explicitas, arredondamento meio para par |
| `Fcc_RATNUM` | BigRat | BigInt | Numerador reduzido |
| `Fcc_RATDEN` | BigRat | BigInt | Denominador positivo reduzido |

## QA e reconstrução

2207/2207 testes da linguagem (40 legados + 2167 ampliados; 512 novos). 69/69 testes de ferramentas (25 diagnósticos + 24 integração + 20 snippets). Ver QA.md. Código-fonte e relatórios incluídos. Para automação QA: Python 3 e Node.js. Para reconstrução, GCC/G++, binutils, Python 3 e libgmp-dev; em Ubuntu, `sudo apt install build-essential libgmp-dev python3`, depois `./build.sh`. GMP e libm são ligados estaticamente ao runtime, sem transpilação. Consulte licenses/GMP-BUILD.txt. GMP não é uma implementação matemática criada pela akdLang. Para cobertura, `./medir-cobertura.sh` usa GCC/GCOV e mede akdlangc.cpp e runtime.c, não internals de GMP ou libm. Não há testes abrangentes de memória, segurança ou benchmarks nesta entrega.

---
## Histórico — referência da alpha.5.2 e versões anteriores (informações históricas)

# akdLang 0.1-alpha.5.2 — ferramentas de desenvolvimento

Atualização sem alteração da gramática. Instale a extensão Akade Language 0.1.9 e use o compilador desta versão (ajuste `akade.compilerPath` se houver versões antigas no workspace). Linux x86-64. Não execute fontes não confiáveis.

- `./akdlangc --check-all arquivo.akd`: diagnóstico múltiplo, sem executar ou criar binário. Limite de 20 erros por validação. Recuperação de erros léxicos e instruções simples; erros estruturais graves podem impedir a análise posterior. Se houver erros léxicos, a análise sintática aguarda sua correção. Diagnósticos subsequentes podem ser consequência de um erro anterior. `--check` mantém o comportamento anterior.
- IntelliSense: Ctrl+Espaço, documentação ao passar o mouse, parâmetros de função, F12 para declaração no mesmo arquivo. 66 funções nativas catalogadas. Análise textual de escopo, não um servidor LSP completo; arquivos incompletos podem limitar as sugestões.
- F5 / comando **Akade: Debug Akade**: depuração nativa instrumentada, sem GDB. Abra um `.akd` salvo, marque um breakpoint na margem esquerda (F9) e execute. F10 passo sobre, F11 entra na função, Shift+F11 sai, F5 continua. As pausas são por instrução (não por máquina); breakpoints somente em linhas instrumentadas. A aba Variables mostra os locais disponíveis; arrays, matrizes e vetores mostram até 8 elementos, Str até 80 bytes. Watch aceita nomes de variáveis, não expressões arbitrárias. Apenas o frame atual é exibido; não há pilha completa, edição de valores, attach, depuração reversa ou pausa durante chamada bloqueante. O modo debug possui sobrecarga elevada e não serve para benchmarks. O binário debug utiliza pipes privados do adaptador VS Code. Para `Scn`, continue até o prompt e use Command Palette > **akdLang: Send Debug Input (Scn)** ou `input 42` no Debug Console, se disponível. O botão Run akdLang / Ctrl+F5 continua utilizando o terminal integrado normal.
- Erros de runtime tratados pela biblioteca incluem `AKD_RUNTIME caminho:linha: mensagem`; na execução normal pelo VS Code o problem matcher os encaminha para Problems, e no debug o adaptador envia a localização para o Debug Console. A linha corresponde à instrução ou condição executada, não necessariamente ao operador exato. Não há captura geral de sinais ou stack overflow. O caminho absoluto de origem é incluído nos executáveis; evite caminhos sensíveis ao distribuí-los.

Exemplo de teste: abra `examples/debug.akd`, coloque um breakpoint na linha 9, pressione F5, continue até ele e inspecione `$VR_N` (5 antes da chamada), depois F11 para entrar em `Fcc_DUPLICAR`. Após voltar, `$VR_N` será 10.

## QA desta atualização

- 1695/1695 casos/grupos de regressão (40 originais + 1655 ampliados).
- 26/26 testes de diagnóstico, incluindo compatibilidade com alpha.5 (opcional passar caminho do binário antigo).
- 21/21 novos testes de ferramentas, incluindo comunicação real entre executável nativo e adaptador DAP com API do editor simulada, análise de erros, localização de runtime e providers do IntelliSense.
- Interface gráfica real do VS Code não testada neste ambiente. Cobertura GCOV não medida novamente. Relatórios anteriores são históricos. Node.js é necessário apenas para executar `./testar-ferramentas.sh`, não para o compilador nem para executáveis normais.

## Referência anterior da linguagem (alpha.5.1, mantida para sintaxe e bibliotecas)

# akdLang 0.1-alpha.5.1

Compilador experimental de computação matemática para Linux x86-64 (Intel/AMD).
Esta versão acrescenta AKSTAT, AKRAND e AKPROB à alpha.4.1, sem mudar a gramática. Os nomes oficiais de MATH e FILE passam a AKMATH e AKFILE, mantendo os aliases antigos. Não use em produção.

## Atualizacao 0.1-alpha.5.1 — diagnosticos

Sem alteracao da gramatica, bibliotecas ou runtime. O novo comando `./akdlangc --check arquivo.akd` valida e gera codigo em memoria, sem gravar ou executar um binario. Em caso de erro de fonte, emite a mensagem tradicional e uma linha `AKD_DIAG` JSON com mensagem, token, linha (1-based), offset e comprimento em bytes UTF-8 (0-based). Erros de infraestrutura podem nao ter posicao de fonte. A extensao 0.1.8 converte offsets UTF-8 para UTF-16 do VS Code, classifica erros, fornece dicas e Quick Fix para casos selecionados. O compilador ainda para no primeiro erro; diagnosticos de runtime nao apontam linha de fonte. Nao ha alteracao na sintaxe original.

## Uso (Ubuntu 64 bits)

Extraia o ZIP em uma pasta de sua escolha e abra o terminal em `akade-alpha5.1`.

```sh
chmod +x akdlangc testar.sh
./akdlangc --version
./testar.sh
./akdlangc examples/geometria.akd -o geometria
./geometria
```

Digite `5.5` quando solicitado. Saída esperada, aproximadamente:

```
Informe o raio: 5.5
Area: 95.033177771091246
Volume: 696.90997032133578
```

Use ponto como separador decimal. Não execute com sudo nem compile código de
origem desconhecida. O compilador e os executáveis gerados são ELF x86-64
estaticamente ligados; não é necessário instalar GCC, Python ou Java para usá-los.

## Sintaxe e tipos

```
CALL_LIB AKMATH;
Int Fcc_MAIN () ::
    Double $VR_X = 2.5;
    Float $VR_Y = 3.25;
    Int $VR_N = 2;
    Psh >> $VR_X ^ $VR_N \L;
    Scn << $VR_X;
    IF $VR_X > 0 ::
        Psh >> Fcc_SQRT($VR_X) \L;
    ELSE IF $VR_X == 0 ::
        Psh >> "zero" \L;
    ELSE ::
        Psh >> "negativo" \L;
    ::EIF
    ret 0;
::EFcc
```

- `Int`: inteiro com sinal de 64 bits (decisão provisória mantida da alpha.1).
- `Float`: precisão IEEE 754 binária de 32 bits, representada internamente em slots
  de 64 bits; operações calculadas em Double e arredondadas para Float.
- `Double`: precisão IEEE 754 binária de 64 bits. Literais com ponto ou expoente
  (`1.25`, `.5`, `1e-3`) são Double.
- Expressões mistas promovem Int -> Float -> Double. Atribuições, parâmetros e
  retornos fazem conversões implícitas; converter para Int trunca em direção a zero
  e encerra com código 2 se o valor for não finito ou estiver fora do intervalo.
- Variáveis escalares e arrays numéricos legados `$VR_`; Matrix e Vector `$VT_` (sufixo em maiúsculas); funções `Fcc_`, parâmetros e retornos numéricos; `Int Fcc_MAIN()`
- O prefixo `Fcc_` é exclusivo da linguagem e não pode ser repetido no início do nome da função. Depois dele e de eventuais `_` extras, a primeira parte, até o próximo `_`, não pode ser `Fcc` nem `EFcc`, em maiúsculas ou minúsculas. `Fcc_Fcc`, `Fcc_FCC_X`, `Fcc_EFcc` e `Fcc__Fcc` são rejeitados. `Fcc_SOMAR` e `Fcc_MeuFcc` são aceitos. [Validação](docs/testes/nomes.md)
  obrigatório. Escopo de variáveis por função; slots inicializados com zero.
- `+ - * / % ^`; `%` apenas Int. Divisão Int trunca para zero; use `4.0 / 3.0`
  para obter resultado fracionário. `^` é potência, associa à direita, tem
  precedência sobre sinal unário: `2 ^ 3 ^ 2 = 512`, `-2 ^ 2 = -4`.
  Expoente Int negativo com dois operandos Int gera erro; `2.0 ^ -1 = 0.5`.
- `== != < <= > >=`, `! && ||` com curto-circuito; TRUE/FALSE = 1/0.
- `IF ... :: ... ELSE IF ... :: ... ELSE :: ... ::EIF` (um fechamento por cadeia),
  `WHILE ... :: ... ::EWHILE`, `FOR inicialização; condição; incremento :: ... ::EFOR`.
- `Psh >>` para expressões ou literais de texto; encadeamento `>>`; `\L` nova linha.
- `Scn << $VR_X;` para ler valores numéricos, aceita encadeamento `<<`; entrada
  inválida, ausente ou decimal não finita encerra com código 2.
- `//` comentários de linha; `/* */` comentários de bloco, sem aninhamento; `++` e `--` como instruções; `ret` retorna da função.

## Biblioteca AKMATH

Importe `CALL_LIB AKMATH;` (alias legado: `CALL_LIB MATH;`). Funções implementadas:

| Função | Operação |
| --- | --- |
| Fcc_ABS(x) | Valor absoluto (Int preservado; outros retornam Double) |
| Fcc_SQRT(x) | Raiz quadrada |
| Fcc_SIN(x), Fcc_COS(x), Fcc_TAN(x) | Trigonometria em radianos |
| Fcc_LN(x) | Logaritmo natural |
| Fcc_LOG(x), Fcc_LOG10(x) | Logaritmo base 10 |
| Fcc_EXP(x) | Exponencial natural |
| Fcc_POW(x,y) | Potência Double |
| Fcc_FLOOR(x), Fcc_CEIL(x) | Arredondamento para baixo/cima (Double) |
| PI, E | Constantes Double |

Exceto ABS(Int), ISFINITE e ISNAN, as funções retornam Double. Fcc_ISFINITE(x) e Fcc_ISNAN(x) retornam Int 1/0. Resultados de domínio inválido
podem ser NaN/Inf (por exemplo, sqrt(-1)); não há tratamento de exceções akdLang.
A saída usa até 9 dígitos significativos para Float e 17 para Double.

## Arrays numéricos

```
Double $VR_VALORES[5] = {10, 20, 30, 40, 50};
Int $VR_I = 0;
$VR_VALORES[$VR_I] = 12.5;
Psh >> $VR_VALORES[$VR_I] \L;
```

- O tamanho é qualquer expressão Int a partir de 1 e não muda depois. Aceita até duas dimensões, como `$VR_M[3][4]`; índice Int começando em zero. Veja a [Sprint 06](docs/SPRINT-06.md).
- Tipos Int, Float, Double. Inicialização parcial ou ausente preenche com zero.
- Atribuição, ++, --, Scn e leitura de elementos; índices são verificados em execução.
- Um array pode ser passado a uma função, que recebe os mesmos dados, sem cópia: `Int Fcc_SOMA(Int $VR_V[])`. `Fcc_LEN` devolve o total de elementos. Não pode ser retornado nem redimensionado. Não há arrays de Str, File ou STRUCT.
- Máximo de 16384 slots de 8 bytes por função (incluindo escalares e arrays de tamanho literal até 8192). Recursão profunda pode esgotar a pilha.

## Str e File (AKFILE)

Importe `CALL_LIB AKFILE;` (alias legado: `CALL_LIB FILE;`).

`Str` é texto imutável, com valor inicial vazio; permite `+` (concatenação), `==`, `!=`, parâmetros e retornos de funções e `Psh`. Não suporta bytes NUL, indexação, Unicode por caracteres ou `Scn` nesta versão. Literais UTF-8 são preservados como bytes. Alocações dinâmicas de texto são gerenciadas pelo GC; limite de 64 MiB de texto alocado simultaneamente (inclui objetos aguardando coleta). Literais permanecem no segmento estático do executável.

```
CALL_LIB AKFILE;
Int Fcc_MAIN () ::
    File $VR_ARQ = Fcc_OPEN("dados.txt", "r");
    Str $VR_LINHA;
    IF $VR_ARQ == NULL :: ret 1; ::EIF
    WHILE Fcc_READLINE($VR_ARQ, $VR_LINHA) ::
        Psh >> $VR_LINHA \L;
    ::EWHILE
    Fcc_CLOSE($VR_ARQ);
    ret 0;
::EFcc
```

| Função | Retorno e comportamento |
| --- | --- |
| Fcc_OPEN(Str caminho, Str modo) | File; NULL se falhar; modos r (ler), w (truncar/escrever), a (acrescentar) |
| Fcc_CLOSE(File arquivo) | Int 1 se fechou com sucesso, 0 se erro de fechamento |
| Fcc_READLINE(File arquivo, Str variavel) | Int 1 se leu uma linha (inclusive vazia), 0 no EOF; atualiza a variável Str; remove LF e CR final |
| Fcc_READ(File arquivo) | Str com texto restante, preserva quebras de linha |
| Fcc_WRITE(File arquivo, Str texto) | Int número de bytes escritos, não acrescenta nova linha automaticamente |
| Fcc_EOF(File arquivo) | Int 1 no fim, 0 caso contrário (consulta por leitura antecipada) |
| Fcc_DELETE(Str caminho) | Int 1 se removeu arquivo, 0 se falhou; não remove diretórios |
| Fcc_EXISTS(Str caminho) | Int 1 se arquivo regular existe, 0 caso contrário |

File começa como NULL; pode ser atribuído, passado ou retornado e comparado com File/NULL. Fechar invalida todas as cópias do handle, sem alterar seus valores. Máximo de 256 arquivos abertos simultaneamente; feche explicitamente. Uso de handle nulo/fechado e erros de leitura/escrita encerram com código 2. Caminhos relativos usam o diretório de trabalho do processo. A biblioteca manipula arquivos reais, incluindo truncamento com w e remoção com DELETE: teste em pastas separadas. Não há acesso binário, seek, permissões isoladas ou sandbox.

## Matrix, Vector e biblioteca AKTRIX

Desde alpha.4.1, Matrix e Vector exigem `$VT_` em declarações, parâmetros e referências. Renomeie as variáveis Matrix/Vector antigas e seus usos; `$VR_` continua nos escalares e arrays numéricos legados da alpha.3. Dimensões, índices e inicializadores existentes foram preservados; nenhuma gramática nova de inicialização foi introduzida.

```akdlang
CALL_LIB AKTRIX;
Int Fcc_MAIN () ::
    Matrix $VT_A[2][2] = {{1, 2}, {3, 4}};
    Matrix $VT_B[2][2] = {{5, 6}, {7, 8}};
    Matrix $VT_C = Fcc_MATMUL($VT_A, $VT_B);
    Vector $VT_Y[2] = {5, 11};
    Vector $VT_X = Fcc_SOLVE($VT_A, $VT_Y);
    Psh >> $VT_C \L;
    Psh >> $VT_X \L;
    ret 0;
::EFcc
```

Saída: `[[19, 22], [43, 50]]` e `[1, 2]`.

- Tipos `Matrix` e `Vector`, armazenando valores Double. `Matrix [linhas][colunas]` e `Vector [tamanho]` aceitam dimensões literais positivas; no máximo 8192 elementos por objeto. Inicialização parcial preenche com zero. Os tipos podem ser declarados sem importar AKTRIX; as funções da biblioteca exigem a importação.
- Índices Int com base zero, leitura, atribuição simples e composta, ++/-- e Scn por elemento. Limites são verificados em execução. Valores inteiros atribuídos a elementos são convertidos a Double (podem perder precisão além de 2^53).
- Referências mutáveis: atribuição de Matrix/Vector e passagem para funções compartilham o objeto, não copiam seus elementos. Dimensões pertencem ao objeto; atribuir outro objeto à variável pode mudar seu tamanho. Funções podem receber e retornar Matrix/Vector. Declaração sem tamanho nem inicializador fica sem objeto; operações sobre ela falham com código 2. Não há operador de igualdade ou aritmética direta entre objetos, nem conversão para arrays comuns.
- Operações AKTRIX que retornam agregados criam objetos novos; não alteram os argumentos. Objetos sem referências podem ser coletados automaticamente; limite de 64 MiB alocados simultaneamente para Matrix/Vector (separado do limite de Str). Espaços de trabalho temporários da eliminação continuam sendo liberados diretamente. Não há destruição explícita.
- `Psh` imprime vetores e matrizes em notação de colchetes. Erros de índice, formato, incompatibilidade de dimensões, matriz singular na inversão/resolução e memória excedida encerram com código 2.

| Função | Operação e retorno |
| --- | --- |
| Fcc_MATMUL(Matrix, Matrix) | Produto matricial: Matrix |
| Fcc_MATADD(Matrix, Matrix) | Soma: Matrix |
| Fcc_MATSUB(Matrix, Matrix) | Subtração: Matrix |
| Fcc_DET(Matrix) | Determinante de matriz quadrada: Double |
| Fcc_INV(Matrix) | Inversa de matriz quadrada não singular: Matrix |
| Fcc_TRANSPOSE(Matrix) | Transposta: Matrix |
| Fcc_IDENTITY(Int n) | Identidade n × n: Matrix |
| Fcc_TRACE(Matrix) | Traço de matriz quadrada: Double |
| Fcc_SOLVE(Matrix A, Vector b) | Solução de Ax=b com A quadrada: Vector |
| Fcc_DOT(Vector, Vector) | Produto escalar de vetores de mesmo tamanho: Double |
| Fcc_CROSS(Vector, Vector) | Produto vetorial de dois vetores de 3 elementos: Vector |
| Fcc_NORM(Vector) | Norma euclidiana: Double |
| Fcc_ROWS(Matrix), Fcc_COLS(Matrix) | Dimensões: Int |
| Fcc_LEN(Vector) | Tamanho: Int. Também aceita array numérico, sem importar AKTRIX |

Determinante, inversa e resolução usam eliminação gaussiana com pivotamento parcial e exigem entradas finitas. Fcc_SOLVE usa a política histórica de pivô nulo quando AKTRIX está importada. Com AKSOLVER sem AKTRIX, distingue sistemas incompatíveis, indeterminados e pivôs numericamente inseguros. Veja o [exemplo](examples/gauss.akd) e os [critérios numéricos](AKSOLVER.md#sistemas-lineares). Matrizes mal condicionadas podem apresentar resultados imprecisos; não há estimativa de condicionamento ou precisão garantida. Determinantes podem sofrer underflow/overflow intermediário; resultados não finitos da eliminação são rejeitados. As demais operações usam Double/IEEE 754, sem rejeição geral de NaN/Inf. Multiplicação é cúbica no caso quadrado, sem BLAS, SIMD ou paralelização. `AKGEOMATH`, `AKPHYS` e `AKPIXEL` continuam planejadas.

## AKSTAT, AKRAND e AKPROB (alpha.5)

A gramática permanece a mesma: `CALL_LIB`, `$VR_`, `$VT_`, `Fcc_`, `::`, `::EFcc`, etc. As novas funções são reservadas somente quando sua biblioteca é importada. Um programa anterior com função própria de mesmo nome continua válido sem importar a nova biblioteca; não pode usar os dois nomes simultaneamente. Vetores contêm Double, com as mesmas regras de tamanho, inicialização e memória da AKTRIX. Os nomes MATH e FILE continuam como aliases legados.

```akdlang
CALL_LIB AKSTAT;
Int Fcc_MAIN () ::
    Vector $VT_DADOS[5] = {10, 20, 30, 40, 50};
    Psh >> Fcc_MEAN($VT_DADOS) \L;
    Psh >> Fcc_VARIANCE($VT_DADOS) \L;
    ret 0;
::EFcc
```

### AKSTAT — 17 funções

| Função | Contrato |
| --- | --- |
| Fcc_MEAN(Vector) | Média aritmética: Double |
| Fcc_MEDIAN(Vector) | Mediana: Double |
| Fcc_MODE(Vector) | Moda: Double; em empate, menor valor (mesmo se todos únicos) |
| Fcc_VARIANCE(Vector) | Variância populacional (divisor n): Double |
| Fcc_STDDEV(Vector) | Desvio padrão populacional: Double |
| Fcc_SAMPLEVAR(Vector) | Variância amostral (n-1): Double; n>=2 |
| Fcc_SAMPLESTD(Vector) | Desvio padrão amostral: Double; n>=2 |
| Fcc_MIN(Vector), Fcc_MAX(Vector) | Extremos: Double |
| Fcc_SUM(Vector) | Soma compensada: Double |
| Fcc_PERCENTILE(Vector, Double p) | Percentil p entre 0 e 100; interpolação linear h=(n-1)p/100 |
| Fcc_QUARTILE(Vector, Int q) | Quartil 0 a 4, equivalente ao percentil 25q |
| Fcc_COVARIANCE(Vector, Vector) | Covariância populacional: Double |
| Fcc_CORRELATION(Vector, Vector) | Correlação de Pearson: Double; ambos não constantes |
| Fcc_REGRESSION(Vector x, Vector y) | Regressão linear y=a*x+b; retorna Vector [a,b]; x não constante |
| Fcc_GEOMEAN(Vector), Fcc_HARMEAN(Vector) | Médias geométrica e harmônica; valores estritamente positivos |

Vetores bivariados devem ter o mesmo tamanho. Vetores vazios não existem nesta versão. Entradas não finitas, vetores não inicializados, domínio inválido e resultados não finitos são rejeitados com código 2. As rotinas não modificam os vetores originais; ordenações usam cópias temporárias. A soma é compensada, e médias, variâncias e regressões usam intermediários long double. O resultado final continua Double; subfluxo e arredondamento podem ocorrer. Não há garantia de precisão para dados mal condicionados ou extremos. A moda usa igualdade exata de Double.

### AKRAND — 6 funções

| Função | Contrato |
| --- | --- |
| Fcc_SEED(Int s) | Define semente; retorna Int 0 |
| Fcc_RANDOM() | Double uniforme em [0,1) |
| Fcc_RANDINT(Int a, Int b) | Int uniforme em [a,b], inclusivo, inclusive todo Int64 |
| Fcc_UNIFORM(Double a, Double b) | Double em [a,b); se iguais, retorna a |
| Fcc_NORMAL(Double media, Double desvio) | Amostra normal; desvio >=0, se zero retorna média |
| Fcc_SHUFFLE(Vector) | Novo vetor embaralhado, sem alterar original |

SplitMix64 com semente inicial 0; Fcc_SEED permite reproduzir sequências. RANDINT usa rejeição para evitar viés de módulo; SHUFFLE usa Fisher-Yates; NORMAL usa Box-Muller. Gerador para simulações, **não criptográfico**. Não use para senhas, tokens ou chaves. Sem paralelismo. Distribuições transcendentais podem variar ligeiramente entre builds; não há certificação estatística do PRNG. SHUFFLE requer vetor finito. Limites e parâmetros inválidos são rejeitados. Como nas demais funções, tipos numéricos podem sofrer conversão implícita; parâmetros Int truncam valores fracionários segundo as regras existentes.

### AKPROB — 6 funções

| Função | Contrato |
| --- | --- |
| Fcc_FACTORIAL(Int n) | Fatorial exato Int64; 0<=n<=20 |
| Fcc_COMBINATION(Int n, Int k) | C(n,k) exato Int64, 0<=k<=n; overflow rejeitado |
| Fcc_PERMUTATION(Int n, Int k) | P(n,k) exato Int64, 0<=k<=n; overflow rejeitado |
| Fcc_BINOMIAL(Int n, Int k, Double p) | P(X=k), 0<=n<=1000000, 0<=k<=n, 0<=p<=1 |
| Fcc_POISSON(Double lambda, Int k) | P(X=k), lambda>=0, 0<=k<=1000000 |
| Fcc_GAUSSIAN(Double x, Double media, Double desvio) | Densidade normal (não CDF), desvio>0 |

As probabilidades e densidades retornam Double. Binomial e Poisson usam log-gama e exponencial com intermediários long double; extremos de probabilidade zero/um e lambda zero são tratados explicitamente. Caudas muito pequenas podem arredondar para zero. Não há garantia de precisão arbitrária nem CDF, quantil de distribuição ou inferência estatística nesta versão.

## Exemplos e testes

- `examples/primos.akd`: 168 números primos até 1000.
- `examples/calculo.akd`: cálculos inteiros e ABS.
- `examples/fatorial.akd`: recursividade.
- `examples/geometria.akd`: área do círculo e volume da esfera com entrada.
- `examples/arrays.akd`: soma, média, variância populacional e desvio padrão.
- `examples/leitura.akd`: leitura do `dados.txt` incluído (execute a partir da raiz).
- `examples/integral.akd`: integração numérica pelo método de Simpson.
- `examples/matrizes.akd`: produto matricial, determinante, sistema linear e norma.
- `examples/estatistica.akd`: estatística, regressão, probabilidade binomial e RNG.
- `examples/montecarlo.akd`: estimação de pi por simulação reproduzível.
- `./testar-completo.sh`: 1695 cenários/grupos (40 originais + 1655 em Python).
- `./testar.sh`: 40 grupos, incluindo os 13 da alpha.2 e novos casos de arrays, strings, arquivos, limites, overflow e integração.

## Arquitetura e recompilação opcional

`akdlangc.cpp` contém lexer, parser, resolução de tipos e funções, emissor de
instruções x86-64 e montagem do ELF. O compilador gera instruções diretamente;
não traduz o programa akdLang para C/C++ nem chama compilador ou linker externo.
Esta versão usa um runtime nativo (`runtime.c`) com glibc/libm estaticamente
ligadas para entrada, saída, conversões e matemática de ponto flutuante.
O runtime é embutido no compilador na sua construção; cada executável recebe
esse runtime mais um segmento RX com o código akdLang gerado. Por isso cada
executável tem cerca de 1 MB, mesmo para programas pequenos.
Programas que importam uma biblioteca `.so`, usam AKREGEX, AKCRYPTO, AKDB ou
AKNET, ou leem e gravam imagens com AKPIXEL recebem a variante dinâmica do
runtime (`runtime_native.c`) e usam a glibc do sistema.

Somente para reconstruir o compilador, em um Linux x86-64 com ferramentas de
compilação instaladas (gcc, g++, libc-dev, binutils e Python 3), execute:

```sh
./build.sh
./testar.sh
```

O script constrói o runtime, extrai suas funções e bytes e gera o cabeçalho
internamente antes de compilar o compilador C++17. A implementação não depende
dessas ferramentas durante o uso normal. O runtime e o compilador usam componentes
GNU; consulte os avisos de bibliotecas em `licenses/`.

## Limitações conhecidas

- Ainda não implementados: Decimal, BigInt, redimensionamento e retorno de arrays, cálculo simbólico, orientação a objetos e tratamento de exceções.
- Float e Double são aproximações binárias, não adequadas a valores financeiros
  que exijam aritmética decimal exata; Float pode ter duplo arredondamento em
  casos extremos devido à representação interna. Não há garantia de precisão
  arbitrária ou de comportamento de ponto flutuante idêntico entre builds.
- Mudança deliberada: Int agora verifica overflow em soma, subtração, multiplicação, potência, negação e ABS, e verifica divisão/módulo por zero e INT64_MIN / -1. Erros encerram com código 2 em vez de comportamento modular ou SIGFPE. O menor Int ainda precisa ser construído por expressão. Float/Double mantêm NaN/Inf IEEE 754 por compatibilidade; use Fcc_ISFINITE e Fcc_ISNAN para verificar. Não há captura de exceções.
- Sem otimizações avançadas, depurador, sandbox, limites robustos de recursos
  ou validação exaustiva. Saída ELF não é relocável/PIE; usa endereços fixos.
- Testado no ambiente Linux x86-64 de desenvolvimento; esta versão ainda não foi testada no Ubuntu do usuário. Sem benchmarks de desempenho; as checagens têm custo.

## Suíte de QA alpha.5

Execute `./testar-completo.sh` para rodar os 864 casos/grupos anteriores e 831 novos. Python 3.9+ é necessário somente para QA. Execute `./medir-cobertura.sh` para medir compilador e runtime (GCC/GCOV necessários). Consulte `QA.md`. A meta de 80% dos branches do compilador não foi atingida; a extensão não está instrumentada.
# akade-lang
# akade-lang
