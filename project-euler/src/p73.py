from fractions import Fraction as F
from itertools import pairwise
from math import gcd

from tqdm import trange

# Stern-Brocot tree
# https://cp-algorithms.com/others/stern_brocot_tree_farey_sequences.html


def repr(self):
    return f"{self.numerator}/{self.denominator}"


F.__repr__ = repr


def sb_tree_lhs(n):
    # no need for rhs of the tree (> 1) b/c we want proper fractions
    # however, generating the whole tree is intractable as it's exponential
    xs = [F(1, 3), F(1, 2)]

    for i in trange(n):
        num = len(xs)
        res = [None] * (2 * num - 1)
        res[::2] = xs
        res[1::2] = [
            F(a.numerator + b.numerator, a.denominator + b.denominator)
            for a, b in pairwise(xs)
        ]
        xs = res

    return xs


def my_gcd(a, b):
    if a == 0:
        return b
    return gcd(a % b, b)


def totient(d):
    return 1 if d == 1 else sum(1 == my_gcd(n, d) for n in range(1, d))


def my_totient(d):
    """
    restrict the original totient function in the given range
    totient will count proper fraction once,
        if a/b is in proper form then totient won't consider a*k/b*k
        b/c when computing phi(b*k), the gcd(a*k, b*k) will not be 1
    """
    lo = 1 / 3
    hi = 1 / 2

    return (
        0
        if d == 1  # b/c 1/1 is outside our range
        else sum(1 == my_gcd(n, d) and lo < n / d < hi for n in range(1, d))
    )


x = sum(my_totient(d) for d in trange(1, 12_001))
print(x)
