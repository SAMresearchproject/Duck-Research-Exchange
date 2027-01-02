# DRX-000118 · Lean results

[Study](../SUMMARY.md) · [All 6 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 118R/R-THREE-220

```lean
curvature_small (p : ℕ) (h : 0 < p) : p / p.gcd 2 ≤ 3 ↔ p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 6
```
'`curvature_small`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 118/TWO-24

```lean
LM119.first_diff (q : ℕ → ℤ) (n : ℕ) : LM119.area q (n + 1) - LM119.area q n = ∑ i ∈ Finset.range (n + 1), q i
```
'`LM119.first_diff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM119.second_diff (q : ℕ → ℤ) (n : ℕ) : LM119.area q (n + 2) - 2 * LM119.area q (n + 1) + LM119.area q n = q (n + 1)
```
'`LM119.second_diff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM119.recover (q r : ℕ → ℤ) (h : LM119.area q = LM119.area r) : q = r
```
'`LM119.recover`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 118R/R-THREE-220

```lean
LM119.period (a p k : ℕ) (hp : 0 < p) (ha : p.Coprime a) : p ∣ 2 * a * k ↔ p / p.gcd 2 ∣ k
```
'`LM119.period`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM119.short_period (a p : ℕ) (hp : 0 < p) (ha : p.Coprime a) :
  (∃ k, 0 < k ∧ k ≤ 3 ∧ p ∣ 2 * a * k) ↔ p = 1 ∨ p = 2 ∨ p = 3 ∨ p = 4 ∨ p = 6
```
'`LM119.short_period`' depends on axioms: [propext, Classical.choice, Quot.sound]
