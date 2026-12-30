# AKSOLVER

[🇺🇸 English](../en/libraries/AKSOLVER.md) · [🇧🇷 Português (Brasil)](AKSOLVER.md) · [🇪🇸 Español](../es-ES/libraries/AKSOLVER.md) · [🇫🇷 Français](../fr-FR/libraries/AKSOLVER.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKSOLVER.md) · [🇯🇵 日本語](../ja-JP/libraries/AKSOLVER.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKSOLVER.md)

Raízes de funções e sistemas lineares e não lineares. O contrato de cada método está em [AKSOLVER.md](../../AKSOLVER.md).

[Exemplo executável](../../examples/gauss.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_LUDET(Matrix)` | Double | Calcula o determinante a partir de Fcc_LU, incluindo o sinal das permutações. |
| `Fcc_LUSOLVE(Matrix, Vector)` | Vector | Resolve Ax=b reutilizando a matriz de fatores retornada por Fcc_LU. |
| `Fcc_JACOBI(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Jacobi a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_GAUSSSEIDEL(Matrix A, Vector B, Vector X0, Double Tol, Int MaxIter)` | Vector | Resolve Ax=B por Gauss-Seidel sequencial a partir de X0. Exige tolerância positiva finita, MaxIter positivo e diagonal segura. Verifica o resíduo em Double. |
| `Fcc_LU(Matrix)` | Matrix | Fatora PA=LU com pivotamento parcial. A última coluna guarda a permutação. |
| `Fcc_RANK(Matrix)` | Int | Posto numérico com corte relativo por coluna. |
| `Fcc_RREF(Matrix)` | Matrix | Forma escalonada reduzida de matriz quadrada ou retangular. |
| `Fcc_GAUSSJORDAN(Matrix, Vector)` | Vector | Resolve Ax=b por Gauss-Jordan com pivoteamento parcial e solução única. |
| `Fcc_NEWTONSYSTEM(Str Func, Vector X0, Double Tol, Int MaxIter)` | Vector | Newton multivariável com nome literal de função Vector(Vector), Jacobiana centrada e tolerância absoluta por equação. |
| `Fcc_NEWTON(Str, Number, Number, Int)` | Double | Newton-Raphson com função Double(Double), tolerância e limite de iterações |
| `Fcc_BISECTION(Str, Number, Number, Number, Int)` | Double | Bisseção com função Double(Double), tolerância e limite de iterações |
| `Fcc_SECANT(Str, Number, Number, Number, Int)` | Double | Secante com função Double(Double), duas estimativas, tolerância e limite de iterações |
<!-- fim -->

## Exemplos resolvidos

### Fcc_LUDET

$$
\begin{gathered}PA=LU,\quad \det(A)=(-1)^s\prod_{i=1}^n U_{ii}\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ s=1,\ U_{11}=3,\ U_{22}=2\\\det(A)=-6\end{gathered}
$$

Determinante a partir de uma fatoração inalterada retornada por Fcc_LU; s é o número de trocas de linhas. A permutação ímpar dá sinal negativo. Entradas singulares ou numericamente singulares falham na fatoração; determinante fora do intervalo e fatores alterados geram erro.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_FMTFIXED(Fcc_LUDET(Fcc_LU($VT_A)), 6) \L;
    ret 0;
::EFcc
```
```output
-6.000000
```

### Fcc_LUSOLVE

$$
\begin{gathered}PA=LU,\quad Ly=Pb,\quad Ux=y\\A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ b=\begin{pmatrix}4\\11\end{pmatrix}\\x=\begin{pmatrix}1\\2\end{pmatrix},\quad Ax=b\end{gathered}
$$

Reutilize um objeto de fatoração Fcc_LU autêntico e inalterado com vetor independente finito de tamanho compatível. A matriz original é preservada internamente; a solução tem o resíduo verificado. Resíduo pequeno não garante precisão em sistemas mal condicionados.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_LUSOLVE(Fcc_LU($VT_A), $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_JACOBI

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,7/3)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Todos os novos componentes usam a iteração anterior. A deve ser quadrada (ordem 1–90) com diagonal numericamente segura; os vetores devem ter tamanho compatível. Tolerância finita positiva e limite de iterações positivo. Dominância diagonal estrita é suficiente, mas não obrigatória para convergência. Falta de convergência gera erro, não solução parcial.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_JACOBI($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_GAUSSSEIDEL

$$
\begin{gathered}x_i^{(k+1)}=\frac{b_i-\sum_{j<i}a_{ij}x_j^{(k+1)}-\sum_{j>i}a_{ij}x_j^{(k)}}{a_{ii}}\\A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\ b=(6,7)^T,\ x^{(0)}=(0,0)^T\\x^{(1)}=(3/2,11/6)^T,\quad x^{(k)}\to(1,2)^T\end{gathered}
$$

Atualiza componentes em ordem, reutilizando imediatamente os novos valores. Mesmas dimensões, requisitos da diagonal e restrições de tolerância de Jacobi. A convergência depende de A e da ordem; resíduo e variação são verificados, salvo quando um resíduo computado exatamente nulo basta.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{4,1},{1,3}};
    Vector $VT_B[2] = {6,7};
    Vector $VT_X0[2] = {0,0};
    Vector $VT_X = Fcc_GAUSSSEIDEL($VT_A, $VT_B, $VT_X0, 1e-12, 1000);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_LU

$$
\begin{gathered}PA=LU,\quad A=\begin{pmatrix}0&2\\3&4\end{pmatrix},\ P=\begin{pmatrix}0&1\\1&0\end{pmatrix}\\L=I_2,\quad U=\begin{pmatrix}3&4\\0&2\end{pmatrix},\quad p=(1,0)\\F=\begin{pmatrix}3&4&1\\0&2&0\end{pmatrix}\end{gathered}
$$

O pivotamento parcial retorna n por n+1 células (ordem 1–90). Elementos inferiores armazenam L sem a diagonal unitária; os superiores e a diagonal armazenam U; a última coluna contém índices de permutação a partir de zero. A fatoração contém metadados privados; não a edite nem reconstrua. Pivôs singulares ou inseguros geram erro.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Psh >> Fcc_LU($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[3, 4, 1], [0, 2, 0]]
```

### Fcc_RANK

$$
\begin{gathered}\operatorname{rank}(A)=\#\{\text{pivots}\}\\A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix},\quad R_2=2R_1\\\operatorname{rank}(A)=1\end{gathered}
$$

O posto numérico é o número de pivôs aceitos, não necessariamente o posto algébrico exato perto do corte relativo. Matriz finita, inclusive retangular, com até 8192 elementos. Um pivô pequeno não nulo pode ser descartado.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RANK($VT_A) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_RREF

$$
\begin{gathered}A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}\\R_2\gets R_2-2R_1\quad\Longrightarrow\quad\operatorname{rref}(A)=\begin{pmatrix}1&2&3\\0&0&0\end{pmatrix}\end{gathered}
$$

A forma escalonada reduzida preserva o formato da matriz, com pivotamento parcial e corte numérico relativo. Matrizes finitas retangulares de até 8192 elementos. Perto do corte, o posto numérico e a idempotência podem não ser confiáveis.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][3] = {{1,2,3},{2,4,6}};
    Psh >> Fcc_RREF($VT_A) \L;
    ret 0;
::EFcc
```
```output
[[1, 2, 3], [0, 0, 0]]
```

### Fcc_GAUSSJORDAN

$$
\begin{gathered}[A\mid b]=\left(\begin{array}{cc|c}0&2&4\\3&4&11\end{array}\right)\\\operatorname{rref}([A\mid b])=\left(\begin{array}{cc|c}1&0&1\\0&1&2\end{array}\right),\quad x=(1,2)^T\end{gathered}
$$

Reduz um sistema aumentado para obter sua solução única. A pode ser retangular com até 8192 elementos; b deve corresponder às linhas. Sistemas incompatíveis ou indeterminados e resultados inseguros geram erro. Resíduo pequeno, por si só, não limita o erro.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Matrix $VT_A[2][2] = {{0,2},{3,4}};
    Vector $VT_B[2] = {4,11};
    Vector $VT_X = Fcc_GAUSSJORDAN($VT_A, $VT_B);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 2.000000
```

### Fcc_NEWTONSYSTEM

$$
\begin{gathered}J(x_k)\Delta_k=-F(x_k),\quad x_{k+1}=x_k+\Delta_k\\F(x,y)=\begin{pmatrix}x^2+y^2-25\\x-y-1\end{pmatrix}\\F(4,3)=(0,0)^T,\quad x_0=(3,2)^T\end{gathered}
$$

Newton resolve um sistema linear com Jacobiana estimada numericamente (sem inversa explícita). Um nome literal identifica um callback Vector(Vector) determinístico de tamanho compatível (1–90); tolerância finita positiva e limite de iterações positivo. A partida importa; não há garantia de raiz única. Reescale equações de unidades diferentes.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Vector Fcc_SYSTEM(Vector $VT_X) ::
    Vector $VT_F[2];
    $VT_F[0] = $VT_X[0]*$VT_X[0] + $VT_X[1]*$VT_X[1] - 25;
    $VT_F[1] = $VT_X[0] - $VT_X[1] - 1;
    ret $VT_F;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X0[2] = {3,2};
    Vector $VT_X = Fcc_NEWTONSYSTEM("Fcc_SYSTEM", $VT_X0, 1e-12, 100);
    Psh >> Fcc_FMTFIXED($VT_X[0], 6) >> " " >> Fcc_FMTFIXED($VT_X[1], 6) \L;
    ret 0;
::EFcc
```
```output
4.000000 3.000000
```

### Fcc_NEWTON

$$
\begin{gathered}D_hf(x)\approx\frac{f(x+h)-f(x-h)}{2h},\quad x_{k+1}=x_k-\frac{f(x_k)}{D_hf(x_k)}\\f(x)=x^2-2,\quad x_0=1,\quad x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Newton usa derivada numérica central (distância real dos pontos representáveis) de um callback Double(Double) determinístico identificado por nome literal. Tolerância finita positiva e 1–100.000 iterações. Requer suavidade perto da raiz desejada e amostras seguras; pode falhar ou convergir para outra raiz. Resultado arredondado a seis casas decimais.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_NEWTON("Fcc_F", 1, 1e-12, 50), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_BISECTION

$$
\begin{gathered}f(a_k)f(b_k)<0,\quad m_k=a_k+(b_k-a_k)/2\\f(x)=x^2-2,\quad [a_0,b_0]=[0,2],\quad m_0=1\\{}[a_1,b_1]=[1,2],\quad m_k\to\sqrt2\approx1.414214\end{gathered}
$$

Escolhe a metade com troca de sinal a cada iteração ou retorna um zero computado exato. Callback Double(Double) por nome literal, extremos finitos ordenados, função contínua e tolerância finita positiva; limite de 1–100.000 iterações. Uma troca de sinal em descontinuidade não estabelece raiz. A implementação compara sinais sem multiplicar.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BISECTION("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```

### Fcc_SECANT

$$
\begin{gathered}x_{k+1}=x_k-f(x_k)\frac{x_k-x_{k-1}}{f(x_k)-f(x_{k-1})}\\f(x)=x^2-2,\quad x_0=0,\ x_1=2,\ x_2=1\\x_k\to\sqrt2\approx1.414214\end{gathered}
$$

Estima a inclinação a partir de dois pontos distintos, sem exigir troca de sinal. Callback Double(Double) por nome literal, partidas finitas, tolerância finita positiva e 1–100.000 iterações. Pode sair do intervalo; inclinações mal condicionadas, não convergência ou amostras inválidas geram erro.

Saída esperada:

```akdlang
CALL_LIB AKSOLVER;
CALL_LIB AKFORMAT;

Double Fcc_F(Double $VR_X) ::
    ret $VR_X * $VR_X - 2;
::EFcc

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECANT("Fcc_F", 0, 2, 1e-12, 100), 6) \L;
    ret 0;
::EFcc
```
```output
1.414214
```
