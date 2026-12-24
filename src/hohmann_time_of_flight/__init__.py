from __future__ import annotations

import math
def solve(r1_m,r2_m,mu=3.986004418e14):
    if min(r1_m,r2_m,mu)<=0: raise ValueError("inputs must be positive")
    return math.pi*math.sqrt(((r1_m+r2_m)/2)**3/mu)
