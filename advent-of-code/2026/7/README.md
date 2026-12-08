---
title: "Day 7: Lava Flows"
url: https://adventofcode.com/2026/day/7
tags: math, z3
---

# Solution
The issue was that I used a dict, ignoring the possibility of having "duplicate" instructions like:
```
['WJB', 'is', '-262,-301', 'from', 'X']
['WJB', 'is', '-262,-301', 'from', 'FFQ']
```
Using the dict overrode the instr. w/ `X`, not making it part of the system.
Part 1 is a simple traversal. For part 2 I used z3 to solve the system of equations.

# Usage
```
$ make
```
