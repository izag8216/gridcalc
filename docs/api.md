# API Reference

## gridcalc.core

### `GridConfig`
```python
@dataclass
class GridConfig:
    columns: int
    gutter: str
    max_width: Optional[str] = None
    margin: Optional[str] = None
```

### `calculate_grid(config: GridConfig) -> GridResult`
Calculates grid-template-columns, gap, max-width, and padding from a `GridConfig`.

### `FlexConfig`
```python
@dataclass
class FlexConfig:
    items: int
    gap: str
    wrap: bool = True
    breakpoints: Optional[List[str]] = None
```

### `calculate_flex(config: FlexConfig) -> FlexResult`
Calculates flex-basis, gap, wrap mode, and optional breakpoint variants.

### `ResponsiveConfig`
```python
@dataclass
class ResponsiveConfig:
    base_columns: int
    fluid: bool = True
    min_width: int = 320
    max_width: int = 1440
    breakpoints: Optional[Dict[str, int]] = None
```

### `calculate_responsive(config: ResponsiveConfig) -> ResponsiveResult`
Generates breakpoint-specific column counts and gutter values using fluid scaling.

### `CSSValidator`
```python
validator = CSSValidator(css_content: str)
issues = validator.validate() -> List[str]
```

## gridcalc.generators

### Grid Output
- `generate_css_grid(result: GridResult, prefix="grid") -> str`
- `generate_scss_grid(result: GridResult, prefix="grid") -> str`
- `generate_tailwind_grid(result: GridResult) -> str`

### Flexbox Output
- `generate_css_flex(result: FlexResult, prefix="flex") -> str`
- `generate_scss_flex(result: FlexResult, prefix="flex") -> str`
- `generate_tailwind_flex(result: FlexResult) -> str`

### Responsive Output
- `generate_css_responsive(result: ResponsiveResult, prefix="fluid") -> str`
- `generate_scss_responsive(result: ResponsiveResult, prefix="fluid") -> str`
- `generate_tailwind_responsive(result: ResponsiveResult) -> str`
