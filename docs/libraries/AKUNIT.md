# AKUNIT

[🇺🇸 English](../en/libraries/AKUNIT.md) · [🇧🇷 Português (Brasil)](AKUNIT.md) · [🇪🇸 Español](../es-ES/libraries/AKUNIT.md) · [🇫🇷 Français](../fr-FR/libraries/AKUNIT.md) · [🇩🇪 Deutsch](../de-DE/libraries/AKUNIT.md) · [🇯🇵 日本語](../ja-JP/libraries/AKUNIT.md) · [🇨🇳 简体中文](../zh-CN/libraries/AKUNIT.md)

Conversão de unidades com conferência de dimensões.

- Uma unidade é um produto de símbolos com potências inteiras: `kg*m/s^2`, `km/h`, `m^-1`.
- `m/s/s` é o mesmo que `m/s^2`: cada barra divide só o símbolo seguinte.
- Prefixos do SI valem para as unidades do SI, de `y` a `Y`. Um símbolo exato vence um prefixo: `min` é minuto, e `cd`, candela.
- `degC` e `degF` têm zero próprio e só valem sozinhas. Para diferenças de temperatura, use `K` ou `degR`.
- Radiano e volta não têm dimensão, então `rad/s` e `Hz` são compatíveis. Confira o sentido.
- `kn` é nó. Os fatores são os exatos do SI, do CODATA 2022 e da IAU.

**Erros.** Unidade desconhecida, dimensões diferentes e temperatura abaixo do zero absoluto. `UNITVALID` e `UNITCOMPATIBLE` conferem antes.

[Exemplo executável](../../examples/libraries/akunit.akdl) · [Todas as bibliotecas](README.md)

## Funções

<!-- funcoes -->
| Função | Devolve | Descrição |
|---|---|---|
| `Fcc_UNITCONVERT(Double Valor, Str De, Str Para)` | Double | Converte entre unidades da mesma grandeza |
| `Fcc_UNITCOMPATIBLE(Str A, Str B)` | Bool | Informa se as unidades medem a mesma grandeza |
| `Fcc_UNITVALID(Str Unidade)` | Bool | Informa se a unidade é reconhecida |
| `Fcc_UNITFACTOR(Str Unidade)` | Double | Valor da unidade no SI |
| `Fcc_UNITDIMENSION(Str Unidade)` | Str | Unidades de base do SI, como m*kg*s^-2 |
| `Fcc_UNITERR()` | Str | Motivo da última unidade inválida |
<!-- fim -->

## Exemplos resolvidos

### Fcc_UNITCONVERT

$$
\begin{gathered}v_{\mathrm{SI}}=a_xv_x+b_x,\quad v_y=(v_{\mathrm{SI}}-b_y)/a_y\\72\,\mathrm{km/h}=72(1000/3600)\,\mathrm{m/s}=20\,\mathrm{m/s}\\25\,^\circ\mathrm C=25(9/5)+32=77\,^\circ\mathrm F\end{gathered}
$$

Converte valores finitos entre vetores de dimensões do SI iguais. O fator é a e o deslocamento é b (zero para unidades lineares). O exemplo converte velocidade e temperatura absoluta. Unidades desconhecidas, dimensões incompatíveis e resultados fora do intervalo causam erro. A verificação do zero absoluto aplica-se a conversões com deslocamento entre símbolos diferentes; não é uma validação geral de temperatura.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(72, "km/h", "m/s"), 6) \L;
    Psh >> Fcc_FMTFIXED(Fcc_UNITCONVERT(25, "degC", "degF"), 6) \L;
    ret 0;
::EFcc
```
```output
20.000000
77.000000
```

### Fcc_UNITCOMPATIBLE

$$
\begin{gathered}[U]=(d_m,d_{kg},d_s,d_A,d_K,d_{mol},d_{cd})\\{}[N\,m]=[J]=(2,1,-2,0,0,0,0),\quad[W]=(2,1,-3,0,0,0,0)\\{}[N\,m]=[J],\quad[N\,m]\ne[W]\end{gathered}
$$

Compara os sete expoentes do SI na ordem m, kg, s, A, K, mol, cd. Dimensões iguais não implicam o mesmo significado físico (por exemplo, torque e energia). Retorna 1 para dimensões iguais e 0 caso contrário; unidades desconhecidas causam erro.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITCOMPATIBLE("N*m", "J") >> " " >> Fcc_UNITCOMPATIBLE("N*m", "W") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITVALID

$$
\begin{gathered}[kg\,m/s^2]=(1,1,-2,0,0,0,0)\\\operatorname{valid}(\mathrm{kg*m/s^2})=1,\quad\operatorname{valid}(\mathrm{unknown})=0\end{gathered}
$$

Verifica o reconhecimento e a sintaxe sem encerrar o programa. Os símbolos diferenciam maiúsculas e minúsculas; os expoentes inteiros devem ser não nulos e estar entre −20 e 20. As unidades com deslocamento degC e degF destinam-se ao uso isolado.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("kg*m/s^2") >> " " >> Fcc_UNITVALID("unknown") \L;
    ret 0;
::EFcc
```
```output
1 0
```

### Fcc_UNITFACTOR

$$
\begin{gathered}a_{\mathrm{km/h}}=10^3/3600=5/18\\1\,\mathrm{km/h}=(5/18)\,\mathrm{m/s}\approx0.277778\,\mathrm{m/s}\end{gathered}
$$

Retorna o multiplicador para a unidade correspondente do SI como Double, não o deslocamento de temperatura. O resultado para km/h é arredondado a seis casas decimais na exibição. Unidades inválidas causam erro.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_UNITFACTOR("km/h"), 6) \L;
    ret 0;
::EFcc
```
```output
0.277778
```

### Fcc_UNITDIMENSION

$$
\begin{gathered}F=ma,\quad[N]=[kg][m][s]^{-2}\\d_N=(1,1,-2,0,0,0,0)\end{gathered}
$$

Retorna o produto canônico das unidades de base do SI com expoentes não nulos; uma grandeza adimensional retorna `1`. O exemplo representa a dimensão da força. Unidades inválidas causam erro.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITDIMENSION("N") \L;
    ret 0;
::EFcc
```
```output
m*kg*s^-2
```

### Fcc_UNITERR

$$
\operatorname{valid}(\mathrm{unknown})=0\ \Longrightarrow\ \operatorname{len}(\mathrm{error})>0
$$

Quando UNITVALID rejeita uma unidade, UNITERR fornece o motivo em texto. O exemplo verifica se o texto não está vazio, sem depender do idioma da mensagem. Leia-o logo após a falha; uma análise bem-sucedida posterior não garante que o erro armazenado seja apagado.

Saída esperada:

```akdlang
CALL_LIB AKUNIT;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_UNITVALID("unknown") \L;
    Psh >> (Fcc_UNITERR() != "") \L;
    ret 0;
::EFcc
```
```output
0
1
```
