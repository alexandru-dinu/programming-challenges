from pathlib import Path
from typing import TextIO
from collections import Counter
from math import prod


def solve(fp: TextIO):
    xs = [int(x) for x in fp.read().splitlines()]

    p1 = prod([k for (k, v) in Counter(xs).most_common()[:3]])
    p2 = prod([k for (k, v) in Counter(xs).most_common()[-3:]])

    return p1, p2


def test_example():
    with open(Path(__file__).parent / "example") as fp:
        p1, p2 = solve(fp)

    assert p1 == 186276
    assert p2 == 193050


def main():
    with open(0) as fp:
        p1, p2 = solve(fp)

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
