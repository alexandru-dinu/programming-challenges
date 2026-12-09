from pathlib import Path
from typing import TextIO

import networkx as nx


def solve(fp: TextIO):
    graph = nx.Graph()

    for line in fp.readlines():
        src, dst = line.strip().split("-")
        for d in dst.split(","):
            graph.add_edge(src, d)

    # center node = node with 4 nei which is furthest apart (all same dist) from node w/ 2 nei (corner)
    cand_center = [u for u in graph.nodes() if len(graph[u]) == 4]
    corners = [u for u in graph.nodes() if len(graph[u]) == 2]
    assert len(corners) == 4

    for u in cand_center:
        cur = [len(nx.shortest_path(graph, source=u, target=v)) for v in corners]
        if all(c == cur[0] for c in cur[1:]):
            p1 = center_pt = u
            break

    coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    # w.l.o.g. let a be the top-left corner; others follow:
    """
     a  - adj
     |     |
    adj - opp
    """

    for a in corners:
        opp = max(
            corners, key=lambda v: nx.shortest_path_length(graph, source=a, target=v)
        )
        adj = [c for c in corners if c not in (a, opp)]

        # now we can get the dimensions of the lattice
        dim1 = nx.shortest_path_length(graph, source=a, target=adj[0])
        dim2 = nx.shortest_path_length(graph, source=a, target=adj[1])
        assert dim1 == dim2  # just to make our lives easier, the lattice is a square
        dim = dim1

        # in the lattice, shortest distance = manhattan
        import z3

        vars = {}

        def var(v):
            if v not in vars:
                vars[v] = z3.Int(v)
            return vars[v]

        s = z3.Solver()
        for t in ["1", "2", "3"]:
            s.add(
                coords[t][0] - var("x_a") + coords[t][1] - var("y_a")
                == nx.shortest_path_length(graph, source=a, target=t)
            )
            s.add(
                coords[t][0] - var("x_a") + var("y_a") + dim - coords[t][1]
                == nx.shortest_path_length(graph, source=adj[0], target=t)
            )
        s.add(
            var("x_2026") - var("x_a") + var("y_2026") - var("y_a")
            == nx.shortest_path_length(graph, source=a, target="2026")
        )
        s.add(
            var("x_2026") - var("x_a") + var("y_a") + dim - var("y_2026")
            == nx.shortest_path_length(graph, source=adj[0], target="2026")
        )

        if s.check() == z3.sat:
            m = s.model()
            xa = m[var("x_a")].as_long()
            ya = m[var("y_a")].as_long()
            x2026 = m[var("x_2026")].as_long()
            y2026 = m[var("y_2026")].as_long()
            p2 = f"{x2026},{y2026}"
            break
    else:
        raise ValueError("UNSAT")


    return p1, p2


def test_example():
    with open(Path(__file__).parent / "example") as fp:
        p1, p2 = solve(fp)

    assert p1 == ...
    assert p2 == ...


def main():
    with open(0) as fp:
        p1, p2 = solve(fp)

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
