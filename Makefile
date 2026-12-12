RPS ?= rps
DISTRIBUTION ?= stable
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

#:help: all      | Runs validate and publish
.PHONY: all
all: publish
