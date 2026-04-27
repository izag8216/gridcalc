"""Output generators for CSS, SCSS, and Tailwind formats."""
from typing import Dict
from gridcalc.core import GridResult, FlexResult, ResponsiveResult


def generate_css_grid(result: GridResult, prefix: str = "grid") -> str:
    """Generate CSS custom properties for a grid layout."""
    lines = [
        f"/* gridcalc generated grid: {result.template_columns} */",
        f":root {{",
        f"  --{prefix}-columns: {result.template_columns};",
        f"  --{prefix}-gap: {result.gap};",
    ]
    if result.max_width:
        lines.append(f"  --{prefix}-max-width: {result.max_width};")
    if result.padding:
        lines.append(f"  --{prefix}-padding: {result.padding};")
    lines.extend([
        "}",
        "",
        f".grid-container {{",
        f"  display: grid;",
        f"  grid-template-columns: var(--{prefix}-columns);",
        f"  gap: var(--{prefix}-gap);",
    ])
    if result.max_width:
        lines.append(f"  max-width: var(--{prefix}-max-width);")
        lines.append(f"  margin-inline: auto;")
    if result.padding:
        lines.append(f"  padding-inline: var(--{prefix}-padding);")
    lines.append("}")
    return "\n".join(lines)


def generate_scss_grid(result: GridResult, prefix: str = "grid") -> str:
    """Generate SCSS variables for a grid layout."""
    lines = [
        f"// gridcalc generated grid",
        f"${prefix}-columns: {result.template_columns};",
        f"${prefix}-gap: {result.gap};",
    ]
    if result.max_width:
        lines.append(f"${prefix}-max-width: {result.max_width};")
    if result.padding:
        lines.append(f"${prefix}-padding: {result.padding};")
    lines.extend([
        "",
        ".grid-container {",
        f"  display: grid;",
        f"  grid-template-columns: ${prefix}-columns;",
        f"  gap: ${prefix}-gap;",
    ])
    if result.max_width:
        lines.append(f"  max-width: ${prefix}-max-width;")
        lines.append(f"  margin-inline: auto;")
    if result.padding:
        lines.append(f"  padding-inline: ${prefix}-padding;")
    lines.append("}")
    return "\n".join(lines)


def generate_tailwind_grid(result: GridResult) -> str:
    """Generate Tailwind config snippet for a grid layout."""
    # Tailwind uses theme.extend for custom gridTemplateColumns
    cols = result.template_columns.replace("repeat(", "").replace(")", "").split(",")[0]
    lines = [
        "// gridcalc generated Tailwind extension",
        "module.exports = {",
        "  theme: {",
        "    extend: {",
        "      gridTemplateColumns: {",
        f"        'layout': '{result.template_columns}',",
        "      },",
        "      gap: {",
        f"        'layout': '{result.gap}',",
        "      },",
        "    },",
        "  },",
        "}",
    ]
    return "\n".join(lines)


def generate_css_flex(result: FlexResult, prefix: str = "flex") -> str:
    """Generate CSS custom properties for a flexbox layout."""
    lines = [
        f"/* gridcalc generated flexbox */",
        f":root {{",
        f"  --{prefix}-basis: {result.basis};",
        f"  --{prefix}-gap: {result.gap};",
        "}",
        "",
        f".flex-container {{",
        f"  display: flex;",
        f"  flex-wrap: {result.wrap};",
        f"  gap: var(--{prefix}-gap);",
        "}",
        "",
        f".flex-item {{",
        f"  flex: 1 1 var(--{prefix}-basis);",
        "}",
    ]
    return "\n".join(lines)


def generate_scss_flex(result: FlexResult, prefix: str = "flex") -> str:
    """Generate SCSS variables for a flexbox layout."""
    lines = [
        f"// gridcalc generated flexbox",
        f"${prefix}-basis: {result.basis};",
        f"${prefix}-gap: {result.gap};",
        "",
        ".flex-container {",
        f"  display: flex;",
        f"  flex-wrap: {result.wrap};",
        f"  gap: ${prefix}-gap;",
        "}",
        "",
        ".flex-item {",
        f"  flex: 1 1 ${prefix}-basis;",
        "}",
    ]
    return "\n".join(lines)


def generate_tailwind_flex(result: FlexResult) -> str:
    """Generate Tailwind config snippet for flexbox."""
    lines = [
        "// gridcalc generated Tailwind extension",
        "module.exports = {",
        "  theme: {",
        "    extend: {",
        "      flexBasis: {",
        f"        'item': '{result.basis}',",
        "      },",
        "      gap: {",
        f"        'layout': '{result.gap}',",
        "      },",
        "    },",
        "  },",
        "}",
    ]
    return "\n".join(lines)


def generate_css_responsive(result: ResponsiveResult, prefix: str = "fluid") -> str:
    """Generate responsive CSS with clamp() and media queries."""
    lines = [
        f"/* gridcalc generated responsive grid */",
        f":root {{",
    ]
    for bp, vals in result.breakpoints.items():
        lines.append(f"  --{prefix}-{bp}-columns: {vals['columns']};")
        lines.append(f"  --{prefix}-{bp}-gap: {vals['gap']};")
    lines.append("}")
    lines.append("")
    for bp, vals in result.breakpoints.items():
        container = vals['container']
        lines.append(f"@media (min-width: {container}) {{")
        lines.append(f"  .grid-container--{bp} {{")
        lines.append(f"    grid-template-columns: repeat(var(--{prefix}-{bp}-columns), minmax(0, 1fr));")
        lines.append(f"    gap: var(--{prefix}-{bp}-gap);")
        lines.append(f"  }}")
        lines.append("}")
    return "\n".join(lines)


def generate_scss_responsive(result: ResponsiveResult, prefix: str = "fluid") -> str:
    """Generate responsive SCSS with media queries."""
    lines = ["// gridcalc generated responsive grid"]
    for bp, vals in result.breakpoints.items():
        container = vals['container']
        lines.append(f"@media (min-width: {container}) {{")
        lines.append(f"  .grid-container--{bp} {{")
        lines.append(f"    grid-template-columns: repeat({vals['columns']}, minmax(0, 1fr));")
        lines.append(f"    gap: {vals['gap']};")
        lines.append(f"  }}")
        lines.append("}")
        lines.append("")
    return "\n".join(lines)


def generate_tailwind_responsive(result: ResponsiveResult) -> str:
    """Generate Tailwind config with responsive grid extensions."""
    lines = [
        "// gridcalc generated responsive Tailwind extension",
        "module.exports = {",
        "  theme: {",
        "    extend: {",
        "      gridTemplateColumns: {",
    ]
    for bp, vals in result.breakpoints.items():
        lines.append(f"        '{bp}-layout': 'repeat({vals['columns']}, minmax(0, 1fr))',")
    lines.append("      },")
    lines.append("      gap: {")
    for bp, vals in result.breakpoints.items():
        lines.append(f"        '{bp}-layout': '{vals['gap']}',")
    lines.append("      },")
    lines.append("    },")
    lines.append("  },")
    lines.append("}")
    return "\n".join(lines)
