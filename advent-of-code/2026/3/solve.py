from pathlib import Path
from typing import TextIO

import numpy as np


def rot(p, th):
    mat = np.array(
        [
            [np.cos(th), -np.sin(th)],
            [np.sin(th), np.cos(th)],
        ]
    ).round(5)
    return c_to_v(p) @ mat.T


def c_to_v(c):
    return np.array([c.real, c.imag])


def v_to_c(v):
    return complex(*v.reshape(-1))


def solve(fp: TextIO):
    grid = set()
    w = h = 0

    for row, line in enumerate(fp.readlines()):
        line = line.strip()
        w = max(w, len(line))
        h += 1
        for col, x in enumerate(line):
            if x == "#":
                grid.add(complex(col, row))

    assert w == h
    N = w

    # TODO: wasting some compute when encountering corners of the same square

    seen = set()
    for d in range(1, N):
        for p in grid:
            sq = (p, p + complex(d, 0), p + complex(0, -d), p + complex(d, -d))
            if all(x in grid for x in sq):
                seen.add(sq)
    part1 = len(seen)

    seen = set()
    for d in range(1, N):
        for w in range(d):
            h = d - w
            for p in grid:
                p1 = p
                p2 = p1 + complex(w, -h)
                p3 = p2 + complex(-h, -w)
                p4 = p3 + complex(-w, h)
                sq = (p1, p2, p3, p4)
                if all(x in grid for x in sq):
                    seen.add(sq)

    part2 = len(seen)

    return part1, part2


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
