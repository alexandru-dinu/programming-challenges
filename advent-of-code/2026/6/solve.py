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
            p1 = u
            break

    coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    print(corners)
    print(nx.shortest_path(graph, source="1", target="2"))
    print(nx.shortest_path(graph, source="1", target="3"))
    print(nx.shortest_path(graph, source="2", target="3"))


    p2 = ...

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
