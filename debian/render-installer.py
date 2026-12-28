#!/usr/bin/env python3
"""Materialize the upstream version in the staged debconf template."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
version_header = (root / "version.h").read_text(encoding="utf-8")
match = re.search(r'^#define AKDLANG_VERSION "([0-9][0-9A-Za-z.+~-]*)"$',
                  version_header, re.MULTILINE)
if not match:
    raise SystemExit("Missing or invalid AKDLANG_VERSION")
template = Path(sys.argv[1])
text = template.read_text(encoding="utf-8")
token = "@AKDLANG_VERSION@"
if text.count(token) != 1:
    raise SystemExit("Installer template must contain exactly one version placeholder")
template.write_text(text.replace(token, match.group(1)), encoding="utf-8")
