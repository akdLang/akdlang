# AKGEOMATH

[🇺🇸 English](../../en/libraries/AKGEOMATH.md) · [🇧🇷 Português (Brasil)](../../libraries/AKGEOMATH.md) · [🇪🇸 Español](AKGEOMATH.md) · [🇫🇷 Français](../../fr-FR/libraries/AKGEOMATH.md) · [🇩🇪 Deutsch](../../de-DE/libraries/AKGEOMATH.md) · [🇯🇵 日本語](../../ja-JP/libraries/AKGEOMATH.md) · [🇨🇳 简体中文](../../zh-CN/libraries/AKGEOMATH.md)

Geometría plana y espacial. Utiliza Vector y Matrix de AKTRIX.

**Convenciones**

- Ángulos en radianes. Los puntos son Vector de 2 o 3 coordenadas, creados por `POINT2` y `POINT3`.
- La rotación positiva es antihoraria, vista con el eje apuntando hacia el observador.
- Esféricas: radio, ángulo a partir de +Z y azimut a partir de +X.
- `ROTEULER` aplica alabeo en X, cabeceo en Y y guiñada en Z, en ese orden.
- Los cuaterniones son `[w, x, y, z]`.
- Un plano es `[nx, ny, nz, k]`, con normal unitaria.
- `AFFINE` une rotación y traslación en una Matrix 4x4, que `MATMUL` compone y `TRANSFORM` aplica.

**Precisión.** `HERON` utiliza la forma de Kahan, estable para triángulos casi planos. El paralelismo y la coincidencia se deciden con tolerancia relativa de 1e-14.

**Errores.** Valores no finitos, medidas negativas, puntos alineados, rectas paralelas y polígono sin área. El borde pertenece al polígono en `INPOLYGON`.

[Ejemplo ejecutable](../../../examples/libraries/akgeomath.akdl) · [Todas las bibliotecas](../libraries.md)

## Funciones

<!-- funcoes -->
| Función | Devuelve | Descripción |
|---|---|---|
| `Fcc_DEG2RAD(Double Graus)` | Double | Grados a radianes |
| `Fcc_RAD2DEG(Double Radianos)` | Double | Radianes a grados |
| `Fcc_WRAPANGLE(Double Angulo)` | Double | Mismo ángulo entre -PI y PI |
| `Fcc_POINT2(Double X, Double Y)` | Vector | Punto del plano |
| `Fcc_POINT3(Double X, Double Y, Double Z)` | Vector | Punto del espacio |
| `Fcc_DISTANCE(Vector A, Vector B)` | Double | Distancia entre puntos |
| `Fcc_MIDPOINT(Vector A, Vector B)` | Vector | Punto medio |
| `Fcc_ANGLEBETWEEN(Vector U, Vector V)` | Double | Ángulo entre dos vectores, de 0 a PI |
| `Fcc_LINEDIST(Vector Ponto, Vector A, Vector B)` | Double | Distancia a la recta por A y B |
| `Fcc_SEGMENTDIST(Vector Ponto, Vector A, Vector B)` | Double | Distancia al segmento de A a B |
| `Fcc_PLANE(Vector A, Vector B, Vector C)` | Vector | Plano por tres puntos: normal unitaria y desplazamiento |
| `Fcc_PLANEDIST(Vector Ponto, Vector Plano)` | Double | Distancia al plano |
| `Fcc_LINEPLANE(Vector A, Vector B, Vector Plano)` | Vector | Intersección de la recta con el plano |
| `Fcc_PARALLEL(Vector U, Vector V)` | Bool | Indica si los vectores son paralelos |
| `Fcc_LINECROSS(Vector A, Vector B, Vector C, Vector D)` | Vector | Intersección de las rectas AB y CD en el plano |
| `Fcc_SEGMENTCROSS(Vector A, Vector B, Vector C, Vector D)` | Bool | Indica si los segmentos AB y CD se tocan |
| `Fcc_CIRCLEHITS(Vector A, Vector B, Vector Centro, Double Raio)` | Int | Número de intersecciones de la recta con la circunferencia o la esfera |
| `Fcc_LINECIRCLE(Vector A, Vector B, Vector Centro, Double Raio)` | Matrix | Intersecciones de la recta con la circunferencia o la esfera, una por fila |
| `Fcc_CIRCLEAREA(Double Raio)` | Double | Área del círculo |
| `Fcc_CIRCLELENGTH(Double Raio)` | Double | Longitud de la circunferencia |
| `Fcc_SECTORAREA(Double Raio, Double Angulo)` | Double | Área del sector circular |
| `Fcc_ELLIPSEAREA(Double SemieixoA, Double SemieixoB)` | Double | Área de la elipse |
| `Fcc_TRAPAREA(Double BaseMaior, Double BaseMenor, Double Altura)` | Double | Área del trapecio |
| `Fcc_HERON(Double A, Double B, Double C)` | Double | Área del triángulo por los lados |
| `Fcc_TRIANGLEAREA(Vector A, Vector B, Vector C)` | Double | Área del triángulo por los vértices |
| `Fcc_POLYGONAREA(Matrix Vertices)` | Double | Área del polígono simple, con un vértice por fila |
| `Fcc_POLYGONLENGTH(Matrix Vertices)` | Double | Perímetro del polígono |
| `Fcc_POLYGONCENTER(Matrix Vertices)` | Vector | Centroide del polígono |
| `Fcc_INPOLYGON(Matrix Vertices, Vector Ponto)` | Bool | Indica si el punto está en el polígono o en el borde |
| `Fcc_SPHEREAREA(Double Raio)` | Double | Superficie de la esfera |
| `Fcc_SPHEREVOLUME(Double Raio)` | Double | Volumen de la esfera |
| `Fcc_CYLINDERAREA(Double Raio, Double Altura)` | Double | Superficie total del cilindro |
| `Fcc_CYLINDERVOLUME(Double Raio, Double Altura)` | Double | Volumen del cilindro |
| `Fcc_CONEAREA(Double Raio, Double Altura)` | Double | Superficie total del cono |
| `Fcc_CONEVOLUME(Double Raio, Double Altura)` | Double | Volumen del cono |
| `Fcc_BOXAREA(Double A, Double B, Double C)` | Double | Superficie del paralelepípedo |
| `Fcc_BOXVOLUME(Double A, Double B, Double C)` | Double | Volumen del paralelepípedo |
| `Fcc_PYRAMIDVOLUME(Double AreaBase, Double Altura)` | Double | Volumen de la pirámide |
| `Fcc_TETRAVOLUME(Vector A, Vector B, Vector C, Vector D)` | Double | Volumen del tetraedro |
| `Fcc_TORUSVOLUME(Double RaioMaior, Double RaioTubo)` | Double | Volumen del toro |
| `Fcc_POLAR2CART(Double R, Double Teta)` | Vector | Polares a cartesianas |
| `Fcc_CART2POLAR(Double X, Double Y)` | Vector | Cartesianas a polares |
| `Fcc_SPHERE2CART(Double R, Double Polar, Double Azimute)` | Vector | Esféricas a cartesianas. El ángulo polar parte del eje z |
| `Fcc_CART2SPHERE(Double X, Double Y, Double Z)` | Vector | Cartesianas a esféricas |
| `Fcc_CYL2CART(Double R, Double Teta, Double Z)` | Vector | Cilíndricas a cartesianas |
| `Fcc_CART2CYL(Double X, Double Y, Double Z)` | Vector | Cartesianas a cilíndricas |
| `Fcc_ROT2(Double Angulo)` | Matrix | Rotación del plano |
| `Fcc_ROTX(Double Angulo)` | Matrix | Rotación alrededor de x |
| `Fcc_ROTY(Double Angulo)` | Matrix | Rotación alrededor de y |
| `Fcc_ROTZ(Double Angulo)` | Matrix | Rotación alrededor de z |
| `Fcc_ROTAXIS(Vector Eixo, Double Angulo)` | Matrix | Rotación alrededor de un eje |
| `Fcc_ROTEULER(Double Guinada, Double Arfagem, Double Rolagem)` | Matrix | Rotación Rz Ry Rx |
| `Fcc_SCALEMATRIX(Double X, Double Y, Double Z)` | Matrix | Escala por eje |
| `Fcc_AFFINE(Matrix Matriz, Vector Translacao)` | Matrix | Transformación 4x4: matriz 3x3 y después traslación |
| `Fcc_TRANSFORM(Matrix Matriz, Vector Ponto)` | Vector | Aplica la transformación 2x2, 3x3 o 4x4 |
| `Fcc_QUATAXIS(Vector Eixo, Double Angulo)` | Vector | Cuaternión [w, x, y, z] de la rotación |
| `Fcc_QUATMUL(Vector P, Vector Q)` | Vector | Producto de cuaterniones: primero Q, después P |
| `Fcc_QUATROTATE(Vector Quaternion, Vector Ponto)` | Vector | Gira el punto |
<!-- fim -->
