# DRX-000108 · Lean results

[Study](../SUMMARY.md) · [All 43 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

These are related results from the fifteen-theorem companion. The LM-RH-01 dependency map connects sections 3–5 to Runs 107 and 108 and sections 9–15 to Run 108. Shared entries can appear under both studies.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### Companion 9

```lean
BinaryRH.subval (f g : BinaryRH.AF) (n : ℕ) : (f - g) n = f n - g n
```
'`BinaryRH.subval`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.shift (Y : ℕ) (p : 0 < Y) (g : BinaryRH.AF) (n : ℕ) : (BinaryRH.spike Y * g) n = if Y ∣ n then g (n / Y) else 0
```
'`BinaryRH.shift`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.move (Y : ℕ) (p : 0 < Y) (g : BinaryRH.AF) (x : ℝ) :
  BinaryRH.M (BinaryRH.spike Y * g) x = BinaryRH.M g (x / ↑Y)
```
'`BinaryRH.move`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.effect (Y : ℕ) (p : 0 < Y) (g : BinaryRH.AF) (x : ℝ) :
  BinaryRH.M (BinaryRH.delta Y * g) x = BinaryRH.M g (x / ↑Y) - 2 * BinaryRH.M g (x / ↑Y / 2)
```
'`BinaryRH.effect`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.count (Y : ℕ) (p : 1 < Y) (n : ℕ) (h : 0 < n) :
  (BinaryRH.plus Y) n = 1 + ((if Y ∣ n then 1 else 0) - 2 * if 2 * Y ∣ n then 1 else 0) ∧
    (BinaryRH.minus Y) n = 1 - ((if Y ∣ n then 1 else 0) - 2 * if 2 * Y ∣ n then 1 else 0)
```
'`BinaryRH.count`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.exist (Y : ℕ) (p : 1 < Y) : (∃ f, BinaryRH.plus Y * f = 1) ∧ ∃ g, BinaryRH.minus Y * g = 1
```
'`BinaryRH.exist`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.small (g : BinaryRH.AF) {x : ℝ} (h : x < 1) : BinaryRH.M g x = 0
```
'`BinaryRH.small`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.vanish (g : BinaryRH.AF) {Y : ℕ} (p : 0 < Y) {x : ℝ} (h : x < ↑Y) : BinaryRH.M (BinaryRH.delta Y * g) x = 0
```
'`BinaryRH.vanish`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.before {Y : ℕ} (p : 1 < Y) {f g : BinaryRH.AF} (hf : BinaryRH.plus Y * f = 1) (hg : BinaryRH.minus Y * g = 1)
  {x : ℝ} (h : x < ↑Y ^ 2) :
  BinaryRH.M f x =
      BinaryRH.M BinaryRH.base x - (BinaryRH.M BinaryRH.base (x / ↑Y) - 2 * BinaryRH.M BinaryRH.base (x / ↑Y / 2)) ∧
    BinaryRH.M g x =
      BinaryRH.M BinaryRH.base x + (BinaryRH.M BinaryRH.base (x / ↑Y) - 2 * BinaryRH.M BinaryRH.base (x / ↑Y / 2))
```
'`BinaryRH.before`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.finiteEnergy (f : BinaryRH.AF) {X : ℝ} (p : 1 ≤ X) :
  IntervalIntegrable (BinaryRH.den f) MeasureTheory.volume 1 X
```
'`BinaryRH.finiteEnergy`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.perturbation {Y : ℕ} (p : 1 < Y) {f g : BinaryRH.AF} (hf : BinaryRH.plus Y * f = 1)
  (hg : BinaryRH.minus Y * g = 1) :
  ↑Y / 2 * (BinaryRH.E f (↑Y ^ 2) + BinaryRH.E g (↑Y ^ 2) - 2 * BinaryRH.E BinaryRH.base (↑Y ^ 2)) =
    ∫ (v : ℝ) in 1..↑Y, BinaryRH.signal v
```
'`BinaryRH.perturbation`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 3–4

```lean
BinaryRH.moments (runs : List ℕ) : 2 * BinaryRH.W runs = BinaryRH.Sp runs 2 + BinaryRH.Sp runs 1
```
'`BinaryRH.moments`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.persistence (runs : List ℕ) (n : ℕ) (h : 128 * BinaryRH.W runs ≤ n) : 64 * BinaryRH.Sp runs 2 ≤ n
```
'`BinaryRH.persistence`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 5

```lean
BinaryRH.cap (x : ℕ → ℕ) (N B L : ℕ) (h : ∀ i < N, x i ≤ L) :
  min B L * ∑ i ∈ Finset.range N, x i ≤ L * ∑ i ∈ Finset.range N, min (x i) B
```
'`BinaryRH.cap`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 10

```lean
BinaryRH.crossover (v q : ℝ) (p : 0 ≤ v) (a : |q| < 1) :
  (v * (v + q) / (1 + 2 * q * v + v ^ 2) = 1 / 2 ↔ v = 1) ∧ (v * (v + q) / (1 + 2 * q * v + v ^ 2) < 1 / 2 ↔ v < 1)
```
'`BinaryRH.crossover`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BinaryRH.terminal (r e w c : ℝ) (hr : 0 ≤ r) (he : 0 < e) (hw : 0 < w) (angle : c ^ 2 < e * w ^ 2) :
  (r * (c + r * w ^ 2) / (e + 2 * r * c + r ^ 2 * w ^ 2) = 1 / 2 ↔ r = √e / w) ∧
    (r * (c + r * w ^ 2) / (e + 2 * r * c + r ^ 2 * w ^ 2) < 1 / 2 ↔ r < √e / w)
```
'`BinaryRH.terminal`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 15

```lean
Radial.symmetry {s : ℂ} (z : Radial.Z s) : Radial.Z (1 - s)
```
'`Radial.symmetry`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.right : RiemannHypothesis ↔ ∀ (s : ℂ), Radial.Z s → Radial.d s ≤ 0
```
'`Radial.right`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.normalized {A : ℝ} (p : 0 < A) (s : ℂ) : Radial.score A s = A * (1 - ‖1 - (s - 1 / 2) / ↑A‖)
```
'`Radial.normalized`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.upper (A : ℝ) (s : ℂ) : Radial.score A s ≤ Radial.d s
```
'`Radial.upper`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.window (A u : ℝ) (s : ℂ) (p : u < A) :
  u < Radial.score A s ↔ Radial.d s ^ 2 + s.im ^ 2 - u ^ 2 < 2 * A * (Radial.d s - u)
```
'`Radial.window`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.first (s : ℂ) (A : ℝ) (p : 0 < A) :
  0 < Radial.score A s ↔ 0 < Radial.d s ∧ (Radial.d s ^ 2 + s.im ^ 2) / (2 * Radial.d s) < A
```
'`Radial.first`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.bounded {f : ℂ → ℝ} (h : ∀ (s : ℂ), f s ≤ Radial.d s) : BddAbove (Radial.pool f)
```
'`Radial.bounded`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.nonneg (A : ℝ) : 0 ≤ Radial.D A
```
'`Radial.nonneg`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.sample (A : ℝ) {s : ℂ} (z : Radial.Z s) : Radial.score A s ≤ Radial.D A
```
'`Radial.sample`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.cap (A : ℝ) : Radial.D A ≤ Radial.excess
```
'`Radial.cap`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.limit : Filter.Tendsto Radial.D Filter.atTop (nhds Radial.excess)
```
'`Radial.limit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.iff_excess : RiemannHypothesis ↔ Radial.excess = 0
```
'`Radial.iff_excess`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.iff_limit : RiemannHypothesis ↔ Filter.Tendsto Radial.D Filter.atTop (nhds 0)
```
'`Radial.iff_limit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.visible {A : ℝ} (p : 0 < A) {s : ℂ} (z : Radial.Z s) (h : 0 < Radial.score A s) : s.im ^ 2 < A
```
'`Radial.visible`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.localized {A : ℝ} (p : 0 < A) : Radial.D A = sSup (insert 0 (Radial.score A '' {s | Radial.Z s ∧ s.im ^ 2 < A}))
```
'`Radial.localized`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.zero_all (rh : RiemannHypothesis) (A : ℝ) : Radial.D A = 0
```
'`Radial.zero_all`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.sparse {A ε : ℕ → ℝ} (ha : Filter.Tendsto A Filter.atTop Filter.atTop)
  (he : Filter.Tendsto ε Filter.atTop (nhds 0)) (hp : ∀ᶠ (n : ℕ) in Filter.atTop, 0 ≤ ε n) :
  RiemannHypothesis ↔ ∃ᶠ (n : ℕ) in Filter.atTop, Radial.D (A n) ≤ ε n
```
'`Radial.sparse`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.disks {A : ℕ → ℝ} (ha : Filter.Tendsto A Filter.atTop Filter.atTop) (p : ∀ (n : ℕ), 0 < A n) :
  RiemannHypothesis ↔ ∃ᶠ (n : ℕ) in Filter.atTop, ∀ (s : ℂ), Radial.Z s → s.im ^ 2 < A n → A n ≤ ‖↑(A n) - (s - 1 / 2)‖
```
'`Radial.disks`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.growth : Filter.Tendsto Radial.A Filter.atTop Filter.atTop
```
'`Radial.growth`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.resolution (n : ℕ) : Radial.allowance n = 1 / 2 / (↑n + 1) + 2 / 16 ^ n
```
'`Radial.resolution`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.vanishes : Filter.Tendsto Radial.allowance Filter.atTop (nhds 0)
```
'`Radial.vanishes`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.dyadic : RiemannHypothesis ↔ ∃ᶠ (n : ℕ) in Filter.atTop, Radial.D (Radial.A n) ≤ Radial.allowance n
```
'`Radial.dyadic`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.transfer (pass : ℕ → Prop) (h : Radial.guarantee pass) : RiemannHypothesis ↔ ∃ᶠ (n : ℕ) in Filter.atTop, pass n
```
'`Radial.transfer`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.detection (pass : ℕ → Prop) (h : Radial.guarantee pass) :
  ¬RiemannHypothesis ↔ ∀ᶠ (n : ℕ) in Filter.atTop, ¬pass n
```
'`Radial.detection`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Radial.pass_only (pass : ℕ → Prop)
  (upperBound : ∀ᶠ (n : ℕ) in Filter.atTop, pass n → Radial.D (Radial.A n) ≤ Radial.allowance n)
  (hits : ∃ᶠ (n : ℕ) in Filter.atTop, pass n) : RiemannHypothesis
```
'`Radial.pass_only`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 11,13,15

```lean
Radial.shared {r : ℕ → ℝ} (limit_r : Filter.Tendsto r Filter.atTop (nhds Radial.excess)) :
  RiemannHypothesis ↔ Filter.Tendsto r Filter.atTop (nhds 0)
```
'`Radial.shared`' depends on axioms: [propext, Classical.choice, Quot.sound]

### Companion 3–4,15

```lean
Radial.run_route (runs : ℕ → List ℕ)
  (lower : 0 < Radial.excess → ∀ᶠ (n : ℕ) in Filter.atTop, n < 64 * BinaryRH.Sp (runs n) 2)
  (hits : ∃ᶠ (n : ℕ) in Filter.atTop, 128 * BinaryRH.W (runs n) ≤ n) : RiemannHypothesis
```
'`Radial.run_route`' depends on axioms: [propext, Classical.choice, Quot.sound]
