#!/usr/bin/env python3
"""Exact checker: bound-5 S1 seeds for 11^c (odd c), F1 doubling towers,
classical F_z fold identity, and the odd-step wall digit.
All arithmetic exact (Python big ints). Seeds found by random search
(C program search_seeds.c / Python); this checker trusts nothing from search:
it recomputes Euclid quotients from (a, 11^c)."""
from fractions import Fraction
import math

# odd c -> numerator a with a/11^c = [0; w], max(w)<=5, 2<=w[0],w[-1]<=4 (S1 at k=5)
SEEDS = {
    1: 3,
    3: 566,
    5: 70072,
    7: 7433906,
    9: 507280266,
    11: 77404096771,
    13: 7745875387443,
    15: 1918533037593609,
    17: 232738512844008143,
    19: 23592162667809459473,
    21: 2052016251916116468460,
    23: 247740115122537907530814,
    25: 32778538469153562672480054,
}

def cf(a, q):
    w = []; x, y = q, a
    while y:
        d, r = divmod(x, y); w.append(d); x, y = y, r
    return w

def frac_of_word(w):
    x = Fraction(0)
    for d in reversed(w): x = Fraction(1, d + x)
    return x

def fold_z(w, z):
    """Classical fold F_z(w) = w, z-1, 1, w[-1]-1, w[-2], ..., w[0],
    with zero-merge [...,d,0,e,...] -> [...,d+e,...] when z=1.
    Denominator multiplies: q -> z*q^2."""
    raw = list(w) + [z-1, 1, w[-1]-1] + list(reversed(w[:-1]))
    out = []
    for d in raw:
        if d == 0:
            # merge: previous digit absorbs next; handle by flag
            out.append(0)
        else:
            if out and out[-1] == 0:
                out.pop(); out[-1] += d
            else:
                out.append(d)
    return out

def main():
    print("== seeds: S1 bound-5 witnesses for 11^c, odd c ==")
    words = {}
    for c, a in sorted(SEEDS.items()):
        q = 11**c
        assert 0 < a < q and math.gcd(a, q) == 1
        w = cf(a, q); words[c] = w
        assert max(w) <= 5, (c, w)
        assert 2 <= w[0] <= 4 and 2 <= w[-1] <= 4, (c, w)  # S1 at k=5
        assert frac_of_word(w) == Fraction(a, q)
        print(f"c={c:2d} a={a} len={len(w)} word={w}")

    print("== F_z identity controls (denominator z*q^2, exact) ==")
    for c, w in sorted(words.items()):
        q = 11**c
        for z in (1, 2, 3, 6, 7, 11):
            f = frac_of_word(fold_z(w, z))
            assert f.denominator == z*q*q, (c, z, f.denominator, z*q*q)
            assert math.gcd(f.numerator, f.denominator) == 1
    print("F_z denominator identity holds for all seeds, z in {1,2,3,6,7,11}")

    print("== F1 doubling towers: 11^(c*2^j), j=0..4, S1 preserved ==")
    for c, w in sorted(words.items()):
        cur = w
        for j in range(5):
            f = frac_of_word(cur)
            assert f.denominator == 11**(c*(2**j)), (c, j)
            assert max(cur) <= 5 and 2 <= cur[0] <= 4 and 2 <= cur[-1] <= 4, (c, j, cur[:5])
            cur = fold_z(cur, 1)
        print(f"c={c:2d}: tower j=0..4 verified (exponents {[c*(2**j) for j in range(5)]})")

    print("== the wall: odd step via classical fold ==")
    # From q=11^n, F_z lands on a pure power 11^(2n+j) iff z=11^j.
    # Middle digit of F_z is z-1 (z>=2). Bound 5 needs z-1<=5, i.e. z<=6.
    for j in (1, 3):
        z = 11**j
        w = words[1]
        fw = fold_z(w, z)
        mid = fw[len(w)]
        print(f"j={j}: z=11^{j}={z}, middle digit z-1={mid} > 5  (first failing digit)")
        assert mid == z-1 > 5
    # boundary control: z=6 is the largest fold preserving bound 5; z=7 fails by digit 6
    w = words[3]
    assert max(fold_z(w, 6)) <= 5
    assert max(fold_z(w, 7)) == 6
    print("boundary: F_6 preserves bound 5, F_7 introduces digit 6 (controls pass)")
    # Hence classical S1 closure for all 11^n needs bound k>=10=p-1 (Shulga), no gain.
    print("classical odd step for p=11 requires k >= 10 = p-1")

    print("== concatenation positivity bound (numeric control) ==")
    # K(u,m,reverse(v)) = m*q*q' + r*q' + q*r'  with r=K(u[:-1]), r'=K(v[:-1]), 0<r/q,r'/q'<1,
    # so cross/(q q') in (0,2). Landing on 11^(n+n'+1)=11 q q' forces m>9.
    for c1, w1 in sorted(words.items()):
        for c2, w2 in sorted(words.items()):
            q1, q2 = 11**c1, 11**c2
            # r(w)=K(w[:-1]) (prefix continuant), 0<r<q
            r1 = frac_of_word(w1[:-1]).denominator
            r2 = frac_of_word(w2[:-1]).denominator
            ratio = Fraction(r1, q1) + Fraction(r2, q2)
            assert 0 < ratio < 2
            for m in range(1, 13):
                total = m*q1*q2 + r1*q2 + q1*r2
                # verify against direct continuant of concatenated word
                direct = frac_of_word(list(w1) + [m] + list(reversed(w2))).denominator
                assert total == direct, (c1, c2, m)
    print("concatenation formula verified on all seed pairs, m=1..12; cross ratio in (0,2)")
    print("=> pure-power landing 11^(n+n'+1) via plain concatenation needs m>=10")
    print("ALL PASS")

if __name__ == "__main__":
    main()
