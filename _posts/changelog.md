---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Changelog: NucleusFlow Library & Documentation"
description: "Complete release history for the NucleusFlow Rust crate (v0.0.1 through v0.0.11) and the nucleusflow.com documentation portal."
keywords: "nucleusflow changelog, nucleusflow releases, v0.0.11 release notes, rust crate history"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/changelog/"
eyebrow: "Release History"
headline: "Release Changelog"
lead: "Version history across the nucleusflow Rust crate and documentation portal."
crumb_label: "Changelog"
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

## Core Library &amp; CLI (`nucleusflow` Crate)

### `v0.0.11` (2026-10-30)

* **Full Pipeline Orchestration**: Connected `NucleusFlow::process()` end-to-end across `ContentProcessor`, `HandlebarsRenderer`, and `HtmlGenerator` with CLI `new`, `build`, and `serve` execution.
* **Dependency &amp; MSRV Modernization**: Raised MSRV to **Rust 1.89.0**, migrated YAML frontmatter parsing to `noyalib 0.0.58`, and upgraded `clap` (`4.5`), `handlebars` (`6.2`), `pulldown-cmark` (`0.13.5`), `minify-html` (`0.18.1`), `toml` (`0.9.5`), `thiserror` (`2.0`), and `criterion` (`0.8`).
* **Architectural &amp; Packaging Suite**: Added `docs/ARCHITECTURE.md`, `docs/BENCHMARKS.md`, `docs/COMPARISON.md`, `docs/MIGRATION-HUGO.md`, `docs/MIGRATION-ZOLA.md`, `docs/ADR` (`0001`..`0003`), and distribution manifests (`pkg/brew`, `pkg/aur`, `pkg/debian`, `pkg/rpm`, `pkg/nix`).

### `v0.0.9` - `v0.0.10`

* **Quality Gate &amp; CI Hardening**: Enforced clippy pedantic lints, SPDX license headers, OpenSSF Scorecard workflows, and deterministic Criterion benchmarks.

### `v0.0.1` - `v0.0.8`

* **Foundation Releases**: Introduced `MarkdownProcessor` (CommonMark + GFM + TOC + HTML sanitization), `HtmlTemplateRenderer` (`parking_lot::RwLock` Handlebars cache + `UppercaseHelper`), `HtmlOutputGenerator` (HTML5 tag balance + `minify-html`), `FileContentProcessor` (`sanitize_path`), and `ConfigBuilder`.

---

## Documentation Website (`nucleusflow.github.io`)

### `v0.0.1` (2026-10-31)

* **Initial Public Launch (`nucleusflow.com`)**: Published 20 WCAG 2.2 Level AAA compliant documentation routes compiled with `ssg 0.0.69` and Skeletonic CSS (`Visage` theme).
* **Cryptographic &amp; AI Readiness**: Added SHA-384 Subresource Integrity (SRI) digests, strict Content-Security-Policy (CSP), CycloneDX 1.5 SBOM (`sbom.cdx.json`), RFC 9116 `security.txt`, and LLM context bundles (`llms.txt` and `llms-full.txt`).
