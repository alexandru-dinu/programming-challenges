---
title: "Day 4: Perilous Pier"
url: https://adventofcode.com/2026/day/4
tags: strings
---

# Solution
find the shortest pattern such that when repeated it matches the template
the shortest pattern must be a subset of the template
if there are N unique chars in the template, then the pattern len >= N
`cur[i], cur[i+l], cur[i+2*l], ...` must all be the same
  first index that's outside the bounds needs to wrap around
need to bound non-? chars from the template
what if all == ?; can be whatever

# Usage
```
$ make
```
