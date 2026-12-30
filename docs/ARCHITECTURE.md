# Architecture

## System context

Nucleusflow.com is a static documentation website for the NucleusFlow Rust static
site generator and content processing pipeline. Authors edit Markdown content in
`_posts/` and templates in `_layouts/`. The Static Site Generator (ssg) 0.0.77
compiles HTML, sitemaps, feeds, search indexes, and accessibility audits.
Deterministic post-build processing ensures valid entity encoding, canonical links,
and search indexing. GitHub Actions runs quality gates and deploys `public/` to
Cloudflare Workers static assets.

## Build flow

```mermaid
flowchart TB
  S["_posts/, _layouts/ and ssg.toml"] --> B["ssg 0.0.77"]
  B --> P["Post-build scripts"]
  P --> O["public/"]
  O --> G["Audits and tests"]
  G --> W["Cloudflare Workers"]
```

Figure 1. From source to the live site. Arrows show the order of the steps;
a failed audit or test stops the site being deployed.

Terms & units: ssg is the Rust static site generator that turns the Markdown in
`_posts/` into pages.

## Theme and design system

The site is built on Skeletonic CSS and the Opensource theme: a charcoal top bar
with search and a system, light and dark mode control, a documentation menu, and
previous and next links. `audit/contrast.py` reads the colours from the stylesheet
and holds text to 7:1 (WCAG 2.2 Level AAA) in both modes.

The layouts are the `opensource` theme of
[ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io), kept
byte-identical by `make theme-sync` and the CI "Layouts match the theme" job.
The theme is anonymous: the site's name, favicon, links, author, licence line
and the CSP's form origin are front matter in every `_posts/` page. After the
build, `scripts/post-build.py` marks the utility pages `noindex` and
`scripts/bundle-css.py` joins the stylesheets into one file.

## Security and privacy

The site adheres to zero-telemetry and privacy-first principles:

- No third-party tracking scripts, analytics cookies, or browser fingerprinting.
- Strict Content Security Policy (CSP) delivered via `<meta http-equiv>` and edge headers.
- Subresource Integrity (SRI) cryptographic digests on stylesheets and scripts.
- CycloneDX Software Bill of Materials (SBOM) and signed Git tags on release.

## Deployment and rollback

Releases are published using cryptographically signed, immutable Git tags. Rollback
is performed by redeploying a verified tag through the automated CI pipeline.
Output directories are generated from source and are not edited manually.
