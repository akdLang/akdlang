#!/usr/bin/env python3
"""Allow only individually reviewed, content-pinned scanner findings."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

FIELDS = ("RuleID", "File", "Commit", "StartLine")


def key(row):
    return tuple(row.get(field) for field in FIELDS)


def source_line(row, root):
    path = pathlib.PurePosixPath(row["File"])
    if path.is_absolute() or ".." in path.parts or not path.parts or path.parts[0] == ".git":
        raise ValueError("Invalid finding path")
    commit = row["Commit"]
    line = row["StartLine"]
    if type(line) is not int or line < 1:
        raise ValueError("Invalid line number")
    if commit:
        if not re.fullmatch(r"[0-9a-f]{40}", commit):
            raise ValueError("Invalid finding commit")
        content = subprocess.check_output(
            ["git", "show", f"{commit}:{path}"], cwd=root, stderr=subprocess.DEVNULL
        )
    else:
        target = (root / path).resolve()
        if not target.is_relative_to(root) or not target.is_file():
            raise ValueError("Invalid finding file")
        content = target.read_bytes()
    return content.splitlines()[line - 1]


def review(rows, reviewed, root, mode):
    approved = {key(row): row for row in reviewed}
    if len(approved) != len(reviewed):
        raise ValueError("Duplicate review records")
    safe = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Invalid finding metadata")
        entry = {field: row.get(field) for field in FIELDS}
        match = approved.get(key(entry))
        verified = False
        if match and bool(entry["Commit"]) == (mode == "git"):
            try:
                digest = hashlib.sha256(source_line(entry, root)).hexdigest()
                verified = digest == match["line_sha256"]
            except (OSError, ValueError, IndexError, subprocess.CalledProcessError):
                pass
        entry["reviewed_fixture"] = verified
        safe.append(entry)
    return safe


def main():
    src, dest, rc, mode = sys.argv[1:]
    if mode not in ("git", "dir") or rc not in ("0", "17"):
        raise ValueError("Unexpected scanner mode or exit code")
    report = pathlib.Path(src)
    if not report.exists() and rc != "0":
        raise ValueError("Missing scanner report")
    rows = json.loads(report.read_text()) if report.exists() else []
    if not isinstance(rows, list) or (rc == "17") != bool(rows):
        raise ValueError("Inconsistent scanner report")
    root = pathlib.Path.cwd().resolve()
    reviewed = json.loads((root / "qa/security-reviewed-findings.json").read_text())
    safe = review(rows, reviewed, root, mode)
    pathlib.Path(dest).write_text(json.dumps(safe, indent=2) + "\n")
    unreviewed = sum(not row["reviewed_fixture"] for row in safe)
    print(f"{mode}: {len(safe)} candidates, {unreviewed} unreviewed (values suppressed)")
    return int(unreviewed != 0)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, TypeError, KeyError, IndexError):
        raise SystemExit("Scanner metadata validation failed; inspect securely")
