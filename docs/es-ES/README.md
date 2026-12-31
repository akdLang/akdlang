# Documentación de akdLang Standard Edition

[🇺🇸 English](../en/README.md) · [🇧🇷 Português (Brasil)](../pt-BR/README.md) · [🇪🇸 Español](../es-ES/README.md) · [🇫🇷 Français](../fr-FR/README.md) · [🇩🇪 Deutsch](../de-DE/README.md) · [🇯🇵 日本語](../ja-JP/README.md) · [🇨🇳 简体中文](../zh-CN/README.md)

El inglés es la referencia. El manual de usuario, las referencias de la API y de los diagnósticos y los contratos detallados de las bibliotecas están disponibles en los siete idiomas. Las traducciones se han revisado con ayuda de IA, pero no han sido validadas por revisores humanos nativos. Todavía no hay ejemplos resueltos individuales para todas las funciones; los registros históricos de desarrollo se mantienen por separado.

**Academic Knowledge Development Language (SE)** para Linux x86-64. La versión actual del código fuente es `1.0.0-beta.1`; el conjunto de funcionalidades está congelado para las pruebas de aceptación de la beta; solo se prevén correcciones, pruebas, documentación y empaquetado. Utilice el comando `akdlang` y archivos fuente `.akdl` para esta revisión. El inglés es el idioma de referencia del manual del usuario. Los [registros técnicos](../README.md) están principalmente en portugués.

## Empezar a programar

[Clases y callbacks de instancia](objects.md)

- [Instalación](install.md): paquete candidato probado, compilación desde el código fuente y verificación en una máquina limpia.
- [Notas de la versión candidata beta.1](../RELEASE-1.0.0-beta.1.es-ES.md)
- [Notas de la versión candidata alpha.2](../RELEASE-1.0.0-alpha.2.es-ES.md)
- [Primeros pasos](first-steps.md): su primer programa, funciones, vectores y matrices.
- [Referencia del lenguaje](language.md): tipos, operadores, flujo de control, módulos, estructuras y memoria.
- [Ejemplos](../../examples/README.es-ES.md) y [nueve aplicaciones](../../applications/README.es-ES.md).

## Referencias y herramientas

- [Línea de comandos](cli.md)
- [API de la biblioteca estándar](libraries.md): 31 bibliotecas, 700 funciones.
- [Contratos detallados](libraries/README.md)
- [AKMATH: logaritmos (ejemplos resueltos)](akmath-logarithms.md)
- [Norma de documentación (documento original)](../DOCUMENTATION-STANDARD.md) y [plan de evolución del ecosistema](../ECOSYSTEM.es-ES.md)
- [Depuración y VS Code](debugging.md) · [Guía de la extensión de VS Code](../../extension/README.es-ES.md)
- [Errores y mensajes](errors.md) e [idiomas de los mensajes](languages.md)
- [Calidad y pruebas](../../QA.md), incluida [AKQUALY](libraries/AKQUALY.md) (documentos originales).

## Distribución y limitaciones

- [Limitaciones conocidas](limitations.md)
- [Licencia](licensing.md)
- [Contribuciones](../../CONTRIBUTING.md) (documento original).

Los ejemplos de código de este manual se compilan y ejecutan mediante `qa/test-docs.py`; también se comprueban los enlaces relativos y las páginas de referencia generadas.
