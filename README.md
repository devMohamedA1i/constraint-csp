# graph-constraint-csp

Backtracking CSP solver with AC-3 arc consistency, MRV variable ordering, and solution counting — demonstrated on map coloring. A Python package for graph algorithms, solvers, and knowledge graphs that runs locally, with a test suite designed to pass completely offline.

## Problem

Constraint problems explode without pruning. AC-3 narrows domains before search; MRV picks the most constrained variable next; backtracking finishes the job.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Solve Australia coloring:

```bash
graph-constraint-csp --json
```

3. Python API:

```bash
python3 -c "from graph_constraint_csp import solve_map_coloring; print(solve_map_coloring([a,b],[(a,b)],[r,g]))"
```

## Architecture

Arc consistency revises domains until every value has support in neighbor domains. Search assigns MRV variables, re-runs AC-3 per branch, and backtracks on dead ends; `count_solutions` enumerates up to a limit.

## Usage

```python
from graph_constraint_csp import solve_map_coloring

solution = solve_map_coloring(regions, edges, ["red", "green", "blue"])
print(solution)
```

CLI flags: `--regions`, `--colors`, and `--json`. Exit `1` when unsatisfiable.

## License

Apache-2.0. See [LICENSE](LICENSE).
