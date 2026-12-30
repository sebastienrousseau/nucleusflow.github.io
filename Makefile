# SPDX-FileCopyrightText: 2024-2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
.PHONY: all build theme-sync audit contrast validate lint test verify serve clean help

all: verify

help:
	@echo "Available Makefile targets:"
	@echo "  make build      - Compile static site using Rust static-site-generator"
	@echo "  make audit      - Run WCAG 2.2 AAA checks and SSG audit"
	@echo "  make contrast   - Check the stylesheet's colours against WCAG 2.2 AAA"
	@echo "  make validate   - Validate Markdown frontmatter schema integrity"
	@echo "  make lint       - Validate README, release versions, notes, SPDX headers, and dependencies"
	@echo "  make test       - Run automated regression tests"
	@echo "  make verify     - Run full gate: lint, test, audit"
	@echo "  make serve      - Serve compiled site locally from public/"
	@echo "  make theme-sync THEME_DIR=<ssg-themes>/themes/opensource - copy _layouts/ from the theme"
	@echo "  make clean      - Remove build artifacts and temporary files"

# public/ is what Cloudflare Workers static assets serve (wrangler.jsonc).
# post-build.py writes the metadata files; prune-output.py then removes
# what the Worker must not publish and moves the 404 page to 404.html.
# `ssg audit` and check-seo.py then gate the final tree.
build:
	@rm -rf public
	@ssg build --content _posts --template _layouts --output public
	@python3 scripts/post-build.py
	@python3 scripts/prune-output.py public
	@python3 scripts/bundle-css.py public
	@ssg audit -f ssg.toml -o public --severity warn --fail-on warn
	@python3 scripts/check-seo.py public https://nucleusflow.com

# The layouts come from the opensource theme in ssg-themes.github.io; CI
# fails when _layouts/ differs from the theme at its pinned commit.
theme-sync:
	@test -d "$(THEME_DIR)/_layouts" || { echo "theme not found at $(THEME_DIR) (set THEME_DIR)"; exit 1; }
	rm -rf _layouts
	cp -R "$(THEME_DIR)/_layouts" _layouts
	@git --no-pager diff --stat -- _layouts

test:
	@python3 scripts/regression-test.py
	@node --test tests/property.test.js

audit: contrast validate
	ssg audit -f ssg.toml -o public --severity warn --fail-on warn

contrast:
	@python3 audit/contrast.py

validate:
	@python3 scripts/validate-frontmatter.py

lint:
	@./scripts/verify_release_version.sh
	@python3 scripts/validate_readme.py
	@python3 scripts/release_notes.py --check
	@python3 scripts/validate_spdx_headers.py
	@python3 scripts/dependency-gate.py

verify: lint test audit

serve: build
	@cd public && python3 -m http.server 8000 --bind 127.0.0.1

clean:
	@rm -rf public dist .cache coverage *.log
	@echo "Workspace cleaned."
