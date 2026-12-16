"""Backtracking CSP solver with AC-3 arc consistency and MRV ordering."""

from __future__ import annotations

from collections import deque


def ac3(variables, domains, neighbors, constraints):
    """constraints: {(a, b): callable(x, y) -> bool} symmetric pairs."""
    arcs = deque()
    for var in variables:
        for nbr in neighbors.get(var, []):
            arcs.append((var, nbr))
    domains = {k: list(v) for k, v in domains.items()}
    while arcs:
        xi, xj = arcs.popleft()
        constraint = constraints.get((xi, xj))
        if constraint is None:
            continue
        revised = False
        kept = []
        for x in domains[xi]:
            if any(constraint(x, y) for y in domains[xj]):
                kept.append(x)
            else:
                revised = True
        if revised:
            domains[xi] = kept
            if not kept:
                return None
            for nbr in neighbors.get(xi, []):
                if nbr != xj:
                    arcs.append((nbr, xi))
    return domains


def solve_csp(variables, domains, neighbors, constraints):
    variables = list(variables or [])
    reduced = ac3(variables, domains, neighbors, constraints)
    if reduced is None:
        return None
    assignment = {}

    def consistent(var, value):
        for nbr in neighbors.get(var, []):
            if nbr in assignment:
                fn = constraints.get((var, nbr))
                if fn is not None and not fn(value, assignment[nbr]):
                    return False
        return True

    def select_unassigned(domains_now):
        unassigned = [v for v in variables if v not in assignment]
        return min(unassigned, key=lambda v: len(domains_now[v]))

    def backtrack(domains_now):
        if len(assignment) == len(variables):
            return dict(assignment)
        var = select_unassigned(domains_now)
        for value in list(domains_now[var]):
            if not consistent(var, value):
                continue
            assignment[var] = value
            pruned = {k: list(v) for k, v in domains_now.items()}
            pruned[var] = [value]
            reduced2 = ac3(variables, pruned, neighbors, constraints)
            if reduced2 is not None:
                solved = backtrack(reduced2)
                if solved is not None:
                    return solved
            del assignment[var]
        return None

    return backtrack(reduced)


def solve_map_coloring(regions, adjacency, colors):
    neighbors = {r: [] for r in regions}
    constraints = {}
    for a, b in adjacency or []:
        neighbors.setdefault(str(a), []).append(str(b))
        neighbors.setdefault(str(b), []).append(str(a))
        constraints[(str(a), str(b))] = lambda x, y: x != y
        constraints[(str(b), str(a))] = lambda x, y: x != y
    variables = [str(r) for r in regions]
    domains = {v: list(colors) for v in variables}
    return solve_csp(variables, domains, neighbors, constraints)


def count_solutions(variables, domains, neighbors, constraints, limit=100):
    found = []

    def consistent(assignment, var, value):
        for nbr in neighbors.get(var, []):
            if nbr in assignment:
                fn = constraints.get((var, nbr))
                if fn is not None and not fn(value, assignment[nbr]):
                    return False
        return True

    def search(assignment, domains_now):
        if len(found) >= limit:
            return
        if len(assignment) == len(variables):
            found.append(dict(assignment))
            return
        unassigned = [v for v in variables if v not in assignment]
        var = min(unassigned, key=lambda v: len(domains_now[v]))
        for value in list(domains_now[var]):
            if not consistent(assignment, var, value):
                continue
            assignment[var] = value
            pruned = {k: list(v) for k, v in domains_now.items()}
            pruned[var] = [value]
            reduced = ac3(variables, pruned, neighbors, constraints)
            if reduced is not None:
                search(assignment, reduced)
            del assignment[var]

    reduced = ac3(list(variables), domains, neighbors, constraints)
    if reduced is not None:
        search({}, reduced)
    return found
