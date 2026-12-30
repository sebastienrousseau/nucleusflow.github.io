---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Getting Started with NucleusFlow: CLI & Library"
description: "Install NucleusFlow with Cargo, Homebrew, Nix or Docker, then scaffold a static site or embed the three-stage Rust content pipeline in under five minutes."
keywords: "install nucleusflow, cargo install nucleusflow, rust static site generator tutorial, nucleusflow cli, nucleusflow rust example, nucleusflow.toml"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/getting-started/"
eyebrow: "Quickstart Guide"
headline: "Getting Started with NucleusFlow"
lead: "Install the standalone CLI or embed the Rust crate in under five minutes."
nav_docs: "true"
docs_nav: "true"
pager: "true"
date_label: "31 October 2026"
crumb_label: "Getting started"
next_href: "formats/"
next_label: "Supported formats"
edit_url: "https://github.com/sebastienrousseau/nucleusflow.github.io/edit/main/_posts/getting-started.md"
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

## 1. Prerequisites &amp; Toolchain Floor

NucleusFlow requires **Rust 1.89.0** or later (2021 Edition). The Minimum Supported Rust Version (MSRV) is enforced at compile time via `Cargo.toml` (`rust-version = "1.89.0"`) and `build.rs`.

---

## 2. Installation

### As a Rust Library Dependency

Add `nucleusflow` to your project's `Cargo.toml`:

```toml
[dependencies]
nucleusflow = "0.0.11"
```

Or run `cargo add`:

```bash
cargo add nucleusflow
```

### As a Standalone Command-Line Binary

Install the `nucleusflow` CLI directly from [Crates.io](https://crates.io/crates/nucleusflow):

```bash
cargo install nucleusflow --locked
```

### System Package Managers &amp; Containers

NucleusFlow ships native packaging definitions across major operating systems in the upstream repository (`pkg/`):

| Channel | Command / Manifest | Notes |
| :--- | :--- | :--- |
| **Cargo** | `cargo install nucleusflow --locked` | Builds from source with Rust 1.89.0+ |
| **Homebrew** | `brew install pkg/brew/nucleusflow.rb` | macOS &amp; Linux formula |
| **Nix Flakes** | `nix run github:sebastienrousseau/nucleusflow` | Reproducible flake (`pkg/nix/flake.nix`) |
| **Arch Linux (AUR)** | `makepkg -si` in `pkg/aur/` | Builds from signed release tarball |
| **Debian / Ubuntu** | `dpkg-buildpackage -us -uc -b` | Includes binary, manpage `nucleusflow.1`, completions |
| **Fedora / RHEL** | `rpmbuild -ba pkg/rpm/nucleusflow.spec` | RPM spec with manpage and shell completions |
| **GNU Make** | `make install PREFIX=/usr/local` | Installs binary, manpage, and bash/zsh/fish/pwsh completions |

---

## 3. CLI Quick Start

### Step 1: Scaffold a New Site

Create a new project directory using one of the built-in starter templates (`blog`, `docs`, or `portfolio`):

```bash
nucleusflow new my-docs --template docs
cd my-docs
```

This creates a standard directory layout with `content/`, `templates/`, `public/`, and `nucleusflow.toml`.

### Step 2: Build the Static Site

Compile all Markdown files in `content/` through your Handlebars layouts in `templates/` and write minified HTML5 to `public/`:

```bash
nucleusflow build \
  --content-dir content \
  --output-dir public \
  --template-dir templates \
  --minify \
  --config nucleusflow.toml
```

### Step 3: Preview Locally with Live Watch

Start the local development server on port `3000` with automatic file watching:

```bash
nucleusflow serve --port 3000 --watch --dir public
```

---

## 4. Rust Library Quick Start

### End-to-End Pipeline (`NucleusFlow`)

Combine `ContentProcessor`, `HandlebarsRenderer`, and `HtmlGenerator` behind the top-level `NucleusFlow` orchestrator:

```rust
use nucleusflow::{
    ContentProcessor, HandlebarsRenderer, HtmlGenerator,
    NucleusFlow, NucleusFlowConfig,
};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    // 1. Configure content, output, and template directories
    let config = NucleusFlowConfig::new("content", "public", "templates");

    // 2. Configure Stage 1 (Markdown + YAML frontmatter + TOC + sanitization)
    let content_processor = ContentProcessor::new()
        .with_toc()
        .with_sanitization();

    // 3. Configure Stage 2 (Handlebars templates + strict variable checking)
    let template_renderer = HandlebarsRenderer::new()
        .with_strict_mode();

    // 4. Configure Stage 3 (HTML5 tag balance check + minification)
    let output_generator = HtmlGenerator::new()
        .with_minification()
        .with_asset_dir("static");

    // 5. Execute the pipeline
    let mut flow = NucleusFlow::new(
        config,
        content_processor,
        template_renderer,
        output_generator,
    );
    flow.process()?;
    Ok(())
}
```

### Standalone Markdown &amp; Frontmatter Processing

You can also invoke individual pipeline stages directly without running a full directory build:

```rust
use nucleusflow::core::traits::Processor;
use nucleusflow::processors::markdown::MarkdownProcessor;

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let processor = MarkdownProcessor::new()
        .with_toc()
        .with_sanitization();

    let markdown = "---\ntitle: Hello NucleusFlow\n---\n\n# Welcome\n\nFast **Rust** content pipeline.";
    let html = processor.process(markdown)?;
    assert!(html.contains("<h1>Welcome</h1>"));
    Ok(())
}
```

---

## 5. Next Steps

* **[Supported Formats](/formats/)**: Explore CommonMark + GFM extensions, YAML 1.2 frontmatter, Handlebars helpers, and TOML configuration schemas.
* **[API &amp; CLI Reference](/api/)**: Inspect every public struct, trait, error variant, and CLI flag.
* **[Pipeline Architecture](/architecture/)**: Understand how the three-stage trait pipeline and `parking_lot::RwLock` template cache work under the hood.
