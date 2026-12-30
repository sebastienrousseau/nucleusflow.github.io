---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Frequently Asked Questions (FAQ) | NucleusFlow"
description: "Common questions about NucleusFlow: Rust MSRV 1.89.0, embedding the crate or using the CLI, Handlebars vs Tera and Go templates, sanitization, licensing."
keywords: "nucleusflow faq, rust static site generator questions, nucleusflow vs zola, nucleusflow vs hugo, handlebars rust template engine"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/faqs/"
eyebrow: "Questions & Answers"
headline: "Frequently Asked Questions"
lead: "Technical guidance on NucleusFlow's three-stage Rust architecture, supported formats, microsecond benchmarks, and dual licensing."
nav_faqs: "true"
crumb_label: "FAQ"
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

<section class="faq" aria-labelledby="architecture-questions">
<h2 id="architecture-questions" class="faq-title">Architecture and API</h2>
<div class="faq-list">
<details class="faq-item"><summary>Can I use NucleusFlow as a Rust library inside my own application, or is it only a CLI?</summary><div class="faq-answer"><p>Both. Unlike monolithic static site binaries such as Hugo or Zola, NucleusFlow is published on Crates.io as both a library crate (<code>nucleusflow</code>) and a CLI binary. You can import <code>ContentProcessor</code>, <code>HandlebarsRenderer</code>, <code>HtmlGenerator</code>, or the top-level <code>NucleusFlow</code> orchestrator directly into your Rust services.</p></div></details>
<details class="faq-item"><summary>What is the Minimum Supported Rust Version (MSRV)?</summary><div class="faq-answer"><p>NucleusFlow requires <strong>Rust 1.89.0</strong> or newer (2021 Edition). This floor is verified in CI and enforced at build time by <code>Cargo.toml</code> and <code>build.rs</code>.</p></div></details>
<details class="faq-item"><summary>Is NucleusFlow thread-safe for concurrent rendering?</summary><div class="faq-answer"><p>Yes. Every core stage implements <code>Send + Sync</code> and the blanket <code>Shareable</code> trait (<code>.into_shared()</code>), wrapping instances in <code>Arc&lt;parking_lot::RwLock&lt;Self&gt;&gt;</code> so compiled Handlebars templates and assets can be shared safely across worker threads.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="formats-questions">
<h2 id="formats-questions" class="faq-title">Formats and templates</h2>
<div class="faq-list">
<details class="faq-item"><summary>Which Markdown extensions and frontmatter formats are supported?</summary><div class="faq-answer"><p><code>MarkdownProcessor</code> parses CommonMark plus GitHub Flavored Markdown (GFM tables, footnotes, and strikethrough) via <code>pulldown-cmark</code> 0.13.5, and extracts <code>---</code> fenced YAML 1.2 frontmatter via <code>noyalib</code> 0.0.58.</p></div></details>
<details class="faq-item"><summary>Why does NucleusFlow use Handlebars (.hbs) templates?</summary><div class="faq-answer"><p>Handlebars enforces logic-less templates with clear separation between presentation layouts and Rust business logic, while supporting partials, custom <code>TemplateHelper</code> functions, and strict variable checking via the battle-tested <code>handlebars</code> 6.2 crate.</p></div></details>
<details class="faq-item"><summary>Does NucleusFlow validate and minify HTML5 output automatically?</summary><div class="faq-answer"><p>Yes. <code>HtmlGenerator</code> verifies structural HTML5 tag balance (accounting for void elements like <code>img</code> and <code>meta</code> as well as optional-closing elements like <code>p</code> and <code>li</code>) and minifies HTML, inline CSS, and inline JS in <code>~8.1 µs</code> using <code>minify-html</code> 0.18.1.</p></div></details>
</div>
</section>

<section class="faq" aria-labelledby="security-questions">
<h2 id="security-questions" class="faq-title">Security and licensing</h2>
<div class="faq-list">
<details class="faq-item"><summary>Does NucleusFlow contain any unsafe Rust code?</summary><div class="faq-answer"><p>No. Both the library crate and CLI binary enforce <code>#![forbid(unsafe_code)]</code> at the crate root per ADR-0001.</p></div></details>
<details class="faq-item"><summary>How is NucleusFlow licensed?</summary><div class="faq-answer"><p>NucleusFlow and its documentation are dual-licensed under your choice of the <strong>Apache License, Version 2.0</strong> (<code>LICENSE-APACHE</code>) or the <strong>MIT License</strong> (<code>LICENSE-MIT</code>).</p></div></details>
</div>
</section>

## Have a question not listed here?

Read the [getting started guide](/getting-started/), open an [issue on GitHub](https://github.com/sebastienrousseau/nucleusflow/issues) or [contact the maintainer](/contact/).
