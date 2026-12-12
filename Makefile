RPS ?= rps
DISTRIBUTION ?= stable
PORT ?= 8000
PACKAGES := $(sort $(wildcard packages/*/*/manifest.toml))

.DEFAULT_GOAL := help

#:help: help     | Displays the GNU makefile help
.PHONY: help
help: ; @sed -n 's/^#:help://p' Makefile

#:help: validate | Validates all package sources
.PHONY: validate
validate:
	@set -eu; test -n "$(PACKAGES)"; for manifest in $(PACKAGES); do \
		$(RPS) validate "$${manifest%/manifest.toml}"; \
	done

#:help: publish  | Publishes all packages locally
.PHONY: publish
publish: validate
	@mkdir -p target
	@set -eu; uri=$$(python -c 'from pathlib import Path; print(Path("target/publication").resolve().as_uri() + "/")'); \
		$(RPS) repository init "$$uri" --distribution "$(DISTRIBUTION)"; \
		for manifest in $(PACKAGES); do \
			$(RPS) publish "$${manifest%/manifest.toml}" --repository "$$uri" --distribution "$(DISTRIBUTION)"; \
		done

#:help: clean    | Removes generated publication artifacts
.PHONY: clean
clean:
	rm -rf target

#:help: html     | Publishes packages and renders HTML indexes
.PHONY: html
html: publish
	python scripts/render_repository.py target/publication

#:help: serve    | Builds and serves the repository locally
.PHONY: serve
serve: html
	python -m http.server $(PORT) --bind 127.0.0.1 --directory target/publication

#:help: all      | Publishes packages and renders HTML indexes
.PHONY: all
all: html
