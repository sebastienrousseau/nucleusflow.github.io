#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify the site's colour pairs meet WCAG 2.2 AAA in light and dark mode.

Reads the tokens from `_layouts/styles.css`, so the check follows the
stylesheet that is served. Text needs 7:1 (1.4.6), borders and the focus
ring 3:1 (1.4.11).

Run: python3 audit/contrast.py
"""

import re
import sys
from pathlib import Path

STYLES = Path(__file__).resolve().parent.parent / "_layouts" / "styles.css"
MODES = (
    ("light", ':root[data-theme="light"]'),
    ("dark", ':root[data-theme="dark"]'),
)
TEXT, NON_TEXT = 7.0, 3.0
PAIRS = (
    # (label, foreground token, background token, minimum ratio)
    ("body text / page", "--ink", "--bg", TEXT),
    ("body text / surface", "--ink", "--surface", TEXT),
    ("secondary text / page", "--ink-soft", "--bg", TEXT),
    ("secondary text / surface", "--ink-soft", "--surface", TEXT),
    ("muted text / page", "--ink-muted", "--bg", TEXT),
    ("muted text / surface", "--ink-muted", "--surface", TEXT),
    ("muted text / soft surface", "--ink-muted", "--surface-soft", TEXT),
    ("link / page", "--accent", "--bg", TEXT),
    ("link / surface", "--accent", "--surface", TEXT),
    ("link / soft surface", "--accent", "--surface-soft", TEXT),
    ("hovered link / surface", "--accent-hover", "--surface", TEXT),
    ("button label / accent", "--accent-ink", "--accent", TEXT),
    ("badge text / accent tint", "--on-accent-soft", "--accent-soft", TEXT),
    ("focus ring / page", "--focus", "--bg", NON_TEXT),
    ("focus ring / surface", "--focus", "--surface", NON_TEXT),
    ("border / page", "--line", "--bg", NON_TEXT),
    ("border / surface", "--line", "--surface", NON_TEXT),
)


def _lin(c: float) -> float:
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(fg: str, bg: str) -> float:
    la, lb = _luminance(fg), _luminance(bg)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def tokens(css: str, selector: str) -> dict[str, str]:
    """The `--name: #rrggbb` declarations of the block `selector` opens."""
    block = css[css.index(selector) :]
    block = block[: block.index("}")]
    return dict(re.findall(r"(--[a-z-]+):\s*(#[0-9a-fA-F]{6});", block))


def main() -> int:
    css = STYLES.read_text(encoding="utf-8")
    failed = 0
    for mode, selector in MODES:
        colours = tokens(css, selector)
        for label, fg, bg, need in PAIRS:
            got = ratio(colours[fg], colours[bg])
            failed += got < need
            verdict = "PASS" if got >= need else "FAIL"
            print(
                f"{verdict}  {mode:5}  {label:25} {colours[fg]} on {colours[bg]}"
                f"  {got:5.2f}:1 (needs {need:g}:1)"
            )
    print(f"contrast: {failed} pair(s) below the minimum")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
