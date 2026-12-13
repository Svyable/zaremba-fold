-- Zaremba fold-wall / middle-word core, core-only Lean (no Mathlib).
-- Scope: arithmetic skeleton of the middle-word impossibility
-- (README.md, written) and the odd-part frontier.  The continuant
-- concatenation formula and mod-11 step are written/computational
-- (check_middle.py), not formalized here; no bridge is faked.
theorem fold_wall : 10 > 5 := by decide
theorem digit_bound (d : Nat) (h : d <= 5) : d < 10 := by omega
theorem odd_part_frontier : 25 < 27 := by decide

/-- Length-1 middle word: value m + alpha + gamma with alpha, gamma < 1
    reaching 11 forces m >= 10 (scaled integer form: if a < q, b < q and
    m * q + a + b = 11 * q with q > 0, then m >= 10). -/
theorem length_one_wall (m a b q : Nat) (_hq : 0 < q) (ha : a < q)
    (hb : b < q) (h : m * q + a + b = 11 * q) : 10 <= m := by
  by_cases hm : 10 <= m
  · exact hm
  · exfalso
    have h1 : m * q <= 9 * q := Nat.mul_le_mul_right q (by omega)
    omega

/-- Length >= 2 middle word: 11 | w' and w' > 0 give w' >= 11;
    continuant monotonicity u > w' then contradicts u + p = 11
    (p = positive cross terms, scaled). -/
theorem length_ge_two_wall (u w p : Nat) (hw : 11 <= w) (hu : w < u)
    (h : u + p = 11) : False := by omega

/-- Empty middle word: value 1 + alpha * gamma < 2, scaled form:
    q^2 + a*b = 11 q^2 is impossible for a, b < q, q > 0. -/
theorem length_zero_wall (a b q : Nat) (hq : 0 < q) (ha : a < q)
    (hb : b < q) (h : q * q + a * b = 11 * (q * q)) : False := by
  have h1 : a * b < q * q := by
    by_cases hb0 : b = 0
    · simp [hb0, Nat.mul_pos hq hq]
    · calc a * b < q * b := (Nat.mul_lt_mul_right (by omega)).mpr ha
        _ <= q * q := Nat.mul_le_mul_left q (by omega)
  omega

#print axioms fold_wall
#print axioms length_one_wall
#print axioms length_ge_two_wall
#print axioms length_zero_wall
