---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Use Cases: Documentation, Embedded Pipelines & CI/CD"
description: "Production patterns for NucleusFlow: technical documentation portals, embedded Rust CMS pipelines, CI/CD release notes and sanitized user content."
keywords: "nucleusflow use cases, rust documentation generator, embedded markdown pipeline rust, ci cd static site build, sanitized markdown rendering"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/use-cases/"
eyebrow: "Production Workflows"
headline: "Real-World Use Cases & Integration Patterns"
lead: "How engineering teams deploy NucleusFlow across web portals and backend services."
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Use cases"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
prev_href: "security/"
prev_label: "Security"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/use-cases.md"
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

## 1. Technical Documentation Portals &amp; Developer Hubs

Engineering organizations use the `nucleusflow` CLI (`--template docs`) to compile multi-version product manuals, ADR catalogs, and API guides with zero runtime JavaScript dependencies.

* **Automated Table of Contents (`with_toc`)**: Every documentation page automatically receives a semantic `<nav class="toc">` anchor tree derived from `h1`..`h6` headings.
* **Schema.org JSON-LD Structured Data**: YAML 1.2 frontmatter fields are automatically emitted as `<script type="application/ld+json">` metadata for search engine and LLM indexing.
* **Sub-30 µs Page Compilation**: Rebuild hundreds of documentation pages in milliseconds during local `nucleusflow serve --watch` editing sessions.

---

## 2. Embedded Content Pipelines in Rust Web Services

Because NucleusFlow is architected as a library crate (`nucleusflow = "0.0.11"`) first and a CLI second, Rust web servers (Axum, Actix-Web, Tower) can embed `ContentProcessor`, `HandlebarsRenderer`, and `HtmlGenerator` directly in-process:

```rust
use std::sync::Arc;
use parking_lot::RwLock;
use nucleusflow::{ContentProcessor, HandlebarsRenderer, HtmlGenerator};
use nucleusflow::core::traits::Shareable;

pub struct ContentEngine {
    pub processor: Arc<RwLock<ContentProcessor>>,
    pub renderer: Arc<RwLock<HandlebarsRenderer>>,
    pub generator: Arc<RwLock<HtmlGenerator>>,
}

impl ContentEngine {
    pub fn new() -> Self {
        Self {
            processor: ContentProcessor::new().with_toc().with_sanitization().into_shared(),
            renderer: HandlebarsRenderer::new().with_strict_mode().into_shared(),
            generator: HtmlGenerator::new().with_minification().into_shared(),
        }
    }
}
```

---

## 3. Sanitized User-Submitted Markdown Rendering

Platforms that accept Markdown from external contributors, webhooks, or CMS editors require strict protection against Cross-Site Scripting (XSS) and resource exhaustion:

* **Explicit Tag Allowlist**: `ContentProcessor::new().with_sanitization()` restricts inline HTML to `ALLOWED_HTML_TAGS` (`p`, `div`, `span`, `h1`..`h6`, `ul`, `ol`, `li`, `a`, `img`, `code`, `pre`, `blockquote`, `em`, `strong`, `del`, `table`, `thead`, `tbody`, `tr`, `th`, `td`, `sup`, `sub`, `br`, `hr`).
* **Active Pattern Blocking**: Rejects `javascript:`, `data:`, `vbscript:`, inline event handlers (`onclick`, `onerror`, `onload`), and `eval(` expressions with `ProcessingError::HtmlSanitizationError`.
* **10 MB Input Ceiling**: Prevents denial-of-service memory spikes before invoking the parser.

---

## 4. High-Speed CI/CD Static Publishing &amp; Changelogs

Run `nucleusflow build --minify` inside ephemeral CI runners or distroless containers to compile release notes, security advisories, and compliance reports into static HTML5 artifacts with `0o644` permissions and verified tag balance.
