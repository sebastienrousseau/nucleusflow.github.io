#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Give every page one stylesheet, and load the search script last.

The theme and ssg link four small stylesheets, and ssg adds its search
script without `defer`. A browser fetches each before it paints. This
joins a page's own stylesheets, in the order the page links them, into
one fingerprinted file with its integrity hash, and defers the script.

ssg's code highlighter stylesheet is left out. It outranks the theme's code
blocks, its colours are below 7:1, and it makes long lines scroll in a box a
keyboard cannot reach. The theme's own code blocks wrap and meet WCAG 2.2 AAA.
The `<span>`s it colours have no use without it, so they go too.

Idempotent: a page with one stylesheet is left as it is.

Usage: bundle-css.py <output-dir>
"""

from __future__ import annotations

import base64
import hashlib
import re
import sys
from pathlib import Path

LINK = re.compile(r'<link rel="stylesheet" href="(/[^"/][^"]*)"[^>]*>\n?')
HIGHLIGHTER = re.compile(r"^/highlight(\.[0-9a-f]+)?\.css$")
CODE_BLOCK = re.compile(r'<pre class="highlight.*?</pre>', re.DOTALL)
SPAN = re.compile(r"</?span\b[^>]*>")
SEARCH_SCRIPT = re.compile(r'(<script src="/_csp/[^"]+\.js")(?! defer)')


def write_bundle(out: Path, hrefs: list[str]) -> str:
    """Write the stylesheets joined in order; return the tag that links them."""
    css = "\n".join((out / h[1:]).read_text(encoding="utf-8") for h in hrefs)
    data = css.encode("utf-8")
    name = f"site.{hashlib.sha256(data).hexdigest()[:8]}.css"
    (out / name).write_bytes(data)
    digest = base64.b64encode(hashlib.sha384(data).digest()).decode("ascii")
    return (
        f'<link rel="stylesheet" href="/{name}" '
        f'integrity="sha384-{digest}" crossorigin="anonymous">'
    )


def bundle_page(out: Path, html: str) -> str:
    """The page with one stylesheet link, where the first one was."""
    html = SEARCH_SCRIPT.sub(r"\1 defer", html)
    html = CODE_BLOCK.sub(lambda m: SPAN.sub("", m.group(0)), html)
    linked = LINK.findall(html)
    if len(linked) < 2:
        return html
    hrefs = [h for h in linked if not HIGHLIGHTER.match(h)]
    tag = write_bundle(out, hrefs)
    first = LINK.search(html).start()
    return html[:first] + tag + "\n" + LINK.sub("", html[first:])


def main(argv: list[str]) -> int:
    """Entry point."""
    out = Path(argv[0])
    pages = sorted(out.rglob("*.html"))
    for page in pages:
        html = page.read_text(encoding="utf-8")
        page.write_text(bundle_page(out, html), encoding="utf-8")
    for sheet in out.glob("highlight*.css"):
        sheet.unlink()
    count = len(list(out.glob("site.*.css")))
    print(f"bundle-css: {len(pages)} pages, {count} stylesheet(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
