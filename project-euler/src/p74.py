from math import factorial

from tqdm import trange


def step(x: int) -> int:
    y = 0
    while x:
        y += factorial(x % 10)
        x //= 10
    return y


CACHE = {}

for start in trange(1_000_000):
    seen = [start]
    x = start
    while True:
        y = step(x)
        if y in seen:
            CACHE[start] = seen
            break
        if y in CACHE:
            CACHE[start] = seen + CACHE[y]
            break
        x = y
        seen.append(x)

res = sum(len(ys) == 60 for ys in CACHE.values())
print(res)
