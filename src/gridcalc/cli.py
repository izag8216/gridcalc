"""CLI entrypoint for gridcalc."""
import argparse
import sys
from pathlib import Path

from gridcalc.core import (
    GridConfig,
    FlexConfig,
    ResponsiveConfig,
    CSSValidator,
    calculate_grid,
    calculate_flex,
    calculate_responsive,
)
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


FORMATS = ["css", "scss", "tailwind"]


def _write_or_print(content: str, output: str | None) -> None:
    if output:
        Path(output).write_text(content, encoding="utf-8")
        print(f"gridcalc: wrote {output}")
    else:
        print(content)


def cmd_grid(args: argparse.Namespace) -> int:
    config = GridConfig(
        columns=args.columns,
        gutter=args.gutter,
        max_width=args.max_width,
        margin=args.margin,
    )
    result = calculate_grid(config)

    for note in result.notes:
        print(f"note: {note}", file=sys.stderr)

    fmt = args.format
    if fmt == "css":
        out = generate_css_grid(result, prefix=args.prefix)
    elif fmt == "scss":
        out = generate_scss_grid(result, prefix=args.prefix)
    elif fmt == "tailwind":
        out = generate_tailwind_grid(result)
    else:
        print(f"error: unknown format '{fmt}'", file=sys.stderr)
        return 1

    _write_or_print(out, args.output)
    return 0


def cmd_flexbox(args: argparse.Namespace) -> int:
    bps = None
    if args.breakpoints:
        bps = [b.strip() for b in args.breakpoints.split(",")]

    config = FlexConfig(
        items=args.items,
        gap=args.gap,
        wrap=args.wrap,
        breakpoints=bps,
    )
    result = calculate_flex(config)

    for note in result.notes:
        print(f"note: {note}", file=sys.stderr)

    fmt = args.format
    if fmt == "css":
        out = generate_css_flex(result, prefix=args.prefix)
    elif fmt == "scss":
        out = generate_scss_flex(result, prefix=args.prefix)
    elif fmt == "tailwind":
        out = generate_tailwind_flex(result)
    else:
        print(f"error: unknown format '{fmt}'", file=sys.stderr)
        return 1

    _write_or_print(out, args.output)
    return 0


def cmd_responsive(args: argparse.Namespace) -> int:
    bps = None
    if args.breakpoints:
        bps = {}
        for part in args.breakpoints.split(","):
            if ":" in part:
                name, val = part.split(":", 1)
                bps[name.strip()] = int(val.strip())
            else:
                print(f"error: breakpoints must be name:value pairs", file=sys.stderr)
                return 1

    config = ResponsiveConfig(
        base_columns=args.base,
        fluid=args.fluid,
        min_width=args.min,
        max_width=args.max,
        breakpoints=bps,
    )
    result = calculate_responsive(config)

    for note in result.notes:
        print(f"note: {note}", file=sys.stderr)

    if not result.breakpoints:
        print("error: no breakpoints generated; check min/max range", file=sys.stderr)
        return 1

    fmt = args.format
    if fmt == "css":
        out = generate_css_responsive(result, prefix=args.prefix)
    elif fmt == "scss":
        out = generate_scss_responsive(result, prefix=args.prefix)
    elif fmt == "tailwind":
        out = generate_tailwind_responsive(result)
    else:
        print(f"error: unknown format '{fmt}'", file=sys.stderr)
        return 1

    _write_or_print(out, args.output)
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    path = Path(args.file)
    if not path.exists():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1

    content = path.read_text(encoding="utf-8")
    validator = CSSValidator(content)
    issues = validator.validate()

    if args.format == "json":
        import json
        print(json.dumps({"file": str(path), "issues": issues}, indent=2))
    else:
        if issues:
            print(f"# Validation report for {path}\n")
            for issue in issues:
                print(f"- {issue}")
            if args.report:
                Path(args.report).write_text(
                    f"# Validation report for {path}\n\n" + "\n".join(f"- {i}" for i in issues),
                    encoding="utf-8",
                )
                print(f"\nReport written to {args.report}")
        else:
            print(f"No issues found in {path}")

    return 1 if issues else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gridcalc",
        description="CSS Grid & Flexbox Calculator CLI",
    )
    parser.add_argument("--version", action="version", version="%(prog)s 0.1.0")

    sub = parser.add_subparsers(dest="command", required=True)

    # grid
    grid_parser = sub.add_parser("grid", help="Calculate a CSS Grid layout")
    grid_parser.add_argument("--columns", type=int, required=True, help="Number of columns")
    grid_parser.add_argument("--gutter", type=str, required=True, help="Gutter size (e.g., 24px)")
    grid_parser.add_argument("--max-width", type=str, default=None, help="Max container width")
    grid_parser.add_argument("--margin", type=str, default=None, help="Inline margin/padding")
    grid_parser.add_argument("--format", choices=FORMATS, default="css", help="Output format")
    grid_parser.add_argument("--prefix", type=str, default="grid", help="CSS variable prefix")
    grid_parser.add_argument("--output", type=str, default=None, help="Output file path")
    grid_parser.set_defaults(func=cmd_grid)

    # flexbox
    flex_parser = sub.add_parser("flexbox", help="Calculate a Flexbox layout")
    flex_parser.add_argument("--items", type=int, required=True, help="Number of items per row")
    flex_parser.add_argument("--gap", type=str, required=True, help="Gap size (e.g., 16px)")
    flex_parser.add_argument("--wrap", action="store_true", default=True, help="Enable flex-wrap")
    flex_parser.add_argument("--no-wrap", action="store_false", dest="wrap", help="Disable flex-wrap")
    flex_parser.add_argument("--breakpoints", type=str, default=None, help="Comma-separated breakpoint names")
    flex_parser.add_argument("--format", choices=FORMATS, default="css", help="Output format")
    flex_parser.add_argument("--prefix", type=str, default="flex", help="CSS variable prefix")
    flex_parser.add_argument("--output", type=str, default=None, help="Output file path")
    flex_parser.set_defaults(func=cmd_flexbox)

    # responsive
    resp_parser = sub.add_parser("responsive", help="Generate responsive breakpoint variants")
    resp_parser.add_argument("--base", type=int, required=True, help="Base column count")
    resp_parser.add_argument("--fluid", action="store_true", default=True, help="Fluid column scaling")
    resp_parser.add_argument("--no-fluid", action="store_false", dest="fluid", help="Fixed columns")
    resp_parser.add_argument("--min", type=int, default=320, help="Minimum viewport width")
    resp_parser.add_argument("--max", type=int, default=1440, help="Maximum viewport width")
    resp_parser.add_argument(
        "--breakpoints",
        type=str,
        default=None,
        help="Breakpoints as name:value pairs separated by commas (e.g., sm:640,md:768)",
    )
    resp_parser.add_argument("--format", choices=FORMATS, default="css", help="Output format")
    resp_parser.add_argument("--prefix", type=str, default="fluid", help="CSS variable prefix")
    resp_parser.add_argument("--output", type=str, default=None, help="Output file path")
    resp_parser.set_defaults(func=cmd_responsive)

    # validate
    val_parser = sub.add_parser("validate", help="Validate a CSS file for grid/flex issues")
    val_parser.add_argument("file", type=str, help="CSS file path")
    val_parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Report format")
    val_parser.add_argument("--report", type=str, default=None, help="Write report to file")
    val_parser.set_defaults(func=cmd_validate)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
