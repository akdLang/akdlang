# Public documentation standard

English (en-US) is the canonical language of all new user-facing GitHub documentation. The same information must be available in pt-BR, es-ES, fr-FR, de-DE, ja-JP and zh-CN. The language selector starts with English. Source syntax, identifiers, commands, file paths, API contracts and program output must not be changed by translation. Existing historical records are preserved and labelled as such; they do not substitute for the current manual.

## Function reference template

For every exposed standard-library function, including aliases:

1. Official name, import, signature, types and return value, verified against the implementation and public contract for the documented revision.
2. Concise definition and purpose. For numerical functions, include a GitHub-rendered display-math LaTeX block (`$$` on its own lines), with the general formula and numerical substitution (or a mathematical invariant for predicates and pseudorandom functions). Include the domain, units, assumptions, and worked result. Plain-text notation alone is not sufficient. Keep formulas language-neutral and identical in all seven locales; explain symbols and conditions in the localized prose. For non-mathematical functions, give a concrete use case instead of a fictitious formula.
3. A minimal, complete, executable akdLang program with reproducible expected output, or a deterministic fixture for external services. Use real function names and official syntax. Clearly distinguish exact values from approximations.
4. Defined edge cases, limits, error behavior and relevant precision or resource caveats. Avoid unsubstantiated accuracy, performance or safety claims.
5. Where needed, cite the versioned source, authoritative specification or mathematical reference. No invented references or historical explanations.

See the [logarithms pilot](en/akmath-logarithms.md). The seven-language user manuals and the generated library and diagnostic references share a single versioned source. The 31 detailed library contracts are available in all seven languages. Individual worked examples remain a separate coverage milestone. AI-assisted language review does not constitute native-speaker human approval; technical validation and native-speaker review remain distinct.

## Acceptance criteria

- Every exported function is accounted for by the version-matched registry; no proposed/unimplemented function is labelled as available. Check that signatures, returns, numeric limits and aliases agree with the registry.
- Every translated function page carries the same executable example and expected output, mathematical meaning and constraints. Preserve mathematical notation; localize prose using correct spelling and technical terminology. Use a common glossary for terms such as natural logarithm, determinant and precision.
- Compile and run examples using the release-matched compiler. Independently verify mathematical results and representative domain/boundary cases; compare floating-point values using justified tolerances. For external APIs, use deterministic fixtures and document real integration separately.
- Check links, locale parity, missing pages, and display-math block presence and parity automatically. For GitHub compatibility use `\mathrm{...}` with appropriate spacing instead of `\operatorname{...}`; avoid `\hbox`, `\tag` and legacy `\rm`. Validate rendering of all added formulas using a compatible TeX math renderer and review the mathematical meaning against the executable example; a successful render is not proof of mathematical correctness. The [existing documentation QA](../qa/test-docs.py) must remain green. Extend parity gates with each migrated library; do not mark translation complete while coverage or human language review is pending.
- On API changes, update the English reference and translations in the same delivery or explicitly mark outdated pages and block the affected manual release until aligned. A native-language and technical review checks meaning rather than merely word counts.

## Layout during migration

Keep `docs/en/` as the English master, with `docs/pt-BR/`, `docs/es-ES/`, `docs/fr-FR/`, `docs/de-DE/`, `docs/ja-JP/` and `docs/zh-CN/` mirroring stable relative filenames. The generated API and diagnostic references use the compiler/editor message catalogs in all seven languages. Detailed contracts retain the Portuguese originals and link to all six translated versions. The API indexes use the reviewed contract descriptions while verifying each signature and return type against the versioned registry. The current user manual covers installation, first steps, language, classes, CLI, editor/debugging, diagnostics, library catalog, limitations and licensing. Each release must track the separate completeness of those manual pages, individual library contracts and executable per-function examples; do not present unfinished technical coverage as complete.
