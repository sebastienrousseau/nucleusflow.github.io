# Agent instructions

- Read `README.md`, `DEVELOPMENT.md`, and `/Users/seb/Code/REPO-STANDARD.md`
  before modifying this repository.
- Build with the `ssg` pinned in `mise.toml` (0.0.77, the latest release);
  CI pins the same version with the release archive's SHA-256.
- Never edit generated output in `public/` directly. Source of truth is
  `_posts/` for content and `_layouts/` for templates.
- `_layouts/` comes from `themes/nucleusflow` in ssg-themes.github.io at
  the `THEME_SHA` in `.github/workflows/quality-gate.yml`: change the
  theme first, then `make theme-sync` and bump the pin.
- `public/` is served by Cloudflare Workers static assets
  (`wrangler.jsonc`, `.github/workflows/deploy-cloudflare.yml`); see
  `docs/WEBSITE-RUNBOOK.md`.
- Preserve WCAG 2.2 AAA accessibility, zero findings, and 100 Lighthouse
  scores on mobile and desktop.
- Run `make verify` before proposing or creating any commit.
- Work on a `feat/vX.Y.Z` branch with patch-only increments.
- Sign and DCO-sign off every commit (`git commit -S -s`).
- Do not publish, tag, release, or merge unless all required checks are green.
