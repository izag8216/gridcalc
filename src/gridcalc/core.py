"""Core math engine for gridcalc."""
from dataclasses import dataclass
from typing import List, Dict, Optional
import re


@dataclass
class GridConfig:
    columns: int
    gutter: str
    max_width: Optional[str] = None
    margin: Optional[str] = None


@dataclass
class GridResult:
    column_width: str
    gap: str
    max_width: Optional[str]
    padding: Optional[str]
    template_columns: str
    notes: List[str]


@dataclass
class FlexConfig:
    items: int
    gap: str
    wrap: bool = True
    breakpoints: Optional[List[str]] = None


@dataclass
class FlexResult:
    basis: str
    gap: str
    wrap: str
    breakpoint_variants: Optional[Dict[str, str]]
    notes: List[str]


@dataclass
class ResponsiveConfig:
    base_columns: int
    fluid: bool = True
    min_width: int = 320
    max_width: int = 1440
    breakpoints: Optional[Dict[str, int]] = None


@dataclass
class ResponsiveResult:
    breakpoints: Dict[str, Dict[str, str]]
    notes: List[str]


def _to_px(value: str) -> float:
    """Convert a CSS length to approximate px float."""
    value = value.strip().lower()
    if value.endswith("px"):
        return float(value[:-2])
    if value.endswith("rem"):
        return float(value[:-3]) * 16
    if value.endswith("em"):
        return float(value[:-2]) * 16
    if value.endswith("vw"):
        return float(value[:-2]) * 3.84  # approximate at 384px/100vw for mobile
    if value.endswith("%"):
        return float(value[:-1]) * 12  # approximate at 1200px base
    return float(value)


def _format_px(px: float) -> str:
    """Format float to clean px/rem string."""
    rem = round(px / 16, 4)
    if rem == int(rem):
        return f"{int(rem)}rem"
    return f"{rem}rem"


def calculate_grid(config: GridConfig) -> GridResult:
    """Calculate CSS Grid properties from layout parameters."""
    notes: List[str] = []
    columns = max(1, config.columns)
    gutter_px = _to_px(config.gutter)

    if columns < 1:
        notes.append("Column count normalized to 1")

    # Use a reference container for percentage math when no max_width given
    container_px = _to_px(config.max_width) if config.max_width else 1200.0
    total_gutter_px = gutter_px * (columns - 1)
    available_px = container_px - total_gutter_px
    col_px = available_px / columns
    col_pct = round((col_px / container_px) * 100, 4)

    # Prefer rem for output
    col_rem = round(col_px / 16, 4)
    gap_rem = round(gutter_px / 16, 4)

    template_columns = f"repeat({columns}, minmax(0, 1fr))"

    result = GridResult(
        column_width=f"{col_pct}%",
        gap=f"{gap_rem}rem",
        max_width=config.max_width,
        padding=config.margin,
        template_columns=template_columns,
        notes=notes,
    )

    # Validation notes
    if gutter_px < 1:
        notes.append("WARNING: gutter is sub-pixel (<1px); may render inconsistently")
    if col_px < 20:
        notes.append("WARNING: column width is very narrow (<20px)")
    if columns > 24:
        notes.append("WARNING: very high column count; consider simplifying layout")

    return result


def calculate_flex(config: FlexConfig) -> FlexResult:
    """Calculate Flexbox properties from layout parameters."""
    notes: List[str] = []
    items = max(1, config.items)
    gap_px = _to_px(config.gap)
    gap_rem = round(gap_px / 16, 4)

    # Basis assumes container with gaps between items
    # flex-basis = (100% - (items - 1) * gap%) / items
    # We express gap in rem; basis in % for robustness
    basis_pct = round(100 / items, 4)

    variants = None
    if config.breakpoints:
        variants = {}
        for bp in config.breakpoints:
            # Simple heuristic: halve items at each breakpoint step
            # Real-world logic could be smarter, but this is a calculator scaffold
            bp_items = max(1, items // 2)
            variants[bp] = f"{round(100 / bp_items, 4)}%"

    if gap_px < 1:
        notes.append("WARNING: gap is sub-pixel (<1px)")

    return FlexResult(
        basis=f"{basis_pct}%",
        gap=f"{gap_rem}rem",
        wrap="wrap" if config.wrap else "nowrap",
        breakpoint_variants=variants,
        notes=notes,
    )


def calculate_responsive(config: ResponsiveConfig) -> ResponsiveResult:
    """Calculate responsive fluid grid breakpoints using clamp()."""
    notes: List[str] = []
    breakpoints = config.breakpoints or {
        "sm": 640,
        "md": 768,
        "lg": 1024,
        "xl": 1280,
        "2xl": 1536,
    }

    result_breakpoints: Dict[str, Dict[str, str]] = {}

    min_px = float(config.min_width)
    max_px = float(config.max_width)
    base_cols = max(1, config.base_columns)

    for name, width in breakpoints.items():
        width_f = float(width)
        if width_f < min_px:
            continue
        if width_f > max_px:
            continue

        # Number of columns scales with width
        # Heuristic: at min_width use base_columns, at max_width use base_columns * 2
        if config.fluid:
            min_cols = base_cols
            max_cols = base_cols * 2
            slope = (max_cols - min_cols) / (max_px - min_px)
            cols_at_width = min_cols + slope * (width_f - min_px)
            cols = max(1, round(cols_at_width))
        else:
            cols = base_cols

        gap_px = 24.0  # default gutter
        total_gutter = gap_px * (cols - 1)
        avail = width_f - total_gutter
        col_px = avail / cols
        col_pct = round((col_px / width_f) * 100, 4)

        result_breakpoints[name] = {
            "columns": str(cols),
            "gap": f"{round(gap_px / 16, 4)}rem",
            "column_width": f"{col_pct}%",
            "container": f"{int(width_f)}px",
        }

    if not result_breakpoints:
        notes.append("WARNING: no breakpoints fell within min/max width range")

    return ResponsiveResult(breakpoints=result_breakpoints, notes=notes)


class CSSValidator:
    """Validate CSS files for common grid/flex anti-patterns."""

    def __init__(self, content: str):
        self.content = content
        self.issues: List[str] = []

    def _extract_properties(self, prop: str) -> List[str]:
        pattern = re.compile(rf"{re.escape(prop)}\s*:\s*([^;]+)", re.IGNORECASE)
        return pattern.findall(self.content)

    def validate(self) -> List[str]:
        self.issues = []

        # Check sub-pixel gaps
        gaps = self._extract_properties("gap")
        gaps += self._extract_properties("column-gap")
        gaps += self._extract_properties("row-gap")
        for g in gaps:
            try:
                val = float(g.strip().replace("px", "").replace("rem", ""))
                if "rem" in g and val < 0.0625:  # <1px
                    self.issues.append(f"Sub-pixel gap detected: {g.strip()}")
                elif "px" in g and val < 1:
                    self.issues.append(f"Sub-pixel gap detected: {g.strip()}")
            except ValueError:
                pass

        # Check inconsistent gutters
        col_gaps = self._extract_properties("column-gap")
        row_gaps = self._extract_properties("row-gap")
        if col_gaps and row_gaps:
            if col_gaps[-1].strip() != row_gaps[-1].strip():
                self.issues.append(
                    f"Inconsistent gutters: column-gap={col_gaps[-1].strip()}, "
                    f"row-gap={row_gaps[-1].strip()}"
                )

        # Check grid without explicit template
        if "display: grid" in self.content.lower():
            if "grid-template-columns" not in self.content.lower():
                self.issues.append("Grid container missing grid-template-columns")
            if "gap" not in self.content.lower():
                self.issues.append("Grid container missing gap (recommended)")

        # Check flex wrap without basis
        if "display: flex" in self.content.lower() and "flex-wrap: wrap" in self.content.lower():
            if "flex-basis" not in self.content.lower() and "width" not in self.content.lower():
                self.issues.append("Flex wrap used without flex-basis or width on children")

        return self.issues
