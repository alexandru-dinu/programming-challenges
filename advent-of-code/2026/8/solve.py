from pathlib import Path
from typing import TextIO


def solve(fp: TextIO):
    seed, start, length = [x.strip() for x in fp.readlines()]
    seed = seed.split(" ")[-1]
    start = int(start.split(" ")[-1])
    length = int(length.split(" ")[-1])

    out = list(seed)
    i = 0
    while len(out) < start + length:
        x = out[i:][: i + 1][::-1]
        out += x
        i += 1
    p1 = "".join(out[start - 1 :][:length])

    # TODO: there must be some sort of cycle;
    #       at some point I'll reverse an already reversed string,
    #       so I'll end back at *some* prior state
    seen = set()
    out = list(seed)
    i = 0
    cache = set()
    while len(out) < start + length:
        x = out[i:][: i + 1][::-1]
        s = ''.join(x)
        if s[:-1] in cache:
            print('>>>>', s[:-1])
        else:
            cache.add(s[:-1])
        out += x
        i += 1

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
