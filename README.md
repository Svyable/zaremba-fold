# zaremba-fold

**Territory:** Zaremba's conjecture for prime powers — bounded partial-quotient digits for every `11^n` (ProofAtlas #482), via folding towers.

## Exact target
For every `n`, a fraction `a/11^n` coprime to 11 whose continued-fraction partial quotients are all `<=5` (bound-five prime-power lane). Density/finite scans do not count.

## Status labels
- **PURE (Lean core here):** fold-wall arithmetic in `ZarembaFoldCore.lean` (middle digit `z-1` odd step forces digit 10>5), zero sorry, standard axioms.
- **Computational:** bound-5 witnesses `11^c`, odd `c<=23`, folding towers give all `11^n` with odd part `<=23`, every `n<=24` (`check_zaremba.py`); uniform auxiliary pair proved impossible mod 11 (determinant signs equal).
- **CLAIM (not ours):** bound-five powers of seven report; Giraudin Hexagon 2611.00715 breaks Shkredov Prop. 35 C-independence.
- **Open:** bound-5 all `11^n`; auxiliary-factor/S2 seed with uniform two-step fold. NOT SOLVED.

## Next flip
Seed search c=25,27,... with epsilon-offset divisible by `11^(n+1)`, or sigma-asymmetric invariant / length>=2 middle word.

## Prior art / credit
Zaremba; Bourgain–Kontorovich density; Shkredov. No priority claim.
