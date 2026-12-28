# POO-04 — Encapsulamento

O [contador](../examples/oop/encapsulamento.akdl) começa em zero e imprime 2.
A classe base guarda o total, a derivada define o passo e o programa principal
só pode avançar o contador e consultar seu valor.

Cada atributo e método exige um modificador de acesso explícito. Esta regra
atualiza a exigência de PUBLIC das entregas anteriores.

| Visibilidade | Classe que declarou | Derivadas | Outros chamadores |
|---|---|---|---|
| PUBLIC | Sim | Sim | Sim |
| PROTECTED | Sim | Sim | Não |
| PRIVATE | Sim | Não | Não |

O compilador considera a classe em que o código foi escrito e a classe
que declarou o membro. A permissão vale também para outra instância.
Uma derivada pode acessar um membro protegido por uma referência da base.
Importar o módulo ou executar um método herdado em outra instância não
altera a classe em que o código foi escrito.

Cada parte de um caminho é verificada antes da leitura, escrita ou passagem
por REF. Um método autorizado que entrega uma referência a outra função
permite a essa função alterar o valor. A visibilidade controla o acesso
ao nome do membro e não torna o valor imutável.

- Construtores continuam públicos, com o nome da classe e fechamento por `::EFcc`.
- `SUPER.Fcc_NOME()` respeita a visibilidade. Para campos herdados use `this`.
- Métodos privados não podem ser VIRT, ABSTRACT ou OVRD.
- OVRD pode manter a visibilidade ou ampliar PROTECTED para PUBLIC.
- A regra anterior que impede redeclarar o nome de um membro herdado continua valendo.

Para observar um erro, acrescente `$VR_C.$VR_TOTAL = 3;` no programa principal
do exemplo. O compilador indica o membro privado de Contador e a linha do acesso.
