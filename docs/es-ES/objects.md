# Clases y callbacks de instancia

[🇺🇸 English](../en/objects.md) · [🇧🇷 Português (Brasil)](../pt-BR/objects.md) · [🇪🇸 Español](../es-ES/objects.md) · [🇫🇷 Français](../fr-FR/objects.md) · [🇩🇪 Deutsch](../de-DE/objects.md) · [🇯🇵 日本語](../ja-JP/objects.md) · [🇨🇳 简体中文](../zh-CN/objects.md)

Utilice [el ejemplo](../../examples/oop/callback.akdl) para llamar a un método de instancia mediante un parámetro de función con firma explícita. Imprime 42.

Declare una clase con `CLASS` y `::ECLASS`, cree una instancia con `NEW` y acceda a sus campos mediante `this` dentro de los métodos. Utilice `PRIVATE` para los campos internos y `PUBLIC` para las operaciones disponibles para el código que invoca la clase. Una clase derivada utiliza `EXTENDS` y puede sobrescribir un método `VIRT` con `OVRD`. Una interfaz utiliza `INTF` y `::EINTF`. Las clases declaran sus contratos con `IMPL`.

Pase `$VR_A.Fcc_APLICAR` a un parámetro `FBACK` compatible. El receptor debe ser accesible y no nulo. El despacho dinámico selecciona la implementación correspondiente al tipo real del objeto. Invocar o reenviar el parámetro mantiene vivo el objeto hasta que termina la llamada que lo contiene. No se puede almacenar el parámetro en un campo ni devolverlo como valor de retorno. Los métodos estáticos y las funciones independientes siguen siendo válidos. Las sobrecargas se distinguen por la cantidad de argumentos.

Consulte la [aplicación SQLite](../../examples/oop/cadastro.akdl) y las [mediciones de rendimiento y GC](../POO-15-18.md) (documento original).
