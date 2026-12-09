---
title: "Day 6: Obscured Airfield"
url: https://adventofcode.com/2026/day/6
tags: grid, z3
---

# Solution
2D lattice; find corners by num of neighbours, then center node = node with 4 nei which is furthest apart (all same dist) from node w/ 2 nei (corner)

For part 2, fix a corner, get its adjacent nei corner, then solve a system of equations to satisfy known coords.

# Usage
```
$ make
```
