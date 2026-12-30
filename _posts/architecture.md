---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Pipeline Architecture: Three-Stage Trait Design"
description: "NucleusFlow's three-stage Rust architecture: ContentProcessor, HandlebarsRenderer with RwLock caching, HtmlGenerator, and the architecture decision records."
keywords: "nucleusflow architecture, rust static site generator design, trait-based content pipeline, parking_lot RwLock template cache, rust ADR, memory-safe ssg"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/architecture/"
eyebrow: "System Design"
headline: "Three-Stage Pipeline Architecture"
lead: "How NucleusFlow processes Markdown, templates, and HTML5 with deterministic concurrency."
nav_migration: "true"
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Architecture"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
prev_href: "api/"
prev_label: "API and CLI reference"
next_href: "benchmarks/"
next_label: "Benchmarks"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/architecture.md"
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

## 1. End-to-End Execution Flow

NucleusFlow decouples static site generation into three composable stages coordinated by `NucleusFlow`:

1. **Configuration and CLI**: `ConfigBuilder` merges `nucleusflow.toml` with `NUCLEUSFLOW_*` environment variables; `clap` 4.5 parses the command line.
2. **Stage 1**: `ContentProcessor` (`Processor`): Enforces the 10 MB input cap and path traversal checks, extracts YAML 1.2 frontmatter (`noyalib` 0.0.58), parses CommonMark + GFM tables and footnotes (`pulldown-cmark` 0.13.5), builds `<nav class="toc">` and Schema.org JSON-LD metadata, enforces `ALLOWED_HTML_TAGS` and blocks XSS attribute and URI patterns.
3. **Stage 2**: `HandlebarsRenderer` (`TemplateRenderer`): Validates balanced braces and strict-mode context variables, reads compiled `.hbs` templates from `Arc<parking_lot::RwLock<...>>`, evaluates partials and custom `TemplateHelper` implementations.
4. **Stage 3**: `HtmlGenerator` (`Generator`): Verifies HTML5 tag balance (void and optional-close aware), injects HTML-escaped `<meta>` tags into `<head>`, minifies HTML, CSS and JS (`minify-html` 0.18.1) or pretty-prints, copies cached static assets and writes output files (`0o644` permissions).

---

## 2. Crate Module Layout

The `nucleusflow` workspace is organized into focused modules with strict complexity ceilings (`<= 10` cyclomatic complexity, `<= 15` cognitive complexity per function):

| Source File | Responsibility |
| :--- | :--- |
| `src/lib.rs` | Top-level `NucleusFlow` orchestrator, `NucleusFlowConfig`, crate-level `#![forbid(unsafe_code)]`, and public re-exports |
| `src/main.rs` | Binary entrypoint initializing structured logging (`dtt` + `log`) and dispatching CLI subcommands |
| `src/cli.rs` | Declarative `clap` 4.5 command-line parser (`new`, `build`, `serve`) and argument validation |
| `src/core/config.rs` | `Config`, `ConfigBuilder`, `Profile`, `ContentConfig`, `TemplateConfig`, `OutputConfig`, and safe environment variable merging |
| `src/core/traits.rs` | Core abstraction traits (`Processor`, `Transform`, `Generator`, `Validator`, `ProcessingContext`, `Shareable`) |
| `src/core/error.rs` | Structured `ProcessingError` enum (`thiserror` 2.0) covering all validation, parsing, template, and I/O failures |
| `src/process.rs` | `FileContentProcessor` with path sanitization (`sanitize_path`), file extension allowlists, and `ProcessError` |
| `src/processors/markdown.rs` | `MarkdownProcessor` implementing CommonMark + GFM parsing, YAML frontmatter extraction, TOC generation, and HTML sanitization |
| `src/template.rs` | `HtmlTemplateRenderer` wrapping `handlebars::Handlebars` in `Arc<parking_lot::RwLock<...>>`, partial management, and `UppercaseHelper` |
| `src/generators/html.rs` | `HtmlOutputGenerator` implementing HTML5 tag balance verification, `<meta>` injection, `minify-html` integration, and asset caching |

---

## 3. Concurrency &amp; `parking_lot::RwLock` Caching

Static site builds are heavily read-biased: templates and configuration are compiled once at startup and read concurrently across hundreds or thousands of content pages.

* **Zero Poisoning Overhead**: NucleusFlow uses `parking_lot::RwLock` (`0.13`) rather than `std::sync::RwLock`, avoiding lock poisoning overhead and providing compact, fast uncontended read locks.
* **Blanket `Shareable` Trait**: Every component implementing `Send + Sync + 'static` automatically gains `.into_shared()`, wrapping the instance in `Arc<RwLock<Self>>` for multi-threaded pipeline execution.
* **Async Runtime Compatibility**: `ConfigBuilder` supports asynchronous reload tasks on `tokio` (`1.47`) while keeping the core parsing and rendering path synchronous and allocation-lean.

---

## 4. Architectural Decision Records (ADRs)

All load-bearing architectural invariants in the `nucleusflow` repository are documented under `docs/adr/`:

| ADR | Title | Status | Core Invariant |
| :--- | :--- | :--- | :--- |
| **ADR-0001** | Zero Unsafe Rust Policy | Accepted | Enforces `#![forbid(unsafe_code)]` at the crate roots (`src/lib.rs` and `src/main.rs`) and audits dependencies via `cargo-deny`. |
| **ADR-0002** | Deterministic Rendering Pipeline | Accepted | Separates content parsing, template evaluation, and HTML generation behind deterministic traits synchronized with `parking_lot::RwLock`. |
| **ADR-0003** | Path Traversal Rejection | Accepted | Rejects `..`, null bytes, and leading slashes in `sanitize_path` before any filesystem read or write, verified by `proptest` fuzzing. |
