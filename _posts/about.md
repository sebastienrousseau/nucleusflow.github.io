---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "About NucleusFlow: Engineering Principles & Governance"
description: "The engineering philosophy behind NucleusFlow, maintained by Sebastien Rousseau: memory-safe Rust, deterministic performance and WCAG 2.2 AAA accessibility."
keywords: "about nucleusflow, sebastien rousseau, rust open source, memory-safe static site generator, nucleusflow governance"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/about/"
eyebrow: "Project & Governance"
headline: "About NucleusFlow"
lead: "Built in London with memory-safe Rust, deterministic engineering, and zero telemetry."
crumb_label: "About"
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

## 1. Mission &amp; Design Philosophy

**NucleusFlow** (`nucleusflow`) was created to bridge the gap between monolithic static site generator binaries and low-level Markdown parsers. Engineering teams frequently need the same reliable content processing pipeline in two places: on the command line for static documentation builds, and inside Rust backend services for dynamic rendering and validation.

NucleusFlow is guided by four core engineering invariants:

1. **Zero Unsafe Code (`#![forbid(unsafe_code)]`)**: Memory safety is non-negotiable when parsing untrusted Markdown, YAML frontmatter, and HTML templates.
2. **Composable Trait Boundaries**: Content processing (`Processor`), template rendering (`TemplateRenderer`), and output generation (`Generator`) are cleanly separated so any stage can be swapped, mocked, or embedded independently.
3. **Deterministic Resource Budgets**: Every stage enforces explicit byte caps (`10 MB` content, `64 KB` metadata, `1 MB` template, `100 MB` cache) to guarantee predictable latency (`~28.0 µs` per page).
4. **Zero Telemetry**: Neither the `nucleusflow` library/CLI nor the `nucleusflow.com` documentation portal makes outbound analytics, telemetry, or tracking requests.

---

## 2. Ecosystem Synergy

NucleusFlow builds upon and integrates with open-source Rust crates maintained by [Sebastien Rousseau](https://sebastienrousseau.com/):

* **[noyalib](https://crates.io/crates/noyalib)**: Pure-Rust, memory-safe YAML 1.2 parser powering NucleusFlow's frontmatter extraction.
* **[dtt](https://crates.io/crates/dtt)**: Date, time, and timezone utilities for structured build timestamps.
* **[ssg](https://static-site-generator.com/)**: The Static Site Generator compiling this documentation portal (`nucleusflow.com`).
* **[Skeletonic CSS](https://skeletonic.com/)**: Lightweight, WCAG 2.2 Level AAA CSS layout foundation.

The [acknowledgements](/thanks/) list every project NucleusFlow and this website build on.

---

## 3. Governance &amp; Maintainer

NucleusFlow is authored and maintained by **[Sebastien Rousseau](https://sebastienrousseau.com/)** in London, United Kingdom. All architectural changes, releases, and security advisories are managed transparently on GitHub:

* **Core Rust Library &amp; CLI**: [github.com/sebastienrousseau/nucleusflow](https://github.com/sebastienrousseau/nucleusflow)
* **Documentation Portal**: [github.com/sebastienrousseau/nucleusflow.github.io](https://github.com/sebastienrousseau/nucleusflow.github.io)
* **Crates.io Package**: [crates.io/crates/nucleusflow](https://crates.io/crates/nucleusflow)
* **API Documentation**: [docs.rs/nucleusflow](https://docs.rs/nucleusflow)
