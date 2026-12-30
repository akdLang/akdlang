# Classes e callbacks de instância

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

Use [o exemplo](../../examples/oop/callback.akdl) para chamar um método de instância
por meio de um parâmetro de função tipado. Ele imprime 42.

Declare uma classe com `CLASS` e `::ECLASS`, crie uma instância com `NEW`
e acesse seus campos por meio de `this` dentro dos métodos. Use `PRIVATE`
para campos internos e `PUBLIC` para operações disponíveis a quem as chama.
Uma classe derivada utiliza `EXTENDS` e pode sobrescrever um método `VIRT`
com `OVRD`. Uma interface utiliza `INTF` e `::EINTF`. As classes declaram
seus contratos com `IMPL`.

Passe `$VR_A.Fcc_APLICAR` para um parâmetro `FBACK` compatível. O objeto
receptor deve ser acessível e não nulo. O despacho dinâmico seleciona
sua implementação real. Chamar ou encaminhar o parâmetro mantém esse
objeto vivo até o retorno da chamada que o envolve. O parâmetro não pode
escapar para um campo nem para um valor de retorno. Métodos estáticos
e funções independentes continuam válidos. As sobrecargas diferem pela
quantidade de argumentos.

Consulte a [aplicação com SQLite](../../examples/oop/cadastro.akdl) e as
[medições de desempenho e GC](../POO-15-18.md).
