---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Supported Formats: CommonMark, GFM, YAML & Handlebars"
description: "Formats NucleusFlow supports: CommonMark, GitHub Flavored Markdown, YAML 1.2 frontmatter, Handlebars templates, TOML configuration and minified HTML5."
keywords: "nucleusflow formats, rust commonmark gfm, yaml 1.2 frontmatter, handlebars templates rust, html5 minification, nucleusflow.toml schema"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/formats/"
eyebrow: "Format Specifications"
headline: "Supported Content, Template & Config Formats"
lead: "Input, template, configuration, and output formats across the three-stage pipeline."
nav_features: "true"
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Supported formats"
crumb_section_label: "Docs"
crumb_section_href: "getting-started/"
prev_href: "getting-started/"
prev_label: "Getting started"
next_href: "api/"
next_label: "API and CLI reference"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/formats.md"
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

## Format Support Matrix

NucleusFlow processes structured text and templates through strict, memory-safe Rust parsers with deterministic resource budgets:

| Format Category | Specification / Syntax | Underlying Crate | Default Size Budget | Stage |
| :--- | :--- | :--- | :--- | :--- |
| **Markdown Content** | CommonMark + GitHub Flavored Markdown (GFM) | `pulldown-cmark` 0.13.5 | `10 MB` (`MAX_CONTENT_SIZE`) | Stage 1 (`MarkdownProcessor`) |
| **Document Frontmatter** | YAML 1.2 (`---` fenced header block) | `noyalib` 0.0.58 | `64 KB` (`max_metadata_size`) | Stage 1 (`MarkdownProcessor`) |
| **Layout Templates** | Handlebars (`.hbs`) with partials &amp; helpers | `handlebars` 6.2 | `1 MB` (`max_template_size`) | Stage 2 (`HandlebarsRenderer`) |
| **Pipeline Configuration** | TOML (`nucleusflow.toml`) &amp; Env Overrides | `toml` 0.9.5 + `serde` 1.0 | `1 MB` (`MAX_CONFIG_SIZE`) | Core (`ConfigBuilder`) |
| **Generated Markup** | HTML5 + Schema.org JSON-LD + `<meta>` tags | `minify-html` 0.18.1 | `100 MB` (`max_output_size`) | Stage 3 (`HtmlGenerator`) |

---

## 1. CommonMark &amp; GitHub Flavored Markdown (GFM)

`MarkdownProcessor` uses `pulldown-cmark` 0.13.5 with GFM extensions enabled by default:

* **GFM Tables (`ENABLE_TABLES`)**: Pipe-delimited tables with column alignment (`:---`, `:---:`, `---:`).
* **Footnotes (`ENABLE_FOOTNOTES`)**: Inline footnote references (`[^1]`) and bottom definition blocks.
* **Strikethrough (`ENABLE_STRIKETHROUGH`)**: Double-tilde (`~~deleted~~`) inline formatting.
* **Automated Table of Contents (`with_toc()`)**: Extracts heading hierarchies (`h1` through `h6`), generates URL-safe slugs, and prepends a semantic `<nav class="toc"><ul>...</ul></nav>` block.
* **HTML Allowlist Sanitization (`with_sanitization()`)**: Inspects inline HTML tags against `ALLOWED_HTML_TAGS` (`p`, `div`, `span`, `h1`..`h6`, `ul`, `ol`, `li`, `a`, `img`, `code`, `pre`, `blockquote`, `em`, `strong`, `del`, `table`, `thead`, `tbody`, `tr`, `th`, `td`, `sup`, `sub`, `br`, `hr`) and rejects suspicious patterns (`<script`, `javascript:`, `data:`, `vbscript:`, `onclick`, `onerror`, `onload`, `eval(`).

---

## 2. YAML 1.2 Frontmatter (`noyalib`)

Every Markdown document may begin with a `---` delimited YAML 1.2 frontmatter block parsed by `noyalib` 0.0.58:

```yaml
---
title: "Deterministic Rust Pipelines"
author: "Sebastien Rousseau"
date: "2026-10-31"
description: "Guide to trait-based static site generation."
---
```

* **Validation**: Rejects empty frontmatter blocks and malformed YAML mappings with a typed `ProcessingError::InvalidFrontmatter`.
* **Automatic Schema.org JSON-LD Synthesis**: Valid frontmatter mappings are serialized into a `<script type="application/ld+json">` block with `@context: "https://schema.org"` and `@type: "Article"` when rendered through `MarkdownProcessor`.

---

## 3. Handlebars Templates (`.hbs`)

`HandlebarsRenderer` (`HtmlTemplateRenderer`) compiles `.hbs` templates using `handlebars` 6.2 and caches compiled templates inside an `Arc<parking_lot::RwLock<Handlebars>>`:

* **Context Variables**: Standard page fields (`title`, `description`, `content`, `author`, `date`) and custom metadata key-value pairs.
* **Reusable Partials (`with_partial`)**: Register shared layout components such as headers, footers, and navigation menus.
* **Custom Helpers (`with_helper` / `TemplateHelper` trait)**: Implement the `TemplateHelper` trait (`fn execute(&self, args: &[Value]) -> Result<Value, ProcessingError>`) or use the built-in `UppercaseHelper`.
* **Strict Mode (`with_strict_mode`)**: Verifies that every `&#123;&#123;variable&#125;&#125;` referenced in the template exists in the rendering context before execution, returning `ProcessingError::TemplateDataError` if any required key is missing.
* **Balanced Brace Verification**: Pre-validates template syntax for matching `&#123;&#123;` and `&#125;&#125;` delimiters before invoking the compiler.

---

## 4. HTML5 Output &amp; Minification

`HtmlGenerator` (`HtmlOutputGenerator`) transforms rendered template output into production-ready HTML5 files:

* **HTML5 Structural Validation**: Validates tag nesting and closing order while properly recognizing HTML5 void elements (`area`, `base`, `br`, `col`, `embed`, `hr`, `img`, `input`, `link`, `meta`, `param`, `source`, `track`, `wbr`) and optional-closing elements (`p`, `dt`, `dd`, `li`, `option`, `thead`, `th`, `tbody`, `tr`, `td`, `tfoot`, `colgroup`).
* **Escaped `<meta>` Injection (`with_meta_tags`)**: Escapes `&`, `<`, `>`, `"`, and `'` in metadata keys and values and injects `<meta name="..." content="...">` into `<head>`.
* **Sub-10 µs Minification (`with_minification`)**: Uses `minify-html` 0.18.1 to minify HTML, inline CSS (`minify_css: true`), and inline JavaScript (`minify_js: true`) while preserving closing tags for strict validator compatibility.
* **Pretty-Printing (`without_minification`)**: Indents nested HTML elements cleanly for local debugging and snapshot inspection.

---

## 5. Multi-Environment Configuration (`nucleusflow.toml`)

`ConfigBuilder` loads TOML configuration files, validates numerical bounds, and optionally applies environment variable overrides:

```toml
profile = "production"

[content]
max_content_size = 10485760
max_metadata_size = 65536
allowed_extensions = ["md", "markdown"]
validate_markdown = true
allow_html = false

[templates]
max_template_size = 1048576
cache_ttl = 3600
max_cache_size = 104857600
allowed_extensions = ["hbs", "handlebars"]

[output]
max_output_size = 104857600
file_permissions = 0o644
create_Backup = false
max_concurrent_ops = 10

[custom]
site_url = "https://nucleusflow.com"
```
