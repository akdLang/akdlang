# akdLang SE 1.0.0-beta.1 — candidata de aceptación beta

[🇺🇸 English](RELEASE-1.0.0-beta.1.md) · [🇧🇷 Português (Brasil)](RELEASE-1.0.0-beta.1.pt-BR.md) · [🇪🇸 Español](RELEASE-1.0.0-beta.1.es-ES.md) · [🇫🇷 Français](RELEASE-1.0.0-beta.1.fr-FR.md) · [🇩🇪 Deutsch](RELEASE-1.0.0-beta.1.de-DE.md) · [🇯🇵 日本語](RELEASE-1.0.0-beta.1.ja-JP.md) · [🇨🇳 简体中文](RELEASE-1.0.0-beta.1.zh-CN.md)

**Estado:** Candidata beta aún no publicada, destinada a pruebas. Última versión publicada: alpha.1. La plataforma de paquetes admitida sigue siendo Ubuntu 24.04 LTS sobre Linux x86-64; las demás distribuciones son experimentales hasta que se verifiquen.

## Congelación de funcionalidades

El conjunto de funcionalidades del lenguaje queda congelado en la base de desarrollo existente: clases e interfaces, espacios de nombres, excepciones, List y Map y las 31 bibliotecas estándar. Antes de la versión estable, solo se contemplan correcciones de errores y de seguridad, documentación, pruebas y distribución. No se prevén nuevas funcionalidades del lenguaje ni nuevas API de bibliotecas.

## Criterios de aceptación

El Quality Gate completo debe superarse sin regresiones, incluidas las pruebas de memoria y de estrés del GC, los sanitizadores, el editor, la documentación, las aplicaciones y la instalación limpia del paquete. El paquete y la extensión del editor deben proceder de la revisión exacta del código fuente probada. Verifique de forma independiente la instalación, actualización, eliminación, selección de idioma y aplicaciones prácticas representativas. Registre las distribuciones no admitidas y las limitaciones conocidas. La beta no está lista para producción.

## Artefactos y publicación

Los artefactos candidatos previstos son `akdlang_1.0.0-beta.1_amd64.deb`, `akdlang-0.9.201.vsix`, `SHA256SUMS` y `SOURCE_COMMIT`. Compruebe el manifiesto, la versión y la revisión del código fuente. El responsable debe aprobar la revisión final de main antes de etiquetar o publicar; no se afirma que exista un PPA, una firma o una versión pública.

[Guía de instalación](es-ES/install.md) · [Limitaciones conocidas](es-ES/limitations.md)
