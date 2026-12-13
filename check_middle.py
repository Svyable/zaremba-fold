#!/usr/bin/env python3
"""Exact checker: plain-concatenation odd step is impossible for 11^n.

Guards are explicit raises (meaningful under `python3 -O`).  Exact integer
arithmetic only.

Theorem (written in README): let w, w2 be continued-fraction words with
denominators q = 11^c, q2 = 11^c2, c, c2 >= 1, and let m be any middle
word with positive digits.  Then the concatenation w + m + reverse(w2)
never has denominator 11^(c+c2+1).  In particular no length>=2 middle
word and no sigma-transformed reversed seed with pure-power denominator
gives the odd step n -> 2n+1 by plain concatenation; the classical fold
escapes only through its truncated reverse and digit 10.

Checked here:
1. Concatenation formula K(w+m+rev(w2)) = [q,r] M_m [q2,s2]^T
   = u q q2 + v s2 q + v' r q2 + w' r s2 on random words, where
   r = K(w[:-1]), s2 = K(w2[:-1]), M_m = [[u,v],[v',w']] the continuant
   matrix of m.
2. Boundary ratios alpha = r/q, gamma = s2/q2 lie in (0,1); for seed
   words with q = 11^c, gcd(r,q) = gcd(s2,q) = 1 (so 11 does not divide
   r or s2) -- the mod-11 step.
3. Middle-word enumeration (digits 1..5, length 0..7, plus digit-10
   boundary): length 0 gives u = w' = 1 (value 1+alpha*gamma < 2);
   length 1 gives w' = 0 and value m+alpha+gamma, forcing m >= 10
   (the fold wall); length >= 2 gives w' >= 1 and u > w' (continuant
   monotonicity), so 11 | w' would force u > 11, contradicting
   u < 11 from positivity of the other terms.
4. Falsifier/positive controls: the classical F_11 fold word really
   contains digit 10 (not a plain concatenation), F_1 doubling stays
   within bound 5, and a perturbed concatenation formula is detected.
"""
import itertools
import math
import random
from fractions import Fraction


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def K(w):
    """Continuant: K([]) = 1, K([d]) = d, K(w) = d_last K(w[:-1]) + K(w[:-2])."""
    a, b = 1, 0
    for d in w:
        a, b = d * a + b, a
    return a


def middle_matrix(m):
    if len(m) == 0:
        return (1, 0, 0, 1)
    if len(m) == 1:
        return (m[0], 1, 1, 0)
    return (K(m), K(m[:-1]), K(m[1:]), K(m[1:-1]))


def cf(a, q):
    w = []
    x, y = q, a
    while y:
        d, r = divmod(x, y)
        w.append(d)
        x, y = y, r
    return w


def check_formula():
    rng = random.Random(20261213)
    trials = 0
    for _ in range(3000):
        w = [rng.randint(1, 5) for _ in range(rng.randint(2, 9))]
        w2 = [rng.randint(1, 5) for _ in range(rng.randint(2, 9))]
        w[-1] = rng.randint(2, 5)
        w2[-1] = rng.randint(2, 5)
        m = [rng.randint(1, 5) for _ in range(rng.randint(0, 6))]
        q, r = K(w), K(w[:-1])
        q2, s2 = K(w2), K(w2[:-1])
        u, v, vp, wp = middle_matrix(m)
        direct = K(w + m + list(reversed(w2)))
        formula = u * q * q2 + v * s2 * q + vp * r * q2 + wp * r * s2
        check(direct == formula,
              f"concatenation formula w={w} m={m} w2={w2}")
        check(0 < r < q and 0 < s2 < q2, "boundary ratios in (0,1)")
        check(math.gcd(r, q) == 1 and math.gcd(s2, q2) == 1,
              "consecutive continuants coprime")
        trials += 1
    # falsifier: perturbed formula (swap v and v') must be detected somewhere
    detected = False
    for _ in range(3000):
        w = [rng.randint(1, 5) for _ in range(rng.randint(2, 9))]
        w2 = [rng.randint(1, 5) for _ in range(rng.randint(2, 9))]
        m = [rng.randint(1, 5) for _ in range(rng.randint(2, 6))]
        q, r = K(w), K(w[:-1])
        q2, s2 = K(w2), K(w2[:-1])
        u, v, vp, wp = middle_matrix(m)
        if v == vp:
            continue
        direct = K(w + m + list(reversed(w2)))
        perturbed = u * q * q2 + vp * s2 * q + v * r * q2 + wp * r * s2
        if direct != perturbed:
            detected = True
            break
    check(detected, "perturbed concatenation formula not detected")
    print(f"concatenation formula: {trials} random words exact; "
          "alpha,gamma in (0,1); gcd controls; falsifier detected")


def check_seeds_mod11():
    # seed numerators for 11^c, odd c (full table in check_zaremba.py)
    seeds = {1: 3, 3: 566, 5: 70072, 7: 7433906, 9: 507280266}
    for c, a in sorted(seeds.items()):
        q = 11**c
        w = cf(a, q)
        check(K(w) == q and max(w) <= 5, f"seed c={c}")
        r, s = K(w[:-1]), K(w[:-1])
        check(math.gcd(r, q) == 1 and math.gcd(s, q) == 1,
              f"seed c={c} boundary coprime to 11")
        check(r % 11 != 0 and s % 11 != 0, f"seed c={c} mod-11 step")
    print("seeds c=1,3,5,7,9: r,s coprime to 11 (mod-11 step valid)")


def check_middle_enumeration():
    counts = {}
    for length in range(0, 8):
        n = 0
        for m in itertools.product(range(1, 6), repeat=length):
            m = list(m)
            u, v, vp, wp = middle_matrix(m)
            if length == 0:
                check((u, v, vp, wp) == (1, 0, 0, 1), "empty middle")
            elif length == 1:
                check(wp == 0 and u == m[0] <= 5, "length-1 middle wall")
                # value m + alpha + gamma < m + 2 <= 7 < 11
                check(u + 2 <= 7, "length-1 value bound")
            else:
                check(wp >= 1, f"w' >= 1 for m={m}")
                check(u > wp, f"continuant monotonicity u>w' for m={m}")
                check(v >= 1 and vp >= 1, f"v,v' >= 1 for m={m}")
                # if 11 | w' then w' >= 11 and u > w' >= 11, but the
                # target equation forces u < 11 (other terms positive)
                if wp % 11 == 0:
                    check(u > 11, f"11|w' forces u>11 for m={m}")
            n += 1
        counts[length] = n
    # boundary control: digit 10 is exactly where length-1 could reach 11
    u, v, vp, wp = middle_matrix([10])
    check((u, wp) == (10, 0), "digit-10 boundary")
    # smallest length>=2 middle with 11 | w': w' = K(m[1:-1]) = 11 needs
    # inner word e.g. [2,5] or [5,2]; then u already exceeds 11
    for m in ([1, 2, 5, 1], [1, 5, 2, 1]):
        u, v, vp, wp = middle_matrix(list(m))
        check(wp % 11 == 0 and u > 11, f"boundary m={m} u={u} w'={wp}")
    print(f"middle words digits<=5 length<=7 enumerated {counts}: "
          "len0 value<2, len1 digit wall m>=10, len>=2 u>w' (11|w' => u>11)")


def check_classical_fold_escapes():
    # F_z(w) = w, z-1, 1, w[-1]-1, reverse(w[:-1]): truncated reverse,
    # not plain concatenation.  z=11 introduces digit 10.
    w = cf(3, 11)
    check(w == [3, 1, 2], f"seed word {w}")
    fold = w + [10, 1, w[-1] - 1] + list(reversed(w[:-1]))
    check(max(fold) == 10, "F_11 digit 10")
    check(K(fold) == 11 * 11**2, "F_11 denominator 11^3")
    # positive control: F_1 doubling within bound 5, denominator squared
    fold1 = w + [0, 1, w[-1] - 1] + list(reversed(w[:-1]))
    # zero-merge: [..., d, 0, e, ...] -> [..., d+e, ...]
    merged = []
    for d in fold1:
        if d == 0:
            merged.append(0)
        elif merged and merged[-1] == 0:
            merged.pop()
            merged[-1] += d
        else:
            merged.append(d)
    check(max(merged) <= 5 and K(merged) == 11**2,
          f"F_1 doubling {merged}")
    print("classical fold: F_11 needs digit 10 + truncated reverse "
          "(escapes plain concatenation); F_1 doubling bound-5 control ok")


def main():
    check_formula()
    check_seeds_mod11()
    check_middle_enumeration()
    check_classical_fold_escapes()
    print("ALL PASS")


if __name__ == "__main__":
    main()
