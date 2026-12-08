#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reduce the built site to what Cloudflare Workers static assets serve.

- ssg writes sitemap.xml, rss.xml, news-sitemap.xml, robots.txt and
  manifest.json into every page directory as well as the root; pages
  link only the root copies, so the nested ones are removed, and the
  news sitemap (the site has no news articles) is removed everywhere.
- Generator state and host files the Worker must not publish are
  removed: .meta/, .ssg-cache/, .ssg-plugin-cache.json, _headers (the
  page CSP is the policy), CNAME and .nojekyll (GitHub Pages only).
- The 404 page is published only as the root 404.html, which the
  Worker serves with status 404, so /404/ is not a 200 page that search
  engines report as a soft 404; its item leaves the RSS, Atom and JSON
  feeds.

Idempotent: a second run leaves the tree unchanged.

Usage: prune-output.py <output-dir>
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

NESTED_COPIES = (
    "sitemap.xml",
    "rss.xml",
    "news-sitemap.xml",
    "robots.txt",
    "manifest.json",
)
DROPPED_FILES = (
    "news-sitemap.xml",
    "CNAME",
    ".nojekyll",
    "_headers",
    ".ssg-plugin-cache.json",
)
DROPPED_DIRS = (".meta", ".ssg-cache", ".ssg")
NOT_FOUND = "404"


def drop_nested_copies(out: Path) -> int:
    removed = 0
    for page in out.rglob("index.html"):
        if page.parent == out:
            continue
        for name in NESTED_COPIES:
            copy = page.parent / name
            if copy.is_file():
                copy.unlink()
                removed += 1
    return removed


def drop_generator_state(out: Path) -> None:
    for name in DROPPED_FILES:
        (out / name).unlink(missing_ok=True)
    for name in DROPPED_DIRS:
        shutil.rmtree(out / name, ignore_errors=True)


def publish_not_found(out: Path) -> None:
    source = out / NOT_FOUND / "index.html"
    target = out / "404.html"
    if source.is_file():
        shutil.copyfile(source, target)
        shutil.rmtree(out / NOT_FOUND)
    if not target.is_file():
        sys.exit(f"prune-output: no 404 page in {out}")
    if 'content="noindex' not in target.read_text(encoding="utf-8"):
        sys.exit(f"prune-output: {target} is not marked noindex")


def _is_not_found(url: str) -> bool:
    return url.rstrip("/").endswith("/" + NOT_FOUND)


def _prune_xml_feed(path: Path, tag: str, link: str) -> None:
    def keep(match: re.Match[str]) -> str:
        found = re.search(link, match.group(0))
        return "" if found and _is_not_found(found.group(1)) else match.group(0)

    text = re.sub(
        rf"\s*<{tag}>.*?</{tag}>",
        keep,
        path.read_text(encoding="utf-8"),
        flags=re.DOTALL,
    )
    path.write_text(text, encoding="utf-8")


def prune_feeds(out: Path) -> None:
    for name, tag, link in (
        ("rss.xml", "item", r"<link>([^<]+)</link>"),
        ("atom.xml", "entry", r'<link href="([^"]+)"'),
    ):
        path = out / name
        if path.is_file():
            _prune_xml_feed(path, tag, link)
    feed_path = out / "feed.json"
    if feed_path.is_file():
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
        feed["items"] = [
            i for i in feed.get("items", []) if not _is_not_found(i.get("url", ""))
        ]
        feed_path.write_text(
            json.dumps(feed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        sys.exit(__doc__.strip().splitlines()[-1])
    out = Path(argv[1])
    removed = drop_nested_copies(out)
    drop_generator_state(out)
    publish_not_found(out)
    prune_feeds(out)
    print(
        f"prune-output: removed {removed} nested copies; 404 published as 404.html only"
    )


if __name__ == "__main__":
    main(sys.argv)
