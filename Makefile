NAME:=rpn-programs
VERSION:=$(shell git describe --always --match='v*' --dirty --tags)

BUILD_DATE=$(shell date -u +'%Y-%m-%dT%H:%M:%SZ')
GIT_COMMIT?=$(shell git rev-parse --short HEAD)
GIT_DESCRIBE?=$(shell git describe --tags --always)
GIT_TREE_STATE?=$(shell test -n "`git status --porcelain`" && echo "dirty" || echo "clean")
GIT_VERSION?=$(shell git describe --long --match='v*' --dirty 2>/dev/null || echo "v0.1.0")
GIT_MAJOR_VERSION=$(shell echo $(GIT_VERSION) | cut -f1 -d'.' | cut -f2 -d'v')
GIT_MINOR_VERSION=$(shell echo $(GIT_VERSION) | cut -f2 -d'.')

export BUILD_DATE
export GIT_COMMIT
export GIT_DESCRIBE
export GIT_TREE_STATE
export GIT_VERSION

#:help: help    | Displays the GNU makefile help
.PHONY: help
help: ; @sed -n 's/^#:help://p' Makefile

#:help: validate | Validates the code
.PHONY: validate
validate:
	@exec echo "Validating code..."

#:help: publish | Publishes the packages
.PHONY: publish
publish:
	@exec echo "Publishing packages..."

#:help: clean   | Cleans the build environment
.PHONY: clean
clean:
	@exec cargo clean
	@rm -fr target

#:help: all     | Runs validate and publish
.PHONY: all
all: validate publish
