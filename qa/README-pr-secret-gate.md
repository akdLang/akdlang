# Continuous pull request secret gate

The GitHub Actions check **PR secret scan** scans every pull request targeting
`develop` or `main`, including contributions from forks once the configured
Actions approval policy permits the run. It has no path filters and also scans
integrations pushed to those existing branches. It does not replace the full
pre-publication history and historical CI-artifact audits.

## Verification contract

* Confirm the event base, head and checked-out integration commit; a mismatch,
  missing commit or unexpected non-fast-forward push fails the job.
* Check every introduced commit (including an addition removed by a later
  commit) and the final integrated tree. Gitleaks 8.30.1 is downloaded from its
  official release and the archive is verified against the fixed SHA-256 before
  extracting the executable. Archive traversal is limited to two levels.
* Use the reviewed verifier and exact finding records from the base commit,
  not from proposed files. For initial promotion when the base does not yet
  have the policy, the sole bootstrap policy is the independently reviewed
  immutable commit of PR #156, which must be an ancestor of the proposed head.
* Force the built-in Gitleaks rules; do not honor candidate configurations or
  inline ignore directives. Gitleaks 8.30.1 still loads a source-root
  `.gitleaksignore` with an explicit ignore path, so such a root file is
  prohibited and quarantined from the ephemeral checkout. Committed additions
  remain visible to the Git scan.
* A candidate exception is recognized only if its rule, source path,
  commit/line and exact line hash match a record in the trusted policy.
  A proposed allowlist edit cannot approve itself.
* An unreviewed candidate, scanner failure, missing or inconsistent scanner
  JSON, invalid finding metadata, or unexpected policy configuration fails
  the job. Never print or persist raw findings. The retained report contains
  rule ID, commit, line, a path SHA-256 correlation hash and reviewed status.
  A maintainer can reproduce the scan locally and correlate paths securely.

The scanner is heuristic; it does not prove absence of all possible secrets.
It scans Git objects and the checked-out tree, not external Git LFS objects,
submodule repositories or arbitrary encrypted content. Nested archives beyond
the configured depth and unsupported credential formats have limited coverage.

## Repository enforcement

Configure **PR secret scan** as a required GitHub Actions status check on both
`develop` and `main` after its first successful execution. Require an up-to-date
branch, a pull request and review; disable bypass, force pushes and branch
deletion. Keep write/merge permissions limited to the authorized maintainer.

The job uses the unprivileged `pull_request` event (not
`pull_request_target`), a read-only repository token and checkout without
persisted credentials. It does not execute PR source, verifier or test scripts
as subprocesses. However, GitHub evaluates the workflow YAML of a proposed
revision for `pull_request`: a malicious contributor could propose a workflow
that omits or impersonates the check. Required status names alone do not
establish trust in modified workflow files. Always inspect changes to workflows,
policy and CI/test tooling, require maintainer/CODEOWNERS review, and do not
auto-merge untrusted PRs. Do not enable sending write tokens or secrets to fork
workflows. A passing check is not a substitute for this review.

## Reproduce the regression suite

With the verified Gitleaks 8.30.1 executable available locally:

```sh
python3 qa/test-pr-secret-gate.py /absolute/path/to/gitleaks
```

The tests extract and execute the same shell block as the workflow against
synthetic temporary Git repositories. They test exact reviewed fixtures, new
and transient credentials, modified fixture content, proposed policy/config
bypasses, inline ignore directives, archive contents, and post-merge pushes.
They use invented tokens that were never issued by a service and require no
network connection or credentials.
