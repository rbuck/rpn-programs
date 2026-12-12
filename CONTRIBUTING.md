# Contributing

## Set up a development shell

Install RPS from its released distribution or build it in its own checkout with `cargo install --path apps/cli --locked`. Ensure `rps`, `make` and `python` (Python 3.11 or newer) are on PATH.

```sh
rps --version
make help
```

## Add or update a package

All packages contributed to the official repository must use the MIT license, including source code and documentation.

Create `packages/<name>/<version>/` with exactly four files: `manifest.toml`, `program.rpn`, `README.md` and `LICENSE`. Follow the existing manifests and canonical ISA mnemonics. Document inputs, outputs, entry label, domain, register effects and reference results. Keep manifest identity consistent with the directory name and version. Retain previous versions; changes to published contents require a new version.

## Validate and publish locally

```sh
make validate
make publish
```

Publication reuses existing archives and indexes; RPS rejects conflicting contents for an existing coordinate. Do not clean the repository merely to bypass such a conflict. `make clean` removes local generated artifacts only; it does not withdraw remote packages.

```sh
make clean
make all
```

RPS validates package format, not mathematical correctness. Check numerical results separately on a compatible calculator or engine. Do not commit generated `target/` files.

## Browse the repository

```sh
make html
make serve
```

Open http://127.0.0.1:8000/ and follow category, package version and archive links. Use `make serve PORT=8080` to select another port. The browser reads published indexes and archives, not source manifests. The generated browse/ subtree is rebuilt on each render. Documentation supports headings, paragraphs, lists and inline code. The local HTTP server is for browser inspection, not RPS HTTPS acquisition.

## Publishing releases

Commit package sources to `master` after validation. Automated deployment and cross-build immutability checks will be introduced separately. A clean local rebuild alone does not enforce immutability against previously deployed archives.
