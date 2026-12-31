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

## Ejemplos resueltos

Todas las entradas deben ser finitas. Las longitudes de un cálculo deben emplear la misma unidad; las áreas y los volúmenes se expresan en su cuadrado y su cubo, respectivamente. Los resultados se muestran con seis decimales; los resultados no finitos provocan un error.

### Fcc_DEG2RAD

$$
\begin{gathered}
\theta_{rad}=\theta_{deg}\frac{\pi}{180}\\
180\frac{\pi}{180}=\pi
\end{gathered}
$$

- **Dominio y unidades:** Convierte grados en radianes; cualquier ángulo finito.

Salida esperada:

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

- **Dominio y unidades:** Convierte radianes en grados; cualquier ángulo finito. El programa utiliza una aproximación de pi en Double.

Salida esperada:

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

- **Dominio y unidades:** Devuelve un ángulo equivalente en el intervalo de −π (incluido) a π (excluido), en radianes.

Salida esperada:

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

- **Dominio y unidades:** Radio r ≥ 0; área del disco.

Salida esperada:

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

- **Dominio y unidades:** Radio r ≥ 0; longitud de la circunferencia.

Salida esperada:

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

- **Dominio y unidades:** Radio r ≥ 0 y ángulo θ entre 0 y 2π, ambos incluidos, en radianes.

Salida esperada:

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

- **Dominio y unidades:** Semiejes a y b ≥ 0.

Salida esperada:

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

- **Dominio y unidades:** Bases paralelas a y b y altura perpendicular h, todas no negativas.

Salida esperada:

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

- **Dominio y unidades:** Lados a, b y c no negativos que cumplen las desigualdades triangulares; se admite la igualdad. La implementación usa la reformulación de Kahan de la fórmula de Herón; un triángulo degenerado tiene área cero.

Salida esperada:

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

- **Dominio y unidades:** Radio r ≥ 0; área total de la superficie esférica.

Salida esperada:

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

- **Dominio y unidades:** Radio r ≥ 0; volumen encerrado.

Salida esperada:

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

- **Dominio y unidades:** Radio r y altura h ≥ 0; incluye ambas bases circulares.

Salida esperada:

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

- **Dominio y unidades:** Radio r y altura h ≥ 0.

Salida esperada:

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

- **Dominio y unidades:** Radio r y altura perpendicular h ≥ 0; superficie total incluida la base. La generatriz es √(r²+h²).

Salida esperada:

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

- **Dominio y unidades:** Radio r y altura perpendicular h ≥ 0.

Salida esperada:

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

- **Dominio y unidades:** Ortoedro de aristas a, b y c ≥ 0; comprende las seis caras.

Salida esperada:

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

- **Dominio y unidades:** Ortoedro de aristas a, b y c ≥ 0.

Salida esperada:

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

- **Dominio y unidades:** Área de la base B y altura perpendicular h ≥ 0; B ya se expresa en unidades cuadradas.

Salida esperada:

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

- **Dominio y unidades:** Radio mayor R y radio del tubo r, con 0 ≤ r ≤ R.

Salida esperada:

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

- **Dominio y unidades:** Dos coordenadas cartesianas en la misma unidad de longitud; devuelve un vector de dos componentes.

Salida esperada:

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

- **Dominio y unidades:** Tres coordenadas cartesianas en la misma unidad de longitud; devuelve un vector de tres componentes.

Salida esperada:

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

- **Dominio y unidades:** Ambos puntos deben tener la misma dimensión (2 o 3); los puntos idénticos dan cero. Devuelve una longitud.

Salida esperada:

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

- **Dominio y unidades:** Ambos puntos deben tener la misma dimensión (2 o 3); el resultado usa las unidades originales de las coordenadas.

Salida esperada:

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

- **Dominio y unidades:** Vectores no nulos de igual dimensión (2 o 3); el ángulo se expresa en radianes entre 0 y π. La fórmula usa direcciones normalizadas.

Salida esperada:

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

- **Dominio y unidades:** Puntos de igual dimensión (2 o 3); A y B deben ser distintos. Distancia a la recta infinita, no al segmento. En 2D, use coordenadas z nulas en la fórmula.

Salida esperada:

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

- **Dominio y unidades:** Puntos de igual dimensión (2 o 3). Si A=B, use t=0 y devuelva la distancia a A. La proyección se restringe al segmento.

Salida esperada:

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

- **Dominio y unidades:** Tres puntos 3D no colineales. Se rechazan direcciones casi colineales con un umbral relativo de 1e-14. Devuelve la normal unitaria y el término independiente de n·x=k; este último tiene unidades de longitud.

Salida esperada:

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

- **Dominio y unidades:** Un punto 3D y un vector de plano de cuatro componentes con normal no nula. Devuelve la distancia perpendicular sin signo; normalizar n y k conserva el plano.

Salida esperada:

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

- **Dominio y unidades:** Dos puntos 3D distintos y un plano con normal no nula. La recta no debe ser paralela al plano; el valor absoluto del producto escalar de las direcciones normalizadas debe ser al menos 1e-14. Devuelve la intersección de la recta infinita.

Salida esperada:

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

- **Dominio y unidades:** Vectores no nulos de igual dimensión (2 o 3); las direcciones opuestas también son paralelas.

Salida esperada:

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

- **Dominio y unidades:** Cuatro puntos 2D definen dos rectas infinitas; los puntos de cada par deben ser distintos. Se rechazan direcciones paralelas o casi paralelas (módulo del determinante normalizado inferior a 1e-14).

Salida esperada:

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

- **Dominio y unidades:** Cuatro puntos 2D; signos opuestos de orientación identifican un cruce propio. También cuentan el solapamiento colineal y el contacto en extremos, comprobando si un punto colineal pertenece al otro segmento.

Salida esperada:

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

- **Dominio y unidades:** Puntos de igual dimensión (2 o 3), extremos distintos de la recta y radio ≥ 0. Cuenta intersecciones de la recta infinita con la circunferencia o superficie esférica; la tangencia está sujeta al redondeo de coma flotante.

Salida esperada:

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

- **Dominio y unidades:** Mismo dominio que CIRCLEHITS. Devuelve una fila si hay tangencia o dos filas ordenadas en el sentido de A a B; si no hay intersección, genera un error.

Salida esperada:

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

- **Dominio y unidades:** Tres puntos de igual dimensión (2 o 3); los puntos colineales dan cero. Resultado en unidades cuadradas de longitud.

Salida esperada:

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

- **Dominio y unidades:** Polígono plano simple con al menos tres vértices ordenados, uno por fila de una matriz de dos columnas. Devuelve el área sin signo; una suma algebraica nula da cero.

Salida esperada:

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

- **Dominio y unidades:** Misma disposición matricial que POLYGONAREA. Incluye el lado de cierre del último al primer vértice; resultado en unidades de longitud.

Salida esperada:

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

- **Dominio y unidades:** Polígono simple con área algebraica no nula, misma disposición matricial que POLYGONAREA. Devuelve el centroide del área, no la media aritmética de los vértices.

Salida esperada:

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

- **Dominio y unidades:** Polígono simple y un punto 2D. Los puntos del borde cuentan como interiores; en otro caso, cuente los cruces del rayo horizontal con la regla semiabierta (un extremo estrictamente por encima del rayo y el otro sobre él o por debajo). La paridad impar indica interior.

Salida esperada:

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

- **Dominio y unidades:** Cuatro puntos 3D; los puntos coplanarios dan cero. Devuelve el volumen sin signo en unidades cúbicas de longitud.

Salida esperada:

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
