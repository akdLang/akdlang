# Documentación de akdLang Standard Edition

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

El inglés es el idioma de referencia del manual. Esta edición española presenta las guías del usuario y las referencias del catálogo; los registros técnicos enlazados y los contratos detallados aún pueden estar en otro idioma. Está pendiente la revisión por hablantes nativos.

**Academic Knowledge Development Language (SE)** para Linux x86-64. La versión actual del código fuente es `1.0.0-alpha.2`; el proyecto está en pruebas beta tras la congelación de funcionalidades y no se ha publicado ningún paquete beta. Utilice el comando `akdlang` y archivos fuente `.akdl` para esta revisión. El inglés es el idioma de referencia del manual del usuario. Los [registros técnicos](../README.md) están principalmente en portugués.

## Empezar a programar

[Clases y funciones de retorno de llamada de instancia](objects.md)

- [Instalación](install.md): paquete candidato probado, compilación desde el código fuente y verificación en una máquina limpia.
- [Notas de la versión candidata alpha.2](../RELEASE-1.0.0-alpha.2.md) (documento original).
- [Primeros pasos](first-steps.md): su primer programa, funciones, vectores y matrices.
- [Referencia del lenguaje](language.md): tipos, operadores, flujo de control, módulos, estructuras y memoria.
- [Ejemplos](../../examples/README.md) y [nueve aplicaciones](../../applications/README.md) (documentos originales).

## Referencias y herramientas

- [Línea de comandos](cli.md)
- [API de la biblioteca estándar](libraries.md): 31 bibliotecas, 700 funciones.
- [AKMATH: logaritmos (ejemplos resueltos)](akmath-logarithms.md)
- [Norma de documentación](../DOCUMENTATION-STANDARD.md) y [plan de evolución del ecosistema](../ECOSYSTEM.md) (documentos originales).
- [Depuración y VS Code](debugging.md)
- [Errores y mensajes](errors.md) e [idiomas de los mensajes](languages.md)
- [Calidad y pruebas](../../QA.md), incluida [AKQUALY](../libraries/AKQUALY.md) (documentos originales).

## Distribución y limitaciones

- [Limitaciones conocidas](limitations.md)
- [Licencia](licensing.md)
- [Contribuciones](../../CONTRIBUTING.md) (documento original).

Los ejemplos de código de este manual se compilan y ejecutan mediante `qa/test-docs.py`; también se comprueban los enlaces relativos y las páginas de referencia generadas.
