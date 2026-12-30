# Ecosistema de akdLang en GitHub

[🇺🇸 English](ECOSYSTEM.md) · [🇧🇷 Português (Brasil)](ECOSYSTEM.pt-BR.md) · [🇪🇸 Español](ECOSYSTEM.es-ES.md) · [🇫🇷 Français](ECOSYSTEM.fr-FR.md) · [🇩🇪 Deutsch](ECOSYSTEM.de-DE.md) · [🇯🇵 日本語](ECOSYSTEM.ja-JP.md) · [🇨🇳 简体中文](ECOSYSTEM.zh-CN.md)

## Responsabilidades de los repositorios

Este es un plan de organización por fases, no una afirmación de que los repositorios propuestos ya existan. En el momento de elaborar este inventario, el repositorio privado de la organización es [akdLang/akdlang](https://github.com/akdLang/akdlang). Los dos repositorios de demostración existentes se mantienen en la cuenta personal del responsable.

| Repositorio | Responsabilidad | Estado |
|---|---|---|
| `akdlang` | Compilador, entorno de ejecución, implementaciones de bibliotecas estándar, ABI, especificación del lenguaje, pruebas de regresión y empaquetado de versiones | Existente; conservar el repositorio canónico y su historial |
| `.github` | Perfil de la organización y navegación entre proyectos | Propuesto; publicar únicamente información aprobada |
| `documentation` | Manual de usuario versionado y referencia de funciones en siete idiomas | Propuesto; estabilizar primero la documentación en el repositorio principal |
| `guldin` | Guldin Framework, arquitectura de aplicaciones nativas y componentes reutilizables | Planificado; no presentar funciones no implementadas como disponibles |
| `vscode-akdlang` | Integración con el editor, gramática, autocompletado, diagnósticos y depurador | Separación propuesta tras probar la compatibilidad entre compilador y editor |
| `examples` | Pequeños tutoriales y demostraciones prácticas independientes | Propuesto; los archivos de pruebas de regresión del núcleo permanecen en el repositorio del compilador |
| [akdCRM](https://github.com/thiagoalanjs/akdCRM) | Demostración de CRM | Repositorio personal existente; transferir solo tras validar los remotos, los secretos y los workflows |
| [SuperMarketAKD](https://github.com/thiagoalanjs/SuperMarketAKD) | Demostración de comercio minorista e inventario | Repositorio personal existente; mismas precauciones para la transferencia |

## Bibliotecas

Mantenga las bibliotecas estándar incluidas con el lenguaje (entre ellas AKMATH, AKMAG, AKTRIX y AKQUALY) en `akdlang` mientras compartan el registro del compilador, el código del entorno de ejecución, la distribución y el Quality Gate obligatorio. La separación de repositorios no justifica introducir una ABI inestable ni duplicar código fuente. Las bibliotecas opcionales distribuidas de forma independiente pueden tener sus propios repositorios cuando se hayan demostrado sus contratos de API, dependencias, empaquetado y compatibilidad. Vincule los proyectos mediante artefactos de versiones publicadas, no mediante una rama en constante cambio.

## Criterios de migración

1. Prepare la descripción general de la organización y el mapa de repositorios. Mantenga privado el repositorio actual; no realice nuevas divulgaciones públicas sin la aprobación del mantenedor.
2. Introduzca la [norma de documentación (en inglés)](DOCUMENTATION-STANDARD.md) y realice una prueba piloto de los siete idiomas. Inventaríe todos los símbolos públicos de la API a partir del registro versionado del compilador y las bibliotecas.
3. Prepare los nuevos repositorios de forma privada cuando proceda, con titularidad, licencias, CI, instrucciones de contribución, compatibilidad de versiones y enlaces verificados. Conserve el historial y las referencias a issues y PRs. Confirme antes de transferir repositorios existentes o cambiar su visibilidad.
4. Separe la documentación, el editor o los ejemplos únicamente después de reproducir la instalación limpia, el Quality Gate existente completo y la compatibilidad entre repositorios. Conserve los puntos de entrada y enlaces existentes durante la transición; esta propuesta no elimina archivos del núcleo ni ramas.
5. Publique versiones mediante PRs revisados; no fusione sin autorización del mantenedor. No promocione un repositorio solo porque tenga un README.

La migración no debe bloquear el desarrollo en curso del compilador o las bibliotecas. Cada cambio es independiente y puede revisarse por separado.
