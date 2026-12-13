# zaremba-fold

**Territory:** Zaremba's conjecture for prime powers — bounded
partial-quotient digits for every `11^n` (ProofAtlas #482), via folding
towers.

## Exact target
For every `n`, a fraction `a/11^n` coprime to 11 whose continued-fraction
partial quotients are all `<=5` (bound-five prime-power lane).
Density/finite scans do not count.

## Verdict (Dec 13, 2026)

**NOT SOLVED.** Bound-5 witnesses for all `11^n` remain open. New exact
wall: **plain concatenation can never give the odd step** — for seed
words of denominators `11^c`, `11^c2` (`c, c2 >= 1`) and *any* middle
word `m` with positive digits, `w + m + reverse(w2)` never has
denominator `11^(c+c2+1)`. This rules out length>=2 middle words and
every sigma-asymmetric variant whose transformed word still has
pure-power denominator `11^c2`; a working invariant must change the
denominator structure (auxiliary factor / offset divisible by a higher
power of 11), not just permute digits. Candidate-novel pending
prior-art audit; no priority claim.

## Status labels
- **Written:** middle-word impossibility theorem below.
- **Computational:** bound-5 witnesses `11^c`, odd `c<=25` (c=25 seed
  `a=32778538469153562672480054`, word length 74, found by random search
  ~1.9e8 trials in one stream, recomputed exactly by the checker),
  folding towers give all `11^n` with odd part `<=25`, every `n<=26`
  (`check_zaremba.py`); uniform auxiliary pair impossible mod 11
  (prior lane). `check_middle.py` (exact, explicit guards, passes
  under `python3` and `python3 -O`): concatenation formula on 3000
  random words, boundary-ratio/gcd controls, middle words digits<=5
  length<=7 enumerated, classical-fold escape controls, perturbed
  formula falsifier detected.
- **PURE (Lean core):** `ZarembaFoldCore.lean`, core-only, zero sorry,
  `-DwarningAsError`, standard axioms only: fold wall `10 > 5`,
  length-0/1/>=2 middle-word arithmetic skeletons. The continuant
  formula and mod-11 step are written/computational, not formalized.
- **CLAIM (not ours):** bound-five powers of seven report; Giraudin
  Hexagon 2611.00715 breaks Shkredov Prop. 35 C-independence.
- **Open:** bound-5 all `11^n`; auxiliary-factor/S2 seed with uniform
  two-step fold; seed frontier `c = 27, 29, ...`.

## Middle-word theorem (written)

Let `w, w2` be words (last digit `>= 2`) with continuant denominators
`q = K(w) = 11^c`, `q2 = K(w2) = 11^c2`, `c, c2 >= 1`. Put
`r = K(w[:-1])`, `r2 = K(w2[:-1])`, boundary ratios
`alpha = r/q`, `gamma = r2/q2` in `(0,1)`, and let
`M_m = [[u,v],[v',w']]` be the continuant matrix of a middle word `m`
(positive digits): `u = K(m)`, `v = K(m[:-1])`, `v' = K(m[1:])`,
`w' = K(m[1:-1])` for `|m| >= 2`. Then (matrix product; checked
exactly in `check_middle.py`)

    K(w + m + reverse(w2)) = [q, r] M_m [q2, r2]^T
        = u q q2 + v r2 q + v' r q2 + w' r r2,

so landing on `11^(c+c2+1) = 11 q q2` is equivalent to

    u + v gamma + v' alpha + w' alpha gamma = 11.        (*)

- `|m| = 0`: `u = w' = 1`, `v = v' = 0`; LHS `= 1 + alpha gamma < 2`.
- `|m| = 1`: `w' = 0`, `v = v' = 1`; LHS `= m + alpha + gamma < m + 2`,
  so `(*)` forces `m >= 10` — the fold wall digit `10 > 5`.
- `|m| >= 2`: `v, v', w' >= 1` and all cross terms in `(*)` are
  positive, so `u < 11`. But the integer form of `(*)` mod 11 gives
  `w' r r2 ≡ 0 (mod 11)` (every other term contains `q` or `q2`), and
  `gcd(r, q) = gcd(r2, q2) = 1` (consecutive continuants), so
  `11 | w'`, hence `w' >= 11`. Continuant monotonicity gives
  `u = K(m) > K(m[1:-1]) = w'` (expanding at both ends:
  `K(m) >= K(m[1:]) = m_last w' + K(m[1:-2]) > w'`). Thus
  `u > w' >= 11`, contradicting `u < 11`. ∎

The classical fold `F_11(w) = w, 10, 1, w_last-1, reverse(w[:-1])`
escapes only by using digit 10 and a *truncated* reverse; `F_1`
doubling (odd part preserved) is unaffected. A sigma-transformed word
with denominator still a pure power of 11 is covered by replacing
`w2` with the transformed word, so digit-level asymmetry alone cannot
close the odd step.

## Residual and next flip
- Seed search `c = 27, 29, ...` (random-search hit probability decays
  like `11^(-0.33c)`; frontier extension is computational, not a proof
  for all `n`).
- Auxiliary-factor seed: word with denominator `11^c * t`, `t > 1`,
  whose fold cancels `t` — equivalently an epsilon-offset divisible by
  `11^(n+1)` — with a uniform two-step invariant. The theorem above
  shows the auxiliary factor is necessary for concatenation routes.
- Formalize continuants + concatenation formula in Lean for PURE.

## Prior art / credit
Zaremba; Bourgain–Kontorovich density; Shkredov; Komatsu folding.
No priority claim.
