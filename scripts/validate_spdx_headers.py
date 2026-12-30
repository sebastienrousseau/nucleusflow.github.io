#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
from __future__ import annotations
import re, subprocess, sys, tomllib
from fnmatch import fnmatch

SOURCE = re.compile(r"\.(py|js|mjs|cjs|sh|css|html|yml|yaml|toml)$|(^|/)Makefile$")
EXEMPT = re.compile(
    r"^public/"
    r"|^_posts/"
    r"|^docs/"
    r"|.*\.min\.(css|js)$"
)
TAGS = ("SPDX-License-Identifier:",)

def declared() -> list[str]:
    """Path patterns whose licence REUSE.toml states in place of a header."""
    with open("REUSE.toml", "rb") as h:
        notes = tomllib.load(h)["annotations"]
    return [n["path"] for n in notes if n.get("SPDX-License-Identifier")]

def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], check=True, capture_output=True, text=True).stdout
    return [f for f in out.splitlines() if SOURCE.search(f) and not EXEMPT.search(f)]

def missing(path: str) -> list[str]:
    with open(path, encoding="utf-8", errors="replace") as h:
        head = "".join(h.readline() for _ in range(10))
    return [t.rstrip(":") for t in TAGS if t not in head]

def main() -> int:
    patterns = declared()
    files = [f for f in tracked() if not any(fnmatch(f, p) for p in patterns)]
    bad = {f: m for f in files if (m := missing(f))}
    for p, tags in sorted(bad.items()):
        print(f"[spdx] {p}: missing {", ".join(tags)}")
    print(f"[spdx] {len(files) - len(bad)} of {len(files)} source files carry their own SPDX header")
    return 1 if bad else 0

if __name__ == "__main__": sys.exit(main())
