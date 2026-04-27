"""Tests for gridcalc.generators."""
import pytest
from gridcalc.core import GridConfig, FlexConfig, ResponsiveConfig, calculate_grid, calculate_flex, calculate_responsive
from gridcalc.generators import (
    generate_css_grid,
    generate_scss_grid,
    generate_tailwind_grid,
    generate_css_flex,
    generate_scss_flex,
    generate_tailwind_flex,
    generate_css_responsive,
    generate_scss_responsive,
    generate_tailwind_responsive,
)


class TestGridGenerators:
    def test_css_grid_output(self):
        result = calculate_grid(GridConfig(columns=12, gutter="24px", max_width="1200px"))
        css = generate_css_grid(result)
        assert "display: grid" in css
        assert "var(--grid-columns)" in css
        assert "max-width: var(--grid-max-width)" in css

    def test_scss_grid_output(self):
        result = calculate_grid(GridConfig(columns=6, gutter="16px"))
        scss = generate_scss_grid(result)
        assert "$grid-columns" in scss
        assert "display: grid" in scss

    def test_tailwind_grid_output(self):
        result = calculate_grid(GridConfig(columns=12, gutter="24px"))
        tw = generate_tailwind_grid(result)
        assert "module.exports" in tw
        assert "gridTemplateColumns" in tw


class TestFlexGenerators:
    def test_css_flex_output(self):
        result = calculate_flex(FlexConfig(items=4, gap="16px"))
        css = generate_css_flex(result)
        assert "display: flex" in css
        assert "flex-wrap: wrap" in css
        assert "var(--flex-basis)" in css

    def test_scss_flex_output(self):
        result = calculate_flex(FlexConfig(items=3, gap="24px", wrap=False))
        scss = generate_scss_flex(result)
        assert "$flex-basis" in scss
        assert "flex-wrap: nowrap" in scss

    def test_tailwind_flex_output(self):
        result = calculate_flex(FlexConfig(items=4, gap="16px"))
        tw = generate_tailwind_flex(result)
        assert "flexBasis" in tw
        assert "module.exports" in tw


class TestResponsiveGenerators:
    def test_css_responsive_output(self):
        result = calculate_responsive(ResponsiveConfig(base_columns=4, min_width=320, max_width=1440))
        css = generate_css_responsive(result)
        assert "@media" in css
        assert ".grid-container--md" in css

    def test_scss_responsive_output(self):
        result = calculate_responsive(ResponsiveConfig(base_columns=2, breakpoints={"xs": 375, "sm": 640}, min_width=300, max_width=800))
        scss = generate_scss_responsive(result)
        assert "@media (min-width: 375px)" in scss

    def test_tailwind_responsive_output(self):
        result = calculate_responsive(ResponsiveConfig(base_columns=4, min_width=320, max_width=1440))
        tw = generate_tailwind_responsive(result)
        assert "'md-layout'" in tw
        assert "module.exports" in tw
