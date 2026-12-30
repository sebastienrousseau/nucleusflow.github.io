# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""bundle-css.py joins a page's stylesheets in order, once."""

import base64
import hashlib
import importlib.util
import re
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "bundle-css.py"
SPEC = importlib.util.spec_from_file_location("bundle_css", SCRIPT)
bundle_css = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bundle_css)

PAGE = (
    '<link rel="stylesheet" href="/a.css" integrity="x" />\n'
    '<script src="/early.js"></script>\n'
    '<link rel="stylesheet" href="/b.css">\n'
    '<script src="/_csp/s.js" integrity="y"></script>'
)


def build(tmp_path):
    (tmp_path / "a.css").write_text("p{color:red}", encoding="utf-8")
    (tmp_path / "b.css").write_text("p{color:blue}", encoding="utf-8")
    page = tmp_path / "index.html"
    page.write_text(PAGE, encoding="utf-8")
    bundle_css.main([str(tmp_path)])
    return page.read_text(encoding="utf-8")


def test_one_stylesheet_in_the_original_order(tmp_path):
    html = build(tmp_path)
    (name, digest), = re.findall(
        r'href="/([^"]+\.css)" integrity="sha384-([^"]+)"', html
    )
    data = (tmp_path / name).read_bytes()
    assert data == b"p{color:red}\np{color:blue}"
    assert base64.b64decode(digest) == hashlib.sha384(data).digest()


def test_only_the_search_script_is_deferred(tmp_path):
    html = build(tmp_path)
    assert '<script src="/_csp/s.js" defer' in html
    assert '<script src="/early.js">' in html


def test_a_second_run_changes_nothing(tmp_path):
    once = build(tmp_path)
    bundle_css.main([str(tmp_path)])
    assert (tmp_path / "index.html").read_text(encoding="utf-8") == once


def test_the_generator_highlighter_is_left_out(tmp_path):
    (tmp_path / "highlight.18a792ed.css").write_text("pre{}", encoding="utf-8")
    (tmp_path / "a.css").write_text("p{}", encoding="utf-8")
    (tmp_path / "index.html").write_text(
        '<link rel="stylesheet" href="/a.css">\n'
        '<link rel="stylesheet" href="/highlight.18a792ed.css">',
        encoding="utf-8",
    )
    bundle_css.main([str(tmp_path)])
    (sheet,) = tmp_path.glob("site.*.css")
    assert sheet.read_text(encoding="utf-8") == "p{}"
    assert not list(tmp_path.glob("highlight*"))


def test_code_blocks_keep_their_text_without_the_highlighter_spans():
    html = '<span>a</span><pre class="highlight"><code><span class="k">let</span> x &lt; 1;</code></pre>'
    assert bundle_css.bundle_page(Path(), html) == (
        '<span>a</span><pre class="highlight"><code>let x &lt; 1;</code></pre>'
    )
