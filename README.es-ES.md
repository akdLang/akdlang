<p align="center"><img src="docs/assets/akdlang-logo.png" alt=".akdLang logo" width="240"></p>

<h1 align="center">akdLang Standard Edition</h1>
<p align="center"><strong>Academic Knowledge Development Language</strong><br>SE · Compilador nativo · Linux x86-64</p>

[🇺🇸 English](README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es-ES.md) · [🇫🇷 Français](README.fr-FR.md) · [🇩🇪 Deutsch](README.de-DE.md) · [🇯🇵 日本語](README.ja-JP.md) · [🇨🇳 简体中文](README.zh-CN.md)

[Documentación](docs/es-ES/README.md) · [Inicio rápido](#inicio-rápido) · [Bibliotecas](docs/es-ES/libraries.md) · [Aplicaciones](applications/README.es-ES.md) · [Calidad (original)](QA.md)

[Plan de evolución del ecosistema](docs/ECOSYSTEM.es-ES.md)

## Acerca de

akdLang es un lenguaje de tipado estático que admite programación procedural y orientada a objetos, diseñado para la computación científica, la ingeniería y la educación. Su compilador genera ejecutables nativos x86-64 directamente, sin pasar el programa del usuario por C, un ensamblador o un enlazador. El compilador está escrito en C++, y el entorno de ejecución y las implementaciones de las bibliotecas nativas están escritos en C.

- **31 bibliotecas estándar, 700 funciones:** métodos numéricos, aritmética exacta, matrices, estadística, física, señales, imágenes, archivos, bases de datos, redes y pruebas de software.
- **Características del lenguaje:** funciones, módulos, callbacks, `REF`, `STRUCT`, `LIVE STRUCT` y gestión automática de memoria.
- **Herramientas de desarrollo:** [extensión y depurador de VS Code](extension/README.es-ES.md), diagnósticos de línea de comandos y [AKQUALY](docs/es-ES/libraries/AKQUALY.md) para pruebas nativas e informes JSON/JUnit.
- **Diagnósticos en siete idiomas:** English, Português, Español, Français, Deutsch, 日本語 y 简体中文. La sintaxis del lenguaje es la misma en los siete idiomas.

## Estado de la versión

| Elemento | Estado |
|---|---|
| Edición | Standard Edition (SE) |
| Versión actual del código fuente | `1.0.0-alpha.2` |
| Fase de desarrollo | Alpha: las funcionalidades aprobadas del lenguaje aún se incorporan antes de la beta |
| Último paquete publicado | [v1.0.0-alpha.1](https://github.com/akdLang/akdlang/releases/tag/v1.0.0-alpha.1) (versión preliminar) |
| Versión candidata | `1.0.0-alpha.2` (aún no publicada; consulte la [instalación](docs/es-ES/install.md)) |
| Plataforma de destino | Linux x86-64; paquete para Ubuntu 24.04 |

La fase de pruebas beta no equivale a la publicación de un paquete beta. La secuencia de versiones sigue siendo `1.0.0-alpha.1` → `1.0.0-alpha.2` → `1.0.0-beta.1` → `1.0.0-rc.1` → `1.0.0`. **Aún no está listo para producción.** Consulte las [limitaciones conocidas](docs/es-ES/limitations.md).

## Inicio rápido

El comando oficial es `akdlang`. El ejecutable del compilador `akdlangc` sigue disponible para las integraciones de compilación existentes. Solo se admiten archivos fuente `.akdl`.

En una máquina limpia, utilice la [guía de instalación](docs/es-ES/install.md) para instalar el paquete Debian probado, verificar su suma de comprobación y seleccionar el idioma de los mensajes. Tras una ejecución satisfactoria de la integración continua de la versión candidata, descargue el paquete desde el artefacto correspondiente; alpha.2 aún no es una versión publicada.

Para compilar el compilador a partir del código fuente (se requiere acceso al repositorio):

```bash
sudo apt update
sudo apt install git build-essential binutils python3 libgmp-dev
git clone https://github.com/akdLang/akdlang.git
cd akdlang
./build.sh
./akdlang --version
```

Guarde el archivo como `root.akdl`:

```akdlang
CALL_LIB AKMATH;
CALL_LIB AKFORMAT;

Int Fcc_MAIN() ::
    Psh >> Fcc_FMTFIXED(Fcc_SQRT(2), 6) \L;
    ret 0;
::EFcc
```

```bash
./akdlang exec root.akdl
./akdlang root.akdl -o root
./root
```

Salida esperada: `1.414214`. Para instalar mediante un paquete Debian, consulte la [guía de instalación](docs/es-ES/install.md).

## Explora el proyecto

| Área | Por dónde empezar |
|---|---|
| Primeros pasos | [Primeros pasos](docs/es-ES/first-steps.md) · [Referencia del lenguaje](docs/es-ES/language.md) |
| Bibliotecas estándar | [Referencia de la API](docs/es-ES/libraries.md) · [Contratos detallados de las bibliotecas](docs/es-ES/libraries/README.md) |
| Proyectos prácticos | [Ejemplos](examples/README.es-ES.md) · [Nueve aplicaciones completas](applications/README.es-ES.md) |
| Herramientas de desarrollo | [Línea de comandos](docs/es-ES/cli.md) · [Depuración](docs/es-ES/debugging.md) · [Diagnósticos](docs/es-ES/errors.md) |
| Calidad | [Guía de pruebas e informes históricos (original)](QA.md) · [Contribuir (original)](CONTRIBUTING.md) |
| Estructura interna del proyecto | [Mapa del repositorio y registros técnicos (original)](docs/README.md) |

## Licencia

Copyright 2026 Thiago Alan. [Apache 2.0 con la excepción LLVM](LICENSE). Los programas compilados también contienen componentes con sus propias licencias; consulte la [información sobre licencias](docs/es-ES/licensing.md) antes de distribuirlos.
