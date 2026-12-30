#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Regression checks on the built public/ tree that Cloudflare serves."""

import os
import re
import sys

REQUIRED_FILES = (
    "robots.txt",
    "sitemap.xml",
    "manifest.json",
    "rss.xml",
    "search-index.json",
    "404.html",
    "llms.txt",
    "llms-full.txt",
    "sw.js",
    "humans.txt",
)
SECURITY_FIELDS = (
    "Contact:",
    "Expires:",
    "Canonical: https://nucleusflow.com/.well-known/security.txt",
)
ENGINE_MARKERS = (
    ("mode-toggle", "Theme Switcher"),
    ("data-ssg-search", "Search slot placement"),
    ("navToggle", "Mobile Nav toggle"),
)
CSP_META = re.compile(r'<meta\s+http-equiv="Content-Security-Policy"\s+content="default-src')


def _read(path):
    if not os.path.isfile(path):
        return ""
    with open(path, encoding="utf-8", errors="ignore") as fp:
        return fp.read()


def check_required_files(site_dir):
    errors = []
    for rf in REQUIRED_FILES:
        fpath = os.path.join(site_dir, rf)
        if not os.path.isfile(fpath) or os.path.getsize(fpath) == 0:
            errors.append(f"Missing or empty essential file: {rf}")
    return errors


def check_security_txt(site_dir):
    # RFC 9116: the disclosure file must be served, complete, at both the
    # standard location and the legacy root path.
    errors = []
    for rel in (".well-known/security.txt", "security.txt"):
        txt = _read(os.path.join(site_dir, rel))
        errors.extend(
            f"{rel} is missing '{field}'"
            for field in SECURITY_FIELDS
            if field not in txt
        )
    return errors


def check_engine_script(site_dir):
    js_files = [
        f
        for f in os.listdir(site_dir)
        if (f.startswith("main.") and f.endswith(".js")) or f == "main.js"
    ]
    if not js_files:
        return ["Missing client engine script (main.js)"]
    errors = []
    for js_f in js_files:
        txt = _read(os.path.join(site_dir, js_f))
        errors.extend(
            f"{js_f} is missing {label}"
            for marker, label in ENGINE_MARKERS
            if marker not in txt
        )
    return errors


def check_html_pages(site_dir):
    errors = []
    for hf in glob_html(site_dir):
        rel = os.path.relpath(hf, site_dir)
        c = _read(hf)
        if not CSP_META.search(c):
            errors.append(f"{rel} missing CSP meta tag")
        if 'class="skip-link"' not in c:
            errors.append(f"{rel} missing skip-link")
    return errors


def run_regression():
    repo_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    site_dir = os.path.join(repo_path, "public")
    print(f"Running Automated Regression Test on: {repo_path}")

    errors = []
    for check in (
        check_required_files,
        check_security_txt,
        check_engine_script,
        check_html_pages,
    ):
        errors.extend(check(site_dir))

    if errors:
        print(f"\n[❌ ERRORS ({len(errors)})]:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("\n[✅ PASSED]: 100% regression tests passed with zero errors!\n")


def glob_html(d):
    res = []
    for r, _, files in os.walk(d):
        for f in files:
            if f.endswith(".html"):
                res.append(os.path.join(r, f))
    return res


if __name__ == "__main__":
    run_regression()
