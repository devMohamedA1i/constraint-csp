"""CLI for graph-constraint-csp."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import solve_map_coloring


def build_parser():
    p = argparse.ArgumentParser(prog="graph-constraint-csp", description="Solve map-coloring CSPs.")
    p.add_argument("--regions", default="WA,NT,QLD,NSW,VIC,SA,TAS")
    p.add_argument("--colors", default="red,green,blue")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


EDGES = [
    ("WA", "NT"),
    ("WA", "SA"),
    ("NT", "SA"),
    ("NT", "QLD"),
    ("SA", "QLD"),
    ("SA", "NSW"),
    ("SA", "VIC"),
    ("QLD", "NSW"),
    ("NSW", "VIC"),
    ("VIC", "TAS"),
]


def main(argv=None):
    args = build_parser().parse_args(argv)
    regions = [r.strip() for r in args.regions.split(",") if r.strip()]
    colors = [c.strip() for c in args.colors.split(",") if c.strip()]
    edges = [(a, b) for a, b in EDGES if a in regions and b in regions]
    result = solve_map_coloring(regions, edges, colors)
    payload = {"solution": result, "solved": result is not None}
    print(json.dumps(payload, indent=2) if args.json else payload)
    return 0 if result is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
