# AKGEOMATH

[🇺🇸 English](../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](AKGEOMATH.md) · [🇪🇸 Español](../es-ES/libraries/AKGEOMATH.md) · [🇫🇷 Français](../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKGEOMATH.md)

Geometria plana e espacial. Usa Vector e Matrix da AKTRIX.

**Convenções**

- Ângulos em radianos. Pontos são Vector de 2 ou 3 coordenadas, que `POINT2` e `POINT3` criam.
- Rotação positiva é anti-horária, vista com o eixo apontando para o observador.
- Esféricas: raio, ângulo a partir de +Z e azimute a partir de +X.
- `ROTEULER` aplica rolagem em X, arfagem em Y e guinada em Z, nessa ordem.
- Quaternions são `[w, x, y, z]`.
- Um plano é `[nx, ny, nz, k]`, com normal unitária.
- `AFFINE` junta rotação e translação em uma Matrix 4x4, que `MATMUL` compõe e `TRANSFORM` aplica.

**Precisão.** `HERON` usa a forma de Kahan, estável para triângulos quase achatados. Paralelismo e coincidência são decididos com tolerância relativa de 1e-14.

**Erros.** Valores não finitos, medidas negativas, pontos alinhados, retas paralelas e polígono sem área. A borda pertence ao polígono em `INPOLYGON`.

[Exemplo executável](../../examples/libraries/akgeomath.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Graus para radianos |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radianos para graus |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Mesmo ângulo entre -PI e PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Ponto do plano |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Ponto do espaço |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distância entre pontos |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Ponto médio |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Ângulo entre dois vetores, de 0 a PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distância até a reta por A e B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distância até o segmento de A a B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plano por três pontos: normal unitária e deslocamento |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distância até o plano |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Encontro da reta com o plano |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Informa se os vetores são paralelos |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Encontro das retas AB e CD no plano |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Informa se os segmentos AB e CD se tocam |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Quantidade de encontros da reta com a circunferência ou esfera |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Encontros da reta com a circunferência ou esfera, um por linha |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Área do círculo |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Comprimento da circunferência |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Área do setor circular |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Área da elipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Área do trapézio |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Área do triângulo pelos lados |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Área do triângulo pelos vértices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Área do polígono simples, com um vértice por linha |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perímetro do polígono |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroide do polígono |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Informa se o ponto está no polígono ou na borda |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Superfície da esfera |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volume da esfera |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Superfície total do cilindro |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volume do cilindro |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Superfície total do cone |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volume do cone |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Superfície do paralelepípedo |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volume do paralelepípedo |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volume da pirâmide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volume do tetraedro |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volume do toro |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polares para cartesianas |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesianas para polares |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Esféricas para cartesianas. O ângulo polar parte do eixo z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesianas para esféricas |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cilíndricas para cartesianas |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesianas para cilíndricas |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotação do plano |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotação em torno de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotação em torno de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotação em torno de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotação em torno de um eixo |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotação Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Escala por eixo |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformação 4x4: matriz 3x3 e depois translação |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Aplica a transformação 2x2, 3x3 ou 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Quaternion [w, x, y, z] da rotação |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Produto de quaternions: primeiro Q, depois P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Gira o ponto |
<!-- fim -->

## Exemplos resolvidos

Todas as entradas devem ser finitas. Os comprimentos de um cálculo devem usar a mesma unidade; áreas e volumes são expressos no quadrado e no cubo dessa unidade, respectivamente. Os resultados são formatados com seis casas decimais; resultados não finitos geram erro.

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **Domínio e unidades:** Converte graus em radianos; qualquer ângulo finito.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DEG2RAD(180), 6) \L;
    ret 0;
::EFcc
```
```output
3.141593
```

### Fcc_RAD2DEG

$$
\begin{gathered}
\theta_{deg}=\theta_{rad}\frac{180}{\pi}\\
\pi\frac{180}{\pi}=180
\end{gathered}
$$

- **Domínio e unidades:** Converte radianos em graus; qualquer ângulo finito. O programa utiliza uma aproximação de pi em Double.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_RAD2DEG(3.141592653589793), 6) \L;
    ret 0;
::EFcc
```
```output
180.000000
```

### Fcc_WRAPANGLE

$$
\begin{gathered}
\theta'=\theta-2\pi\left\lfloor\frac{\theta+\pi}{2\pi}\right\rfloor\\
4-2\pi\approx-2.283185
\end{gathered}
$$

- **Domínio e unidades:** Retorna um ângulo equivalente no intervalo de −π (inclusive) a π (exclusive), em radianos.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_WRAPANGLE(4), 6) \L;
    ret 0;
::EFcc
```
```output
-2.283185
```

### Fcc_CIRCLEAREA

$$
\begin{gathered}
A=\pi r^2\\
A=\pi(2)^2=4\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r ≥ 0; área do disco.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CIRCLEAREA(2), 6) \L;
    ret 0;
::EFcc
```
```output
12.566371
```

### Fcc_CIRCLELENGTH

$$
\begin{gathered}
L=2\pi r\\
L=2\pi(2)=4\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r ≥ 0; comprimento da circunferência.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CIRCLELENGTH(2), 6) \L;
    ret 0;
::EFcc
```
```output
12.566371
```

### Fcc_SECTORAREA

$$
\begin{gathered}
A=\frac{r^2\theta}{2}\\
A=\frac{2^2\cdot1}{2}=2
\end{gathered}
$$

- **Domínio e unidades:** Raio r ≥ 0 e ângulo θ entre 0 e 2π inclusive, em radianos.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SECTORAREA(2, 1), 6) \L;
    ret 0;
::EFcc
```
```output
2.000000
```

### Fcc_ELLIPSEAREA

$$
\begin{gathered}
A=\pi ab\\
A=\pi\cdot2\cdot3=6\pi
\end{gathered}
$$

- **Domínio e unidades:** Semieixos a e b ≥ 0.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ELLIPSEAREA(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
18.849556
```

### Fcc_TRAPAREA

$$
\begin{gathered}
A=\frac{(a+b)h}{2}\\
A=\frac{(5+3)4}{2}=16
\end{gathered}
$$

- **Domínio e unidades:** Bases paralelas a e b e altura perpendicular h, todas não negativas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRAPAREA(5, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
16.000000
```

### Fcc_HERON

$$
\begin{gathered}
s=\frac{a+b+c}{2},\quad A=\sqrt{s(s-a)(s-b)(s-c)}\\
s=6,\quad A=\sqrt{6\cdot3\cdot2\cdot1}=6
\end{gathered}
$$

- **Domínio e unidades:** Lados a, b e c não negativos que satisfazem as desigualdades triangulares, admitindo igualdade. A implementação usa a reformulação de Kahan da fórmula de Heron; um triângulo degenerado tem área zero.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_HERON(3, 4, 5), 6) \L;
    ret 0;
::EFcc
```
```output
6.000000
```

### Fcc_SPHEREAREA

$$
\begin{gathered}
A=4\pi r^2\\
A=4\pi\cdot2^2=16\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r ≥ 0; área total da superfície esférica.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SPHEREAREA(2), 6) \L;
    ret 0;
::EFcc
```
```output
50.265482
```

### Fcc_SPHEREVOLUME

$$
\begin{gathered}
V=\frac{4\pi r^3}{3}\\
V=\frac{4\pi\cdot2^3}{3}=\frac{32\pi}{3}
\end{gathered}
$$

- **Domínio e unidades:** Raio r ≥ 0; volume interno.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SPHEREVOLUME(2), 6) \L;
    ret 0;
::EFcc
```
```output
33.510322
```

### Fcc_CYLINDERAREA

$$
\begin{gathered}
A=2\pi r(r+h)\\
A=2\pi\cdot2(2+3)=20\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r e altura h ≥ 0; inclui as duas bases circulares.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CYLINDERAREA(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
62.831853
```

### Fcc_CYLINDERVOLUME

$$
\begin{gathered}
V=\pi r^2h\\
V=\pi\cdot2^2\cdot3=12\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r e altura h ≥ 0.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CYLINDERVOLUME(2, 3), 6) \L;
    ret 0;
::EFcc
```
```output
37.699112
```

### Fcc_CONEAREA

$$
\begin{gathered}
A=\pi r(r+\sqrt{r^2+h^2})\\
A=3\pi(3+5)=24\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r e altura perpendicular h ≥ 0; área total incluindo a base. A geratriz é √(r²+h²).

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CONEAREA(3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
75.398224
```

### Fcc_CONEVOLUME

$$
\begin{gathered}
V=\frac{\pi r^2 h}{3}\\
V=\frac{\pi\cdot3^2\cdot4}{3}=12\pi
\end{gathered}
$$

- **Domínio e unidades:** Raio r e altura perpendicular h ≥ 0.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_CONEVOLUME(3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
37.699112
```

### Fcc_BOXAREA

$$
\begin{gathered}
A=2(ab+bc+ac)\\
A=2(6+12+8)=52
\end{gathered}
$$

- **Domínio e unidades:** Paralelepípedo retângulo com arestas a, b e c ≥ 0; todas as seis faces.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BOXAREA(2, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
52.000000
```

### Fcc_BOXVOLUME

$$
\begin{gathered}
V=abc\\
V=2\cdot3\cdot4=24
\end{gathered}
$$

- **Domínio e unidades:** Paralelepípedo retângulo com arestas a, b e c ≥ 0.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_BOXVOLUME(2, 3, 4), 6) \L;
    ret 0;
::EFcc
```
```output
24.000000
```

### Fcc_PYRAMIDVOLUME

$$
\begin{gathered}
V=\frac{Bh}{3}\\
V=\frac{12\cdot5}{3}=20
\end{gathered}
$$

- **Domínio e unidades:** Área da base B e altura perpendicular h ≥ 0; B já está em unidades quadradas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_PYRAMIDVOLUME(12, 5), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
```

### Fcc_TORUSVOLUME

$$
\begin{gathered}
V=2\pi^2 Rr^2\\
V=2\pi^2\cdot3\cdot1^2=6\pi^2
\end{gathered}
$$

- **Domínio e unidades:** Raio maior R e raio do tubo r, com 0 ≤ r ≤ R.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TORUSVOLUME(3, 1), 6) \L;
    ret 0;
::EFcc
```
```output
59.217626
```

### Fcc_POINT2

$$
P=(x,y),\quad P(2,3)=(2,3)
$$

- **Domínio e unidades:** Duas coordenadas cartesianas na mesma unidade de comprimento; retorna um vetor de duas componentes.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POINT2(2, 3);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 3.000000
```

### Fcc_POINT3

$$
P=(x,y,z),\quad P(2,3,4)=(2,3,4)
$$

- **Domínio e unidades:** Três coordenadas cartesianas na mesma unidade de comprimento; retorna um vetor de três componentes.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POINT3(2, 3, 4);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 3.000000 4.000000
```

### Fcc_DISTANCE

$$
\begin{gathered}d(A,B)=\|B-A\|_2\\d((1,2),(4,6))=\sqrt{3^2+4^2}=5\end{gathered}
$$

- **Domínio e unidades:** Os pontos devem ter a mesma dimensão (2 ou 3); pontos idênticos resultam em zero. Retorna um comprimento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_DISTANCE(Fcc_POINT2(1, 2), Fcc_POINT2(4, 6)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_MIDPOINT

$$
\begin{gathered}M=\frac{A+B}{2}\\M=\frac{(1,2)+(5,6)}{2}=(3,4)\end{gathered}
$$

- **Domínio e unidades:** Os pontos devem ter a mesma dimensão (2 ou 3); o resultado usa as unidades originais das coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_MIDPOINT(Fcc_POINT2(1, 2), Fcc_POINT2(5, 6));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 4.000000
```

### Fcc_ANGLEBETWEEN

$$
\begin{gathered}\theta=2\operatorname{atan2}(\|\hat u-\hat v\|,\|\hat u+\hat v\|),\quad \hat u=\frac{u}{\|u\|},\quad\hat v=\frac{v}{\|v\|}\\u=(1,0),\ v=(0,1)\Rightarrow\theta=\frac{\pi}{2}\end{gathered}
$$

- **Domínio e unidades:** Vetores não nulos de mesma dimensão (2 ou 3); o ângulo está em radianos, de 0 a π. A fórmula usa direções normalizadas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_ANGLEBETWEEN(Fcc_POINT2(1, 0), Fcc_POINT2(0, 1)), 6) \L;
    ret 0;
::EFcc
```
```output
1.570796
```

### Fcc_LINEDIST

$$
\begin{gathered}d(P,AB)=\frac{\|(P-A)\times(B-A)\|}{\|B-A\|}\\P=(2,3,0),\ A=(0,0,0),\ B=(4,0,0)\Rightarrow d=3\end{gathered}
$$

- **Domínio e unidades:** Pontos de mesma dimensão (2 ou 3); A e B devem ser distintos. Distância à reta infinita, não ao segmento. Em 2D, use coordenadas z nulas na fórmula.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_LINEDIST(Fcc_POINT3(2, 3, 0), Fcc_POINT3(0, 0, 0), Fcc_POINT3(4, 0, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_SEGMENTDIST

$$
\begin{gathered}u=B-A,\quad t=\min(1,\max(0,\frac{(P-A)\cdot u}{u\cdot u})),\quad d=\|P-(A+tu)\|\\P=(5,3),\ A=(0,0),\ B=(1,0)\Rightarrow t=1,\ d=5\end{gathered}
$$

- **Domínio e unidades:** Pontos de mesma dimensão (2 ou 3). Se A=B, use t=0 e retorne a distância até A. A projeção é restringida ao segmento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SEGMENTDIST(Fcc_POINT2(5, 3), Fcc_POINT2(0, 0), Fcc_POINT2(1, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
5.000000
```

### Fcc_PLANE

$$
\begin{gathered}u=(B-A)\times(C-A),\quad n=\frac{u}{\|u\|},\quad k=n\cdot A\\A=(0,0,2),\ B=(1,0,2),\ C=(0,1,2)\Rightarrow(n,k)=(0,0,1,2)\end{gathered}
$$

- **Domínio e unidades:** Três pontos 3D não colineares. Direções quase colineares são rejeitadas com limiar relativo de 1e-14. Retorna a normal unitária e o termo independente de n·x=k; esse termo tem unidade de comprimento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.000000 0.000000 1.000000 2.000000
```

### Fcc_PLANEDIST

$$
\begin{gathered}d(P,\Pi)=\frac{|n\cdot P-k|}{\|n\|}\\n=(0,0,1),\ k=2,\ P=(1,1,5)\Rightarrow d=3\end{gathered}
$$

- **Domínio e unidades:** Um ponto 3D e um vetor de plano de quatro componentes com normal não nula. Retorna a distância perpendicular sem sinal; normalizar n e k preserva o plano.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_PLANEDIST(Fcc_POINT3(1, 1, 5), Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2))), 6) \L;
    ret 0;
::EFcc
```
```output
3.000000
```

### Fcc_LINEPLANE

$$
\begin{gathered}u=B-A,\quad X=A+\frac{k-n\cdot A}{n\cdot u}u\\A=(1,1,0),\ B=(1,1,4),\ n=(0,0,1),\ k=2\Rightarrow X=(1,1,2)\end{gathered}
$$

- **Domínio e unidades:** Dois pontos 3D distintos e um plano com normal não nula. A reta não pode ser paralela ao plano; o valor absoluto do produto escalar das direções normalizadas deve ser pelo menos 1e-14. Retorna a interseção da reta infinita.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_LINEPLANE(Fcc_POINT3(1, 1, 0), Fcc_POINT3(1, 1, 4), Fcc_PLANE(Fcc_POINT3(0, 0, 2), Fcc_POINT3(1, 0, 2), Fcc_POINT3(0, 1, 2)));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.000000 2.000000
```

### Fcc_PARALLEL

$$
\begin{gathered}\|\hat u\times\hat v\|<10^{-14},\quad \hat u=u/\|u\|,\ \hat v=v/\|v\|\\u=(2,0,0),\ v=(-3,0,0)\Rightarrow0<10^{-14}\end{gathered}
$$

- **Domínio e unidades:** Vetores não nulos de mesma dimensão (2 ou 3); direções opostas também são paralelas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    IF Fcc_PARALLEL(Fcc_POINT3(2, 0, 0), Fcc_POINT3(-3, 0, 0)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_LINECROSS

$$
\begin{gathered}u=B-A,\ v=D-C,\quad X=A+\frac{\det(C-A,v)}{\det(u,v)}u\\A=(0,0),\ B=(4,4),\ C=(0,4),\ D=(4,0)\Rightarrow X=(2,2)\end{gathered}
$$

- **Domínio e unidades:** Quatro pontos 2D definem duas retas infinitas; cada par deve ser distinto. Direções paralelas ou quase paralelas (módulo do determinante normalizado inferior a 1e-14) são rejeitadas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_LINECROSS(Fcc_POINT2(0, 0), Fcc_POINT2(4, 4), Fcc_POINT2(0, 4), Fcc_POINT2(4, 0));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 2.000000
```

### Fcc_SEGMENTCROSS

$$
\begin{gathered}o(P,Q,R)=\det(Q-P,R-P)\\o(A,B,C)o(A,B,D)<0,\quad o(C,D,A)o(C,D,B)<0\\A=(0,0),\ B=(4,4),\ C=(0,4),\ D=(4,0)\\o(A,B,C)o(A,B,D)=-256,\quad o(C,D,A)o(C,D,B)=-256\end{gathered}
$$

- **Domínio e unidades:** Quatro pontos 2D; sinais opostos das orientações identificam uma interseção própria. Sobreposição colinear e contato pelas extremidades também contam, verificando se um ponto colinear pertence ao outro segmento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    IF Fcc_SEGMENTCROSS(Fcc_POINT2(0, 0), Fcc_POINT2(4, 4), Fcc_POINT2(0, 4), Fcc_POINT2(4, 0)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_CIRCLEHITS

$$
\begin{gathered}h=\frac{\|(O-A)\times(B-A)\|}{\|B-A\|},\quad N=\begin{cases}0&h>r\\1&h=r\\2&h<r\end{cases}\\O=(0,0,0),\ A=(-3,0,0),\ B=(3,0,0),\ r=2\Rightarrow h=0,\ N=2\end{gathered}
$$

- **Domínio e unidades:** Pontos de mesma dimensão (2 ou 3), extremos distintos da reta e raio ≥ 0. Conta interseções da reta infinita com a circunferência ou superfície esférica; a tangência está sujeita ao arredondamento de ponto flutuante.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_CIRCLEHITS(Fcc_POINT3(-3, 0, 0), Fcc_POINT3(3, 0, 0), Fcc_POINT3(0, 0, 0), 2) \L;
    ret 0;
::EFcc
```
```output
2
```

### Fcc_LINECIRCLE

$$
\begin{gathered}u=(B-A)/\|B-A\|,\quad c=(O-A)\cdot u,\quad h=\|(O-A)\times u\|\\X_{\pm}=A+(c\pm\sqrt{r^2-h^2})u\\A=(-3,0,0),\ B=(3,0,0),\ O=(0,0,0),\ r=2\\X_-=(-2,0,0),\quad X_+=(2,0,0)\end{gathered}
$$

- **Domínio e unidades:** Mesmo domínio de CIRCLEHITS. Retorna uma linha na tangência ou duas linhas ordenadas no sentido de A para B; sem interseção, gera erro.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_R[1][1];
    $VT_R = Fcc_LINECIRCLE(Fcc_POINT3(-3, 0, 0), Fcc_POINT3(3, 0, 0), Fcc_POINT3(0, 0, 0), 2);
    Psh >> Fcc_FMTFIXED($VT_R[0][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[0][2], 6) \L;
    Psh >> Fcc_FMTFIXED($VT_R[1][0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][1], 6) >> " " >> Fcc_FMTFIXED($VT_R[1][2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 0.000000 0.000000
2.000000 0.000000 0.000000
```

### Fcc_TRIANGLEAREA

$$
\begin{gathered}S=\tfrac12\|(B-A)\times(C-A)\|\\A=(0,0,0),\ B=(4,0,0),\ C=(0,3,0)\Rightarrow S=\tfrac12(12)=6\end{gathered}
$$

- **Domínio e unidades:** Três pontos de mesma dimensão (2 ou 3); pontos colineares resultam em zero. Resultado em unidades quadradas de comprimento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TRIANGLEAREA(Fcc_POINT3(0, 0, 0), Fcc_POINT3(4, 0, 0), Fcc_POINT3(0, 3, 0)), 6) \L;
    ret 0;
::EFcc
```
```output
6.000000
```

### Fcc_POLYGONAREA

$$
\begin{gathered}S=\frac12\left|\sum_{i=1}^{n}(x_i y_{i+1}-x_{i+1}y_i)\right|,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow S=12\end{gathered}
$$

- **Domínio e unidades:** Polígono plano simples com pelo menos três vértices ordenados, um por linha da matriz, duas colunas. Retorna área sem sinal; soma algébrica nula resulta em zero.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Psh >> Fcc_FMTFIXED(Fcc_POLYGONAREA($VT_P), 6) \L;
    ret 0;
::EFcc
```
```output
12.000000
```

### Fcc_POLYGONLENGTH

$$
\begin{gathered}L=\sum_{i=1}^{n}\|P_{i+1}-P_i\|,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow L=4+3+4+3=14\end{gathered}
$$

- **Domínio e unidades:** Mesmo formato de matriz de POLYGONAREA. Inclui o lado de fechamento, do último vértice ao primeiro; resultado em unidade de comprimento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Psh >> Fcc_FMTFIXED(Fcc_POLYGONLENGTH($VT_P), 6) \L;
    ret 0;
::EFcc
```
```output
14.000000
```

### Fcc_POLYGONCENTER

$$
\begin{gathered}q_i=x_i y_{i+1}-x_{i+1}y_i,\quad S_s=\tfrac12\sum_i q_i\\C=\frac{1}{6S_s}\sum_i(P_i+P_{i+1})q_i,\quad P_{n+1}=P_1\\P=((0,0),(4,0),(4,3),(0,3))\Rightarrow S_s=12,\ C=(2,1.5)\end{gathered}
$$

- **Domínio e unidades:** Polígono simples com área algébrica não nula, mesmo formato de matriz de POLYGONAREA. Retorna o centroide da área, não a média aritmética dos vértices.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    Vector $VT_R[1];
    $VT_R = Fcc_POLYGONCENTER($VT_P);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 1.500000
```

### Fcc_INPOLYGON

$$
\begin{gathered}P\in\Omega\iff P\in\partial\Omega\ \lor\ N_{\mathrm{ray}}(P)\equiv1\pmod2\\\Omega=[0,4]\times[0,3],\quad P=(2,1),\quad N_{\mathrm{ray}}=1\end{gathered}
$$

- **Domínio e unidades:** Polígono simples e um ponto 2D. Pontos da borda contam como internos; caso contrário, conte cruzamentos do raio horizontal pela regra semiaberta (um extremo estritamente acima do raio, o outro nele ou abaixo). Paridade ímpar indica interior.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Matrix $VT_P[4][2] = {{0,0},{4,0},{4,3},{0,3}};
    IF Fcc_INPOLYGON($VT_P, Fcc_POINT2(2, 1)) ::
        Psh >> 1 \L;
    ::EIF

    ret 0;
::EFcc
```
```output
1
```

### Fcc_TETRAVOLUME

$$
\begin{gathered}V=\frac{|(B-A)\cdot((C-A)\times(D-A))|}{6}\\A=(0,0,0),\ B=(2,0,0),\ C=(0,3,0),\ D=(0,0,4)\Rightarrow V=4\end{gathered}
$$

- **Domínio e unidades:** Quatro pontos 3D; pontos coplanares resultam em zero. Retorna volume sem sinal em unidades cúbicas de comprimento.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_TETRAVOLUME(Fcc_POINT3(0, 0, 0), Fcc_POINT3(2, 0, 0), Fcc_POINT3(0, 3, 0), Fcc_POINT3(0, 0, 4)), 6) \L;
    ret 0;
::EFcc
```
```output
4.000000
```

### Fcc_POLAR2CART

$$
\begin{gathered}x=r\cos\theta,\quad y=r\sin\theta\\r=2,\ \theta=\pi/3\Rightarrow(x,y)=(1,\sqrt3)\end{gathered}
$$

- **Domínio e unidades:** Raio convencional r ≥ 0; ângulos em radianos a partir de +X. A implementação não rejeita raios negativos.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_POLAR2CART(2, 1.0471975511965976);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.732051
```

### Fcc_CART2POLAR

$$
\begin{gathered}r=\sqrt{x^2+y^2},\quad\theta=\operatorname{atan2}(y,x)\\(x,y)=(3,4)\Rightarrow(r,\theta)=(5,\operatorname{atan2}(4,3))\end{gathered}
$$

- **Domínio e unidades:** Retorna raio e azimute em radianos por atan2. Na origem, o azimute é matematicamente indefinido; a implementação usa a convenção de ponto flutuante de atan2.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2POLAR(3, 4);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000 0.927295
```

### Fcc_SPHERE2CART

$$
\begin{gathered}(x,y,z)=(r\sin\phi\cos\theta,r\sin\phi\sin\theta,r\cos\phi)\\r=2,\ \phi=\theta=\pi/3\Rightarrow(x,y,z)=(\sqrt3/2,3/2,1)\end{gathered}
$$

- **Domínio e unidades:** Convencionalmente r ≥ 0, ângulo polar φ a partir de +Z em [0,π], azimute θ a partir de +X; ângulos em radianos. A função avalia as fórmulas sem impor essas restrições de faixa.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_SPHERE2CART(2, 1.0471975511965976, 1.0471975511965976);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
0.866025 1.500000 1.000000
```

### Fcc_CART2SPHERE

$$
\begin{gathered}\rho=\sqrt{x^2+y^2},\quad r=\sqrt{\rho^2+z^2}\\\phi=\operatorname{atan2}(\rho,z),\quad\theta=\operatorname{atan2}(y,x)\\(x,y,z)=(3,4,12)\Rightarrow(r,\phi,\theta)=(13,\operatorname{atan2}(5,12),\operatorname{atan2}(4,3))\end{gathered}
$$

- **Domínio e unidades:** Retorna raio, ângulo polar a partir de +Z e azimute a partir de +X, ambos em radianos. O azimute no eixo Z e ambos os ângulos na origem não são matematicamente únicos; atan2 determina os valores retornados.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2SPHERE(3, 4, 12);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
13.000000 0.394791 0.927295
```

### Fcc_CYL2CART

$$
\begin{gathered}(x,y,z)=(r\cos\theta,r\sin\theta,z)\\r=2,\ \theta=\pi/3,\ z=5\Rightarrow(x,y,z)=(1,\sqrt3,5)\end{gathered}
$$

- **Domínio e unidades:** Raio convencional r ≥ 0; ângulos em radianos a partir de +X. A implementação não rejeita raios negativos. A altura z não muda.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CYL2CART(2, 1.0471975511965976, 5);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 1.732051 5.000000
```

### Fcc_CART2CYL

$$
\begin{gathered}(r,\theta,z)=(\sqrt{x^2+y^2},\operatorname{atan2}(y,x),z)\\(x,y,z)=(3,4,5)\Rightarrow(r,\theta,z)=(5,\operatorname{atan2}(4,3),5)\end{gathered}
$$

- **Domínio e unidades:** Retorna raio, azimute em radianos e altura inalterada. Quando x=y=0, o azimute é matematicamente indefinido; atan2 o determina.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_CART2CYL(3, 4, 5);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
5.000000 0.927295 5.000000
```

### Fcc_ROT2

$$
\begin{gathered}R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\\R(\pi/2)(2,3)^T=(-3,2)^T\end{gathered}
$$

- **Domínio e unidades:** Ângulo em radianos; rotação ativa pela regra da mão direita. O exemplo aplica a matriz retornada a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROT2(Fcc_DEG2RAD(90)), Fcc_POINT2(2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) \L;
    ret 0;
::EFcc
```
```output
-3.000000 2.000000
```

### Fcc_ROTX

$$
\begin{gathered}R_x(\theta)=\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}\\R_x(\pi/2)(1,2,3)^T=(1,-3,2)^T\end{gathered}
$$

- **Domínio e unidades:** Ângulo em radianos; rotação ativa pela regra da mão direita. O exemplo aplica a matriz retornada a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTX(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
1.000000 -3.000000 2.000000
```

### Fcc_ROTY

$$
\begin{gathered}R_y(\theta)=\begin{pmatrix}\cos\theta&0&\sin\theta\\0&1&0\\-\sin\theta&0&\cos\theta\end{pmatrix}\\R_y(\pi/2)(1,2,3)^T=(3,2,-1)^T\end{gathered}
$$

- **Domínio e unidades:** Ângulo em radianos; rotação ativa pela regra da mão direita. O exemplo aplica a matriz retornada a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTY(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 2.000000 -1.000000
```

### Fcc_ROTZ

$$
\begin{gathered}R_z(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}\\R_z(\pi/2)(1,2,3)^T=(-2,1,3)^T\end{gathered}
$$

- **Domínio e unidades:** Ângulo em radianos; rotação ativa pela regra da mão direita. O exemplo aplica a matriz retornada a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTZ(Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```

### Fcc_ROTAXIS

$$
\begin{gathered}\hat u=u/\|u\|,\quad R=I\cos\theta+(1-\cos\theta)\hat u\hat u^T+[\hat u]_\times\sin\theta\\{}[\hat u]_\times v=\hat u\times v\\u=(0,0,2),\ \theta=\pi/2,\ v=(1,2,3)\Rightarrow Rv=(-2,1,3)\end{gathered}
$$

- **Domínio e unidades:** Eixo 3D não nulo, normalizado internamente, e ângulo em radianos. O exemplo aplica a matriz de rotação a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```

### Fcc_ROTEULER

$$
\begin{gathered}R=R_z(\psi)R_y(\theta)R_x(\phi)\\\psi=\theta=\phi=\pi/2,\ v=(1,2,3)^T\Rightarrow Rv=(3,2,-1)^T\end{gathered}
$$

- **Domínio e unidades:** Os argumentos são guinada ψ, arfagem θ e rolagem φ, em radianos. Rotações ativas são aplicadas em X, depois Y, depois Z; a matriz retornada é aplicada a um ponto.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_ROTEULER(Fcc_DEG2RAD(90), Fcc_DEG2RAD(90), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
3.000000 2.000000 -1.000000
```

### Fcc_SCALEMATRIX

$$
\begin{gathered}S=\operatorname{diag}(s_x,s_y,s_z)\\S=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T\Rightarrow Sv=(2,6,12)^T\end{gathered}
$$

- **Domínio e unidades:** Três fatores de escala finitos e adimensionais; zero colapsa um eixo e valores negativos o refletem. O exemplo aplica a matriz retornada.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 6.000000 12.000000
```

### Fcc_AFFINE

$$
\begin{gathered}H=\begin{pmatrix}R&t\\0&1\end{pmatrix},\quad H\binom{v}{1}=\binom{Rv+t}{1}\\R=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T,\ t=(5,6,7)^T\\Rv+t=(7,12,19)^T\end{gathered}
$$

- **Domínio e unidades:** Requer matriz 3×3 e vetor de translação de três componentes; retorna matriz homogênea 4×4. A transformação linear precede a translação.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_AFFINE(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(5, 6, 7)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
7.000000 12.000000 19.000000
```

### Fcc_TRANSFORM

$$
\begin{gathered}v'=Mv\quad(M\in\mathbb R^{n\times n},\ n=2,3)\\(w_1,w_2,w_3,w_4)^T=H(v_1,v_2,v_3,1)^T,\quad v'=(w_1,w_2,w_3)^T/w_4\\M=\operatorname{diag}(2,3,4),\ v=(1,2,3)^T\Rightarrow v'=(2,6,12)^T\end{gathered}
$$

- **Domínio e unidades:** Matriz 2×2 ou 3×3 com vetor de dimensão correspondente, ou 4×4 com ponto 3D. Neste último caso, divide pela quarta componente homogênea; zero gera erro.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_TRANSFORM(Fcc_SCALEMATRIX(2, 3, 4), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
2.000000 6.000000 12.000000
```

### Fcc_QUATAXIS

$$
\begin{gathered}\hat u=u/\|u\|,\quad q=(\cos(\theta/2),\hat u\sin(\theta/2))\\u=(0,0,2),\ \theta=\pi/2\Rightarrow q=(\sqrt2/2,0,0,\sqrt2/2)\end{gathered}
$$

- **Domínio e unidades:** Eixo 3D não nulo, normalizado internamente, e ângulo em radianos. Retorna um quatérnio unitário na ordem [w,x,y,z].

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_QUATAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
0.707107 0.000000 0.000000 0.707107
```

### Fcc_QUATMUL

$$
\begin{gathered}p=(a,u),\ q=(b,v),\quad pq=(ab-u\cdot v,av+bu+u\times v)\\p=(1,2,3,4),\ q=(5,6,7,8)\Rightarrow pq=(-60,12,30,24)\end{gathered}
$$

- **Domínio e unidades:** Dois quatérnios de quatro componentes [w,x,y,z]; produto de Hamilton, não multiplicação componente a componente. Para rotações unitárias, Q atua antes de P; a função não normaliza os operandos.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_P[4] = {1,2,3,4};
    Vector $VT_Q[4] = {5,6,7,8};
    Vector $VT_R[1];
    $VT_R = Fcc_QUATMUL($VT_P, $VT_Q);
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) >> " " >> Fcc_FMTFIXED($VT_R[3], 6) \L;
    ret 0;
::EFcc
```
```output
-60.000000 12.000000 30.000000 24.000000
```

### Fcc_QUATROTATE

$$
\begin{gathered}\hat q=q/\|q\|,\quad (0,v')=\hat q(0,v)\hat q^*\\q=(\sqrt2/2,0,0,\sqrt2/2),\ v=(1,2,3)\Rightarrow v'=(-2,1,3)\end{gathered}
$$

- **Domínio e unidades:** Quatérnio não nulo de quatro componentes, normalizado internamente, e ponto 3D. O conjugado q* troca o sinal da parte vetorial; o resultado conserva as unidades das coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKGEOMATH;
CALL_LIB AKFORMAT;
CALL_LIB AKTRIX;

Int Fcc_MAIN() ::
    Vector $VT_R[1];
    $VT_R = Fcc_QUATROTATE(Fcc_QUATAXIS(Fcc_POINT3(0, 0, 2), Fcc_DEG2RAD(90)), Fcc_POINT3(1, 2, 3));
    Psh >> Fcc_FMTFIXED($VT_R[0], 6) >> " " >> Fcc_FMTFIXED($VT_R[1], 6) >> " " >> Fcc_FMTFIXED($VT_R[2], 6) \L;
    ret 0;
::EFcc
```
```output
-2.000000 1.000000 3.000000
```
