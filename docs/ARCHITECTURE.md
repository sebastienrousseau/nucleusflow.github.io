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

```text
_posts/ + _layouts/ + ssg.toml
              |
              v
          ssg 0.0.77
              |
              v
         public/ tree
              |
              v
     post-build optimization
              |
              v
    CI accessibility & lint gates
              |
              v
  Cloudflare Workers deployment
```

## Theme and design system

The site is built on the Skeletonic CSS layout engine with an Apple Human Interface
Guidelines (HIG) Visage design system. It provides a sticky glass navigation bar,
squircle action buttons, responsive mobile drawer navigation, and accessible dark/light
theme auto-detection with zero visual flash. Color tokens are audited against
WCAG 2.2 Level AAA contrast ratios (at least 7.0:1 for text, 4.5:1 for headings).

The layouts are the `pipeline` theme of
[ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io), kept
byte-identical by `make theme-sync` and the CI "Layouts match the theme" job.
The theme is anonymous: the site's name, logo, favicons, author, licence line
and the CSP's image and form origins are front matter in every `_posts/` page.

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
