---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Contributing to NucleusFlow: Workflow & Quality Gates"
description: "Contributor guide for the NucleusFlow Rust library and documentation portal: branch naming, complexity ceilings, SSH-signed commits, and verification commands."
keywords: "contribute to nucleusflow, rust open source contribution, nucleusflow development guide, make verify"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/contributing/"
eyebrow: "Open Source"
headline: "Contributing to NucleusFlow"
lead: "Engineering standards, verification gates, and pull request discipline."
nav_community: "true"
crumb_label: "Contributing"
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

## 1. Development Workflow

We welcome contributions to both the [core Rust repository](https://github.com/sebastienrousseau/nucleusflow) and the [documentation portal](https://github.com/sebastienrousseau/nucleusflow.github.io).

1. **Fork &amp; Branch**: Create a feature branch targeting the next patch iteration (`feat/vX.Y.Z`).
2. **Code Quality &amp; Complexity Ceilings**:
   * Zero `unsafe` blocks (`#![forbid(unsafe_code)]`).
   * Cyclomatic complexity `<= 10` per function; cognitive complexity `<= 15` per function.
   * Maximum `60` lines of code per function and `500` lines per file.
3. **SPDX Headers**: Every source file must carry `SPDX-FileCopyrightText` and `SPDX-License-Identifier: Apache-2.0 OR MIT` headers.

---

## 2. Running Local Quality Gates

### Core Rust Library (`nucleusflow`)

```bash
cargo fmt --all -- --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-targets --all-features
```

### Documentation Website (`nucleusflow.github.io`)

```bash
# Compile with ssg 0.0.77 and run all lint, test, and WCAG AAA audit suites
make verify
```

---

## 3. Commit &amp; Pull Request Conventions

* **Conventional Commits**: `<type>: <subject>` (maximum 50 characters, imperative mood; body wrapped at 72 characters).
* **Signed Commits**: Sign commits with SSH/GPG (`git commit -S -s`).
* **Dual Licensing**: All contributions are provided under the repository's dual `Apache-2.0 OR MIT` license.
