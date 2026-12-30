# Accessibility & compliance audit - nucleusflow.com

This site targets **WCAG 2.2 level AAA**.

## Colour contrast (WCAG 1.4.6 Contrast Enhanced, AAA)

AAA requires **>= 7:1** for normal text; borders and the focus ring need 3:1
(WCAG 1.4.11). The worst text pair is 7.22:1.

| Mode and pair | Foreground | Background | Contrast | Minimum |
| :--- | :--- | :--- | :--- | :--- |
| Light: body text / page | `#1C1C1E` | `#F0EEE9` | 14.67:1 | 7:1 |
| Light: body text / surface | `#1C1C1E` | `#FAF9F6` | 16.16:1 | 7:1 |
| Light: secondary text / page | `#3A3936` | `#F0EEE9` | 9.96:1 | 7:1 |
| Light: secondary text / surface | `#3A3936` | `#FAF9F6` | 10.97:1 | 7:1 |
| Light: muted text / page | `#4A4743` | `#F0EEE9` | 7.97:1 | 7:1 |
| Light: muted text / surface | `#4A4743` | `#FAF9F6` | 8.77:1 | 7:1 |
| Light: muted text / soft surface | `#4A4743` | `#E7E3DC` | 7.22:1 | 7:1 |
| Light: link / page | `#7F2805` | `#F0EEE9` | 8.20:1 | 7:1 |
| Light: link / surface | `#7F2805` | `#FAF9F6` | 9.03:1 | 7:1 |
| Light: link / soft surface | `#7F2805` | `#E7E3DC` | 7.44:1 | 7:1 |
| Light: hovered link / surface | `#6E2104` | `#FAF9F6` | 10.60:1 | 7:1 |
| Light: button label / accent | `#FFFFFF` | `#7F2805` | 9.51:1 | 7:1 |
| Light: badge text / accent tint | `#6E2104` | `#FBE3D8` | 9.07:1 | 7:1 |
| Light: focus ring / page | `#7F2805` | `#F0EEE9` | 8.20:1 | 3:1 |
| Light: focus ring / surface | `#7F2805` | `#FAF9F6` | 9.03:1 | 3:1 |
| Light: border / page | `#7E7972` | `#F0EEE9` | 3.72:1 | 3:1 |
| Light: border / surface | `#7E7972` | `#FAF9F6` | 4.10:1 | 3:1 |
| Dark: body text / page | `#F0EEE9` | `#1C1C1E` | 14.67:1 | 7:1 |
| Dark: body text / surface | `#F0EEE9` | `#252527` | 13.20:1 | 7:1 |
| Dark: secondary text / page | `#D8D4CC` | `#1C1C1E` | 11.51:1 | 7:1 |
| Dark: secondary text / surface | `#D8D4CC` | `#252527` | 10.35:1 | 7:1 |
| Dark: muted text / page | `#C4BFB6` | `#1C1C1E` | 9.30:1 | 7:1 |
| Dark: muted text / surface | `#C4BFB6` | `#252527` | 8.36:1 | 7:1 |
| Dark: muted text / soft surface | `#C4BFB6` | `#2C2C2F` | 7.61:1 | 7:1 |
| Dark: link / page | `#FFA683` | `#1C1C1E` | 8.94:1 | 7:1 |
| Dark: link / surface | `#FFA683` | `#252527` | 8.04:1 | 7:1 |
| Dark: link / soft surface | `#FFA683` | `#2C2C2F` | 7.32:1 | 7:1 |
| Dark: hovered link / surface | `#FFC2A8` | `#252527` | 9.86:1 | 7:1 |
| Dark: button label / accent | `#1C1C1E` | `#FFA683` | 8.94:1 | 7:1 |
| Dark: badge text / accent tint | `#FFC2A8` | `#3D2318` | 9.32:1 | 7:1 |
| Dark: focus ring / page | `#FFA683` | `#1C1C1E` | 8.94:1 | 3:1 |
| Dark: focus ring / surface | `#FFA683` | `#252527` | 8.04:1 | 3:1 |
| Dark: border / page | `#7D7973` | `#1C1C1E` | 3.93:1 | 3:1 |
| Dark: border / surface | `#7D7973` | `#252527` | 3.54:1 | 3:1 |

Reproduce: `python3 audit/contrast.py`

## Structure & interaction

- **Landmarks**: one `<header>`, one `<main id="main">`, one `<footer>` per
  page; `<nav>` landmarks named Primary, Breadcrumb, Documentation and
  "Previous and next pages".
- **Headings**: single `<h1>` per page, no skipped levels.
- **Keyboard**: skip link, visible `:focus-visible` outline (AAA-contrast),
  Escape closes the mobile menu, no keyboard traps.
- **Motion**: `prefers-reduced-motion` disables transitions and smooth scroll.
- **Themes**: honours `prefers-color-scheme`; a persisted toggle overrides it,
  set before first paint (no flash).
- **Forms**: every control has an associated `<label>`; hints via
  `aria-describedby`.
- **Colour independence**: links are underlined, not colour-only.

## HTML validation

```shell
npx html-validate "public/**/*.html"   # config: .htmlvalidate.json
```

Extends `html-validate:recommended` plus WCAG rules; the whole `public/` tree
passes with zero errors.

## Privacy / best practices

- No cookies, analytics, web fonts, or third-party tracking requests.
- Strict `Content-Security-Policy` on every page (`default-src 'self'`).

## Browser checks

CI runs Lighthouse on five pages and pa11y (axe and HTML_CodeSniffer, WCAG 2.2
AAA) on every page in the sitemap; see `.github/workflows/quality-gate.yml`.
