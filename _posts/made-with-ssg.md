---
author: "Sebastien Rousseau"
title: "Made with SSG & Skeletonic CSS | NucleusFlow Documentation"
description: "How nucleusflow.com is compiled using the Rust Static Site Generator (ssg 0.0.77) and styled with the Skeletonic CSS Visage design system."
keywords: "made with ssg, rust static site generator, skeletonic css, visage theme, wcag 2.2 aaa"
date: "2026-10-31T00:00:00+00:00"
updated: "2026-10-31T00:00:00+00:00"
apple_status_bar_style: "black-translucent"
apple-touch-icon: "https://cloudcdn.pro/nucleusflow/v1/icons/192x192.png"
banner: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
canonical: "https://nucleusflow.com/made-with-ssg/"
Category: "Legal"
item_url: "https://nucleusflow.com/made-with-ssg/"
lang: "en-GB"
eyebrow: "Documentation Stack"
headline: "Made with SSG & Skeletonic CSS"
lead: "How this documentation portal is compiled, fingerprinted, and audited."
layout: "page"
locale: "en_GB"
logo: "https://cloudcdn.pro/nucleusflow/v1/logos/nucleusflow.svg"
manifest: "/manifest.json"
name: "NucleusFlow"
permalink: "https://nucleusflow.com/made-with-ssg/"
robots: "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
rss: "/rss.xml"
short_name: "nucleusflow"
subtitle: "How this documentation portal is compiled, fingerprinted, and audited."
theme_color: "#11355c"
twitter_card: "summary_large_image"
url: "https://nucleusflow.com/made-with-ssg/"
viewport: "width=device-width, initial-scale=1, shrink-to-fit=no"
author_url: "https://sebastienrousseau.com/"
copyright_year: "2026"
licence_note: "Dual-licensed under Apache-2.0 or MIT."
tagline: "Fast, flexible, and secure static site generator and content processing pipeline in Rust with zero unsafe code."
license_url: "https://opensource.org/licenses/Apache-2.0"
favicon_ico: "https://cloudcdn.pro/nucleusflow/v1/favicon.ico"
touch_icon: "https://cloudcdn.pro/nucleusflow/v1/icons/192x192.png"
img_origin: "https://cloudcdn.pro"
form_origin: "https://formspree.io"
og_locale: "en_GB"
language: "en-GB"
---

## Built with Rust `ssg` (`v0.0.77`) &amp; Skeletonic CSS

The **`nucleusflow.com`** documentation portal is compiled using the [Static Site Generator (`ssg`)](https://static-site-generator.com/) (`v0.0.77`) and styled with [Skeletonic CSS](https://skeletonic.com/) (`Visage` design system).

### Build &amp; Verification Pipeline

1. **Content &amp; Templates**: Markdown articles in `_posts/*.md` are rendered into `_layouts/*.html` templates.
2. **Asset Fingerprinting &amp; SRI**: `ssg` hashes stylesheets and scripts (`styles.<hash>.css`, `main.<hash>.js`) and injects `sha384-` Subresource Integrity (SRI) attributes.
3. **Syndication &amp; Discovery**: Automatically emits `sitemap.xml`, `rss.xml`, `atom.xml`, `feed.json`, `search-index.json`, `llms.txt`, `llms-full.txt`, and CycloneDX SBOM (`sbom.cdx.json`).
4. **10-Pillar Quality Gate**: Every commit is verified against WCAG 2.2 Level AAA contrast ratios, HTML5 structural validation, Hypothesis property tests, and SPDX license compliance.
