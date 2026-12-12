# rpn-programs

**Reusable mathematical programs for HP-15C-compatible RPN calculators.**

A source collection and reference package repository for the RPN Package System (RPS).

---

### Why rpn-programs?

Mathematical routines can be documented, versioned and distributed independently of calculator applications. RPS provides package validation, deterministic archives and repository indexes; this project supplies the programs.

### Available packages

| Package | Version | Description |
| --- | --- | --- |
| [identity](packages/identity/1.0.0/) | 1.0.0 | Identity function |
| [power](packages/power/1.0.0/) | 1.0.0 | Scaled power function |
| [log-log-interpolation](packages/log-log-interpolation/1.0.0/) | 1.0.0 | Interpolation in logarithmic coordinates |

### Quick Start

Install the `rps` executable from the RPS project and ensure `rps`, `make` and `python` (Python 3.11 or newer) are on PATH.

```sh
python -m pip install -r requirements.txt
make validate
make all
make serve
```

The generated repository resides in `target/publication/`, with `dists/stable/Packages.toml` and package archives under `pool/`. Browse the local site at http://127.0.0.1:8000/. Search names, descriptions and keywords, or select categories to filter the published packages.

### Architecture

Versioned source directories contain `manifest.toml`, `program.rpn`, `README.md` and `LICENSE`. RPS owns archive and index generation. Generated files are not committed. Static HTML indexes are generated from published RPS metadata. Category and version-specific package pages display documentation and source from published archives. GitHub Actions builds and deploys the static repository from master.

### Documentation

See [CONTRIBUTING.md](CONTRIBUTING.md) for development and publication procedures. Each package documents its mathematical domain and calling convention.

### License

[MIT](LICENSE).
