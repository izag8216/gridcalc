"""Integration tests for gridcalc CLI."""
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
PYTHON = sys.executable


def run(args: list[str]) -> subprocess.CompletedProcess:
    cmd = [PYTHON, "-m", "gridcalc.cli"] + args
    env = {"PYTHONPATH": str(SRC)}
    return subprocess.run(cmd, capture_output=True, text=True, env=env)


class TestGridCommand:
    def test_grid_css_stdout(self):
        result = run(["grid", "--columns", "12", "--gutter", "24px", "--max-width", "1200px"])
        assert result.returncode == 0
        assert "display: grid" in result.stdout

    def test_grid_scss_stdout(self):
        result = run(["grid", "--columns", "6", "--gutter", "16px", "--format", "scss"])
        assert result.returncode == 0
        assert "$grid-columns" in result.stdout

    def test_grid_output_file(self, tmp_path):
        out = tmp_path / "grid.css"
        result = run([
            "grid", "--columns", "4", "--gutter", "24px",
            "--output", str(out),
        ])
        assert result.returncode == 0
        assert out.exists()
        assert "display: grid" in out.read_text()


class TestFlexboxCommand:
    def test_flexbox_css_stdout(self):
        result = run(["flexbox", "--items", "4", "--gap", "16px"])
        assert result.returncode == 0
        assert "display: flex" in result.stdout

    def test_flexbox_nowrap(self):
        result = run(["flexbox", "--items", "3", "--gap", "8px", "--no-wrap"])
        assert result.returncode == 0
        assert "flex-wrap: nowrap" in result.stdout


class TestResponsiveCommand:
    def test_responsive_css_stdout(self):
        result = run(["responsive", "--base", "4", "--min", "320", "--max", "1440"])
        assert result.returncode == 0
        assert "@media" in result.stdout

    def test_responsive_custom_breakpoints(self):
        result = run([
            "responsive", "--base", "2",
            "--breakpoints", "xs:375,sm:640",
            "--min", "300", "--max", "800",
        ])
        assert result.returncode == 0
        assert "xs" in result.stdout


class TestValidateCommand:
    def test_validate_no_issues(self, tmp_path):
        css = tmp_path / "ok.css"
        css.write_text(".g { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; }")
        result = run(["validate", str(css)])
        assert result.returncode == 0
        assert "No issues" in result.stdout

    def test_validate_issues(self, tmp_path):
        css = tmp_path / "bad.css"
        css.write_text(".g { display: grid; gap: 0.5px; }")
        result = run(["validate", str(css)])
        assert result.returncode == 1
        assert "Sub-pixel" in result.stdout

    def test_validate_json(self, tmp_path):
        css = tmp_path / "bad.css"
        css.write_text(".f { display: flex; flex-wrap: wrap; }")
        result = run(["validate", str(css), "--format", "json"])
        assert result.returncode == 1
        assert '"issues"' in result.stdout
