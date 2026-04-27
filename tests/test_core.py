"""Tests for gridcalc.core."""
import pytest
from gridcalc.core import GridConfig, FlexConfig, ResponsiveConfig, calculate_grid, calculate_flex, calculate_responsive, CSSValidator


class TestCalculateGrid:
    def test_basic_12_column(self):
        config = GridConfig(columns=12, gutter="24px", max_width="1200px")
        result = calculate_grid(config)
        assert result.gap == "1.5rem"
        assert "repeat(12, minmax(0, 1fr))" in result.template_columns
        assert result.max_width == "1200px"

    def test_subpixel_warning(self):
        config = GridConfig(columns=4, gutter="0.5px")
        result = calculate_grid(config)
        assert any("sub-pixel" in n.lower() for n in result.notes)

    def test_narrow_column_warning(self):
        config = GridConfig(columns=100, gutter="1px", max_width="1200px")
        result = calculate_grid(config)
        assert any("narrow" in n.lower() for n in result.notes)

    def test_margin_and_max_width(self):
        config = GridConfig(columns=6, gutter="16px", max_width="960px", margin="24px")
        result = calculate_grid(config)
        assert result.padding == "24px"
        assert result.max_width == "960px"


class TestCalculateFlex:
    def test_basic_flex(self):
        config = FlexConfig(items=4, gap="16px")
        result = calculate_flex(config)
        assert result.basis == "25.0%"
        assert result.gap == "1.0rem"
        assert result.wrap == "wrap"

    def test_nowrap(self):
        config = FlexConfig(items=3, gap="24px", wrap=False)
        result = calculate_flex(config)
        assert result.wrap == "nowrap"

    def test_breakpoint_variants(self):
        config = FlexConfig(items=4, gap="16px", breakpoints=["md", "lg"])
        result = calculate_flex(config)
        assert result.breakpoint_variants is not None
        assert "md" in result.breakpoint_variants


class TestCalculateResponsive:
    def test_default_breakpoints(self):
        config = ResponsiveConfig(base_columns=4, fluid=True, min_width=320, max_width=1440)
        result = calculate_responsive(config)
        assert "md" in result.breakpoints
        assert "lg" in result.breakpoints

    def test_custom_breakpoints(self):
        config = ResponsiveConfig(
            base_columns=2,
            breakpoints={"xs": 375, "sm": 640},
            min_width=300,
            max_width=800,
        )
        result = calculate_responsive(config)
        assert "xs" in result.breakpoints
        assert "sm" in result.breakpoints

    def test_out_of_range_warning(self):
        config = ResponsiveConfig(base_columns=4, min_width=2000, max_width=2500)
        result = calculate_responsive(config)
        assert any("no breakpoints" in n.lower() for n in result.notes)


class TestCSSValidator:
    def test_subpixel_gap(self):
        css = ".g { gap: 0.5px; }"
        v = CSSValidator(css)
        issues = v.validate()
        assert any("sub-pixel" in i.lower() for i in issues)

    def test_missing_grid_template(self):
        css = ".g { display: grid; }"
        v = CSSValidator(css)
        issues = v.validate()
        assert any("missing grid-template-columns" in i.lower() for i in issues)

    def test_flex_wrap_without_basis(self):
        css = ".f { display: flex; flex-wrap: wrap; }"
        v = CSSValidator(css)
        issues = v.validate()
        assert any("flex-basis" in i.lower() for i in issues)

    def test_no_issues(self):
        css = ".g { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }"
        v = CSSValidator(css)
        issues = v.validate()
        assert not issues
