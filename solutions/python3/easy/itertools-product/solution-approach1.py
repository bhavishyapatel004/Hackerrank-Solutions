# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/itertools-product/problem?isFullScreen=true
# Problem     itertools.product()
# Difficulty  Easy
# Subdomain   Itertools
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-07, 10:28 p.m.
# ──────────────────────────────────────────────────

from itertools import product

A=tuple(map(int,input().split()))
B=tuple(map(int,input().split()))

print(*product(A,B))
