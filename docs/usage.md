# Usage Guide

## Installation

```bash
pip install gridcalc
```

Or install from source:

```bash
git clone https://github.com/izag8216/gridcalc.git
cd gridcalc
pip install -e .
```

## Commands

### `gridcalc grid`

Calculate CSS Grid properties.

| Flag | Description | Default |
|------|-------------|---------|
| `--columns` | Number of columns | required |
| `--gutter` | Gutter size (px/rem) | required |
| `--max-width` | Container max-width | none |
| `--margin` | Inline padding/margin | none |
| `--format` | Output format (css/scss/tailwind) | css |
| `--prefix` | CSS variable prefix | grid |
| `--output` | Output file path | stdout |

### `gridcalc flexbox`

Calculate Flexbox properties.

| Flag | Description | Default |
|------|-------------|---------|
| `--items` | Items per row | required |
| `--gap` | Gap size | required |
| `--wrap` / `--no-wrap` | Enable/disable wrap | wrap |
| `--breakpoints` | Comma-separated breakpoint names | none |
| `--format` | Output format | css |
| `--prefix` | CSS variable prefix | flex |
| `--output` | Output file path | stdout |

### `gridcalc responsive`

Generate responsive breakpoint variants.

| Flag | Description | Default |
|------|-------------|---------|
| `--base` | Base column count | required |
| `--fluid` / `--no-fluid` | Fluid column scaling | fluid |
| `--min` | Minimum viewport width | 320 |
| `--max` | Maximum viewport width | 1440 |
| `--breakpoints` | Name:value pairs (e.g., sm:640,md:768) | built-in |
| `--format` | Output format | css |
| `--prefix` | CSS variable prefix | fluid |
| `--output` | Output file path | stdout |

### `gridcalc validate`

Validate a CSS file for grid/flex issues.

| Flag | Description | Default |
|------|-------------|---------|
| `file` | CSS file path | required |
| `--format` | Report format (markdown/json) | markdown |
| `--report` | Write report to file | stdout |

## Design System Integration

Use `gridcalc` in your build pipeline to generate token files:

```bash
gridcalc responsive --base 4 --fluid --format css --output src/styles/grid-tokens.css
```

Then import the tokens in your main CSS:

```css
@import './styles/grid-tokens.css';
```
