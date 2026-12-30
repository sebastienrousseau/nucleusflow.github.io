---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Accessibility Statement (WCAG 2.2 Level AAA) | NucleusFlow"
description: "WCAG 2.2 Level AAA statement for nucleusflow.com: 7.0:1+ colour contrast, keyboard navigation, semantic landmarks and reduced motion support."
keywords: "nucleusflow accessibility, wcag 2.2 aaa compliance, accessible documentation, contrast ratio verification"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/accessibility/"
eyebrow: "WCAG 2.2 Level AAA"
headline: "Accessibility Statement"
lead: "Engineered and continuously audited to meet WCAG 2.2 Level AAA contrast and structure."
crumb_label: "Accessibility"
brand_name: "NucleusFlow"
nav_extra_label: "Benchmarks"
nav_extra_url: "/benchmarks/"
nav_install_label: "Install"
nav_install_href: "getting-started/"
nav_repo_label: "NucleusFlow source code"
label_features: "Formats"
slug_features: "formats/"
slug_contribute: "contributing/"
slug_documentation: "api/"
label_command_reference: "API and CLI reference"
slug_migration: "architecture/"
migration_label: "Architecture"
label_verifying: "Security"
label_api_reference: "Rust docs (docs.rs)"
slug_made_with: "made-with-ssg/"
favicon_url: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
touch_icon_url: "https://cloudcdn.pro/nucleusflow/v1/icons/192x192.png"
logo: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
og_image: "https://cloudcdn.pro/stocks/images/corporate-finance-1200.webp"
og_image_width: "1200"
og_image_height: "742"
form_origin: "https://formspree.io"
app_id: "software"
app_name: "NucleusFlow"
app_description: "Fast, flexible, and secure static site generator and content processing pipeline in Rust with zero unsafe code."
app_os: "Linux, macOS, Windows"
app_language: "Rust"
app_price_currency: "GBP"
app_license: "[\"https://opensource.org/licenses/Apache-2.0\", \"https://opensource.org/licenses/MIT\"]"
repo_url: "https://github.com/sebastienrousseau/nucleusflow"
repo_label: "Source code"
package_url: "https://crates.io/crates/nucleusflow"
package_label: "crates.io"
api_url: "https://docs.rs/nucleusflow"
author_name: "Sebastien Rousseau"
author_url: "https://sebastienrousseau.com/"
author_same_as: "https://github.com/sebastienrousseau"
licence_href: "terms/"
footer_tagline: "Fast, flexible, and secure static site generator and content processing pipeline in Rust with zero unsafe code."
copyright_year: "2026"
copyright_url: "https://sebastienrousseau.com/"
copyright_holder: "Sebastien Rousseau"
licence_note: "Dual-licensed under Apache-2.0 or MIT."
---

## 1. Conformance Status

**NucleusFlow (`nucleusflow.com`)** targets and enforces **Web Content Accessibility Guidelines (WCAG) 2.2 Level AAA** across all 20 documentation routes. Every build runs automated contrast verification (`python3 audit/contrast.py`), HTML5/WCAG structural validation (`npx html-validate "public/**/*.html"`), `ssg audit`, and pa11y on every page in the sitemap.

---

## 2. Verified Colour Contrast (`>= 7.0:1` AAA)

The colours are read from the site's stylesheet on every build. Text pairs must reach `7:1` (WCAG 1.4.6, Level AAA); borders and the focus ring must reach `3:1` (WCAG 1.4.11):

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

---

## 3. Assistive Technology &amp; Interaction Features

* **Keyboard Navigation &amp; Skip Link**: Every page opens with a `<a class="skip-link" href="#main">Skip to main content</a>` link, high-contrast `:focus-visible` outlines, and `Escape` key dismissal for mobile navigation and search modals.
* **Semantic Landmarks &amp; Heading Hierarchy**: Every route contains exactly one `<header>`, one `<main id="main">`, one `<h1>`, and one `<footer>`, with no skipped heading levels (`h1` -> `h2` -> `h3`).
* **Reduced Motion**: Respects `prefers-reduced-motion: reduce` by disabling animations and smooth scrolling.
* **Generated Content Accessibility**: The core `nucleusflow` library itself emits semantic `<nav class="toc">` landmarks when `with_toc()` is enabled.
