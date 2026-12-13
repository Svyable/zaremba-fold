-- Zaremba fold-wall core, core-only Lean.
theorem fold_wall : 10 > 5 := by decide
theorem digit_bound (d : Nat) (h : d <= 5) : d < 10 := by omega
theorem odd_part_frontier : 23 < 25 := by decide
#print axioms fold_wall
