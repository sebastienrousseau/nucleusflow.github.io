---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Security & Memory Safety: Zero Unsafe Rust & XSS Defense"
description: "NucleusFlow security: #![forbid(unsafe_code)], property-tested path traversal rejection, HTML allowlist sanitization, bounded DoS budgets, supply chain checks."
keywords: "nucleusflow security, rust forbid unsafe_code, markdown xss sanitization, path traversal protection rust, cargo-deny audit, static site security"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/security/"
eyebrow: "Defense in Depth"
headline: "Security & Memory-Safe Rust"
lead: "Crate-wide #![forbid(unsafe_code)], path traversal prevention, and HTML sanitization."
nav_security: "true"
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Security"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
prev_href: "benchmarks/"
prev_label: "Benchmarks"
next_href: "use-cases/"
next_label: "Use cases"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/security.md"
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

## 1. Crate-Wide `#![forbid(unsafe_code)]` (ADR-0001)

Both `src/lib.rs` and `src/main.rs` declare `#![forbid(unsafe_code)]` at the crate root. Any attempt to introduce an `unsafe` block fails compilation immediately. Combined with `cargo-deny` and `cargo-audit` in CI, NucleusFlow eliminates buffer overflows, use-after-free bugs, and undefined memory behavior across its content processing pipeline.

---

## 2. Path Traversal Prevention (ADR-0003)

Static site generators read content files, templates, and static assets from disk and mirror directory structures into output trees. NucleusFlow enforces strict path validation at every I/O boundary:

* **`FileContentProcessor` (`sanitize_path`)**: Rejects any path containing `..` parent traversal segments, null bytes (`\0`), or leading `/` root escapes before opening a file, returning `ProcessError::InvalidInput`.
* **`HtmlGenerator::copy_assets_to`**: Verifies that every cached relative asset path contains no `..` components before creating subdirectories or writing output files.
* **Property-Based Fuzzing (`proptest 1.6`)**: Path sanitization invariants are continuously fuzz-tested against arbitrary string inputs in the test suite.

---

## 3. HTML Allowlist Sanitization &amp; XSS Prevention

When `ContentProcessor::new().with_sanitization()` is active, `MarkdownProcessor` enforces a two-layer filter on rendered HTML:

1. **Tag Allowlist (`ALLOWED_HTML_TAGS`)**: Only permits `p`, `div`, `span`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `ul`, `ol`, `li`, `a`, `img`, `code`, `pre`, `blockquote`, `em`, `strong`, `del`, `table`, `thead`, `tbody`, `tr`, `th`, `td`, `sup`, `sub`, `br`, and `hr`. Any unapproved tag (such as `<script>`, `<iframe>`, `<object>`, `<embed>`, `<form>`, or `<style>`) triggers `ProcessingError::HtmlSanitizationError`.
2. **Suspicious Pattern Blocker**: Scans for `javascript:`, `data:`, `vbscript:`, `onclick`, `onerror`, `onload`, and `eval(`, blocking dangerous URI schemes and inline event handlers.
3. **Escaped `<meta>` Injection**: `HtmlGenerator` escapes `&`, `<`, `>`, `"`, and `'` in all `<meta>` tag names and values before inserting them into `<head>`.

---

## 4. Deterministic Denial-of-Service (DoS) Budgets

Every stage enforces explicit upper bounds so untrusted or malformed files cannot exhaust process memory:

| Resource Budget | Default Limit | Enforced By |
| :--- | :--- | :--- |
| **Markdown Content Size** | `10 MB` (`10,485,760` bytes) | `MarkdownProcessor::MAX_CONTENT_SIZE` &amp; `ContentConfig` |
| **Frontmatter Metadata Size** | `64 KB` (`65,536` bytes) | `ContentConfig::max_metadata_size` |
| **Template File Size** | `1 MB` (`1,048,576` bytes) | `TemplateConfig::max_template_size` |
| **Template Cache Memory** | `100 MB` (`104,857,600` bytes) | `TemplateConfig::max_cache_size` |
| **Configuration File Size** | `1 MB` (`1,048,576` bytes) | `ConfigBuilder::MAX_CONFIG_SIZE` |
| **Generated Output Size** | `100 MB` (`104,857,600` bytes) | `OutputConfig::max_output_size` |
| **Environment Variable Filter** | Blocks `PATH`, `HOME`, `USER`, `SHELL` | `ConfigBuilder::is_safe_env_var` |

---

## 5. Vulnerability Disclosure Policy (RFC 9116)

Report suspected vulnerabilities privately via [GitHub Security Advisories](https://github.com/sebastienrousseau/nucleusflow/security/advisories/new). Machine-readable disclosure metadata is published at [`/.well-known/security.txt`](/.well-known/security.txt). Initial acknowledgement is provided within **48 hours**.
