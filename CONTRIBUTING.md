# akdLang contribution and quality policy

Stability, numerical accuracy and integrity are acceptance requirements. **Every PR to develop or main, including documentation-only changes, must satisfy this policy before merge.**

## Alpha/Beta strategy (owner decision, 2026-12-23)

During Alpha, complete the functional scope and cover essential positive, negative and boundary contracts. Preserve all existing regression tests and run the required workflow. Critical and high-severity failures block integration; document other gaps. During Beta freeze the scope and conduct extended testing of types, boundaries, memory, GC, sanitizers, fuzzing, security, performance, accuracy, real applications and documentation. This decision limits expansion of new combinatorial tests during Alpha; it disables no existing checks or review requirements.

## Approval requirements

- Run the entire required suite against the current integration revision: 100% passing, zero failures, zero skipped tests and zero known regressions.
- Document new and modified cases with verifiable evidence and references to the executed revision.
- Obtain independent technical review of the latest revision (code, tests, numerical accuracy, evidence and coverage). Resolve all review discussions.
- Never merge with missing, pending, cancelled, skipped or failing checks. A prior run does not approve subsequent commits.

The initial baseline is [commit f1d559d](https://github.com/thiagoalanjs/akdlang/commit/f1d559dfd6da08997be9591f62eabd07331f6bee), with 137 scenarios and 2486 checks. These are minimum floors, not current totals. Each PR must preserve all subsequent cases.

| Suite | Minimum | Scope |
|---|---:|---|
| Functional regression | 40 | Compilation, execution, inputs, files, errors |
| Extended | 2330 | Compiler, runtime, libraries, accuracy and negative cases |
| Editor | 69 | Diagnostics, tools, simulated integration, snippets |
| Memory | 38 | Allocation, limits, normal and stress GC |
| Sanitizers | 9 | ASan, UBSan, LeakSanitizer C harness groups |

The extended suite also runs with AKDLANG_GC_STRESS=1; repeated execution and coverage measurements do not increase the original case total. Sanitizers do not directly instrument generated machine code, GMP or libc.

## Test integrity

Include positive, negative, boundary and exception cases where applicable, with reasons when a category does not apply. Mathematical cases must check tolerances, stability, convergence/nonconvergence, extreme values, NaN, infinity, overflow and underflow. Record independent analytical/reference oracles.

Never remove, disable or modify a test simply to pass. Legitimate changes require technical justification, documentation and review of code and oracle. Never substitute observed output for expected output without independent verification. Preserve IDs and history; if an identity legitimately changes, document its mapping and review validation changes.

## Technical review

1. Required CI passes for the actual integration revision.
2. A separate AI agent reviews the latest changes; record what it reviewed and found.
3. The owner gives written merge approval in the PR.

AI cross-review is **not independent human review**. Human review remains required; if unavailable, the owner must explicitly record the exception and authorized revision in the PR (see [PR 60](https://github.com/thiagoalanjs/akdlang/pull/60#issuecomment-8045767455)). Approved by the owner on 2026-12-24, effective from PR 69.

## Documentation and evidence

Follow the [historical test acceptance criteria](docs/testing/aceite.md). Every parameterized case needs scenario/case ID, name, purpose, component, prerequisites, inputs, source, mathematical parameters, reproduction steps, expected/observed results, tolerance, status, test reference, executed commit and evidence. Explicitly explain intentional empty values (e.g. stdin = "") and nonapplicable fields. Missing fields block approval.

Update scenario cards, indexes, [traceability matrix](docs/testing/evidencias/rastreabilidade.tsv), logs and captures as appropriate. Preserve original historical revisions and recompute evidence hashes when the evidence itself changes; verify with sha256sum -c SHA256SUMS. Never fabricate evidence or represent historical outputs as current execution. Historical test identities and report languages remain unchanged by the English layout migration.

## CI and reproduction

The [quality workflow](.github/workflows/qualidade.yml) runs **akdLang QA** on PRs to develop and main, including opening, changes and reopening. It tests the integration SHA; revisao.txt records base, head and tested commit. Check all three.

On Linux x86-64 with Bash, GCC/G++, binutils, gcov, libgmp-dev, Python 3.12 and Node.js, run from the root:

```bash
git fetch origin develop
destination="$(mktemp -d)/evidence"
bash .github/qa/executar.sh origin/develop "$destination"
```

For main, replace develop in both commands. Commit changes first: the script tests recorded HEAD, in isolated temporary copies, with a new output directory; it never reuses old qa-results. Download the correct Actions artifact and verify SHA256SUMS. It contains available logs, JSON/JUnit, Python runner captures, binary identification, coverage and comparison. JSONL byte sequences are hexadecimal. Archive inputs, oracles and actual results before artifact expiry. Interrupted runs may produce partial evidence.

## Coverage and review

Compare executed lines and branches taken at least once in akdlangc.cpp and runtime.c. Base and PR are rebuilt in the same environment. The historical machine-readable field "quedas" in comparacao.json lists decreases. For each decrease publish a report in docs/testing/cobertura/*.md with exact metric key, values, affected code/decisions, risk and justification. Restore coverage where possible. CI verifies the report exists; reviewers judge the explanation.

Passing tests alone do not prove complete functional coverage. Review gaps, regressions, oracle changes, omissions and changes to CI/validation.

## Branch protection

Require PRs, independent approval of the latest change and the **akdLang QA** check on an updated base for develop and main. Dismiss stale approvals, require resolved discussions, block unauthorized direct pushes, force pushes and deletion, including administrators. Restrict rule changes and require CI-file review; verify effective server enforcement.

Workflow/checklist alone do not enforce server protection. While GitHub does not offer protection for this repository, merge only if the owner explicitly records the missing protection and authorized revision in the PR. This exception does not waive passing CI, separate AI cross-review or owner approval. Enable protection before merges once available. Human review exceptions are governed by the technical review section above. As of 2026-12-24, branch protection was not enabled; confirm current configuration before merging.

## Definition of done

Implementation and review complete; tests automated and documented; required campaign passed; evidence available; all acceptance criteria checked; owner authorized merge.
