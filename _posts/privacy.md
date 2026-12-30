---
name: "NucleusFlow"
short_name: "nucleusflow"
title: "Privacy Policy: Zero Telemetry & Zero Cookies | NucleusFlow"
description: "Privacy policy for nucleusflow.com and the NucleusFlow crate: no cookies, no analytics beacons, no telemetry, and a strict Content Security Policy."
keywords: "nucleusflow privacy policy, zero telemetry ssg, no cookies documentation, gdpr compliant static site"
author: "Sebastien Rousseau"
date: "2026-10-31"
language: "en-GB"
layout: "page"
permalink: "https://nucleusflow.com/privacy/"
eyebrow: "Zero Telemetry"
headline: "Privacy Policy"
lead: "Zero tracking, zero analytics cookies, and 100% offline-capable software."
crumb_label: "Privacy"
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

## 1. Zero Telemetry in `nucleusflow` Library &amp; CLI

The `nucleusflow` Rust library crate and command-line binary operate 100% locally on your files. They contain **zero telemetry**, **zero crash-reporting beacons**, and **zero outbound network requests** during project scaffolding (`new`) or static site compilation (`build`).

---

## 2. Zero Tracking on `nucleusflow.com`

This documentation website (`https://nucleusflow.com`) is a purely static site compiled with `ssg` and served by Cloudflare (Workers static assets):

* **No Cookies**: We do not set tracking, advertising, or session cookies.
* **No Third-Party Analytics**: We do not embed Google Analytics, Meta pixels, or third-party behavioral scripts.
* **Local Theme Preference Only**: Your selected colour theme (`light`, `dark`, or `system`) is stored exclusively in your browser's local `localStorage` under the key `theme` and is never transmitted over the network.
* **Client-Side Search**: Site search queries run entirely in-browser against the static `/search-index.json` file.
* **Contact Form**: If you voluntarily submit a message via the [Contact](/contact/) page, the fields you enter (`name`, `email`, `message`) are processed via Formspree solely to deliver your inquiry to the maintainer.
