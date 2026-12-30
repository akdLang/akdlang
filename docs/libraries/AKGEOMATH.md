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
