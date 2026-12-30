# AKOPT

[🇺🇸 English](../en/libraries/AKOPT.md) · [🇧🇷 Português (Brasil)](AKOPT.md) · [🇪🇸 Español](../es-ES/libraries/AKOPT.md) · [🇫🇷 Français](../fr-FR/libraries/AKOPT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKOPT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKOPT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKOPT.md)

Mínimos e máximos de funções do programa.

| Função | Método | Quando usar |
|---|---|---|
| `MINIMIZE1`, `MAXIMIZE1` | Brent | Uma variável, em um intervalo |
| `GOLDEN` | Seção áurea | Uma variável, convergência previsível |
| `MINIMIZE`, `MAXIMIZE` | Nelder-Mead | Sem gradiente, até cerca de 10 variáveis |
| `GRADMIN` | BFGS com gradiente numérico | Função suave |
| `GRADMINWITH` | BFGS com gradiente do programa | Função suave, maior precisão |

- A função é passada pelo nome, como `Fcc_CUSTO`, ou por um parâmetro FBACK.
- Todos encontram um extremo **local** (mínimo ou máximo, conforme o método). Em um intervalo com vários, o resultado pode ser qualquer um deles.
- **Confira `OPTCONVERGED` depois de cada busca.** Se for falso, o resultado é o melhor ponto encontrado, e `OPTSTATUS` diz por que a busca parou.
- Em `GRADMIN`, a tolerância é sobre o gradiente. O gradiente numérico raramente permite menos de 1e-7.

**Erros.** Intervalo invertido, tolerância não positiva, função que devolve NaN ou infinito e gradiente com outra dimensão.

[Exemplo executável](../../examples/libraries/akopt.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_MINIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pelo método de Brent |
| `Fcc_MAXIMIZE1(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Máximo no intervalo pelo método de Brent |
| `Fcc_GOLDEN(FBACK Double(Double) Funcao, Double A, Double B, Double Tolerancia, Int Limite)` | Double | Mínimo no intervalo pela seção áurea |
| `Fcc_MINIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo sem derivadas pelo método de Nelder-Mead |
| `Fcc_MAXIMIZE(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Máximo sem derivadas pelo método de Nelder-Mead |
| `Fcc_GRADMIN(FBACK Double(Vector) Funcao, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com gradiente numérico |
| `Fcc_GRADMINWITH(FBACK Double(Vector) Funcao, FBACK Vector(Vector) Gradiente, Vector Inicio, Double Tolerancia, Int Limite)` | Vector | Mínimo por BFGS com o gradiente do programa |
| `Fcc_GRADIENT(FBACK Double(Vector) Funcao, Vector Ponto)` | Vector | Gradiente numérico |
| `Fcc_OPTCONVERGED()` | Bool | Informa se a última busca atingiu a tolerância |
| `Fcc_OPTITER()` | Int | Iterações da última busca |
| `Fcc_OPTVALUE()` | Double | Valor da função no ponto encontrado |
| `Fcc_OPTSTATUS()` | Str | Motivo do fim da última busca |
<!-- fim -->

## Exemplos resolvidos

Todos os exemplos são adimensionais. As buscas exigem tolerância positiva e finita e limite de 1 a 10.000.000 iterações. O intervalo escalar deve ser crescente. Confira a convergência antes de usar o resultado; métodos locais não garantem, em geral, um ótimo global.

### Fcc_MINIMIZE1

$$
f(x)=(x-3)^2+5,\quad \underset{0\le x\le6}{\arg\min}\, f(x)=3
$$

O método de Brent busca no intervalo [0, 6]. O termo quadrático positivo prova que o mínimo ocorre em 3. Exiba a convergência e a coordenada.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MAXIMIZE1

$$
f(x)=5-(x-3)^2,\quad \underset{0\le x\le6}{\arg\max}\, f(x)=3
$$

O método de Brent busca no intervalo [0, 6]. O termo quadrático negativo prova que o máximo ocorre em 3. Exiba a convergência e a coordenada.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret 5 - ($VR_X - 3)^2;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MAXIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_GOLDEN

$$
\varphi=\frac{1+\sqrt5}{2},\quad f(x)=(x-3)^2+5,\quad x_* =3
$$

O método da seção áurea reduz o intervalo [0, 6] em direção ao mínimo em 3. Exiba a convergência e a coordenada.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_GOLDEN(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VR_R, 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000
```

### Fcc_MINIMIZE

$$
f(x,y)=(x-3)^2+2(y+1)^2+5,\quad \arg\min f=(3,-1)
$$

Partindo de (0, 0), Nelder–Mead busca sem derivadas. Os dois termos quadráticos se anulam em (3, −1); exiba a convergência e as coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MINIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_MAXIMIZE

$$
f(x,y)=5-(x-3)^2-2(y+1)^2,\quad \arg\max f=(3,-1)
$$

Partindo de (0, 0), Nelder–Mead maximiza uma função quadrática côncava. Os dois termos quadráticos se anulam em (3, −1); exiba a convergência e as coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret 5 - ($VT_X[0] - 3)^2 - 2*($VT_X[1] + 1)^2;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_MAXIMIZE(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMIN

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

BFGS estima o gradiente numericamente. A Hessiana positiva definida prova que o mínimo é único e ocorre em (3, −1). Exiba a convergência e as coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMIN(Fcc_COST, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADMINWITH

$$
\nabla f=(2(x-3),4(y+1)),\quad \nabla f(3,-1)=(0,0),\quad \nabla^2 f=\operatorname{diag}(2,4)
$$

Forneça o gradiente analítico ao BFGS. A Hessiana positiva definida prova que o mínimo é único e ocorre em (3, −1). Exiba a convergência e as coordenadas.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Vector Fcc_GRAD(Vector $VT_X) ::
    Vector $VT_G[2];
    $VT_G[0] = 2*($VT_X[0] - 3);
    $VT_G[1] = 4*($VT_X[1] + 1);
    ret $VT_G;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADMINWITH(Fcc_COST, Fcc_GRAD, $VT_X, 1e-7, 1000);
    Psh >> Fcc_OPTCONVERGED() >> " " >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
1 3.0000 -1.0000
```

### Fcc_GRADIENT

$$
\nabla f(0,0)=(2(0-3),4(0+1))=(-6,4)
$$

Estime o gradiente em (0, 0) da função quadrática anterior. As derivadas parciais exatas são −6 e 4.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Vector $VT_X) ::
    ret ($VT_X[0] - 3)^2 + 2*($VT_X[1] + 1)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Vector $VT_X[2] = {0, 0};
    Vector $VT_R[1];
    $VT_R = Fcc_GRADIENT(Fcc_COST, $VT_X);
    Psh >> Fcc_FMTFIXED($VT_R[0], 4) >> " " >> Fcc_FMTFIXED($VT_R[1], 4) \L;
    ret 0;
::EFcc
```
```output
-6.0000 4.0000
```

### Fcc_OPTCONVERGED

$$
x_*=3,\quad f(x_*)=5,\quad \varepsilon=10^{-8}
$$

Após a minimização escalar, verifique se a tolerância solicitada foi atingida; 1 representa verdadeiro.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTCONVERGED()) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTITER

$$
1\le n_{\mathrm{iter}}\le1000
$$

Após a minimização escalar, verifique se o número de iterações é positivo e não ultrapassa o limite. A contagem exata depende da implementação.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTITER() > 0 && Fcc_OPTITER() <= 1000) \L;
    ret 0;
::EFcc
```
```output
1
```

### Fcc_OPTVALUE

$$
f(x_*)=f(3)=(3-3)^2+5=5
$$

Após a minimização escalar, consulte o valor da função objetivo, não a coordenada do mínimo.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_FMTFIXED(Fcc_OPTVALUE(), 4)) \L;
    ret 0;
::EFcc
```
```output
5.0000
```

### Fcc_OPTSTATUS

$$
x_*=3,\quad f(x_*)=5
$$

Após a minimização escalar, verifique se a mensagem de estado não está vazia. O texto pode variar conforme o idioma configurado.

Saída esperada:

```akdlang
CALL_LIB AKOPT;
CALL_LIB AKFORMAT;

Double Fcc_COST(Double $VR_X) ::
    ret ($VR_X - 3)^2 + 5;
::EFcc

Int Fcc_MAIN() ::
    Double $VR_R = Fcc_MINIMIZE1(Fcc_COST, 0, 6, 1e-8, 1000);
    Psh >> (Fcc_OPTSTATUS() != "") \L;
    ret 0;
::EFcc
```
```output
1
```
