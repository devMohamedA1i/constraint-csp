import json

from graph_constraint_csp import solve_map_coloring
from graph_constraint_csp.cli import main

REGIONS = ["WA", "NT", "QLD", "NSW", "VIC", "SA", "TAS"]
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


def test_australia_coloring_valid():
    solution = solve_map_coloring(REGIONS, EDGES, ["red", "green", "blue"])
    assert solution is not None
    for a, b in EDGES:
        assert solution[a] != solution[b]
    assert set(solution) == set(REGIONS)


def test_unsatisfiable_two_colors_triangle():
    triangle = [("a", "b"), ("b", "c"), ("c", "a")]
    assert solve_map_coloring(["a", "b", "c"], triangle, ["x", "y"]) is None


def test_cli(capsys):
    assert main(["--json"]) == 0
    assert json.loads(capsys.readouterr().out)["solved"] is True
