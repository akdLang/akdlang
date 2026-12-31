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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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

Exemplo e saída esperada:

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
