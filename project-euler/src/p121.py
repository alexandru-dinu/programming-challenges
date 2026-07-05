from itertools import combinations
from math import factorial, floor, prod

"""
A sequence S is formed of B and R.
p(S) = prod_{k=1}^{len(S)} (1 if Sk==B else k) / (k+1)
and since only R can affect the numerator, we are interested in R's positions
which can be further rewritten as
p(S) = (prod_{k = R pos in S} k) / (len(S) + 1)!

profit = fee - prize * p(win)

if p = P(win | N rounds)
E = p * (PRIZE - FEE) - (1-p) * FEE
  = p * PRIZE - FEE

we want E > 0, but the banker wants E < 0, so the threshold is at E = 0, meaning
    p * PRIZE = FEE
    PRIZE = FEE / p = 1/p
"""


def solve(N):
    div = factorial(N + 1)

    p_win = 0
    # for each sequence S : {8B7R, ..., 15B0R}
    for R in range(N - N // 2):
        # for each arrangement of R in S
        for rs in combinations(range(1, N + 1), R):
            # consider current sequence for winning
            p_win += prod(rs) / div

    return floor(1 / p_win)


print(f"{solve(4)=}")
print(f"{solve(15)=}")
