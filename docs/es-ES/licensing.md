# Licencia

[🇺🇸 English](../en/licensing.md) · [🇧🇷 Português (Brasil)](../pt-BR/licensing.md) · [🇪🇸 Español](../es-ES/licensing.md) · [🇫🇷 Français](../fr-FR/licensing.md) · [🇩🇪 Deutsch](../de-DE/licensing.md) · [🇯🇵 日本語](../ja-JP/licensing.md) · [🇨🇳 简体中文](../zh-CN/licensing.md)

Copyright 2026 Thiago Alan. akdLang se publica bajo la [licencia Apache 2.0 con la excepción LLVM](../../LICENSE), incluida la documentación y los ejemplos. Puede utilizarlo, modificarlo y distribuirlo, también en productos comerciales. Esta página es un resumen, no asesoramiento jurídico.

## Sus programas

El código que escribe es suyo, bajo la licencia que elija. El ejecutable también contiene otros componentes, que tienen condiciones **cuando entrega el programa a otra persona**:

| Componente dentro del ejecutable | Licencia | Qué hacer |
|---|---|---|
| Entorno de ejecución de akdLang | Apache 2.0 con la excepción LLVM | Nada. La excepción cubre los componentes que el compilador incorpora a su programa |
| Biblioteca GNU C | LGPL 2.1 o posterior | Incluya el aviso y la licencia y permita que la persona utilice otra versión de la biblioteca |
| Biblioteca GNU MP | LGPL 3 o posterior, o GPL 2 o posterior | Lo mismo |
| Entorno de ejecución de GCC | GPL 3 con la excepción de ejecución | Nada |

Un programa que utiliza solo usted no tiene estas obligaciones. Los textos se encuentran en [licenses](../../licenses).

Las bibliotecas de bases de datos, HTTP, imágenes, criptografía y expresiones regulares no están dentro del ejecutable. Este las carga desde el sistema.
