# gridcalc Examples

## Basic Grid

```bash
gridcalc grid --columns 12 --gutter 24px --max-width 1200px --output grid.css
```

Generates a 12-column grid with 24px gutters and a 1200px max-width container.

## Flexbox Layout

```bash
gridcalc flexbox --items 4 --gap 16px --wrap --output flex.css
```

Generates a flexbox layout with 4 items per row and 16px gaps.

## Responsive Fluid Grid

```bash
gridcalc responsive --base 4 --fluid --min 320 --max 1440 --output tokens.css
```

Generates responsive breakpoint variants scaling from 4 columns at 320px up to 8 columns at 1440px.

## CSS Validation

```bash
gridcalc validate styles.css --report grid-issues.md
```

Checks `styles.css` for common grid/flex anti-patterns and writes a markdown report.

## SCSS Output

```bash
gridcalc grid --columns 6 --gutter 16px --format scss --output grid.scss
```

Generates SCSS variables instead of CSS custom properties.

## Tailwind Config Snippet

```bash
gridcalc grid --columns 12 --gutter 24px --format tailwind --output tailwind-grid.js
```

Outputs a Tailwind CSS `theme.extend` snippet for custom grid columns and gaps.
