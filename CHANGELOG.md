<!-- SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to `nucleusflow.github.io` (`nucleusflow.com`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.2] - Unreleased

### Changed

- Bumped the `python-test` dependency group in `requirements/` (`hypothesis` 6.170.15, then 6.170.28 from #10).
- Bumped the GitHub Actions group from #11 (`actions/setup-node` 7.2.0, `github/codeql-action` 4.39.5, `ossf/scorecard-action` 2.6.0).
- Hosting moved from GitHub Pages to Cloudflare Workers static assets (`wrangler.jsonc`, `worker/notFound.js`, `.github/workflows/deploy-cloudflare.yml`): a workers.dev preview on `feat/**` pushes and production on `main`; the missing-page response is the site's 404 page with status 404. The GitHub Pages deploy job is removed.
- Built with `ssg` 0.0.77, pinned in `mise.toml` and installed in CI from the release archive with its SHA-256 checked.
- The layouts are declared as the `nucleusflow` theme of ssg-themes; CI fails when `_layouts/` differs from the theme at its pinned commit (`make theme-sync`).
- `public/` is the only build output; the built copy in `docs/` is removed, so `docs/` holds Markdown only. `scripts/prune-output.py` drops generator state, nested sitemap/feed/robots/manifest copies and Pages-only files, and publishes the 404 page as `404.html`.
- The favicon loads from cloudcdn.pro like every other image.
- Internal links, canonical URLs and permalinks use the directory form (`/x/`, not `/x/index.html`), and page titles and descriptions fit 60 and 110 to 160 characters.
- `security.txt` names `https://nucleusflow.com/security/` as its policy.
- Added `docs/WEBSITE-RUNBOOK.md`, the site's checklist against the website standard.

## [0.0.1] - 2026-10-31

### Added

- **Initial Documentation Portal (`v0.0.1`)**: Launched `nucleusflow.com`, the official static documentation website for the `nucleusflow` (`v0.0.11`) Rust static site generator and content processing pipeline.
- **20 Comprehensive Documentation Routes**: Published guides covering Getting Started (`getting-started`), Supported Formats (`formats`), API & CLI Reference (`api`), Pipeline Architecture (`architecture`), Performance Benchmarks (`benchmarks`), Use Cases (`use-cases`), Memory-Safe Security (`security`), FAQs (`faqs`), About & Governance (`about`), Release Changelog (`changelog`), Contact (`contact`), Contributing (`contributing`), WCAG AAA Accessibility (`accessibility`), Privacy (`privacy`), Terms (`terms`), Acknowledgements (`thanks`), Made with SSG (`made-with-ssg`), 404 (`404`), and Offline PWA (`offline`).
- **Visage Theme & WCAG 2.2 Level AAA Compliance**: Engineered on Skeletonic CSS with verified `>= 7.0:1` contrast ratios across light and dark modes (`7.09:1` worst light pair, `8.10:1` worst dark pair), skip links, semantic landmarks, and zero-flash theme persistence.
- **Rust SSG 0.0.69 Compilation & Supply Chain Hardening**: Configured deterministic builds emitting SHA-384 Subresource Integrity (SRI) digests, strict Content-Security-Policy (CSP) headers, CycloneDX 1.5 SBOM (`docs/sbom.cdx.json`), RFC 9116 `security.txt`, and AI context bundles (`llms.txt` and `llms-full.txt`).
