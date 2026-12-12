# Contributing

## Set up a development shell

Install RPS from its released distribution or build it in its own checkout with `cargo install --path apps/cli --locked`. Ensure `rps`, `make` and `python` (Python 3.11 or newer) are on PATH.

```sh
python -m pip install -r requirements.txt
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

Open http://127.0.0.1:8000/ and follow category, package version and archive links. Use `make serve PORT=8080` to select another port. The browser reads published indexes and archives, not source manifests. The generated browse/ subtree is rebuilt on each render. Documentation uses CommonMark with tables enabled and raw HTML disabled. The local HTTP server is for browser inspection, not RPS HTTPS acquisition.

## Publishing releases

Commit package sources to `master` after validation. Pull requests run CI; pushes to `master` run the same build and deploy to GitHub Pages. CI uses the pinned RPS release in `.github/workflows/ci.yml`. No Git tags are required.

Set Pages source to GitHub Actions and restrict the `github-pages` environment to `master`. For the first deployment only, manually run the Publish workflow on `master` with `bootstrap` enabled. Subsequent deployments must retrieve the previous public index successfully and retain every published coordinate and its metadata unchanged. A missing index fails closed unless explicitly bootstrapping. This comparison covers distributions present in the new build (currently only stable); it is not a permanent publication ledger.

The verifier checks MIT metadata, archive size and SHA-256, and local HTML links. A clean local rebuild alone does not enforce immutability against previously deployed archives.
