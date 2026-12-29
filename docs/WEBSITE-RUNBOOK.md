<!-- SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# NucleusFlow Website Runbook

Domain: nucleusflow.com · Repository: sebastienrousseau/nucleusflow.github.io · Worker: nucleusflow
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled in for this site. Output
directory: `public`. Security contacts: GitHub private vulnerability
reporting for this repository and for `sebastienrousseau/nucleusflow`.
Policy: <https://nucleusflow.com/security/>. Retired paths: none.
Documentation host: `docs.nucleusflow.com` (the crate's API docs, served
from another repository); `doc.nucleusflow.com` only redirects there.

## 1. Hosting and deploy

- [x] Workers named by product and type
  (2026-12-29: `nucleusflow` is now `nucleusflow-site` and `nucleusflow-preview` is now
  `nucleusflow-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route nucleusflow.com/*
  (`wrangler.jsonc`: `nucleusflow-preview` on workers.dev, `env.production`
  `nucleusflow` with route `nucleusflow.com/*`, zone_name
  `nucleusflow.com`; 2026-12-08 `npx wrangler@4.168.0 deploy --dry-run`
  passes for both).
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (`wrangler.jsonc`; `worker/notFound.js` answers `/404` and `/404/`
  with status 404; `scripts/prune-output.py` publishes the page as the
  root `404.html` only).
- [x] Deploy workflow: preview on pull requests, production from main
  (`.github/workflows/deploy-cloudflare.yml`: dry run on pull requests,
  preview on `feat/**` pushes, production on `main`).
- [ ] Deploy token created by the owner and stored as a secret. Pending:
  `gh` was unavailable on 2026-12-08 (`gh secret list` is in the owner's
  finish script); the preview deploy below used CLOUDFLARE_API_TOKEN and
  CLOUDFLARE_ACCOUNT_ID, values never read.
- [ ] GitHub Pages kept as fallback until one release has shipped. The
  Pages deploy job is removed in 0.0.2, so main deploys only the Worker;
  the last Pages deployment stays as the fallback until the live domain
  is verified on the Worker, then the Pages site is deleted
  (`gh api -X DELETE repos/sebastienrousseau/nucleusflow.github.io/pages`).
  Pending.

## 2. Cloudflare zone

- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone script
  (2026-12-08 `dig +dnssec nucleusflow.com @1.1.1.1`: no `ad` flag).
- [ ] Apex and www proxied; verification records DNS-only. Pending: owner
  zone script (apex and www resolve to Cloudflare addresses; the record
  types and proxy flags need the API).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08 `dig`:
  `v=spf1 -all`; `_dmarc` `p=reject; sp=reject`; MX `0 .`;
  `*._domainkey` `v=DKIM1; p=`).
- [x] CAA (2026-12-08 `dig CAA nucleusflow.com`: letsencrypt.org,
  pki.goog, ssl.com, digicert.com, comodoca.com, issue and issuewild).
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (2026-12-08 `http://nucleusflow.com/`
  answers 301 to https; the other settings need the API).
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted.
  Pending: owner zone script (2026-12-08 the apex sends
  `max-age=31536000; includeSubDomains; preload`; preload list
  submission not checked).
- [x] Redirect 1: retired paths. Not applicable: the site has no retired
  paths.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08 `https://www.nucleusflow.com/about/?q=1` answers 301
  to `https://nucleusflow.com/`, dropping path and query; `http://www`
  takes two hops).
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08 `/about/index.html` answers 200).
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers 307; the zone rule makes it one 301).
- [ ] Security headers rule, CSP covering every third-party host. Pending:
  owner zone script (2026-12-08 the apex sends nosniff, Referrer-Policy,
  Permissions-Policy, X-Frame-Options and HSTS; the CSP is the page
  meta tag, which lists cdn.jsdelivr.net, formspree.io and cloudcdn.pro).
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner
  zone script.
- [ ] Rate limit, log read after one week. Pending: owner zone script.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script.
- [ ] security.txt: Contact GitHub private vulnerability reporting,
  Policy <https://nucleusflow.com/security/>, Expires 2027-12-31. The
  site publishes the file at both paths (`.well-known/security.txt`,
  copied by `scripts/post-build.py`), but on 2026-12-08 the live
  `/.well-known/security.txt` is Cloudflare's managed security.txt
  (a mailto contact the repository removed in de9b02a). Pending: owner
  zone script turns the managed file off.

## 3. Build

- [x] ssg at the latest release, pinned in mise (2026-12-08 GitHub API
  `releases/latest` for static-site-generator: v0.0.77; `mise.toml`
  `"cargo:ssg" = "0.0.77"`; CI installs the release archive and checks
  SHA-256 `4e2633b0...a55452` against the release asset digest).
- [x] Post-build script idempotent; drops unpublished outputs
  (`scripts/prune-output.py public` run twice: the second run removes
  0 files; nested sitemap/rss/robots/manifest copies, `news-sitemap.xml`,
  `.meta/`, `.ssg-cache/`, `.ssg-plugin-cache.json`, `_headers`, `CNAME`,
  `.nojekyll` and `/404/` are not in `public/`).
- [x] No development host in the output (2026-12-08
  `grep -rE '127\.0\.0\.1|localhost' public`: no match).

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (2026-12-08
  internal links and permalinks moved from `/x/index.html` to `/x/`;
  `grep -rE 'href="/[^"]*index\.html"' public`: no match).
- [x] Titles <= 60, descriptions 110 to 160, unique (2026-12-08 measured
  over the 20 built pages: all within limits, no duplicates).
- [x] One h1 per page (CI "Structure & no-third-party guardrails").
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (`404.html` carries `noindex, follow`; the sitemap lists 18 pages
  without 404 and offline).
- [x] JSON-LD valid (2026-12-08 all 20 blocks parse; `ssg audit` jsonld OK).
- [x] llms.txt (`public/llms.txt`, written by post-build.py).
- [ ] Every external link 200; forms post to real endpoints. Pending: not
  checked on 2026-12-08.
- [x] Image alt, width and height; social cards (`ssg audit` images OK;
  every image and social card loads from cloudcdn.pro, each URL 200 on
  2026-12-08).

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed.
  Pending: owner (a `google-site-verification` TXT record exists).
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner.
- [ ] Fixed issues sent for validation after the release. Pending: owner.

## 6. Release

- [ ] feat/v0.0.2 pull request, preview checked, merged by the owner.
  Preview checked 2026-12-08 on
  `https://nucleusflow-preview.team-rousseau-account.workers.dev` (commit
  275c6aa): `/` 200, `/no-such-page` 404 with the site's 404 page, `/404`
  and `/404/` 404, all 18 sitemap pages 200 without redirect, both
  security.txt paths 200, `/CNAME` and `/.ssg-plugin-cache.json` 404,
  48 of 49 files byte-identical to `public/` (`sbom.cdx.json` differs
  only in its timestamp and serial number), no development host, every
  image from cloudcdn.pro. Pending: pull request and merge
  (`/tmp/nucleusflow.github.io/finish-release.sh`).

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: run
  after the production deploy (finish script step 5) and the zone script.

## Log

- 2026-12-08: moved from GitHub Pages to Cloudflare Workers static assets
  on feat/v0.0.2: ssg 0.0.77 pinned in mise and CI, layouts declared as
  the `pipeline` ssg theme (pin pending its publication), output in
  `public/` only, the built copy in `docs/` removed.
