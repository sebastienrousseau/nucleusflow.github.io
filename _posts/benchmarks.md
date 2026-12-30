---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Benchmarks: Sub-30 Microsecond Rust Content Pipeline"
description: "Criterion 0.8 benchmarks for NucleusFlow on Apple M4 (Rust 1.89.0): ~4.2 µs parse, ~12.5 µs render, ~8.1 µs minify and ~28.0 µs end to end per page."
keywords: "nucleusflow benchmarks, rust static site generator speed, criterion benchmarks rust, pulldown-cmark benchmark, minify-html benchmark, hugo vs zola vs nucleusflow"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/benchmarks/"
eyebrow: "Performance Engineering"
headline: "Sub-30 Microsecond Benchmarks"
lead: "Reproducible Criterion 0.8 latency measurements and ecosystem comparison."
nav_extra_current: "true"
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Benchmarks"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
prev_href: "architecture/"
prev_label: "Architecture"
next_href: "security/"
next_label: "Security"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/benchmarks.md"
issue_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/issues/new/choose"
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

## 1. Benchmark Methodology &amp; Hardware Baseline

All performance numbers reported for NucleusFlow are measured using [Criterion.rs](https://github.com/bheisler/criterion.rs) (`criterion = "0.8"`) in `/benches/processing_benchmark.rs` and can be reproduced locally on any machine.

* **Hardware**: Apple Silicon (M4, macOS)
* **Toolchain**: `rustc 1.89.0` (2021 Edition), `--release` profile (`opt-level = 3`, `lto = true`, `codegen-units = 1`)
* **Harness**: `cargo bench --bench processing_benchmark`

---

## 2. Stage-by-Stage Micro-Benchmarks

| Benchmark Suite | Operation | Median Time | Throughput Equivalent |
| :--- | :--- | :--- | :--- |
| `markdown_processing` | Parse CommonMark + GFM + extract YAML 1.2 frontmatter | **`~4.2 µs`** | ~238,000 docs / sec (single core) |
| `template_rendering` | Evaluate compiled Handlebars layout with nested partials | **`~12.5 µs`** | ~80,000 renders / sec (single core) |
| `html_minification` | Validate HTML5 tags &amp; collapse whitespace (`minify-html`) | **`~8.1 µs`** | ~123,000 pages / sec (single core) |
| `single_page_pipeline` | End-to-end read, parse, render, minify, and write | **`~28.0 µs`** | ~35,700 pages / sec (single core) |

At `~28.0 µs` per page on a single thread, a 1,000-page documentation portal processes through the entire Markdown, Handlebars, and HTML5 minification pipeline in **~28 milliseconds**.

---

## 3. Ecosystem Comparison

How NucleusFlow compares against established static site generators and content engines:

| Feature / Dimension | **NucleusFlow (`v0.0.11`)** | **Zola** | **Hugo** | **Eleventy (11ty)** |
| :--- | :--- | :--- | :--- | :--- |
| **Implementation Language** | Rust (`1.89.0+`) | Rust | Go | JavaScript (Node.js) |
| **Memory Safety Guarantee** | `#![forbid(unsafe_code)]` | Standard Rust | Go GC | V8 GC |
| **Usage Model** | **Library Crate + CLI Binary** | CLI Binary only | CLI Binary only | Node CLI / NPM package |
| **Template Engine** | Handlebars (`.hbs`) | Tera (`.html`) | Go `html/template` | Liquid / Nunjucks / Hbs |
| **Frontmatter Parser** | YAML 1.2 (`noyalib`) | TOML (`+++`) / YAML | YAML / TOML / JSON | YAML / JSON / JS |
| **Built-in HTML Sanitizer** | Yes (`ALLOWED_HTML_TAGS` + XSS filter) | No | Partial | Via external plugins |
| **Built-in HTML5 Minifier** | Yes (`minify-html` in `~8.1 µs`) | Yes | Yes | Via external plugins |
| **Bounded DoS Budgets** | Explicit content, template &amp; cache caps | Unbounded | Unbounded | Unbounded |

---

## 4. Reproducing Benchmarks Locally

Clone the core library repository and run the Criterion benchmark suite:

```bash
git clone https://github.com/sebastienrousseau/nucleusflow.git
cd nucleusflow
cargo bench --bench processing_benchmark
```

HTML latency distribution plots and regression comparisons are written automatically to `target/criterion/report/index.html`.
