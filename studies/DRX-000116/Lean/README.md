# DRX-000116 · Lean results

[Study](../SUMMARY.md) · [All 63 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 116/FOUR-240

```lean
LMScan.noise (q : ℕ) (hq : 2 ≤ q) : 16 * LMScan.delta q < 942 / 1000 ∧ (30 * LMScan.delta q) ^ 2 / 2 < 156 / 100
```
'`LMScan.noise`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.cost.{u_1} {ι : Type u_1} (s t : Finset ι) (e : ι → ℚ) (c : ℚ) (sub : t ⊆ s) (pay : ∀ i ∈ t, c ≤ e i ^ 2) :
  ↑t.card * c ≤ ∑ i ∈ s, e i ^ 2
```
'`LMScan.cost`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.counts.{u_1} {ι : Type u_1} (s changed eligible : Finset ι) (e : ι → ℚ) (hc : changed ⊆ s) (he : eligible ⊆ s)
  (miss : ∀ i ∈ changed, 1 / 2 ≤ |e i|) (near : ∀ i ∈ eligible, 58 / 1000 ≤ |e i|)
  (budget : ∑ i ∈ s, e i ^ 2 < 156 / 100) : changed.card ≤ 6 ∧ eligible.card ≤ 463
```
'`LMScan.counts`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.other_neighbor (z r : ℤ) (x : ℚ) (diff : z ≠ r) (close : |x - ↑z| < 942 / 1000) (nearest : |x - ↑r| ≤ |x - ↑z|) :
  |z - r| = 1 ∧ 1 / 2 ≤ |x - ↑z| ∧ 58 / 1000 < |x - ↑r|
```
'`LMScan.other_neighbor`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.scan.{u_1} {ι : Type u_1} (q : ℕ) (hq : 2 ≤ q) (s : Finset ι) (z r : ι → ℤ) (x : ι → ℚ)
  (point : ∀ i ∈ s, |x i - ↑(z i)| ≤ 16 * LMScan.delta q)
  (energy : ∑ i ∈ s, (x i - ↑(z i)) ^ 2 ≤ (30 * LMScan.delta q) ^ 2 / 2)
  (nearest : ∀ i ∈ s, |x i - ↑(r i)| ≤ |x i - ↑(z i)|) :
  {i ∈ s | z i ≠ r i}.card ≤ 6 ∧
    {i ∈ s | 58 / 1000 < |x i - ↑(r i)|}.card ≤ 463 ∧ ∀ i ∈ s, z i ≠ r i → |z i - r i| = 1 ∧ 58 / 1000 < |x i - ↑(r i)|
```
'`LMScan.scan`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.fixed (q : ℕ) (hq : 2 ≤ q) (z r : ℤ) (x : ℚ) (bound : |x - ↑z| ≤ 8 * LMScan.delta q)
  (nearest : |x - ↑r| ≤ |x - ↑z|) : z = r
```
'`LMScan.fixed`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/FOUR-243

```lean
LMScan.separate (x y obs : ℚ) (gap : 2 / 17 ≤ |x - y|) (hx : |x - obs| < 1 / 17) : 1 / 17 ≤ |y - obs|
```
'`LMScan.separate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.midpoint : 2 / 17 ≤ |0 - 2 / 17| ∧ |0 - 1 / 17| ≤ 1 / 17 ∧ |2 / 17 - 1 / 17| ≤ 1 / 17
```
'`LMScan.midpoint`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.tournament.{u_1} {ι : Type u_1} {α : Type} (predict : α → ι → ℚ) (obs : ι → ℚ) (pick : α → α → ι)
  (gap : ∀ (a b : α), a ≠ b → 2 / 17 ≤ |predict a (pick a b) - predict b (pick a b)|) (target : α)
  (ok : ∀ (i : ι), |predict target i - obs i| < 1 / 17) (xs : List α) (a : α) (mem : target ∈ a :: xs) :
  List.foldl (LMScan.duel predict obs pick) a xs = target
```
'`LMScan.tournament`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/FOUR-241

```lean
LMScan.debits (j : ℕ) (hj : 58 ≤ j) (hi : j ≤ 499) (t : ℚ) (l : ↑j / 1000 ≤ t) (u : t ≤ (↑j + 1) / 1000) :
  ↑(LMScan.keep j) ≤ 10000 * t ^ 2 ∧ ↑(LMScan.flip j) ≤ 10000 * (1 - t) ^ 2 ∧ 2500 ≤ LMScan.flip j
```
'`LMScan.debits`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LMScan.envelope (B : ℕ → ℤ → ℤ → ℕ) (stop : ∀ (m : ℕ) (s : ℤ), 0 ≤ s → 1 ≤ B m s 0)
  (branch :
    ∀ (m j : ℕ),
      58 ≤ j →
        j ≤ m →
          ∀ (s d : ℤ),
            B j (s - LMScan.keep j) d + max (B j (s - LMScan.flip j) (d + 1)) (B j (s - LMScan.flip j) (d - 1)) ≤
              B m s d)
  {m : ℕ} {xs : List (ℕ × ℤ)} (h : LMScan.Ordered m xs) (s d : ℤ) : LMScan.ways xs s d ≤ B m s d
```
'`LMScan.envelope`' depends on axioms: [propext]

### 116S/S-THREE-001

```lean
LM119.cyclic_sum {N : ℕ} {z : ℂ} (hz : IsPrimitiveRoot z N) (k : ℤ) :
  ∑ j ∈ Finset.range N, (z ^ k) ^ j = if ↑N ∣ k then ↑N else 0
```
'`LM119.cyclic_sum`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM119.short_block {N : ℕ} {z : ℂ} (hz : IsPrimitiveRoot z N) (s : Finset ℤ) (h : ∀ k ∈ s, k.natAbs < N) (c : ℤ → ℂ)
  (phase : ℂ) : ∑ j ∈ Finset.range N, ∑ k ∈ s, c k * phase ^ k * (z ^ k) ^ j = if 0 ∈ s then c 0 * ↑N else 0
```
'`LM119.short_block`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/ONE-338 116R/R-TWO-066

```lean
Catchup.tail_unique (d : ℕ → ℝ) (B : ℝ) (hb : ∀ (k : ℕ), |d k| ≤ B)
  (tail : ∀ (b : ℝ), (∀ (k : ℕ), |d k| ≤ b) → ∀ (k : ℕ), |d k| ≤ b / 2) (k : ℕ) : d k = 0
```
'`Catchup.tail_unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.harmonic_unique (d w : ℕ → ℝ) (B : ℝ) (hb : ∀ (k : ℕ), |d k| ≤ B) (hw : Summable fun j => |w j|)
  (small : ∑' (j : ℕ), |w j| ≤ 1 / 2) (zero : ∀ (k : ℕ), HasSum (fun j => w j * d (k * (2 * j + 3))) (-d k)) (k : ℕ) :
  d k = 0
```
'`Catchup.harmonic_unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.odd_bound (w : ℕ → ℝ) (hw : ∀ (j : ℕ), |w j| ≤ 1 / (2 * ↑j + 3) ^ 2) :
  (Summable fun j => |w j|) ∧ ∑' (j : ℕ), |w j| ≤ 1 / 4
```
'`Catchup.odd_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.stable (d w : ℕ → ℝ) (B ε : ℝ) (hb : ∀ (k : ℕ), |d k| ≤ B) (hw : ∀ (j : ℕ), |w j| ≤ 1 / (2 * ↑j + 3) ^ 2)
  (err : ∀ (k : ℕ), |d k + ∑' (j : ℕ), w j * d (k * (2 * j + 3))| ≤ ε) (k : ℕ) : |d k| ≤ 4 * ε / 3
```
'`Catchup.stable`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116R/R-ONE-314

```lean
Catchup.worst_noise (q : ℕ) (hq : 2 ≤ q) : LMScan.delta q ≤ LMScan.delta 2
```
'`Catchup.worst_noise`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.error_budget (q : ℕ) (hq : 2 ≤ q) : 16 * LMScan.delta q < 942 / 1000 ∧ 450 * LMScan.delta q ^ 2 < 156 / 100
```
'`Catchup.error_budget`' depends on axioms: [propext, Classical.choice, Quot.sound]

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

### 116/TWO-76 116/TWO-77

```lean
Catchup.pivot (a b c d : ℚ) :
  4 * a + 11 * b + 4 * c = 2 ∧ a + 4 * b + 4 * d = 0 ∧ 2 * a + 2 * c + 11 * d = -6 / 7 ∧ 2 * b + c + 2 * d = 4 / 7 ↔
    a = -64 / 175 ∧ b = 334 / 1925 ∧ c = 68 / 175 ∧ d = -158 / 1925
```
'`Catchup.pivot`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.probability (a b c d : ℚ)
  (h :
    4 * a + 11 * b + 4 * c = 2 ∧ a + 4 * b + 4 * d = 0 ∧ 2 * a + 2 * c + 11 * d = -6 / 7 ∧ 2 * b + c + 2 * d = 4 / 7) :
  a + 2 * c = 72 / 175 ∧ b + 2 * d = 18 / 1925
```
'`Catchup.probability`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/TWO-69

```lean
Catchup.no_atom (m : ℝ) (hm : 0 ≤ m) (h : m ≤ 28 / (2 + √11) ^ 2 * m) : m = 0
```
'`Catchup.no_atom`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/ONE-338 116R/R-TWO-066

```lean
Quarter.full (x : ℝ) (a : 0 ≤ x) (b : x ≤ 1) : HasSum (fun n => Quarter.wave n x) (Real.pi ^ 2 * (x ^ 2 - x + 1 / 6))
```
'`Quarter.full`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.firstHalf (x : ℝ) (a : 0 ≤ x) (b : x ≤ 1 / 2) :
  HasSum (fun j => Quarter.wave (2 * j + 1) x) (Real.pi ^ 2 / 4 * (1 - 2 * x - 1 / 2))
```
'`Quarter.firstHalf`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.reflect (n : ℕ) (x : ℝ) : Quarter.wave n (Quarter.dist x) = Quarter.wave n x
```
'`Quarter.reflect`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.series (x : ℝ) : HasSum (fun j => Quarter.wave (2 * j + 1) x) (Real.pi ^ 2 / 4 * (Quarter.h x - 1 / 2))
```
'`Quarter.series`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.bounds (x : ℝ) : 0 ≤ Quarter.h x ∧ Quarter.h x ≤ 1
```
'`Quarter.bounds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.int_h (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) (δ : ℝ) :
  MeasureTheory.Integrable (fun x => Quarter.h (↑k * x + δ)) μ
```
'`Quarter.int_h`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.average (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) (δ : ℝ) :
  HasSum (fun j => ∫ (x : ℝ), Quarter.wave (2 * j + 1) (↑k * x + δ) ∂μ) (Real.pi ^ 2 / 4 * (Quarter.prob μ k δ - 1 / 2))
```
'`Quarter.average`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.aligned (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) :
  HasSum (fun j => Quarter.weight j * Quarter.C μ (k * (2 * j + 1))) (Real.pi ^ 2 / 4 * (Quarter.prob μ k 0 - 1 / 2))
```
'`Quarter.aligned`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.phase (k j : ℕ) (x : ℝ) :
  Real.cos (2 * Real.pi * (2 * ↑j + 1) * (↑k * x + 1 / 4)) =
    (-1) ^ j * -Real.sin (2 * Real.pi * (↑k * (2 * ↑j + 1)) * x)
```
'`Quarter.phase`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.offset (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) :
  HasSum (fun j => (-1) ^ j * Quarter.weight j * Quarter.S μ (k * (2 * j + 1)))
    (Real.pi ^ 2 / 4 * (1 / 2 - Quarter.prob μ k (1 / 4)))
```
'`Quarter.offset`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.rotate (v d : ℝ) (a : 0 ≤ v) (b : v < 1) :
  Int.fract (v + d) = if v + Int.fract d < 1 then v + Int.fract d else v + Int.fract d - 1
```
'`Quarter.rotate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.low (d : ℝ) (h : Int.fract d ≤ 1 / 2) :
  Quarter.agreeSet d = Set.Ico 0 (1 / 2 - Int.fract d) ∪ Set.Ico (1 / 2) (1 - Int.fract d)
```
'`Quarter.low`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.high (d : ℝ) (h : 1 / 2 ≤ Int.fract d) :
  Quarter.agreeSet d = Set.Ico (1 - Int.fract d) (1 / 2) ∪ Set.Ico (3 / 2 - Int.fract d) 1
```
'`Quarter.high`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.length_union (a b c d : ℝ) (u : a ≤ b) (v : b ≤ c) (w : c ≤ d) :
  MeasureTheory.volume.real (Set.Ico a b ∪ Set.Ico c d) = b - a + (d - c)
```
'`Quarter.length_union`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.agreement (d : ℝ) : MeasureTheory.volume.real (Quarter.agreeSet d) = Quarter.h d
```
'`Quarter.agreement`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.observation (μ : MeasureTheory.Measure ℝ) (k : ℕ) (δ : ℝ) :
  ∫ (u : ℝ), MeasureTheory.volume.real (Quarter.agreeSet (↑k * u + δ)) ∂μ = Quarter.prob μ k δ
```
'`Quarter.observation`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.invert (x y w p q : ℕ → ℝ) (ε : ℝ) (hx : ∀ (k : ℕ), |x k| ≤ 1) (hy : ∀ (k : ℕ), |y k| ≤ 1) (w0 : w 0 = 1)
  (hw : ∀ (j : ℕ), |w j| ≤ Quarter.weight j) (a : ∀ (k : ℕ), HasSum (fun j => w j * x (k * (2 * j + 1))) (p k))
  (b : ∀ (k : ℕ), HasSum (fun j => w j * y (k * (2 * j + 1))) (q k)) (noise : ∀ (k : ℕ), |p k - q k| ≤ ε) (k : ℕ) :
  |x k - y k| ≤ 4 * ε / 3
```
'`Quarter.invert`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.C_bound (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) : |Quarter.C μ k| ≤ 1
```
'`Quarter.C_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.S_bound (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (k : ℕ) : |Quarter.S μ k| ≤ 1
```
'`Quarter.S_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.stable_C (μ ν : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν] (ε : ℝ) (err : ∀ (k : ℕ), |Quarter.prob μ k 0 - Quarter.prob ν k 0| ≤ ε)
  (k : ℕ) : |Quarter.C μ k - Quarter.C ν k| ≤ Real.pi ^ 2 * ε / 3
```
'`Quarter.stable_C`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.stable_S (μ ν : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν] (ε : ℝ)
  (err : ∀ (k : ℕ), |Quarter.prob μ k (1 / 4) - Quarter.prob ν k (1 / 4)| ≤ ε) (k : ℕ) :
  |Quarter.S μ k - Quarter.S ν k| ≤ Real.pi ^ 2 * ε / 3
```
'`Quarter.stable_S`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.wrap_cont : Continuous Quarter.wrap
```
'`Quarter.wrap_cont`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.integ {E : Type} [NormedAddCommGroup E] [SecondCountableTopology E] {X : Type} [TopologicalSpace X]
  [MeasurableSpace X] [OpensMeasurableSpace X] (μ : MeasureTheory.Measure X) [MeasureTheory.IsFiniteMeasure μ]
  (f : X → E) (hf : Continuous f) (c : ℝ) (b : ∀ (x : X), ‖f x‖ ≤ c) : MeasureTheory.Integrable f μ
```
'`Quarter.integ`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.unique (μ ν : MeasureTheory.Measure Quarter.Turn) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν]
  (eq : ∀ (n : ℤ), (Quarter.avg μ) (AddCircle.fourier n) = (Quarter.avg ν) (AddCircle.fourier n)) : μ = ν
```
'`Quarter.unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.coeff (μ : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ] (n : ℕ) :
  (Quarter.avg (MeasureTheory.Measure.map Quarter.wrap μ)) (AddCircle.fourier ↑n) =
    ↑(Quarter.C μ n) + ↑(Quarter.S μ n) * Complex.I
```
'`Quarter.coeff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.identify (μ ν : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν] (a : ∀ (k : ℕ), Quarter.prob μ k 0 = Quarter.prob ν k 0)
  (b : ∀ (k : ℕ), Quarter.prob μ k (1 / 4) = Quarter.prob ν k (1 / 4)) :
  MeasureTheory.Measure.map Quarter.wrap μ = MeasureTheory.Measure.map Quarter.wrap ν
```
'`Quarter.identify`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.recovery (μ ν : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν]
  (a :
    ∀ (k : ℕ),
      0 < k →
        ∀ (δ : ℝ),
          δ = 0 ∨ δ = 1 / 4 →
            ∫ (u : ℝ), MeasureTheory.volume.real (Quarter.agreeSet (↑k * u + δ)) ∂μ =
              ∫ (u : ℝ), MeasureTheory.volume.real (Quarter.agreeSet (↑k * u + δ)) ∂ν) :
  MeasureTheory.Measure.map Quarter.wrap μ = MeasureTheory.Measure.map Quarter.wrap ν
```
'`Quarter.recovery`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.even_h (x : ℝ) : Quarter.h (-x) = Quarter.h x
```
'`Quarter.even_h`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.contrast :
  (∀ (k : ℕ),
      Quarter.prob (MeasureTheory.Measure.dirac (1 / 4)) k 0 =
        Quarter.prob (MeasureTheory.Measure.dirac (-(1 / 4))) k 0) ∧
    Quarter.prob (MeasureTheory.Measure.dirac (1 / 4)) 1 (1 / 4) = 0 ∧
      Quarter.prob (MeasureTheory.Measure.dirac (-(1 / 4))) 1 (1 / 4) = 1
```
'`Quarter.contrast`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 116/ONE-339 116R/R-TWO-067

```lean
Quarter.settings (n : ℕ) : (n - 1) / 2 + n / 2 = n - 1
```
'`Quarter.settings`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.necessary {n m : ℕ} (hn : 0 < n) (f : (Fin n → ℝ) →ₗ[ℝ] Fin m → ℝ)
  (inj :
    ∀ (x y : Fin n → ℝ),
      (∀ (i : Fin n), 0 < x i) → (∀ (i : Fin n), 0 < y i) → ∑ i, x i = 1 → ∑ i, y i = 1 → f x = f y → x = y) :
  n - 1 ≤ m
```
'`Quarter.necessary`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Quarter.four (a b c d : ℝ) :
  a + b + c + d = 4 ∧
      (3 * a + b + c + 3 * d) / 16 = 1 / 2 ∧
        (a + b + 3 * c + 3 * d) / 16 = 5 / 8 ∧ (a + 3 * b + c + 3 * d) / 16 = 9 / 16 ↔
    a = 1 / 4 ∧ b = 3 / 4 ∧ c = 5 / 4 ∧ d = 7 / 4
```
'`Quarter.four`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.folds {N : ℕ} (p : 0 < N) (d : ℕ → ℝ) (a : Fin N → ℝ) (g : ℝ → ℝ) (σ : ℝ)
  (shift : ∀ (x : ℝ) (i : ℕ), g (x + ↑i * (2 * Real.pi)) = g x) (flip : ∀ (x : ℝ), g (-x) = σ * g x)
  (e : ∀ (k : ℕ), 2 * Real.pi * ↑k * d k = Grid.edge N a g k) : Grid.cyclic N d σ
```
'`Grid.folds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.cfold {N : ℕ} {μ : MeasureTheory.Measure ℝ} (p : 0 < N) (b : Grid.bins N μ) : Grid.cyclic N (Quarter.C μ) (-1)
```
'`Grid.cfold`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.sfold {N : ℕ} {μ : MeasureTheory.Measure ℝ} (p : 0 < N) (b : Grid.bins N μ) : Grid.cyclic N (Quarter.S μ) 1
```
'`Grid.sfold`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.shrink {N : ℕ} {σ : ℝ} {d : ℕ → ℝ} (p : 0 < N) (s : σ = 1 ∨ σ = -1) (cy : Grid.cyclic N d σ) (z : d 0 = 0) (b : ℝ)
  (bp : 0 ≤ b) (low : ∀ (k : ℕ), 0 < k → 2 * k < N ∨ σ = 1 ∧ 2 * k = N → |d k| ≤ b) (k : ℕ) : |d k| ≤ b
```
'`Grid.shrink`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.compressed {N : ℕ} {σ : ℝ} {x y : ℕ → ℝ} (p : 0 < N) (s : σ = 1 ∨ σ = -1) (cx : Grid.cyclic N x σ)
  (cy : Grid.cyclic N y σ) (z : x 0 = y 0) (hx : ∀ (k : ℕ), |x k| ≤ 1) (hy : ∀ (k : ℕ), |y k| ≤ 1) (w : ℕ → ℝ)
  (w0 : w 0 = 1) (hw : ∀ (j : ℕ), |w j| ≤ Quarter.weight j)
  (eq :
    ∀ (k : ℕ),
      0 < k →
        2 * k < N ∨ σ = 1 ∧ 2 * k = N →
          ∃ v, HasSum (fun j => w j * x (k * (2 * j + 1))) v ∧ HasSum (fun j => w j * y (k * (2 * j + 1))) v)
  (k : ℕ) : x k = y k
```
'`Grid.compressed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Grid.sufficient {N : ℕ} (p : 0 < N) (μ ν : MeasureTheory.Measure ℝ) [MeasureTheory.IsProbabilityMeasure μ]
  [MeasureTheory.IsProbabilityMeasure ν] (u : Grid.bins N μ) (v : Grid.bins N ν)
  (a : ∀ (k : ℕ), 0 < k → 2 * k < N → Quarter.prob μ k 0 = Quarter.prob ν k 0)
  (b : ∀ (k : ℕ), 0 < k → 2 * k ≤ N → Quarter.prob μ k (1 / 4) = Quarter.prob ν k (1 / 4)) :
  MeasureTheory.Measure.map Quarter.wrap μ = MeasureTheory.Measure.map Quarter.wrap ν
```
'`Grid.sufficient`' depends on axioms: [propext, Classical.choice, Quot.sound]
