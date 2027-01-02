# DRX-000115 · Lean results

[Study](../SUMMARY.md) · [All 20 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 115R/R-TWO-192

```lean
DuckPilot.digit_cost (xs : List (Fin 3)) :
  DuckPilot.distance xs * DuckPilot.queries xs * 3 ^ List.count 1 xs = 3 ^ xs.length * 4 ^ List.count 1 xs
```
'`DuckPilot.digit_cost`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DuckPilot.erasure_gain (p : ℝ) (hp : 0 < p) (hq : p < 1) : 3 * p ^ 6 - 2 * p ^ 9 < (3 * p ^ 2 - 2 * p ^ 3) ^ 3
```
'`DuckPilot.erasure_gain`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-07

```lean
LMProbe.centered {B m x y : ℤ} (hm : 2 * B < m) (hx : -B ≤ x ∧ x ≤ B) (hy : -B ≤ y ∧ y ≤ B) (h : x ≡ y [ZMOD m]) : x = y
```
'`LMProbe.centered`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.interval (B m : ℤ) (pos : 0 < m) :
  (∀ (x y : ℤ), -B ≤ x ∧ x ≤ B → -B ≤ y ∧ y ≤ B → x ≡ y [ZMOD m] → x = y) ↔ 2 * B + 1 ≤ m
```
'`LMProbe.interval`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.axis (a b t : ℤ) (ha : 0 < a) (hb : 0 < b) (ht : -(a + b - 1) ≤ t ∧ t ≤ a + b - 1) : LMProbe.inside a b (t, 0)
```
'`LMProbe.axis`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.box (a b : ℤ) (ha : 0 < a) (hb : 0 < b) (w : LMProbe.Point) (h : LMProbe.inside a b w) :
  (-(a + b - 1) ≤ w.1 ∧ w.1 ≤ a + b - 1) ∧ -(a + b - 1) ≤ w.2 ∧ w.2 ≤ a + b - 1
```
'`LMProbe.box`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-01

```lean
LMProbe.digit {a b : ℤ} (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) {w v x y z u t : LMProbe.Point} (h : LMProbe.step a b w x y u)
  (g : LMProbe.step a b v x z t) (eq : LMProbe.same 3 w v) : y = z
```
'`LMProbe.digit`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-07

```lean
LMProbe.advance {m a b : ℤ} {w v x y u t : LMProbe.Point} (h : LMProbe.step a b w x y u)
  (g : LMProbe.step a b v x y t) : LMProbe.same (3 * m) w v ↔ LMProbe.same m u t
```
'`LMProbe.advance`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.transcript {a b : ℤ} (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) (F : LMProbe.Machine)
  (legal : ∀ (w x : LMProbe.Point), LMProbe.step a b w x (F w x).1 (F w x).2) (P : LMProbe.Policy) (k : ℕ)
  (hist : List LMProbe.Point) (w v : LMProbe.Point) :
  LMProbe.trace F P k hist w = LMProbe.trace F P k hist v ↔ LMProbe.same (3 ^ k) w v
```
'`LMProbe.transcript`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.sharp (a b : ℤ) (ha : 0 < a) (hb : 0 < b) (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) (F : LMProbe.Machine)
  (legal : ∀ (w x : LMProbe.Point), LMProbe.step a b w x (F w x).1 (F w x).2) (P : LMProbe.Policy) (k : ℕ) :
  Set.InjOn (LMProbe.trace F P k []) {w | LMProbe.inside a b w} ↔ 2 * (a + b) - 1 ≤ 3 ^ k
```
'`LMProbe.sharp`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-01

```lean
LMProbe.bal_spec (z : ℤ) : (-1 ≤ LMProbe.bal z ∧ LMProbe.bal z ≤ 1) ∧ LMProbe.bal z ≡ z [ZMOD 3]
```
'`LMProbe.bal_spec`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.exists_machine (a b : ℤ) (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) :
  ∃ F, ∀ (w x : LMProbe.Point), LMProbe.step a b w x (F w x).1 (F w x).2
```
'`LMProbe.exists_machine`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.reverse_step {a b : ℤ} {w y u : LMProbe.Point} {x : LMProbe.PairDigit}
  (h : LMProbe.step a b w (LMProbe.input a b x) y u) :
  LMProbe.step a (-b) (-w) (a * y.1 - b * y.2, b * y.1 + a * y.2) (↑x) (-u)
```
'`LMProbe.reverse_step`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMProbe.perm {a b : ℤ} (F : LMProbe.Machine) (legal : ∀ (w x : LMProbe.Point), LMProbe.step a b w x (F w x).1 (F w x).2)
  (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) (w : LMProbe.Point) : Function.Bijective (LMProbe.emit F legal w)
```
'`LMProbe.perm`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-07

```lean
LMProbe.uniform {a b : ℤ} (F : LMProbe.Machine)
  (legal : ∀ (w x : LMProbe.Point), LMProbe.step a b w x (F w x).1 (F w x).2) (unit : ↑a ^ 2 + ↑b ^ 2 ≠ 0) (n : ℕ)
  (w : LMProbe.Point) : Function.Bijective (LMProbe.output F legal n w)
```
'`LMProbe.uniform`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-01

```lean
LMProbe.norm_unit (a b : ℤ) (cop : a.gcd b = 1) : ↑a ^ 2 + ↑b ^ 2 ≠ 0
```
'`LMProbe.norm_unit`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/TWO-07

```lean
LMProbe.examples (F G : LMProbe.Machine) (hF : ∀ (w x : LMProbe.Point), LMProbe.step 4 1 w x (F w x).1 (F w x).2)
  (hG : ∀ (w x : LMProbe.Point), LMProbe.step 4 3 w x (G w x).1 (G w x).2) (P : LMProbe.Policy) :
  Set.InjOn (LMProbe.trace F P 2 []) {w | LMProbe.inside 4 1 w} ∧
    ¬Set.InjOn (LMProbe.trace G P 2 []) {w | LMProbe.inside 4 3 w} ∧
      Set.InjOn (LMProbe.trace G P 3 []) {w | LMProbe.inside 4 3 w}
```
'`LMProbe.examples`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 115/ONE-108 115R/R-THREE-026 116S/S-THREE-001

```lean
Catchup.blind {N : ℕ} {z : ℂ} (hz : IsPrimitiveRoot z N) (s : Finset ℤ) (h : ∀ k ∈ s, k.natAbs < N) (c : ℤ → ℂ)
  (u v : ℂ) : Catchup.observe N z s c u = Catchup.observe N z s c v
```
'`Catchup.blind`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.half_turn {N : ℕ} {z : ℂ} (hz : IsPrimitiveRoot z N) (u b : ℂ) (hu : u ^ N = -1) :
  Catchup.edge N z 1 b - Catchup.edge N z u b = 4 * ↑N * b
```
'`Catchup.half_turn`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.onset {N : ℕ} {z : ℂ} (hz : IsPrimitiveRoot z N) (s : Finset ℤ) (h : ∀ k ∈ s, k.natAbs < N) (c : ℤ → ℂ)
  (u b : ℂ) (hu : u ^ N = -1) :
  Catchup.observe N z s c 1 + Catchup.edge N z 1 b - (Catchup.observe N z s c u + Catchup.edge N z u b) = 4 * ↑N * b
```
'`Catchup.onset`' depends on axioms: [propext, Classical.choice, Quot.sound]
