from pathlib import Path
from typing import TextIO


def one(template: str):
    n = len(template)
    uniq = set(template) - {"?"}

    if len(uniq) == 0:  # all ?
        return 1

    for l in range(len(uniq), n):
        cur = template[:l]
        d, m = divmod(n, l)
        rep = cur * d + cur[:m]
        assert len(rep) == len(template)

        sol = list(rep)
        for idx, (i, j) in enumerate(zip(sol, template)):
            # NOTE: need to bound '?' across indices
            #   ?a?[?]
            #   ?a?[b]
            #   this last ? is the first one
            if i == j:
                if i != "?":  # both non-?
                    sol[idx] = i
                else:  # both ?
                    sol[idx] = "?"
            elif i != j:
                k = idx % l
                if i == "?":
                    while k < len(sol):
                        sol[k] = j
                        k += l
                elif j == "?":
                    while k < len(sol):
                        sol[k] = i
                        k += l
                else:
                    break  # found incompat
            else:
                assert False, (i, j)
        else:
            # print(f'{template=}, {rep=}, sol={"".join(sol)}')
            return l

    # no repeat patterns, must use the full len
    return len(template)


def solve(fp: TextIO):
    templates = [x.strip() for x in fp.readlines()]

    p1 = sum(one(t) for t in templates)
    p2 = one("".join(templates))

    return p1, p2


def test_example():
    with open(Path(__file__).parent / "example") as fp:
        p1, p2 = solve(fp)

    assert p1 == 16
    assert p2 == ...


def main():
    with open(0) as fp:
        p1, p2 = solve(fp)

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
