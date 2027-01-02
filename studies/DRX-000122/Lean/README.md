# DRX-000122 · Lean results

[Study](../SUMMARY.md) · [All 208 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 122/ONE-017 122/ONE-021

```lean
RingRecovery.descent (S D L : ℤ) (hS : 2 * L < S) (f : ℕ → ℤ) (hf : ∀ (n : ℕ), -L ≤ f n ∧ f n ≤ L)
  (hp : ∀ (n : ℕ), S ∣ f n - ↑n * D) (j : ℕ) (hj : S ∣ 2 ^ j * D) : S ∣ D
```
'`RingRecovery.descent`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RingRecovery.mirror (L S M : ℤ) (pos : 0 ≤ L) (hm : 4 * L < M) (hs : 2 * L < S) (pow : ∃ j, S = 2 ^ j) (h : ℤ → ℤ)
  (bound : ∀ (i : ℤ), -L ≤ h i ∧ h i ≤ L)
  (data : ∀ (i : ℤ), M * S ∣ h i + h (-i) - 2 * h 0 + M * (h (1 + i) + h (1 - i) - 2 * h 1)) (i : ℤ) : h i = h 0
```
'`RingRecovery.mirror`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RingRecovery.expand {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] (a : G) (M K : ℤ) (x : G → ℤ) (d : G) :
  RingRecovery.corr (RingRecovery.mark a M K x) d =
    K ^ 2 * RingRecovery.corr x d + RingRecovery.corr (RingRecovery.pilot a M) d +
      K * (x d + x (-d) + M * (x (a + d) + x (a - d)))
```
'`RingRecovery.expand`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RingRecovery.unique {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] (a : G) (cyc : ∀ (i : G), ∃ n, n • a = i)
  (L S M : ℤ) (pos : 0 ≤ L) (hm : 4 * L < M) (hs : 2 * L < S) (pow : ∃ j, S = 2 ^ j) (x y : G → ℤ)
  (bx : ∀ (i : G), 0 ≤ x i ∧ x i ≤ L) (byy : ∀ (i : G), 0 ≤ y i ∧ y i ≤ L)
  (obs :
    ∀ (i : G),
      (M * S) ^ 2 ∣
        RingRecovery.delta (RingRecovery.mark a M (M * S) x) i - RingRecovery.delta (RingRecovery.mark a M (M * S) y) i)
  (i : G) : x i - y i = x 0 - y 0
```
'`RingRecovery.unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/ONE-010 122/ONE-033

```lean
Pilot8.finiteCheck (a b i j l m : Fin 3) :
  Pilot8.valid (Pilot8.num a) (Pilot8.num b) (Pilot8.num i) (Pilot8.num j) →
    8 ∣ Pilot8.num i + Pilot8.num m + 3 * (Pilot8.num j + Pilot8.num l) - 2 * (Pilot8.num a + 3 * Pilot8.num b) →
      Pilot8.valid (Pilot8.num a) (Pilot8.num b) (Pilot8.num l) (Pilot8.num m) ∧
        (Pilot8.num a ≠ Pilot8.num b →
          Pilot8.phi (Pilot8.num a) (Pilot8.num b) (Pilot8.num l) -
              Pilot8.phi (Pilot8.num a) (Pilot8.num b) (Pilot8.num i) =
            2 * Pilot8.num i)
```
'`Pilot8.finiteCheck`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.repr {i : ℤ} (h : Pilot8.small i) : ∃ a, i = Pilot8.num a
```
'`Pilot8.repr`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.keep {c d u v w z : ℤ} (hc : Pilot8.small c) (hd : Pilot8.small d) (hu : Pilot8.small u) (hv : Pilot8.small v)
  (h : Pilot8.valid c d u v) (hs : Pilot8.step c d u v w z) :
  Pilot8.valid c d w z ∧ (c ≠ d → Pilot8.phi c d w - Pilot8.phi c d u = 2 * u)
```
'`Pilot8.keep`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.high {G : Type} [AddCommGroup G] [Fintype G] (a : G) (cyc : ∀ (i : G), ∃ n, n • a = i) (h : G → ℤ)
  (hb : ∀ (i : G), Pilot8.small (h i))
  (data : ∀ (i : G), 8 ∣ h i + h (-i) + 3 * (h (a + i) + h (a - i)) - 2 * (h 0 + 3 * h a)) :
  (h 0 = h a → ∀ (i : G), h i = 0 ↔ h 0 = 0) ∧ (h 0 ≠ h a → Pilot8.tot h = 0)
```
'`Pilot8.high`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.flat {G : Type} [Fintype G] (f : G → ℤ) (h : ∀ (i : G), 0 ≤ f i) (s : Pilot8.tot f = 0) (i : G) : f i = 0
```
'`Pilot8.flat`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.binary {G : Type} [AddCommGroup G] [Fintype G] (a : G) (cyc : ∀ (i : G), ∃ n, n • a = i) (x y : G → ℤ)
  (bx : ∀ (i : G), 0 ≤ x i ∧ x i ≤ 1) (byy : ∀ (i : G), 0 ≤ y i ∧ y i ≤ 1) (h : G → ℤ) (eh : ∀ (i : G), h i = x i - y i)
  (data : ∀ (i : G), 8 ∣ h i + h (-i) + 3 * (h (a + i) + h (a - i)) - 2 * (h 0 + 3 * h a))
  (obs : Pilot8.score a x = Pilot8.score a y) (i : G) : h i = h 0
```
'`Pilot8.binary`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.totals {G : Type} [AddCommGroup G] [Fintype G] (x : G → ℤ) :
  ∑ i, Pilot8.centered x i = Pilot8.tot x ^ 2 - ↑(Fintype.card G) * RingRecovery.corr x 0
```
'`Pilot8.totals`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.scored {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] (a : G) (x : G → ℤ)
  (bx : ∀ (i : G), 0 ≤ x i ∧ x i ≤ 1) :
  ∑ i, Pilot8.centered (RingRecovery.mark a 3 8 x) i =
    8 * Pilot8.score a x + 16 - ↑(Fintype.card G) * RingRecovery.corr (RingRecovery.pilot a 3) 0
```
'`Pilot8.scored`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot8.measured {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] (a : G) (cyc : ∀ (i : G), ∃ n, n • a = i)
  (x y : G → ℤ) (bx : ∀ (i : G), 0 ≤ x i ∧ x i ≤ 1) (byy : ∀ (i : G), 0 ≤ y i ∧ y i ≤ 1)
  (data : ∀ (i : G), Pilot8.centered (RingRecovery.mark a 3 8 x) i = Pilot8.centered (RingRecovery.mark a 3 8 y) i)
  (i : G) : x i - y i = x 0 - y 0
```
'`Pilot8.measured`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-050

```lean
Frame122.propagate (n : ℕ) (h w : ℕ → ℝ) (eqn : ∀ (j : ℕ), ∑ i ∈ Finset.range n, h i * w (j + i) = 0)
  (init : ∀ (i : ℕ), i + 1 < n → w i = 0) (nontrivial : ∃ i < n, h i ≠ 0) (j : ℕ) : w j = 0
```
'`Frame122.propagate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.periodShift (n p : ℕ) (h w : ℕ → ℝ) (c : ℝ) (eqn : ∀ (j : ℕ), ∑ i ∈ Finset.range n, h i * w (j + i) = c)
  (init : ∀ (i : ℕ), i + 1 < n → w (i + p) = w i) (nontrivial : ∃ i < n, h i ≠ 0) (j : ℕ) : w (j + p) = w j
```
'`Frame122.periodShift`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.comb (n p m : ℕ) (h w : ℕ → ℝ) (c : ℝ) (eqn : ∀ (j : ℕ), ∑ i ∈ Finset.range n, h i * w (j + i) = c)
  (init : ∀ (i : ℕ), i + 1 < n → w (i + p) = w i) (ringPeriod : ∀ (i : ℕ), w (i + m * p + 1) = w i)
  (edge : ∃ i, w (i + 1) ≠ w i) (i : ℕ) : i < n → h i = 0
```
'`Frame122.comb`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-034 122/TWO-035 122/TWO-050

```lean
Frame122.zeroPair {B m x y : ℤ} (b : 1 < B) (mx : B * B ≤ m) (hx : Frame122.Bound B x) (hy : Frame122.Bound B y)
  (d : m ∣ x + B * y) : x = 0 ∧ y = 0
```
'`Frame122.zeroPair`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.carryPair {B x y : ℤ} (b : 1 < B) (hx : Frame122.Bound B x) (hy : Frame122.Bound B y)
  (d : B * B - 1 ∣ x + B * y) : x = y ∧ B - 1 ∣ x
```
'`Frame122.carryPair`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.decode {B m : ℤ} (b : 1 < B) (mx : B * B ≤ m) (x y : ℕ → ℤ) (hx : ∀ (i : ℕ), Frame122.Bound B (x i))
  (hy : ∀ (i : ℕ), Frame122.Bound B (y i)) (init : x 0 = 0 ∧ y 0 = 0) (d : Frame122.Sweep B m x y) (i : ℕ) :
  x i = 0 ∧ y i = 0
```
'`Frame122.decode`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.twoSweep {B : ℤ} (b : 2 < B) (x y : ℕ → ℤ) (hx : ∀ (i : ℕ), Frame122.Bound B (x i))
  (hy : ∀ (i : ℕ), Frame122.Bound B (y i)) (init : x 0 = 0 ∧ y 0 = 0) (d : Frame122.Sweep B (B * B - 1) x y)
  (lift : (∀ (i : ℕ), B - 1 ∣ x i ∧ B - 1 ∣ y i) → Frame122.Sweep B ((B - 1) * (B * B - 1)) x y) (i : ℕ) :
  x i = 0 ∧ y i = 0
```
'`Frame122.twoSweep`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.congruence (q : ℕ) (x y : ℤ → ℤ) (m d : ℤ) (h : ∀ (i : ℤ), m ∣ x i - y i) :
  m ∣ Frame122.variogram q x d - Frame122.variogram q y d
```
'`Frame122.congruence`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Frame122.calibrated (q : ℕ) (B : ℤ) (hb : 2 < B) (x y : ℤ → ℤ) (h : ∀ (i : ℤ), Frame122.Bound B (x i - y i))
  (hz : x 0 = y 0) (ho : x 1 = y 1)
  (obs :
    ∀ (d : ℤ),
      1 ≤ d →
        x (-d) - y (-d) + B * (x (1 + d) - y (1 + d)) + (x d - y d + B * (x (1 - d) - y (1 - d))) =
          (B * B - 1) * (Frame122.variogram q x d - Frame122.variogram q y d)) :
  x = y
```
'`Frame122.calibrated`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/THREE-017 122/THREE-018

```lean
SignedSensor.decode_correct {n : ℕ} (a : Fin n) (s : SignedSensor.Wiring n) (diag : ∀ (i : Fin n), s i i = false) :
  SignedSensor.decode a (SignedSensor.pair s) (SignedSensor.tri s a) = SignedSensor.normalized s a
```
'`SignedSensor.decode_correct`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
SignedSensor.code_injective (xs ys : List Bool) (hlen : xs.length = ys.length)
  (h : SignedSensor.code xs = SignedSensor.code ys) : xs = ys
```
'`SignedSensor.code_injective`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
SignedSensor.shifted_mask_unique (xs ys : List Bool) (m : ℕ) (hlen : xs.length = ys.length)
  (h : 2 * m + 12 * SignedSensor.code xs = 2 * m + 12 * SignedSensor.code ys) : xs = ys
```
'`SignedSensor.shifted_mask_unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/THREE-028

```lean
BinarySensor.assoc (x y z : BinarySensor.Mat) :
  BinarySensor.mul (BinarySensor.mul x y) z = BinarySensor.mul x (BinarySensor.mul y z)
```
'`BinarySensor.assoc`' depends on axioms: [propext]

```lean
BinarySensor.cyc (x y : BinarySensor.Mat) :
  BinarySensor.tr (BinarySensor.mul x y) = BinarySensor.tr (BinarySensor.mul y x)
```
'`BinarySensor.cyc`' depends on axioms: [propext]

```lean
BinarySensor.rightOne (x : BinarySensor.Mat) : BinarySensor.mul x BinarySensor.one = x
```
'`BinarySensor.rightOne`' depends on axioms: [propext]

```lean
BinarySensor.sq (x w : BinarySensor.Mat) :
  BinarySensor.tr (BinarySensor.mul x (BinarySensor.mul x w)) =
    BinarySensor.tr x * BinarySensor.tr (BinarySensor.mul x w) - BinarySensor.det x * BinarySensor.tr w
```
'`BinarySensor.sq`' depends on axioms: [propext, Quot.sound]

```lean
BinarySensor.sand (x y w : BinarySensor.Mat) :
  BinarySensor.tr (BinarySensor.mul x (BinarySensor.mul y (BinarySensor.mul x w))) =
    BinarySensor.tr (BinarySensor.mul x y) * BinarySensor.tr (BinarySensor.mul x w) +
      BinarySensor.det x * (BinarySensor.tr (BinarySensor.mul y w) - BinarySensor.tr y * BinarySensor.tr w)
```
'`BinarySensor.sand`' depends on axioms: [propext, Quot.sound]

```lean
BinarySensor.rotate (x u y : BinarySensor.Mat) :
  BinarySensor.tr (BinarySensor.mul x (BinarySensor.mul u y)) =
    BinarySensor.tr (BinarySensor.mul y (BinarySensor.mul x u))
```
'`BinarySensor.rotate`' depends on axioms: [propext]

```lean
BinarySensor.extend {x y u v : BinarySensor.Mat} (h : BinarySensor.Match x y u v) :
  BinarySensor.Match x y (BinarySensor.mul x u) (BinarySensor.mul v x)
```
'`BinarySensor.extend`' depends on axioms: [propext, Quot.sound]

```lean
BinarySensor.exchange {x y u v : BinarySensor.Mat} (h : BinarySensor.Match x y u v) : BinarySensor.Match y x u v
```
'`BinarySensor.exchange`' does not depend on any axioms

```lean
BinarySensor.snoc (x y : BinarySensor.Mat) (l : List Bool) (b : Bool) :
  BinarySensor.word x y (l ++ [b]) = BinarySensor.mul (BinarySensor.word x y l) (if b = true then x else y)
```
'`BinarySensor.snoc`' depends on axioms: [propext]

```lean
BinarySensor.mirror (x y : BinarySensor.Mat) (l : List Bool) :
  BinarySensor.Match x y (BinarySensor.word x y l) (BinarySensor.word x y l.reverse)
```
'`BinarySensor.mirror`' depends on axioms: [propext, Quot.sound]

```lean
BinarySensor.binaryTrace (x y : BinarySensor.Mat) (l : List Bool) :
  BinarySensor.tr (BinarySensor.word x y l) = BinarySensor.tr (BinarySensor.word x y l.reverse)
```
'`BinarySensor.binaryTrace`' depends on axioms: [propext, Quot.sound]

### 122/THREE-034

```lean
GapSense.vandermonde16 (x y z : ℤ) : GapSense.skew GapSense.even16 x y z = -384 * (x - y) * (y - z) * (z - x)
```
'`GapSense.vandermonde16`' depends on axioms: [propext, Quot.sound]

```lean
GapSense.vandermonde49 (x y z : ℤ) : GapSense.skew GapSense.even49 x y z = -10976 * (x - y) * (y - z) * (z - x)
```
'`GapSense.vandermonde49`' depends on axioms: [propext, Quot.sound]

```lean
GapSense.triangular (a b c d e f g h i : ℤ) :
  GapSense.tr
      (GapSense.mul (GapSense.mul { a := a, b := b, c := 0, d := c } { a := d, b := e, c := 0, d := f })
        { a := g, b := h, c := 0, d := i }) =
    GapSense.tr
      (GapSense.mul (GapSense.mul { a := g, b := h, c := 0, d := i } { a := d, b := e, c := 0, d := f })
        { a := a, b := b, c := 0, d := c })
```
'`GapSense.triangular`' depends on axioms: [propext]

```lean
GapSense.correction (a b c : ℤ) : (c - 3) * (a + 1) * (b + 3) - (a - 3) * (c + 1) * (b + 3) = 4 * (c - a) * (b + 3)
```
'`GapSense.correction`' depends on axioms: [propext, Quot.sound]

```lean
GapSense.strictGap (a b c : ℤ) (ha : 3 ≤ a) (hb : 9 ≤ b) (hc : 3 ≤ c) : 8 * (b + 3) < 3 * (a + b) * (c + b)
```
'`GapSense.strictGap`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
GapSense.oriented (a b c : ℤ) (ha : 3 ≤ a) (hb : 9 ≤ b) (hc : 3 ≤ c) (hne : a ≠ c) :
  GapSense.skew GapSense.even16 (-a) b (-c) + 256 * ((c - 3) * (a + 1) * (b + 3) - (a - 3) * (c + 1) * (b + 3)) ≠ 0
```
'`GapSense.oriented`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/FOUR-011 122/FOUR-029

```lean
Narrow122.rot {x y z : ℤ} (h : Narrow122.cyclic x y z) : Narrow122.cyclic z x y
```
'`Narrow122.rot`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.bounds {N x y q r L : ℤ} (hn : 0 < N) (hx : |2 * x| < N) (hy : |2 * y| < N) (lt : x < y) (h1 : L ≤ N * q - x)
  (h2 : N * q - x < L + N) (h3 : L ≤ N * r - y) (h4 : N * r - y < L + N) : q ≤ r ∧ r ≤ q + 1
```
'`Narrow122.bounds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.jump {N B x y a b p r : ℤ} (hn : 0 < N) (hb : 0 < B) (hx : |2 * x| < N) (hy : |2 * y| < N)
  (ha : B * a = x + (N + 1) * p) (hc : B * b = y + (N + 1) * r) (h : p < r ∨ p = r ∧ x < y) : a < b
```
'`Narrow122.jump`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.ordered (s : Narrow122.View) {x y z a b c : ℤ} (ha : s.step x a) (hb : s.step y b) (hc : s.step z c)
  (l : x < y) (r : y < z) : Narrow122.cyclic a b c
```
'`Narrow122.ordered`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.preserve (ss : List Narrow122.View) {a b c x y z : ℤ} (ha : Narrow122.path ss a x)
  (hb : Narrow122.path ss b y) (hc : Narrow122.path ss c z) (h : Narrow122.cyclic x y z) : Narrow122.cyclic a b c
```
'`Narrow122.preserve`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.noThree (ss : List Narrow122.View) {a b c : ℤ} (ha : Narrow122.path ss a (-a)) (hb : Narrow122.path ss b (-b))
  (hc : Narrow122.path ss c (-c)) (l : a < b) (r : b < c) : False
```
'`Narrow122.noThree`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Narrow122.admit (s : Narrow122.View) {x a q lo hi t m : ℤ} (hx : |2 * x| < s.N) (hm : s.B = 2 * m + 1)
  (hband : lo ≤ t ∧ t ≤ hi) (width : s.B * (hi - lo + 1) ≤ s.N) (start : s.L = s.B * lo - m) (hu : |s.u q| ≤ m)
  (obs : s.N * q - x = s.B * t + s.u q) (state : s.B * a = x + (s.N + 1) * s.u q) : s.step x a
```
'`Narrow122.admit`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/FOUR-041 122/FOUR-047

```lean
Scores122.recover (B : ℕ) (K : ℕ → ℕ) (mono : Monotone K) {h j x y : ℕ} (hx : x < B) (hy : y < B) (ph : 0 < K h)
  (pj : 0 < K j) (eq : Scores122.score B K h x = Scores122.score B K j y) : h = j ∧ x = y
```
'`Scores122.recover`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Scores122.monotoneExposure (n : ℕ) : Monotone fun i => Scores122.exposure n (i + 1)
```
'`Scores122.monotoneExposure`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Scores122.extreme (n B i j x y : ℕ) (hx : x < B) (hy : y < B)
  (e : Scores122.exposure n (i + 1) * ((i + 1) * B + x) = Scores122.exposure n (j + 1) * ((j + 1) * B + y)) :
  i = j ∧ x = y
```
'`Scores122.extreme`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-034 122/TWO-035

```lean
FiniteFrame.transfer {q : ℕ} [NeZero q] {B p : ℤ} (hp : 0 < p) {x y : ZMod q → ℤ} (hx : FiniteFrame.legal B x)
  (hy : FiniteFrame.legal B y)
  (eq : FiniteFrame.data (RingRecovery.mark 1 B p x) = FiniteFrame.data (RingRecovery.mark 1 B p y)) (d : ZMod q) :
  x (-d) - y (-d) + B * (x (1 + d) - y (1 + d)) + (x d - y d + B * (x (1 - d) - y (1 - d))) =
    p * (FiniteFrame.data x d - FiniteFrame.data y d)
```
'`FiniteFrame.transfer`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.liftMod {q : ℕ} [NeZero q] {x y : ZMod q → ℤ} (m : ℤ) (h : ∀ (i : ZMod q), m ∣ x i - y i) (d : ZMod q) :
  m ∣ FiniteFrame.data x d - FiniteFrame.data y d
```
'`FiniteFrame.liftMod`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.reserved {q : ℕ} [NeZero q] {B p : ℤ} (b : 1 < B) (mode : p = B * B ∨ 2 < B ∧ p = B * B - 1)
  {x y : ZMod q → ℤ} (hx : FiniteFrame.legal B x) (hy : FiniteFrame.legal B y)
  (eq : FiniteFrame.data (RingRecovery.mark 1 B p x) = FiniteFrame.data (RingRecovery.mark 1 B p y)) : x = y
```
'`FiniteFrame.reserved`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.reflection {q : ℕ} [NeZero q] (x : ZMod q → ℝ) :
  (FiniteFrame.profile fun i => x (-i)) = FiniteFrame.profile x
```
'`FiniteFrame.reflection`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.shortCollision {q : ℕ} [NeZero q] (a : ℝ) (hq : 3 ≤ q) :
  ∃ x y,
    x ≠ y ∧
      x 0 = a ∧
        y 0 = a ∧
          (∀ (i : ZMod q), i ≠ 0 → (x i = 0 ∨ x i = 1) ∧ (y i = 0 ∨ y i = 1)) ∧
            FiniteFrame.profile x = FiniteFrame.profile y
```
'`FiniteFrame.shortCollision`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.scaling {q : ℕ} [NeZero q] (B p : ℤ) (hp : 0 < p) (x : ZMod q → ℤ) (d : ZMod q) :
  ↑p ^ 2 * FiniteFrame.profile (FiniteFrame.fractional B p x) d = ↑(FiniteFrame.data (RingRecovery.mark 1 B p x) d)
```
'`FiniteFrame.scaling`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.recover {q : ℕ} [NeZero q] {B p : ℤ} (b : 1 < B) (mode : p = B * B ∨ 2 < B ∧ p = B * B - 1)
  {x y : ZMod q → ℤ} (hx : FiniteFrame.legal B x) (hy : FiniteFrame.legal B y)
  (eq : FiniteFrame.profile (FiniteFrame.fractional B p x) = FiniteFrame.profile (FiniteFrame.fractional B p y)) : x = y
```
'`FiniteFrame.recover`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-048

```lean
BoxRecovery.fewer {n m : ℕ} (R : ℝ) (hr : 0 < R) (h : m < n) (F : BoxRecovery.Vec n → BoxRecovery.Vec m)
  (L : BoxRecovery.Vec n →ₗ[ℝ] BoxRecovery.Vec m) (diff : ∀ (x : BoxRecovery.Vec n), F x - F (-x) = L x) :
  ∃ x y, BoxRecovery.inside R x ∧ BoxRecovery.inside R y ∧ x ≠ y ∧ F x = F y
```
'`BoxRecovery.fewer`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.shortBox {n q : ℕ} (R : ℝ) (hr : 0 < R) (short : q < 2 * n) (b : Fin (q / 2) → Fin q → ℝ)
  (a : Fin (q / 2) → Fin q → BoxRecovery.Vec n →ₗ[ℝ] ℝ) :
  ∃ x y,
    BoxRecovery.inside R x ∧
      BoxRecovery.inside R y ∧ x ≠ y ∧ BoxRecovery.observations b a x = BoxRecovery.observations b a y
```
'`BoxRecovery.shortBox`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.productBound {n : ℕ} {R : ℝ} {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) (j k : Fin n) : |x j * x k - y j * y k| ≤ R * (|x j - y j| + |x k - y k|)
```
'`BoxRecovery.productBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.energyBound {n : ℕ} {R : ℝ} {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) : |BoxRecovery.energy x - BoxRecovery.energy y| ≤ 2 * R * BoxRecovery.mass (x - y)
```
'`BoxRecovery.energyBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.diagBound {n : ℕ} (hn : 0 < n) {R : ℝ} {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) :
  ∑ i, |BoxRecovery.diag x i - BoxRecovery.diag y i| ≤ (2 * ↑n - 1) * R * BoxRecovery.mass (x - y)
```
'`BoxRecovery.diagBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.slot {n : ℕ} (j k : Fin n) (c : ℝ) : (∑ i, if ↑i + (↑j).dist ↑k = n then c else 0) = if j = k then 0 else c
```
'`BoxRecovery.slot`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.pairBound {n : ℕ} {R : ℝ} {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) :
  ∑ i, |BoxRecovery.pairs x i - BoxRecovery.pairs y i| ≤ (↑n - 1) * R * BoxRecovery.mass (x - y)
```
'`BoxRecovery.pairBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.noiseBound {n : ℕ} (hn : 0 < n) {R : ℝ} {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) :
  BoxRecovery.mass (BoxRecovery.noise x - BoxRecovery.noise y) ≤ (3 * ↑n - 2) * R * BoxRecovery.mass (x - y)
```
'`BoxRecovery.noiseBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.stable {n : ℕ} (hn : 0 < n) {R : ℝ} (A : ℝ) {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x)
  (hy : BoxRecovery.inside R y) :
  (|A| - (3 * ↑n - 2) * R) * BoxRecovery.mass (x - y) ≤
    BoxRecovery.mass (BoxRecovery.readings A x - BoxRecovery.readings A y)
```
'`BoxRecovery.stable`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.unique {n : ℕ} (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y)
  (same : BoxRecovery.readings A x = BoxRecovery.readings A y) : x = y
```
'`BoxRecovery.unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.simplifyArc {n : ℕ} (i : Fin n) (x : BoxRecovery.Vec n) :
  BoxRecovery.arcProduct x (n - ↑i) = BoxRecovery.pairs x i
```
'`BoxRecovery.simplifyArc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.markerAt {n : ℕ} (i : Fin n) (A : ℝ) (x : BoxRecovery.Vec n) :
  BoxRecovery.markerProduct A x (n - ↑i) = A * x i
```
'`BoxRecovery.markerAt`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.longArc {n : ℕ} (d : ℕ) (hd : n ≤ d) (x : BoxRecovery.Vec n) : BoxRecovery.arcProduct x d = 0
```
'`BoxRecovery.longArc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.longMarker {n : ℕ} (d : ℕ) (hd : n < d) (A : ℝ) (x : BoxRecovery.Vec n) :
  BoxRecovery.markerProduct A x d = 0
```
'`BoxRecovery.longMarker`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.reduction {n : ℕ} (A : ℝ) (x : BoxRecovery.Vec n) :
  BoxRecovery.adjusted A (BoxRecovery.arcD A x) = BoxRecovery.readings A x
```
'`BoxRecovery.reduction`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.stableArc {n : ℕ} (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y) :
  BoxRecovery.mass (x - y) ≤
    BoxRecovery.mass (BoxRecovery.adjusted A (BoxRecovery.arcD A x) - BoxRecovery.adjusted A (BoxRecovery.arcD A y)) /
      (|A| - (3 * ↑n - 2) * R)
```
'`BoxRecovery.stableArc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.recoverArc {n : ℕ} (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y)
  (eq : ∀ (d : ℕ), 1 ≤ d → d ≤ n → BoxRecovery.arcD A x d = BoxRecovery.arcD A y d) : x = y
```
'`BoxRecovery.recoverArc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.shortCast {n a b : ℕ} (ha : a < 2 * n) (hb : b < 2 * n) : ↑a = ↑b ↔ a = b
```
'`BoxRecovery.shortCast`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.evalOnArc {n : ℕ} (hn : 0 < n) (A : ℝ) (x : BoxRecovery.Vec n) (i : ℕ) (hi : i < 2 * n) :
  BoxRecovery.circle A x ↑i = (if i = n then A else 0) + ∑ j, if i = ↑j then x j else 0
```
'`BoxRecovery.evalOnArc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.integrate {n : ℕ} [NeZero (2 * n)] (A : ℝ) (x : BoxRecovery.Vec n) (f : ZMod (2 * n) → ℝ) :
  ∑ i, BoxRecovery.circle A x i * f i = A * f ↑n + ∑ j, x j * f ↑↑j
```
'`BoxRecovery.integrate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.atPayload {n : ℕ} (A : ℝ) (x : BoxRecovery.Vec n) (j : Fin n) : BoxRecovery.circle A x ↑↑j = x j
```
'`BoxRecovery.atPayload`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.atEnd {n : ℕ} (hn : 0 < n) (A : ℝ) (x : BoxRecovery.Vec n) : BoxRecovery.circle A x ↑n = A
```
'`BoxRecovery.atEnd`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.directed {n : ℕ} (x : BoxRecovery.Vec n) {d : ℕ} (hd : 0 < d) :
  (∑ j, ∑ k, if ↑j + d = ↑k then x j * x k else 0) = BoxRecovery.arcProduct x d
```
'`BoxRecovery.directed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.lagIdentity {n : ℕ} [NeZero (2 * n)] (hn : 0 < n) (A : ℝ) (x : BoxRecovery.Vec n) (d : ℕ) (hd : 1 ≤ d)
  (dn : d ≤ n) : FiniteFrame.profile (BoxRecovery.circle A x) ↑d = BoxRecovery.arcD A x d
```
'`BoxRecovery.lagIdentity`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.observedEq {n : ℕ} [NeZero (2 * n)] (hn : 0 < n) (A : ℝ) (x : BoxRecovery.Vec n) :
  BoxRecovery.observed A x = BoxRecovery.readings A x
```
'`BoxRecovery.observedEq`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.stableCircle {n : ℕ} [NeZero (2 * n)] (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|)
  {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y) :
  BoxRecovery.mass (x - y) ≤
    BoxRecovery.mass (BoxRecovery.observed A x - BoxRecovery.observed A y) / (|A| - (3 * ↑n - 2) * R)
```
'`BoxRecovery.stableCircle`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.recoverCircle {n : ℕ} [NeZero (2 * n)] (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|)
  {x y : BoxRecovery.Vec n} (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y)
  (eq :
    ∀ (d : ℕ),
      1 ≤ d →
        d ≤ n → FiniteFrame.profile (BoxRecovery.circle A x) ↑d = FiniteFrame.profile (BoxRecovery.circle A y) ↑d) :
  x = y
```
'`BoxRecovery.recoverCircle`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
BoxRecovery.shortCircle {n q : ℕ} [NeZero q] {R : ℝ} (hr : 0 < R) (short : q < 2 * n) (b : ZMod q → ℝ)
  (a : ZMod q → BoxRecovery.Vec n →ₗ[ℝ] ℝ) :
  ∃ x y,
    BoxRecovery.inside R x ∧
      BoxRecovery.inside R y ∧
        x ≠ y ∧
          ∀ (i : Fin (q / 2)),
            FiniteFrame.profile (fun j => b j + (a j) x) (↑↑i + 1) =
              FiniteFrame.profile (fun j => b j + (a j) y) (↑↑i + 1)
```
'`BoxRecovery.shortCircle`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-034 122/TWO-035

```lean
FiniteFrame.evenLag {q : ℕ} [NeZero q] (x : ZMod q → ℝ) (d : ZMod q) :
  FiniteFrame.profile x (-d) = FiniteFrame.profile x d
```
'`FiniteFrame.evenLag`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.half {q : ℕ} [NeZero q] {x y : ZMod q → ℝ}
  (eq : ∀ (i : Fin (q / 2)), FiniteFrame.profile x (↑↑i + 1) = FiniteFrame.profile y (↑↑i + 1)) :
  FiniteFrame.profile x = FiniteFrame.profile y
```
'`FiniteFrame.half`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
FiniteFrame.recoverHalf {q : ℕ} [NeZero q] {B p : ℤ} (b : 1 < B) (mode : p = B * B ∨ 2 < B ∧ p = B * B - 1)
  {x y : ZMod q → ℤ} (hx : FiniteFrame.legal B x) (hy : FiniteFrame.legal B y)
  (eq :
    ∀ (i : Fin (q / 2)),
      FiniteFrame.profile (FiniteFrame.fractional B p x) (↑↑i + 1) =
        FiniteFrame.profile (FiniteFrame.fractional B p y) (↑↑i + 1)) :
  x = y
```
'`FiniteFrame.recoverHalf`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-048

```lean
BoxRecovery.shortFull {n q : ℕ} [NeZero q] {R : ℝ} (hr : 0 < R) (short : q < 2 * n) (b : ZMod q → ℝ)
  (a : ZMod q → BoxRecovery.Vec n →ₗ[ℝ] ℝ) :
  ∃ x y,
    BoxRecovery.inside R x ∧
      BoxRecovery.inside R y ∧
        x ≠ y ∧ (FiniteFrame.profile fun j => b j + (a j) x) = FiniteFrame.profile fun j => b j + (a j) y
```
'`BoxRecovery.shortFull`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002

```lean
Phase122.centered {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m j : ℕ) :
  ∑ i, ↑(Phase122.coeff m j i) * x i = ↑q * Phase122.residual x m j
```
'`Phase122.centered`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.moment {q : ℕ} [NeZero q] (x : Phase122.Signal q) (r : Phase122.Row q) :
  Phase122.form (Phase122.gram r) x = ↑q ^ 3 * Phase122.variance x r
```
'`Phase122.moment`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.lagForm {q : ℕ} [NeZero q] (x : Phase122.Signal q) (d : ZMod q) :
  Phase122.form (Phase122.target d) x = 2 * FiniteFrame.profile x d
```
'`Phase122.lagForm`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.weighted {q : ℕ} [NeZero q] {W : Phase122.Weights q} {s : ℤ} (ok : Phase122.valid q s W)
  (x : Phase122.Signal q) (d : Phase122.Row q) :
  ∑ r, ↑(W d r) * (↑q ^ 3 * Phase122.variance x r) = ↑s * (2 * FiniteFrame.profile x (↑↑d + 1))
```
'`Phase122.weighted`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.inversion {q : ℕ} [NeZero q] {W : Phase122.Weights q} {s : ℤ} (ok : Phase122.valid q s W) (hs : s ≠ 0)
  (x : Phase122.Signal q) (d : Phase122.Row q) :
  Phase122.decode s W (Phase122.variance x) d = FiniteFrame.profile x (↑↑d + 1)
```
'`Phase122.inversion`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.bridge {q : ℕ} [NeZero q] {W : Phase122.Weights q} {s : ℤ} (ok : Phase122.valid q s W) (hs : s ≠ 0)
  {x y : Phase122.Signal q} (eq : Phase122.variance x = Phase122.variance y) :
  FiniteFrame.profile x = FiniteFrame.profile y
```
'`Phase122.bridge`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-034 122/TWO-035

```lean
Phase122.digits {q : ℕ} [NeZero q] {W : Phase122.Weights q} {s : ℤ} (ok : Phase122.valid q s W) (hs : s ≠ 0) {B p : ℤ}
  (b : 1 < B) (mode : p = B * B ∨ 2 < B ∧ p = B * B - 1) {x y : ZMod q → ℤ} (hx : FiniteFrame.legal B x)
  (hy : FiniteFrame.legal B y)
  (eq : Phase122.variance (FiniteFrame.fractional B p x) = Phase122.variance (FiniteFrame.fractional B p y)) : x = y
```
'`Phase122.digits`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-048

```lean
Phase122.box {s : ℤ} {n : ℕ} [NeZero (2 * n)] {w : Phase122.Weights (2 * n)} (ok : Phase122.valid (2 * n) s w)
  (hs : s ≠ 0) (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y)
  (eq : Phase122.variance (BoxRecovery.circle A x) = Phase122.variance (BoxRecovery.circle A y)) : x = y
```
'`Phase122.box`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002

```lean
Phase122.inject {q : ℕ} {W U : Phase122.Weights q} {t : ℤ} (ht : t ≠ 0) (inv : Phase122.left q t W U)
  (f g : Phase122.Row q → ℝ) (h : ∀ (d : Phase122.Row q), ∑ r, ↑(W d r) * f r = ∑ r, ↑(W d r) * g r) : f = g
```
'`Phase122.inject`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.equivalent {q : ℕ} [NeZero q] (ok : Phase122.ready q) (x y : Phase122.Signal q) :
  Phase122.variance x = Phase122.variance y ↔ FiniteFrame.profile x = FiniteFrame.profile y
```
'`Phase122.equivalent`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-034 122/TWO-035

```lean
Phase122.collision {q : ℕ} [NeZero q] (ok : Phase122.ready q) (hq : 3 ≤ q) (a : ℝ) :
  ∃ x y,
    x ≠ y ∧
      x 0 = a ∧
        y 0 = a ∧
          (∀ (i : ZMod q), i ≠ 0 → (x i = 0 ∨ x i = 1) ∧ (y i = 0 ∨ y i = 1)) ∧
            Phase122.variance x = Phase122.variance y
```
'`Phase122.collision`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-048

```lean
Phase122.shortRaw {q n : ℕ} [NeZero q] {R : ℝ} (hr : 0 < R) (short : q < 2 * n) (b : Phase122.Signal q)
  (a : ZMod q → BoxRecovery.Vec n →ₗ[ℝ] ℝ) :
  ∃ x y,
    BoxRecovery.inside R x ∧
      BoxRecovery.inside R y ∧
        x ≠ y ∧ (Phase122.variance fun j => b j + (a j) x) = Phase122.variance fun j => b j + (a j) y
```
'`Phase122.shortRaw`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.restoreEq {n : ℕ} [NeZero (2 * n)] {s : ℤ} {w : Phase122.Weights (2 * n)} (ok : Phase122.valid (2 * n) s w)
  (hs : s ≠ 0) (A : ℝ) (x : BoxRecovery.Vec n) :
  Phase122.restored s w A (Phase122.variance (BoxRecovery.circle A x)) = BoxRecovery.observed A x
```
'`Phase122.restoreEq`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.stableRaw {n : ℕ} [NeZero (2 * n)] {s : ℤ} {w : Phase122.Weights (2 * n)} (ok : Phase122.valid (2 * n) s w)
  (hs : s ≠ 0) (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y) :
  BoxRecovery.mass (x - y) ≤
    BoxRecovery.mass
        (Phase122.restored s w A (Phase122.variance (BoxRecovery.circle A x)) -
          Phase122.restored s w A (Phase122.variance (BoxRecovery.circle A y))) /
      (|A| - (3 * ↑n - 2) * R)
```
'`Phase122.stableRaw`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002

```lean
Phase122.cert2 : Phase122.valid 2 1 Phase122.w2
```
'`Phase122.cert2`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back2 : Phase122.left 2 1 Phase122.w2 Phase122.u2
```
'`Phase122.back2`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring2 : Phase122.ready 2
```
'`Phase122.ring2`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert3 : Phase122.valid 3 3 Phase122.w3
```
'`Phase122.cert3`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back3 : Phase122.left 3 1 Phase122.w3 Phase122.u3
```
'`Phase122.back3`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring3 : Phase122.ready 3
```
'`Phase122.ring3`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert4 : Phase122.valid 4 32 Phase122.w4
```
'`Phase122.cert4`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back4 : Phase122.left 4 16 Phase122.w4 Phase122.u4
```
'`Phase122.back4`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring4 : Phase122.ready 4
```
'`Phase122.ring4`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert5 : Phase122.valid 5 25 Phase122.w5
```
'`Phase122.cert5`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back5 : Phase122.left 5 5 Phase122.w5 Phase122.u5
```
'`Phase122.back5`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring5 : Phase122.ready 5
```
'`Phase122.ring5`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert6 : Phase122.valid 6 216 Phase122.w6
```
'`Phase122.cert6`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back6 : Phase122.left 6 72 Phase122.w6 Phase122.u6
```
'`Phase122.back6`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring6 : Phase122.ready 6
```
'`Phase122.ring6`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert7 : Phase122.valid 7 98 Phase122.w7
```
'`Phase122.cert7`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back7 : Phase122.left 7 14 Phase122.w7 Phase122.u7
```
'`Phase122.back7`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring7 : Phase122.ready 7
```
'`Phase122.ring7`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert8 : Phase122.valid 8 512 Phase122.w8
```
'`Phase122.cert8`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back8 : Phase122.left 8 128 Phase122.w8 Phase122.u8
```
'`Phase122.back8`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring8 : Phase122.ready 8
```
'`Phase122.ring8`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert9 : Phase122.valid 9 729 Phase122.w9
```
'`Phase122.cert9`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back9 : Phase122.left 9 81 Phase122.w9 Phase122.u9
```
'`Phase122.back9`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring9 : Phase122.ready 9
```
'`Phase122.ring9`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert10 : Phase122.valid 10 3000 Phase122.w10
```
'`Phase122.cert10`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back10 : Phase122.left 10 600 Phase122.w10 Phase122.u10
```
'`Phase122.back10`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring10 : Phase122.ready 10
```
'`Phase122.ring10`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert11 : Phase122.valid 11 3025 Phase122.w11
```
'`Phase122.cert11`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back11 : Phase122.left 11 275 Phase122.w11 Phase122.u11
```
'`Phase122.back11`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring11 : Phase122.ready 11
```
'`Phase122.ring11`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert12 : Phase122.valid 12 3456 Phase122.w12
```
'`Phase122.cert12`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back12 : Phase122.left 12 576 Phase122.w12 Phase122.u12
```
'`Phase122.back12`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring12 : Phase122.ready 12
```
'`Phase122.ring12`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert13 : Phase122.valid 13 22477 Phase122.w13
```
'`Phase122.cert13`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back13 : Phase122.left 13 1729 Phase122.w13 Phase122.u13
```
'`Phase122.back13`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring13 : Phase122.ready 13
```
'`Phase122.ring13`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert14 : Phase122.valid 14 49392 Phase122.w14
```
'`Phase122.cert14`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back14 : Phase122.left 14 7056 Phase122.w14 Phase122.u14
```
'`Phase122.back14`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring14 : Phase122.ready 14
```
'`Phase122.ring14`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert15 : Phase122.valid 15 108000 Phase122.w15
```
'`Phase122.cert15`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back15 : Phase122.left 15 7200 Phase122.w15 Phase122.u15
```
'`Phase122.back15`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring15 : Phase122.ready 15
```
'`Phase122.ring15`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert16 : Phase122.valid 16 40960 Phase122.w16
```
'`Phase122.cert16`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back16 : Phase122.left 16 5120 Phase122.w16 Phase122.u16
```
'`Phase122.back16`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring16 : Phase122.ready 16
```
'`Phase122.ring16`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert17 : Phase122.valid 17 2025312 Phase122.w17
```
'`Phase122.cert17`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back17 : Phase122.left 17 119136 Phase122.w17 Phase122.u17
```
'`Phase122.back17`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring17 : Phase122.ready 17
```
'`Phase122.ring17`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert18 : Phase122.valid 18 122472 Phase122.w18
```
'`Phase122.cert18`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back18 : Phase122.left 18 13608 Phase122.w18 Phase122.u18
```
'`Phase122.back18`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring18 : Phase122.ready 18
```
'`Phase122.ring18`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert19 : Phase122.valid 19 23733945 Phase122.w19
```
'`Phase122.cert19`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back19 : Phase122.left 19 1249155 Phase122.w19 Phase122.u19
```
'`Phase122.back19`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring19 : Phase122.ready 19
```
'`Phase122.ring19`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.cert20 : Phase122.valid 20 48000 Phase122.w20
```
'`Phase122.cert20`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.back20 : Phase122.left 20 4800 Phase122.w20 Phase122.u20
```
'`Phase122.back20`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.ring20 : Phase122.ready 20
```
'`Phase122.ring20`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Phase122.verifiedRange {q : ℕ} [NeZero q] (lo : 2 ≤ q) (hi : q ≤ 20) : Phase122.ready q
```
'`Phase122.verifiedRange`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.castCos {q : ℕ} [NeZero q] (n : ℕ) : Universal.cs ↑n = Real.cos (2 * Real.pi * ↑n / ↑q)
```
'`Universal.castCos`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.series {q : ℕ} [NeZero q] (a : ZMod q) :
  HasSum (fun n => 1 / ↑n ^ 2 * Universal.cs (↑n * a)) (Real.pi ^ 2 * (1 / 6 - Universal.K a / ↑q ^ 2))
```
'`Universal.series`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.allZ {q : ℕ} [NeZero q] (f : ZMod q → ℝ) : ∑ j ∈ Finset.range q, f ↑j = ∑ j, f j
```
'`Universal.allZ`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.sawSub {q : ℕ} [NeZero q] (j a : ZMod q) : ↑(j - a).val - ↑j.val = (if j.val < a.val then ↑q else 0) - ↑a.val
```
'`Universal.sawSub`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.sample {q : ℕ} [NeZero q] {j m : ℕ} (hj : j < q) (hm : 0 < m) (mq : m < q) (i : ZMod q) :
  (∑ t ∈ Finset.range m, if Phase122.cell q m j t = i then 1 else 0) = if (↑j - ↑m * i).val < m then 1 else 0
```
'`Universal.sample`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.zeroJump {q : ℕ} [NeZero q] (x : Phase122.Signal q) : ∑ i, Universal.jump x i = 0
```
'`Universal.zeroJump`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.waveId {q : ℕ} [NeZero q] (x : Phase122.Signal q) {j m : ℕ} (hj : j < q) (hm : 0 < m) (mq : m < q) :
  Universal.wave x ↑m ↑j = ↑q * Phase122.residual x m j
```
'`Universal.waveId`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.normSaw {q : ℕ} [NeZero q] (a : ZMod q) : ∑ j, (↑(j - a).val - ↑j.val) ^ 2 = ↑q * Universal.K a
```
'`Universal.normSaw`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.normShift {q : ℕ} [NeZero q] (m i k : ZMod q) :
  ∑ j, (↑(j - m * k).val - ↑(j - m * i).val) ^ 2 = ↑q * Universal.K (m * (k - i))
```
'`Universal.normShift`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.energyId {q : ℕ} [NeZero q] (y f : Phase122.Signal q) (h : ∑ i, y i = 0) :
  ∑ i, ∑ k, y i * y k * (f k - f i) ^ 2 = -2 * (∑ i, y i * f i) ^ 2
```
'`Universal.energyId`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.profileCorr {q : ℕ} [NeZero q] (x : Phase122.Signal q) (d : ZMod q) :
  FiniteFrame.profile x d = Universal.corr x 0 - Universal.corr x d
```
'`Universal.profileCorr`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.symmetric {q : ℕ} [NeZero q] (x : Phase122.Signal q) (d : ZMod q) : Universal.corr x (-d) = Universal.corr x d
```
'`Universal.symmetric`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.lapUnique {q : ℕ} [NeZero q] {x y : Phase122.Signal q} (h : Universal.lap x = Universal.lap y)
  (z : x 0 = y 0) : x = y
```
'`Universal.lapUnique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.reduce {q : ℕ} [NeZero q] (x f : Phase122.Signal q) :
  ∑ i, ∑ k, x i * x k * f (k - i) = ∑ d, Universal.corr x d * f d
```
'`Universal.reduce`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.csNeg {q : ℕ} [NeZero q] (a : ZMod q) : Universal.cs (-a) = Universal.cs a
```
'`Universal.csNeg`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.prod {q : ℕ} [NeZero q] (a b : ZMod q) :
  2 * Universal.cs a * Universal.cs b = Universal.cs (a + b) + Universal.cs (a - b)
```
'`Universal.prod`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.orth {q : ℕ} [NeZero q] (a : ZMod q) : ∑ r, Universal.cs (r * a) = if a = 0 then ↑q else 0
```
'`Universal.orth`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.Jlap {q : ℕ} [NeZero q] (x : Phase122.Signal q) : Universal.J x = Universal.lap (FiniteFrame.profile x)
```
'`Universal.Jlap`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.sumJ {q : ℕ} [NeZero q] (x : Phase122.Signal q) : ∑ d, Universal.J x d = 0
```
'`Universal.sumJ`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.raw {q : ℕ} [NeZero q] (x : Phase122.Signal q) (r : Phase122.Row q) :
  Universal.weightedK x (↑↑r + 1) = -2 * ↑q ^ 2 * Phase122.variance x r
```
'`Universal.raw`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.selfDual {q : ℕ} [NeZero q] (x : Phase122.Signal q) (a : ZMod q) :
  2 * Universal.spec (Universal.spec x) a = ↑q * x (-a) + ↑q * x a
```
'`Universal.selfDual`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.specUnique {q : ℕ} [NeZero q] {x y : Phase122.Signal q} (sx : ∀ (d : ZMod q), x (-d) = x d)
  (sy : ∀ (d : ZMod q), y (-d) = y d) (e : Universal.spec x = Universal.spec y) : x = y
```
'`Universal.specUnique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.dominance {q : ℕ} (f : ZMod q → ℝ) (m : ZMod q) (z : ℝ) (s : HasSum (Universal.mix f m) z)
  (h : ∀ (k : ZMod q), |f k| ≤ |f m|) : (2 - Real.pi ^ 2 / 6) * |f m| ≤ |z|
```
'`Universal.dominance`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.inject {q : ℕ} [NeZero q] {f g : ZMod q → ℝ} (h : ∀ (m : ZMod q), HasSum (Universal.mix (f - g) m) 0) : f = g
```
'`Universal.inject`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.fourier {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m : ZMod q) :
  HasSum (Universal.mix (Universal.spec (Universal.J x)) m) (-(Real.pi ^ 2 / ↑q ^ 2) * Universal.weightedK x m)
```
'`Universal.fourier`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.evenK {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m : ZMod q) :
  Universal.weightedK x (-m) = Universal.weightedK x m
```
'`Universal.evenK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.measured {q : ℕ} [NeZero q] {x y : Phase122.Signal q} (eq : Phase122.variance x = Phase122.variance y) :
  Universal.weightedK x = Universal.weightedK y
```
'`Universal.measured`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.powers {q : ℕ} [NeZero q] {x y : Phase122.Signal q} (eq : Phase122.variance x = Phase122.variance y) :
  Universal.spec (Universal.J x) = Universal.spec (Universal.J y)
```
'`Universal.powers`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.equiv {q : ℕ} [NeZero q] (x y : Phase122.Signal q) :
  Phase122.variance x = Phase122.variance y ↔ FiniteFrame.profile x = FiniteFrame.profile y
```
'`Universal.equiv`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-034 122/TWO-035

```lean
Universal.digits {q : ℕ} [NeZero q] {B p : ℤ} (b : 1 < B) (mode : p = B * B ∨ 2 < B ∧ p = B * B - 1) {x y : ZMod q → ℤ}
  (hx : FiniteFrame.legal B x) (hy : FiniteFrame.legal B y)
  (eq : Phase122.variance (FiniteFrame.fractional B p x) = Phase122.variance (FiniteFrame.fractional B p y)) : x = y
```
'`Universal.digits`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.collision {q : ℕ} [NeZero q] (hq : 3 ≤ q) (a : ℝ) :
  ∃ x y,
    x ≠ y ∧
      x 0 = a ∧
        y 0 = a ∧
          (∀ (i : ZMod q), i ≠ 0 → (x i = 0 ∨ x i = 1) ∧ (y i = 0 ∨ y i = 1)) ∧
            Phase122.variance x = Phase122.variance y
```
'`Universal.collision`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002 122/TWO-048

```lean
Universal.box {n : ℕ} [NeZero (2 * n)] (hn : 0 < n) {R A : ℝ} (hA : (3 * ↑n - 2) * R < |A|) {x y : BoxRecovery.Vec n}
  (hx : BoxRecovery.inside R x) (hy : BoxRecovery.inside R y)
  (eq : Phase122.variance (BoxRecovery.circle A x) = Phase122.variance (BoxRecovery.circle A y)) : x = y
```
'`Universal.box`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 122/TWO-002

```lean
Universal.physicalSeries {q : ℕ} [NeZero q] (x : Phase122.Signal q) (r : Phase122.Row q) :
  HasSum (Universal.mix (Universal.spec (Universal.J x)) (↑↑r + 1)) (2 * Real.pi ^ 2 * Phase122.variance x r)
```
'`Universal.physicalSeries`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.spectralGain {q : ℕ} [NeZero q] (x y : Phase122.Signal q) {ε : ℝ} (pos : 0 ≤ ε)
  (err : ∀ (r : Phase122.Row q), |Phase122.variance x r - Phase122.variance y r| ≤ ε) (k : ZMod q) :
  |Universal.spec (Universal.J x) k - Universal.spec (Universal.J y) k| ≤ 2 * Real.pi ^ 2 * ε / (2 - Real.pi ^ 2 / 6)
```
'`Universal.spectralGain`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.jumpGain {q : ℕ} [NeZero q] (x y : Phase122.Signal q) {ε : ℝ} (pos : 0 ≤ ε)
  (err : ∀ (r : Phase122.Row q), |Phase122.variance x r - Phase122.variance y r| ≤ ε) (d : ZMod q) :
  |Universal.J x d - Universal.J y d| ≤ 2 * Real.pi ^ 2 * ε / (2 - Real.pi ^ 2 / 6)
```
'`Universal.jumpGain`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.rate : 0 ≤ Universal.rho ∧ Universal.rho < 1
```
'`Universal.rate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.tailSum {q : ℕ} [NeZero q] (f : Phase122.Signal q) (m : ZMod q) :
  HasSum (fun n => Universal.mix f m (n + 2)) (Universal.tailOp f m)
```
'`Universal.tailSum`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.tailLip {q : ℕ} [NeZero q] (f g : Phase122.Signal q) {B : ℝ} (h : ∀ (k : ZMod q), |f k - g k| ≤ B)
  (m : ZMod q) : |Universal.tailOp f m - Universal.tailOp g m| ≤ Universal.rho * B
```
'`Universal.tailLip`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.entryEq {q : ℕ} [NeZero q] (x : Phase122.Signal q) (d : ℕ) (h : d ≤ q / 2) :
  Universal.entry (Phase122.variance x) d = -(Real.pi ^ 2 / ↑q ^ 2) * Universal.weightedK x ↑d
```
'`Universal.entryEq`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.liftEq {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m : ZMod q) :
  Universal.liftV (Phase122.variance x) m = -(Real.pi ^ 2 / ↑q ^ 2) * Universal.weightedK x m
```
'`Universal.liftEq`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.fixed {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m : ZMod q) :
  Universal.spec (Universal.J x) m =
    Universal.liftV (Phase122.variance x) m - Universal.tailOp (Universal.spec (Universal.J x)) m
```
'`Universal.fixed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.geometric {q : ℕ} [NeZero q] (x : Phase122.Signal q) {B : ℝ}
  (h : ∀ (k : ZMod q), |Universal.spec (Universal.J x) k| ≤ B) (n : ℕ) (m : ZMod q) :
  |Universal.iterateV (Phase122.variance x) n m - Universal.spec (Universal.J x) m| ≤ Universal.rho ^ n * B
```
'`Universal.geometric`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.converges {q : ℕ} [NeZero q] (x : Phase122.Signal q) (m : ZMod q) :
  Filter.Tendsto (fun n => Universal.iterateV (Phase122.variance x) n m) Filter.atTop
    (nhds (Universal.spec (Universal.J x) m))
```
'`Universal.converges`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.decodeJump {q : ℕ} [NeZero q] (x : Phase122.Signal q) :
  Universal.decodedJ (Phase122.variance x) = Universal.J x
```
'`Universal.decodeJump`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Universal.decodeProfile {q : ℕ} [NeZero q] (x : Phase122.Signal q) (n : ℕ) :
  Universal.decodedD (Phase122.variance x) n = FiniteFrame.profile x ↑n
```
'`Universal.decodeProfile`' depends on axioms: [propext, Classical.choice, Quot.sound]
