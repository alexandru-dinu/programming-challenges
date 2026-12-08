from itertools import product
from pathlib import Path
from typing import TextIO


def push(btn: str, disp: str):
    if btn[0] == "*":
        return str(int(disp) * int(btn[1:]))

    if btn[0] == "/":
        return str(int(disp) // int(btn[1:]))

    if "->" in btn:
        l, r = btn.split("->")
        return disp.replace(l, r)

    if btn == "oct":
        return oct(int(disp))[2:]

    if btn == "bksp":
        if len(disp) == 1:
            return "0"
        return disp[:-1]

    if len(disp) == 1 and disp[0] == "0":
        return btn
    return disp + btn


def solve(fp: TextIO):
    btns = [x[1:-1] for x in fp.read().strip().split(" ")]

    seen = set()
    for rep in [1, 2, 3]:
        for cur in product(btns, repeat=rep):
            disp = "0"
            for b in cur:
                disp = push(b, disp)
            seen.add(int(disp))

    p1 = sum(seen)

    cache = {}
    for b in btns:
        disp = push(b, "0")
        cache[(b,)] = int(disp)

    rep = 2
    values = set(cache.values())
    while True:
        new_cache = {}
        for pressed, disp in cache.items():
            for b in btns:
                new_disp = push(b, str(disp))
                inew_disp = int(new_disp)
                # this is the key part: don't cache seen values
                if len(new_disp) > 4 or inew_disp in values:
                    continue
                new_cache[pressed + (b,)] = inew_disp
                values.add(inew_disp)
        if set(new_cache.values()) <= set(cache.values()):  # no new info
            break
        else:
            cache |= new_cache
            rep += 1
            # print(rep, len(cache), sum(values))

    p2 = sum(values)

    return p1, p2


def test_example():
    with open(Path(__file__).parent / "example") as fp:
        p1, p2 = solve(fp)

    assert p1 == 4268
    assert p2 == 35332647


def main():
    with open(0) as fp:
        p1, p2 = solve(fp)

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
