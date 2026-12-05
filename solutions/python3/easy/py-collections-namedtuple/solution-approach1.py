# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-collections-namedtuple/problem?isFullScreen=true
# Problem     Collections.namedtuple()
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-05, 07:09 p.m.
# ──────────────────────────────────────────────────

from collections import namedtuple

N=int(input())
columns=input().split()
students=namedtuple('students',columns)
total=0

for i in range(N):
    data=input().split()
    s=students(*data)
    total+=int(s.MARKS)
    average=total/N
    
print(f"{average:2f}")
