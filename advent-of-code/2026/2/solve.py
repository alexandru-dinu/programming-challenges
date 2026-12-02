from collections import Counter
from pathlib import Path
from typing import TextIO

WAY = "roygbv"
N = len(WAY)


def solve(fp: TextIO):
    inst = fp.read().strip()

    tot = 0
    pos = 0
    for x in inst:
        assert 0 <= pos < N
        i = WAY.index(x)
        tot += (i - pos) + N * (i <= pos)
        pos = i

    p1 = tot

    tot = 0
    pos = 0
    cnt = Counter(inst)
    while cnt.total() > 0:
        for delta in reversed(range(1, N + 1)):  # max distance from cur
            new = WAY[(pos + delta) % N]
            if cnt[new] > 0:
                tot += delta
                pos = WAY.index(new)
                cnt[new] -= 1
                break
        else:
            assert False

    p2 = tot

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
