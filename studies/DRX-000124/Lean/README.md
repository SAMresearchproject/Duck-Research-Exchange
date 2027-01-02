# DRX-000124 · Lean results

[Study](../SUMMARY.md) · [All 7 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### Run 124 · TWO

```lean
LM124.scanBound (p best : ℕ) (xs : List (ℕ × ℕ)) (z : ℕ) :
  LM124.scan p best xs ≤ z ↔ best ≤ z ∧ ∀ v ∈ LM124.quotes p xs, v ≤ z
```
'`LM124.scanBound`' depends on axioms: [propext, Quot.sound]

```lean
LM124.scanAttained (p best : ℕ) (xs : List (ℕ × ℕ)) : LM124.scan p best xs ∈ best :: LM124.quotes p xs
```
'`LM124.scanAttained`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM124.costIdentity (r c g : ℕ) (h : g ≤ r) : ((LM124.coordinate r c g).1 + c * if g = 0 then 1 else 0) = c * (r + 1 - g)
```
'`LM124.costIdentity`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Run 124 · THREE

```lean
LM124.exactReadout {X Y : Type} (a : X → Y) (inv : Y → X) (ok : ∀ (x : X), inv (a x) = x) (x : X) (b : Y) :
  a x = b ↔ x = inv b ∧ a (inv b) = b
```
'`LM124.exactReadout`' depends on axioms: [propext]

```lean
LM124.cyclicStep (a c y : ℤ) : (2 * c - 2 * a - (2 * c - 2 * a - y) % 7) % 7 = y % 7
```
'`LM124.cyclicStep`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Run 124 · ONE

```lean
LM124.varianceUpdate (n s q x : ℤ) : (n + 1) * (q + x * x) - (s + x) ^ 2 = n * q - s ^ 2 + q + n * x ^ 2 - 2 * s * x
```
'`LM124.varianceUpdate`' depends on axioms: [propext]

```lean
LM124.varianceMerge (n s q m t r : ℤ) :
  (n + m) * (q + r) - (s + t) ^ 2 = n * q - s ^ 2 + (m * r - t ^ 2) + n * r + m * q - 2 * s * t
```
'`LM124.varianceMerge`' depends on axioms: [propext]
