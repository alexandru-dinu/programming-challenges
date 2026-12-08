from pathlib import Path
from typing import TextIO


def resolve(coords, c):
    for x in coords:
        if x[0] == c:
            val = x[1:]
            if val[0] == "exact":
                return val[1]
            if val[0] == "rel":
                return resolve(coords, val[1]) + val[2]
            if val[0] == "mid":
                z1 = resolve(coords, val[1])
                z2 = resolve(coords, val[2])
                return (z1 + z2) / 2

    raise ValueError(c)


def z3_model(coords):
    from z3 import And, Real, RealVal, Solver, sat

    class P:
        def __init__(self, x, y):
            self.x, self.y = x, y

        @staticmethod
        def var(n):
            return P(Real(n + "_x"), Real(n + "_y"))

        @staticmethod
        def const(x, y):
            return P(RealVal(x), RealVal(y))

        def __add__(self, o):
            return P(self.x + o.x, self.y + o.y)

        def __sub__(self, o):
            return P(self.x - o.x, self.y - o.y)

        def __rmul__(self, k):
            return P(k * self.x, k * self.y)

        __mul__ = __rmul__

        def __truediv__(self, k):
            return P(self.x / k, self.y / k)

        def eq(self, o):
            return And(self.x == o.x, self.y == o.y)

    vars = {}

    def var(v):
        if v not in vars:
            vars[v] = P.var(v)
        return vars[v]

    s = Solver()

    for x in coords:
        c, val = x[0], x[1:]
        if val[0] == "exact":
            s.add(var(c).eq(P.const(val[1].real, val[1].imag)))
        elif val[0] == "rel":
            delta = P.const(val[2].real, val[2].imag)
            s.add(var(c).eq(var(val[1]) + delta))
        elif val[0] == "mid":
            s.add(var(c).eq((var(val[1]) + var(val[2])) / 2))
        else:
            raise ValueError

    # for a in s.assertions():
    #     print(a)

    assert s.check() == sat
    m = s.model()
    X = var("X")
    x = m.eval(X.x, model_completion=True)
    y = m.eval(X.y, model_completion=True)
    return f"{x},{y}"


def solve(fp: TextIO):
    insts = [line.strip() for line in fp.readlines()]

    coords = set()
    for inst in insts:
        cur = inst.split(" ")
        if cur[0] == "WJB":
            print(">>>", cur)
        if "at" in inst:
            coords.add((cur[0], "exact", complex(*map(int, cur[-1].split(",")))))
        elif "from" in inst:
            src, rel = cur[0], cur[-1]
            delta = cur[2]
            coords.add((src, "rel", rel, complex(*map(int, delta.split(",")))))
        elif "between" in inst:
            src = cur[0]
            rel1, rel2 = cur[-3], cur[-1]
            coords.add((src, "mid", rel1, rel2))
        else:
            raise ValueError(inst)

    z = resolve(coords, "SHOVEL")
    p1 = f"{int(z.real)},{int(z.imag)}"
    p2 = z3_model(coords)
    return p1, p2


def test_example():
    with open(Path(__file__).parent / "example") as fp:
        p1, p2 = solve(fp)

    assert p1 == complex(10185, 13797)
    assert p2 == ...


def main():
    with open(0) as fp:
        p1, p2 = solve(fp)

    print(f"Part 1: {p1}")
    print(f"Part 2: {p2}")


if __name__ == "__main__":
    main()
