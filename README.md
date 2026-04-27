<p align="center">
  <a href="https://github.com/izag8216/gridcalc">
    <img src="assets/header.svg" alt="gridcalc header" width="100%">
  </a>
</p>

<h1 align="center">gridcalc</h1>

<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License: MIT">
  </a>
  <a href="https://github.com/izag8216/gridcalc/actions">
    <img src="https://img.shields.io/badge/Tests-passing-brightgreen?style=for-the-badge&logo=pytest&logoColor=white" alt="Tests passing">
  </a>
  <a href="https://pypi.org/project/gridcalc/">
    <img src="https://img.shields.io/badge/PyPI-v0.1.0-blue?style=for-the-badge&logo=pypi&logoColor=white" alt="PyPI">
  </a>
</p>

<p align="center">
  <strong>CSS Grid & Flexbox Calculator CLI</strong><br>
  Generate responsive layout CSS from simple parameters. Zero runtime dependencies.
</p>

<p align="center">
  <a href="README.ja.md">日本語</a>
</p>

---

## Features

- **Grid Calculator** — Compute `grid-template-columns`, gap, max-width, and padding from column count and gutter size
- **Flexbox Calculator** — Compute `flex-basis`, gap, and wrap mode with optional breakpoint variants
- **Responsive Generator** — Produce fluid breakpoint variants using configurable min/max widths
- **CSS Validator** — Detect sub-pixel gaps, missing grid templates, and flex anti-patterns
- **Multiple Output Formats** — CSS custom properties, SCSS variables, and Tailwind config snippets
- **Pipeline-Ready** — Output to stdout or file for easy build-system integration

## Installation

```bash
pip install gridcalc
```

Or install from source:

```bash
git clone https://github.com/izag8216/gridcalc.git
cd gridcalc
pip install -e ".[dev]"
```

## Quickstart

### Generate a 12-column grid

```bash
gridcalc grid --columns 12 --gutter 24px --max-width 1200px --output grid.css
```

### Generate a flexbox layout

```bash
gridcalc flexbox --items 4 --gap 16px --wrap --output flex.css
```

### Generate responsive breakpoint variants

```bash
gridcalc responsive --base 4 --fluid --min 320 --max 1440 --output tokens.css
```

### Validate an existing CSS file

```bash
gridcalc validate styles.css --report issues.md
```

## Usage

See [docs/usage.md](docs/usage.md) for the full command reference and [docs/api.md](docs/api.md) for the Python API.

## Examples

Check the [examples/basic/](examples/basic/) directory for common use cases.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and guidelines.

## License

MIT License. See [LICENSE](LICENSE) for details.
