# DRX-000123 · Lean results

[Study](../SUMMARY.md) · [All 169 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 123/ONE-034

```lean
R123.stableOK : R123.stable = true
```
'`R123.stableOK`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stableOK._native.native_decide.ax_1_1]

```lean
R123.testOK : (List.range 3).all R123.test = true
```
'`R123.testOK`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.testOK._native.native_decide.ax_1_1]

```lean
R123.stepOK : ((List.range 8192).all fun x => decide (R123.step x < 8192)) = true
```
'`R123.stepOK`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stepOK._native.native_decide.ax_1_1]

```lean
R123.step_lt (x : ℕ) (hx : x < 8192) : R123.step x < 8192
```
'`R123.step_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stepOK._native.native_decide.ax_1_1]

```lean
R123.walk_lt (x : ℕ) (hx : x < 8192) (n : ℕ) : R123.walk n x < 8192
```
'`R123.walk_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stepOK._native.native_decide.ax_1_1]

```lean
R123.walk_add (a b x : ℕ) : R123.walk (a + b) x = R123.walk b (R123.walk a x)
```
'`R123.walk_add`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
R123.retreat (x : ℕ) (hx : x < 8192) (n : ℕ) : R123.undo[R123.walk (20 + n + 1) x]! = R123.walk (20 + n) x
```
'`R123.retreat`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stableOK._native.native_decide.ax_1_1, R123.stepOK._native.native_decide.ax_1_1]

```lean
R123.state (k x n : ℕ) : (R123.run k x n).1 = R123.walk n x
```
'`R123.state`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
R123.freeze (k x n : ℕ) : (R123.run k x (20 + n)).2 = (R123.run k x 20).2
```
'`R123.freeze`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
R123.read20 (k x : ℕ) (hk : k < 3) (hx : x < 8192) : (R123.table (R123.key k))[R123.key k x]! = x
```
'`R123.read20`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.testOK._native.native_decide.ax_1_1]

```lean
R123.archive (k x y h : ℕ) (hk : k < 3) (hx : x < 8192) (hy : y < 8192) (ph : k = 0 ∨ R123.phase x = R123.phase y)
  (he : R123.run k x h = R123.run k y h) : x = y
```
'`R123.archive`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stableOK._native.native_decide.ax_1_1, R123.stepOK._native.native_decide.ax_1_1, R123.testOK._native.native_decide.ax_1_1]

```lean
R123.lower39 :
  R123.witness
      (have x :=
        have x :=
          have x := [7306, 7314, 7316, 7336, 7361];
          7224 :: 7237 :: 7249 :: 7252 :: 7272 :: x;
        have x := 5282 :: 5313 :: 5314 :: 7190 :: 7196 :: x;
        5176 :: 5187 :: 5217 :: 5251 :: 5254 :: x;
      have x :=
        have x := 3234 :: 3240 :: 3265 :: 5142 :: 5148 :: x;
        3124 :: 3141 :: 3153 :: 3156 :: 3218 :: x;
      have x := 1091 :: 1097 :: 1155 :: 1172 :: 3116 :: x;
      1052 :: 1065 :: 1068 :: 1076 :: x)
      39 false =
    true
```
'`R123.lower39`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.lower39._native.native_decide.ax_1_1]

```lean
R123.lower13 :
  R123.witness [2110, 2135, 2141, 2155, 2157, 2222, 2234, 2236, 2247, 2251, 2259, 2261, 2282] 13 true = true
```
'`R123.lower13`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.lower13._native.native_decide.ax_1_1]

```lean
R123.finiteWidth : (List.range 3).all R123.widthTest = true
```
'`R123.finiteWidth`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.finiteWidth._native.native_decide.ax_1_1]

```lean
R123.capacity (k x h : ℕ) (hk : k < 3) (hx : x < 8192) : (R123.run k x h).2 < R123.width k
```
'`R123.capacity`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.finiteWidth._native.native_decide.ax_1_1]

### 123/ONE-054

```lean
Sparse123.stableOK : Sparse123.stable = true
```
'`Sparse123.stableOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stableOK._native.native_decide.ax_1_1]

```lean
Sparse123.testOK : (List.range 3).all Sparse123.test = true
```
'`Sparse123.testOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.testOK._native.native_decide.ax_1_1]

```lean
Sparse123.stepOK : ((List.range 8192).all fun x => decide (Sparse123.step x < 8192)) = true
```
'`Sparse123.stepOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stepOK._native.native_decide.ax_1_1]

```lean
Sparse123.step_lt (x : ℕ) (hx : x < 8192) : Sparse123.step x < 8192
```
'`Sparse123.step_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stepOK._native.native_decide.ax_1_1]

```lean
Sparse123.walk_lt (x : ℕ) (hx : x < 8192) (n : ℕ) : Sparse123.walk n x < 8192
```
'`Sparse123.walk_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stepOK._native.native_decide.ax_1_1]

```lean
Sparse123.walk_add (a b x : ℕ) : Sparse123.walk (a + b) x = Sparse123.walk b (Sparse123.walk a x)
```
'`Sparse123.walk_add`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Sparse123.retreat (x : ℕ) (hx : x < 8192) (n : ℕ) :
  Sparse123.undo[Sparse123.walk (20 + n + 1) x]! = Sparse123.walk (20 + n) x
```
'`Sparse123.retreat`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stableOK._native.native_decide.ax_1_1, Sparse123.stepOK._native.native_decide.ax_1_1]

```lean
Sparse123.state (k x n : ℕ) : (Sparse123.run k x n).1 = Sparse123.walk n x
```
'`Sparse123.state`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Sparse123.freeze (k x n : ℕ) : (Sparse123.run k x (20 + n)).2 = (Sparse123.run k x 20).2
```
'`Sparse123.freeze`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Sparse123.read20 (k x : ℕ) (hk : k < 3) (hx : x < 8192) : (Sparse123.table (Sparse123.key k))[Sparse123.key k x]! = x
```
'`Sparse123.read20`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.testOK._native.native_decide.ax_1_1]

```lean
Sparse123.archive (k x y h : ℕ) (hk : k < 3) (hx : x < 8192) (hy : y < 8192)
  (ph : k = 0 ∨ Sparse123.phase x = Sparse123.phase y) (he : Sparse123.run k x h = Sparse123.run k y h) : x = y
```
'`Sparse123.archive`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.stableOK._native.native_decide.ax_1_1, Sparse123.stepOK._native.native_decide.ax_1_1, Sparse123.testOK._native.native_decide.ax_1_1]

```lean
Sparse123.lower39 :
  Sparse123.witness
      (have x :=
        have x :=
          have x := [7306, 7314, 7316, 7336, 7361];
          7224 :: 7237 :: 7249 :: 7252 :: 7272 :: x;
        have x := 5282 :: 5313 :: 5314 :: 7190 :: 7196 :: x;
        5176 :: 5187 :: 5217 :: 5251 :: 5254 :: x;
      have x :=
        have x := 3234 :: 3240 :: 3265 :: 5142 :: 5148 :: x;
        3124 :: 3141 :: 3153 :: 3156 :: 3218 :: x;
      have x := 1091 :: 1097 :: 1155 :: 1172 :: 3116 :: x;
      1052 :: 1065 :: 1068 :: 1076 :: x)
      39 false =
    true
```
'`Sparse123.lower39`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.lower39._native.native_decide.ax_1_1]

```lean
Sparse123.lower13 :
  Sparse123.witness [2110, 2135, 2141, 2155, 2157, 2222, 2234, 2236, 2247, 2251, 2259, 2261, 2282] 13 true = true
```
'`Sparse123.lower13`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.lower13._native.native_decide.ax_1_1]

```lean
Sparse123.finiteWidth : (List.range 3).all Sparse123.widthTest = true
```
'`Sparse123.finiteWidth`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.finiteWidth._native.native_decide.ax_1_1]

```lean
Sparse123.capacity (k x h : ℕ) (hk : k < 3) (hx : x < 8192) : (Sparse123.run k x h).2 < Sparse123.width k
```
'`Sparse123.capacity`' depends on axioms: [propext, Classical.choice, Quot.sound, Sparse123.finiteWidth._native.native_decide.ax_1_1]

```lean
Witness123.constraint_True_ok : Witness123.constraint_True.all (Witness123.checkWitness true true) = true
```
'`Witness123.constraint_True_ok`' depends on axioms: [propext, Classical.choice, Quot.sound, Witness123.constraint_True_ok._native.native_decide.ax_1_1]

```lean
Witness123.constraint_False_ok : Witness123.constraint_False.all (Witness123.checkWitness false true) = true
```
'`Witness123.constraint_False_ok`' depends on axioms: [propext, Classical.choice, Quot.sound, Witness123.constraint_False_ok._native.native_decide.ax_1_1]

```lean
Witness123.unphased_True_ok : Witness123.unphased_True.all (Witness123.checkWitness true false) = true
```
'`Witness123.unphased_True_ok`' depends on axioms: [propext, Classical.choice, Quot.sound, Witness123.unphased_True_ok._native.native_decide.ax_1_1]

```lean
Witness123.unphased_False_ok : Witness123.unphased_False.all (Witness123.checkWitness false false) = true
```
'`Witness123.unphased_False_ok`' depends on axioms: [propext, Classical.choice, Quot.sound, Witness123.unphased_False_ok._native.native_decide.ax_1_1]

### 123/ONE-035

```lean
Clock123.stepOK : ((List.range 8192).all fun x => decide (Clock123.step x < 8192)) = true
```
'`Clock123.stepOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
Clock123.step_lt (x : ℕ) (hx : x < 8192) : Clock123.step x < 8192
```
'`Clock123.step_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
Clock123.walk_lt (x : ℕ) (hx : x < 8192) (n : ℕ) : Clock123.walk n x < 8192
```
'`Clock123.walk_lt`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
Clock123.walk_add (a b x : ℕ) : Clock123.walk (a + b) x = Clock123.walk b (Clock123.walk a x)
```
'`Clock123.walk_add`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Clock123.clockOK : [false, true].all Clock123.test = true
```
'`Clock123.clockOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1]

```lean
Clock123.orbitOK : ((List.range 8192).all fun i => Clock123.orbit (Clock123.walk 4 i) == Clock123.orbit i) = true
```
'`Clock123.orbitOK`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.orbitOK._native.native_decide.ax_1_1]

```lean
Clock123.reduceTime (x h : ℕ) (hx : x < 8192) :
  Clock123.orbit (Clock123.walk h x) = Clock123.orbit (Clock123.walk (h % 4) x)
```
'`Clock123.reduceTime`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
Clock123.recover (b : Bool) (x h : ℕ) (hx : x < 8192) :
  (Clock123.inverse b)[Clock123.combined b x h]! = 4 * x + h % 4 ∧ Clock123.report b x h < if b = true then 152 else 150
```
'`Clock123.recover`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
Clock123.witness :
  (List.map Prod.fst Clock123.tight).eraseDups.length = 150 ∧ Clock123.tight.all Clock123.checkTight = true
```
'`Clock123.witness`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.witness._native.native_decide.ax_1_1]

### 123/ONE-036

```lean
Seven.tiny :
  (Seven.vals.all fun a =>
      Seven.vals.all fun b => Seven.vals.all fun c => !Seven.passes (a, b, c) || Seven.valid (a, b, c)) =
    true
```
'`Seven.tiny`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.mem (a : ℤ) (h : Seven.bounded a) : a ∈ Seven.vals
```
'`Seven.mem`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.smallStep :
  (Seven.vals.all fun a =>
      Seven.vals.all fun b =>
        Seven.vals.all fun c =>
          Seven.vals.all fun d =>
            decide ((-23 * a - 21 * b + 9 * c + 27 * d) % 7 = 0 → Seven.next (a, b, c) = (b, c, d))) =
    true
```
'`Seven.smallStep`' does not depend on any axioms

```lean
Seven.evolution (d : ℕ → ℤ) (hd : ∀ (i : ℕ), Seven.bounded (d i)) (hw : ∀ (i : ℕ), Seven.work d i % 7 = 0) (i : ℕ) :
  Seven.next (Seven.frame d i) = Seven.frame d (i + 1)
```
'`Seven.evolution`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.trajectory (d : ℕ → ℤ) (hd : ∀ (i : ℕ), Seven.bounded (d i)) (hw : ∀ (i : ℕ), Seven.work d i % 7 = 0) (i : ℕ) :
  Seven.iter i (Seven.frame d 0) = Seven.frame d i
```
'`Seven.trajectory`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.localShape (d : ℕ → ℤ) (hd : ∀ (i : ℕ), Seven.bounded (d i)) (hw : ∀ (i : ℕ), Seven.work d i % 7 = 0) :
  Seven.valid (Seven.frame d 0) = true
```
'`Seven.localShape`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.orbit (s : Seven.S) (h : Seven.iter 8 s = s) (n : ℕ) : Seven.iter n s = Seven.iter (n % 8) s
```
'`Seven.orbit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.invisible (d : ℕ → ℤ) (hd : ∀ (i : ℕ), Seven.bounded (d i)) (hw : ∀ (i : ℕ), Seven.work d i % 7 = 0) (n : ℕ)
  (hn : ∀ (i : ℕ), d (n + i) = d i) : (∀ (i : ℕ), d i = 0) ∨ n % 8 = 0 ∧ Seven.shape (d 0) (d 2) = true
```
'`Seven.invisible`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.separated (a b c d : ℤ) (ha : Seven.trit a) (hb : Seven.trit b) (hc : Seven.trit c) (hd : Seven.trit d)
  (h : Seven.shape (a - c) (b - d) = true) : Seven.extra a b ≠ Seven.extra c d
```
'`Seven.separated`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Seven.reconstruct (x y : ℕ → ℤ) (n : ℕ) (a : ∀ (i : ℕ), Seven.trit (x i)) (b : ∀ (i : ℕ), Seven.trit (y i))
  (px : ∀ (i : ℕ), x (n + i) = x i) (py : ∀ (i : ℕ), y (n + i) = y i)
  (same : ∀ (i : ℕ), Seven.work x i % 7 = Seven.work y i % 7)
  (side : n % 8 ≠ 0 ∨ Seven.extra (x 0) (x 2) = Seven.extra (y 0) (y 2)) : x = y
```
'`Seven.reconstruct`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-055

```lean
Shell.cert_pos {X Y Z : ℝ} (hx : 0 < X) (hy : 0 < Y) (hz : 0 < Z) : 0 < Shell.cert X Y Z
```
'`Shell.cert_pos`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.clear_cert (A C d L N T S u : ℝ) (hd : 0 < d) (hL : 0 < L) (hC : 0 < C) (hS : 0 < S) (hCA : A < C)
  (he : S = 2 * C * L * N)
  (hp :
    0 <
      A * T * L ^ 3 * N ^ 2 * (C - A) + d * A * (S - T) ^ 2 * L ^ 2 +
        d * (C - A) * (L ^ 2 * T ^ 2 - u * (2 * L * T * S - S ^ 2))) :
  0 < A / C / 2 * (N / d) * (T / S) + A / (C - A) * (1 - T / S) ^ 2 + (T / S) ^ 2 - u * (2 * (T / S) / L - 1 / L ^ 2)
```
'`Shell.clear_cert`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.moment_sign (r m u J K W : ℝ) (hm : 0 < m) (hr : r < 1) (hmom : K * m = J) (hi : K = 1 - u / W + 3 * r / 2 * J)
  (hw : 0 < W)
  (hpos : 0 < r / 2 * J * (1 / m) + r / (1 - r) * (1 - 1 / m) ^ 2 + (1 / m) ^ 2 - u * (2 * (1 / m) / W - 1 / W ^ 2)) :
  m ^ 2 * (1 - u / W ^ 2 + 5 * r / 2 * K) - 2 * m * K - (m - 1) ^ 2 / (1 - r) < 0
```
'`Shell.moment_sign`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.tangent_factor (u v : ℝ) :
  ((u ^ 3 + v) / 2) ^ 2 * ((1 + v ^ 2) / 2) - v ^ 2 * ((1 + u ^ 2) / 2) ^ 3 =
    (u - v) ^ 2 * (u ^ 3 * (u + 2 * v) + v * (2 * u + v)) / 8
```
'`Shell.tangent_factor`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.triple_bound (y z : ℝ) (hy : 0 < y) (hz : z < 1) (h : y < z) :
  y * z * (1 + y) * (1 - z) * (z - y) / (1 - (z - y)) ≤ 1 / 16
```
'`Shell.triple_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.interp (L u J : ℝ) (hL : 1 < L) (lo : 2 * (u - 1) + 2 * (L - 1) / (L + 1) < J)
  (hi : J < 2 * (u - 1) + u * (L - 1)) :
  ∃ Z, 0 < Z ∧ J * ((L + 1) * (1 + Z)) = 2 * (u - 1) * ((L + 1) * (1 + Z)) + (L - 1) * (2 + u * (L + 1) * Z)
```
'`Shell.interp`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Shell.centered_sign (L u J K m r : ℝ) (hL : 1 < L) (hu : 1 < u) (hm : 0 < m) (hr : r = (u ^ 2 - 1) / (L * u ^ 2 - 1))
  (lo : 2 * (u - 1) + 2 * (L - 1) / (L + 1) < J) (hi : J < 2 * (u - 1) + u * (L - 1))
  (hK : K = 1 - u / L + 3 * r / 2 * J) (hmom : K * m = J) :
  m ^ 2 * (1 - u / L ^ 2 + 5 * r / 2 * K) - 2 * m * K - (m - 1) ^ 2 / (1 - r) < 0
```
'`Shell.centered_sign`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-065

```lean
Cumulative.discrete_parts (p x : ℕ → ℝ) (n : ℕ) :
  ∑ i ∈ Finset.range (n + 1), p i * (x (i + 1) - x i) =
    p n * x (n + 1) - p 0 * x 0 + ∑ i ∈ Finset.range n, (p i - p (i + 1)) * x (i + 1)
```
'`Cumulative.discrete_parts`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cumulative.charge {E e : ℝ} (p x : ℕ → ℝ) (n : ℕ) (hx : ∀ i ≤ n, |x (i + 1)| ≤ E) (h0 : |x 0| ≤ e) :
  ∑ i ∈ Finset.range (n + 1), p i * (x (i + 1) - x i) ≤
    |p 0| * e + (|p n| + ∑ i ∈ Finset.range n, |p i - p (i + 1)|) * E
```
'`Cumulative.charge`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cumulative.wedge_dual {E e : ℝ} (n : ℕ) (A B U w x y : ℕ → ℝ) (hx : ∀ i ≤ n, |x (i + 1)| ≤ E) (x0 : |x 0| ≤ e)
  (hy : ∀ i ≤ n, |y (i + 1)| ≤ E) (y0 : |y 0| ≤ e) (hw : ∀ i ≤ n, 0 ≤ w i)
  (h : ∀ i ≤ n, B (i + 1) + y (i + 1) - (B i + y i) ≤ U i * (A (i + 1) + x (i + 1) - (A i + x i))) :
  ∑ i ∈ Finset.range (n + 1), w i * (B (i + 1) - B i - U i * (A (i + 1) - A i)) ≤
    Cumulative.cost (fun i => w i * U i) n E e + Cumulative.cost (fun i => -w i) n E e
```
'`Cumulative.wedge_dual`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cumulative.chord_defect (r t b : ℝ) (hb : b ^ 2 = t + (1 - t) * r ^ 2) :
  ((1 + t * (r - 1)) * b) ^ 2 - r ^ 2 = t * (1 - t) * (r - 1) ^ 2 * ((1 - t) * (2 * r + 1) + t * r * (r + 2))
```
'`Cumulative.chord_defect`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-077

```lean
Cap123.discrete_parts (p x : ℕ → ℝ) (n : ℕ) :
  ∑ i ∈ Finset.range (n + 1), p i * (x (i + 1) - x i) =
    p n * x (n + 1) - p 0 * x 0 + ∑ i ∈ Finset.range n, (p i - p (i + 1)) * x (i + 1)
```
'`Cap123.discrete_parts`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cap123.support_penalty (n : ℕ) (p x : ℕ → ℝ) (hx : x 0 = 0) (hp : ∀ i < n, p (i + 1) ≤ p i)
  (hactive : ∀ i < n, p (i + 1) < p i → x (i + 1) ≤ 0) :
  ∑ i ∈ Finset.range (n + 1), p i * (x (i + 1) - x i) ≤ p n * x (n + 1)
```
'`Cap123.support_penalty`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cap123.cap_obstruction (n : ℕ) (p q x y : ℕ → ℝ) (hx : x 0 = 0) (hy : y 0 = 0) (hp : ∀ i < n, p (i + 1) ≤ p i)
  (hq : ∀ i < n, q (i + 1) ≤ q i) (hpx : ∀ i < n, p (i + 1) < p i → x (i + 1) ≤ 0)
  (hqy : ∀ i < n, q (i + 1) < q i → y (i + 1) ≤ 0)
  (hloc : ∀ i ≤ n, 0 ≤ p i * (x (i + 1) - x i) + q i * (y (i + 1) - y i)) (he : p n * x (n + 1) + q n * y (n + 1) < 0) :
  False
```
'`Cap123.cap_obstruction`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Cap123.price_cut (r u v m k : ℝ) (hm : 0 ≤ m) (hM : m ≤ k) :
  0 ≤ u * (-r * (m - if v - u * r < 0 then k else 0)) + v * (m - if v - u * r < 0 then k else 0)
```
'`Cap123.price_cut`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-070

```lean
PathReads.astep (n : ℕ) : PathReads.A (n + 2) = PathReads.A (n + 1) + PathReads.A n
```
'`PathReads.astep`' does not depend on any axioms

```lean
PathReads.tstep (n : ℕ) : PathReads.T (n + 2) = PathReads.T (n + 1) + PathReads.T n + PathReads.A (n + 3)
```
'`PathReads.tstep`' does not depend on any axioms

```lean
PathReads.addA (a b : ℕ) :
  PathReads.A (a + b + 1) = PathReads.A (a + 1) * PathReads.A (b + 1) + PathReads.A a * PathReads.A b
```
'`PathReads.addA`' depends on axioms: [propext]

```lean
PathReads.first_read (l r : ℕ) : PathReads.excess l r = PathReads.A l * PathReads.A r
```
'`PathReads.first_read`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
PathReads.positive (l : ℕ) : 0 < PathReads.A (l + 1)
```
'`PathReads.positive`' depends on axioms: [propext]

```lean
PathReads.interior (l r : ℕ) : 0 < PathReads.excess (l + 1) (r + 1)
```
'`PathReads.interior`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/THREE-048

```lean
DRX123.Costs.wheel (a b c : ℤ) (ha : -1 ≤ a ∧ a ≤ 1) (hb : -1 ≤ b ∧ b ≤ 1) :
  (-42 * a + 18 * b + 54 * c) % 54 = 0 ↔ a = 0 ∧ b = 0
```
'`DRX123.Costs.wheel`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DRX123.Costs.joint (a b c : ℤ) (ha : -1 ≤ a ∧ a ≤ 1) (hb : -1 ≤ b ∧ b ≤ 1) (hc : -1 ≤ c ∧ c ≤ 1)
  (hw : (-42 * a + 18 * b + 54 * c) % 54 = 0) (hd : (-42 * a + 18 * b + 54 * c) % 4 = 0) : a = 0 ∧ b = 0 ∧ c = 0
```
'`DRX123.Costs.joint`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DRX123.Costs.lower {k b cost Q : ℕ} (h : DRX123.Costs.Counts k b cost Q) : Q ≤ cost + DRX123.Costs.phi b
```
'`DRX123.Costs.lower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DRX123.Costs.fixed_lower {k cost Q : ℕ} (h : DRX123.Costs.Counts k 0 cost Q) : Q ≤ cost
```
'`DRX123.Costs.fixed_lower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DRX123.Costs.repeat_bound {e n c : ℕ} (h : DRX123.Costs.Repeats e n c) : c ≤ n * (e + 1) + e
```
'`DRX123.Costs.repeat_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/THREE-041

```lean
DRX123.Three.hit_le_one.{u_1} {G : Type u_1} [DecidableEq G] (x y : G) : DRX123.Three.oneHit x y ≤ 1
```
'`DRX123.Three.hit_le_one`' does not depend on any axioms

```lean
DRX123.Three.pair_bound.{u_1} {G : Type u_1} [AddCommGroup G] [DecidableEq G] {a b : G} (ha : a + a ≠ 0)
  (hb : b + b ≠ 0) (t : G) : DRX123.Three.pairHits a b t ≤ 1 + DRX123.Three.oneHit t (DRX123.Three.extra a b)
```
'`DRX123.Three.pair_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
DRX123.Three.shift_hit.{u_1} {G : Type u_1} [AddCommGroup G] [DecidableEq G] (x y z : G) :
  DRX123.Three.oneHit (x - y) z = DRX123.Three.oneHit (x - z) y
```
'`DRX123.Three.shift_hit`' depends on axioms: [propext]

```lean
DRX123.Three.four_bound.{u_1} {G : Type u_1} [AddCommGroup G] [DecidableEq G] {a b c d : G} (ha : a + a ≠ 0)
  (hb : b + b ≠ 0) (hc : c + c ≠ 0) (hd : d + d ≠ 0) (t : G) : DRX123.Three.fourHits a b c d t ≤ 6
```
'`DRX123.Three.four_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/THREE-040

```lean
DRX123.Three.spectrum :
  List.filter (fun d => DRX123.Three.sites.any fun i => DRX123.Three.rows[i]![d]! != 0) DRX123.Three.divisors =
    DRX123.Three.orders
```
'`DRX123.Three.spectrum`' depends on axioms: [propext, Classical.choice, Quot.sound, DRX123.Three.spectrum._native.native_decide.ax_1_1]

```lean
DRX123.Three.sixMasks :
  List.filter DRX123.Three.legal (List.range 4096) = DRX123.Three.candidates ∧
    List.filter DRX123.Three.balance (List.range 4096) = DRX123.Three.candidates ∧
      List.filter DRX123.Three.threeRows (List.range 4096) = DRX123.Three.candidates
```
'`DRX123.Three.sixMasks`' depends on axioms: [propext, Classical.choice, Quot.sound, DRX123.Three.sixMasks._native.native_decide.ax_1_1]

```lean
DRX123.Three.decoded :
  (DRX123.Three.candidates.all fun b =>
        DRX123.Three.binary (DRX123.Three.word b) && DRX123.Three.readAt b [0, 54] == [0, 0]) =
      true ∧
    DRX123.Three.separated DRX123.Three.candidates [313, 314, 290] = true ∧
      DRX123.Three.separated [0, 655, 95] [5, 8] = true ∧ DRX123.Three.separated [4000, 3440, 4095] [5, 8] = true
```
'`DRX123.Three.decoded`' depends on axioms: [propext, Classical.choice, Quot.sound, DRX123.Three.decoded._native.native_decide.ax_1_1]

```lean
DRX123.Three.scans : DRX123.Three.sameScans = true
```
'`DRX123.Three.scans`' depends on axioms: [propext, Classical.choice, Quot.sound, DRX123.Three.scans._native.native_decide.ax_1_1]

### 123/FOUR-035

```lean
Pilot.cachedOK (D : Pilot.Dom) (ps : List Pilot.P) (r : List ℤ) : Pilot.cached (List.map D.get ps) r = Pilot.fits D ps r
```
'`Pilot.cachedOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.setOK {h : Pilot.P → ℤ} {D : Pilot.Dom} (H : Pilot.holds h D) (p : Pilot.P) (vs : List ℤ) (hv : h p ∈ vs) :
  Pilot.holds h (Pilot.setD D p vs)
```
'`Pilot.setOK`' depends on axioms: [propext]

```lean
Pilot.fitsOK {h : Pilot.P → ℤ} {D : Pilot.Dom} (H : Pilot.holds h D) (ps : List Pilot.P) :
  Pilot.fits D ps (List.map h ps) = true
```
'`Pilot.fitsOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.reviseOK {h : Pilot.P → ℤ} (ps : List Pilot.P) (D : Pilot.Dom) (rs : List (List ℤ)) (H : Pilot.holds h D)
  (M : List.map h ps ∈ rs) : Pilot.holds h (Pilot.revise D ps rs)
```
'`Pilot.reviseOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.passOK {h : Pilot.P → ℤ} {L : List (List ℤ)} (V : Pilot.valid h L) (a : Pilot.Acc) (ds : List Pilot.P)
  (H : Pilot.holds h a.1) : Pilot.holds h (Pilot.pass L a ds).1
```
'`Pilot.passOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.runOK {h : Pilot.P → ℤ} {L : List (List ℤ)} (V : Pilot.valid h L) (G : ∀ (p : Pilot.P), h p ∈ Pilot.tri)
  (ds : List Pilot.P) (D : Pilot.Dom) (tr : Pilot.Tree) (H : Pilot.holds h D) : Pilot.run L ds D tr = false
```
'`Pilot.runOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.table : (Pilot.tri.all fun a => Pilot.tri.all fun b => Pilot.tri.all fun c => Pilot.test a b c) = true
```
'`Pilot.table`' depends on axioms: [propext, Classical.choice, Quot.sound, Pilot.table._native.native_decide.ax_1_1]

```lean
Pilot.edges : Pilot.edge 1 = true ∧ Pilot.edge (-1) = true
```
'`Pilot.edges`' depends on axioms: [propext, Classical.choice, Quot.sound, Pilot.edges._native.native_decide.ax_1_1]

```lean
Pilot.rowmem {a b c d e f t : ℤ} (A : a ∈ Pilot.tri) (B : b ∈ Pilot.tri) (C : c ∈ Pilot.tri) (D : d ∈ Pilot.tri)
  (E : e ∈ Pilot.tri) (F : f ∈ Pilot.tri) (R : (a + b + 2 * (c + d) + 7 * (e + f) - 2 * t) % 19 = 0) :
  [a, b, c, d, e, f] ∈ Pilot.rows t
```
'`Pilot.rowmem`' depends on axioms: [propext, Quot.sound]

```lean
Pilot.liftOK {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.rel h b c) (d : ℤ) :
  Pilot.valid (Pilot.liftH h b c d) (Pilot.rows (h 0 + 2 * h b + 7 * h c))
```
'`Pilot.liftOK`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.equalSeeds (Tab : (Pilot.tri.all fun a => Pilot.tri.all fun b => Pilot.tri.all fun c => Pilot.test a b c) = true)
  {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.rel h b c) : h 0 = h b ∧ h b = h c
```
'`Pilot.equalSeeds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.constEdge {a b c : ℤ} (E : Pilot.edge a = true) {h : ℤ → ℤ} (G : Pilot.good h) (R : Pilot.rel h b c) (A : h 0 = a)
  (B : h b = a) (C : h c = a) (d : ℤ) : h d = a
```
'`Pilot.constEdge`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.bound {h : ℤ → ℤ} (G : Pilot.good h) (x : ℤ) : -1 ≤ h x ∧ h x ≤ 1
```
'`Pilot.bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.moves {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.homogen h b c) (x : ℤ) :
  (h x = 0 → h (b - x) = 0 → h (-x) = 0 ∧ h (b + x) = 0) ∧
    (h x = 0 → h (b + x) = 0 → h (-x) = 0) ∧ (h (c - x) = 0 → h (c + x) = 0)
```
'`Pilot.moves`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.firstOrbit {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.homogen h b c) (U : h 0 = 0) (V : h b = 0)
  (n : ℕ) : h (-↑n * b) = 0 ∧ h ((↑n + 1) * b) = 0
```
'`Pilot.firstOrbit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.orbit {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.homogen h b c) (U : h 0 = 0) (V : h b = 0) (n : ℕ)
  (i : ℤ) : h (↑n * (c + c) + i * b) = 0
```
'`Pilot.orbit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.decode19 (Tab : (Pilot.tri.all fun a => Pilot.tri.all fun b => Pilot.tri.all fun c => Pilot.test a b c) = true)
  (Edg : Pilot.edge 1 = true ∧ Pilot.edge (-1) = true) {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.rel h b c)
  (L : Pilot.reachable h b c) (x : ℤ) : h x = h 0
```
'`Pilot.decode19`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Pilot.recovery19 {h : ℤ → ℤ} {b c : ℤ} (G : Pilot.good h) (R : Pilot.rel h b c) (L : Pilot.reachable h b c) (x : ℤ) :
  h x = h 0
```
'`Pilot.recovery19`' depends on axioms: [propext, Classical.choice, Quot.sound, Pilot.edges._native.native_decide.ax_1_1, Pilot.table._native.native_decide.ax_1_1]

```lean
Pilot.cyclic19 {q b c : ℤ} (Q : 0 < q) (gen : ∃ u v w, u * b + v * (c + c) + w * q = 1) {x y : ℤ → ℤ}
  (X : Pilot.binary x) (Y : Pilot.binary y) (PX : Pilot.circular q x) (PY : Pilot.circular q y)
  (same : ∀ (j : ℤ), Pilot.read19 b c x j = Pilot.read19 b c y j) (j : ℤ) : x j - y j = x 0 - y 0
```
'`Pilot.cyclic19`' depends on axioms: [propext, Classical.choice, Quot.sound, Pilot.edges._native.native_decide.ax_1_1, Pilot.table._native.native_decide.ax_1_1]

### 123/ONE-032 123/ONE-035

```lean
LM12.loopSize {α : Type} [DecidableEq α] (f : α → α) (x : α) : (LM12.loopSet f x).card = Function.minimalPeriod f x
```
'`LM12.loopSize`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.loopSame {α : Type} [DecidableEq α] {f : α → α} {x y : α}
  (e : Function.periodicOrbit f x = Function.periodicOrbit f y) : LM12.loopSet f x = LM12.loopSet f y
```
'`LM12.loopSame`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.cyclePacking {α β : Type} [Fintype α] [Fintype β] (f : α → α) (u : β → α) (inj : Function.Injective u)
  (per : ∀ (i : β), u i ∈ Function.periodicPts f) (m : ℕ) (multiple : ∀ (i : β), m ∣ Function.minimalPeriod f (u i)) :
  ∃ k, Fintype.card β ≤ m * k ∧ m * k ≤ Fintype.card α
```
'`LM12.cyclePacking`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.advance {α : Type} {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L) (w t : ℕ) (ht : 7 ≤ t) (n : ℕ) :
  L w (t + n) = f^[n] (L w t)
```
'`LM12.advance`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.lateStop {α : Type} [Fintype α] {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L) (w t : ℕ) (ht : 7 ≤ t) :
  ∃ n, L w (t + 36 * n) ∈ Function.periodicPts f
```
'`LM12.lateStop`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.forcedPeriod {α : Type} {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L) (i : Fin 150) (t : ℕ)
  (ht : 20 ≤ t) : LM12.periodicWord L i (Function.minimalPeriod f (L (LM12.wordOf i) t))
```
'`LM12.forcedPeriod`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.time20 (i : Fin 150) : 20 ≤ LM12.time i
```
'`LM12.time20`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.packedBound {α : Type} [Fintype α] {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L) (full : Bool)
  (ok : LM12.correct full L) (r m : ℕ) (size : r ≤ 9) (mode : full = false → r = 1)
  (div : ∀ (i : Fin 150) (p : ℕ), LM12.periodicWord L i p → m ∣ p) : ∃ k, 150 * r ≤ m * k ∧ m * k ≤ Fintype.card α
```
'`LM12.packedBound`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1]

```lean
LM12.minimumReduced {α : Type} [Fintype α] {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L)
  (ok : LM12.correct false L) : 152 ≤ Fintype.card α
```
'`LM12.minimumReduced`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.minimumFull {α : Type} [Fintype α] {f : α → α} {L : ℕ → ℕ → α} (hf : LM12.autonomous f L)
  (ok : LM12.correct true L) : 1368 ≤ Fintype.card α
```
'`LM12.minimumFull`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.fromLag {α : Type} {L : ℕ → ℕ → α}
  (ok :
    ∀ (x y h j l m : ℕ),
      x < 8192 →
        y < 8192 →
          7 ≤ h →
            7 ≤ j →
              l < 36 →
                m < 36 →
                  (l + h) % 36 = (m + j) % 36 →
                    Clock123.walk h x = Clock123.walk j y →
                      L (Clock123.inputs x).2 h = L (Clock123.inputs y).2 j → x = y ∧ l = m) :
  LM12.correct true L
```
'`LM12.fromLag`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.seedTable : ((List.range 8192).all fun x => LM12.seed7 (Clock123.inputs x).2 == (Clock123.inputs x).1) = true
```
'`LM12.seedTable`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.seedTable._native.native_decide.ax_1_1]

```lean
LM12.seedCorrect {x : ℕ} (hx : x < 8192) : LM12.seed7 (Clock123.inputs x).2 = (Clock123.inputs x).1
```
'`LM12.seedCorrect`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.seedTable._native.native_decide.ax_1_1]

```lean
LM12.seedSmall (w : ℕ) : LM12.seed7 w < 152
```
'`LM12.seedSmall`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.shortTick : LM12.autonomous LM12.shortStep LM12.shortLabel
```
'`LM12.shortTick`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.longTick : LM12.autonomous LM12.longStep LM12.longLabel
```
'`LM12.longTick`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.shortCorrect : LM12.correct false LM12.shortLabel
```
'`LM12.shortCorrect`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1, LM12.seedTable._native.native_decide.ax_1_1]

```lean
LM12.longCorrect : LM12.correct true LM12.longLabel
```
'`LM12.longCorrect`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1, LM12.seedTable._native.native_decide.ax_1_1]

```lean
LM12.sharpReduced : IsLeast (LM12.feasible false) 152
```
'`LM12.sharpReduced`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1, LM12.seedTable._native.native_decide.ax_1_1, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.sharpFull : IsLeast (LM12.feasible true) 1368
```
'`LM12.sharpFull`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1, LM12.seedTable._native.native_decide.ax_1_1, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.registerEquiv {α : Type} (L : ℕ → ℕ → α) : LM12.registerRecovery L ↔ LM12.correct true L
```
'`LM12.registerEquiv`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.sharpRegister : IsLeast LM12.registerSizes 1368
```
'`LM12.sharpRegister`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1, LM12.seedTable._native.native_decide.ax_1_1, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.twins (i : Fin 150) :
  LM12.twinA i < 8192 ∧
    LM12.twinB i < 8192 ∧
      LM12.twinA i ≠ LM12.twinB i ∧
        (Clock123.inputs (LM12.start i)).2 = (Clock123.inputs (LM12.twinA i)).2 ∧
          (Clock123.inputs (LM12.start i)).2 = (Clock123.inputs (LM12.twinB i)).2 ∧
            Clock123.walk 20 (LM12.twinA i) = Clock123.walk 22 (LM12.twinB i) ∧
              Clock123.walk 20 (LM12.twinB i) = Clock123.walk 22 (LM12.twinA i)
```
'`LM12.twins`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.twinShift (i : Fin 150) (n : ℕ) :
  Clock123.walk (20 + n) (LM12.twinA i) = Clock123.walk (22 + n) (LM12.twinB i) ∧
    Clock123.walk (20 + n) (LM12.twinB i) = Clock123.walk (22 + n) (LM12.twinA i)
```
'`LM12.twinShift`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.twinOrbit (i : Fin 150) (n k : ℕ) :
  Clock123.walk (20 + n) (LM12.twinA i) = Clock123.walk (20 + n + 4 * k) (LM12.twinA i)
```
'`LM12.twinOrbit`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.forceFour {α : Type} (label : ℕ → ℕ → α)
  (ok :
    ∀ (x y h j : ℕ),
      x < 8192 →
        y < 8192 →
          7 ≤ h →
            7 ≤ j →
              Clock123.walk h x = Clock123.walk j y →
                label (Clock123.inputs x).2 h = label (Clock123.inputs y).2 j → x = y)
  (i : Fin 150) (p : ℕ) (per : LM12.periodicWord label i p) : 4 ∣ p
```
'`LM12.forceFour`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.twins._native.native_decide.ax_1_1]

```lean
LM12.forceThirtySix {α : Type} (label : ℕ → ℕ → α)
  (ok :
    ∀ (x y h j : ℕ),
      x < 8192 →
        y < 8192 →
          7 ≤ h →
            7 ≤ j →
              Clock123.walk h x = Clock123.walk j y →
                label (Clock123.inputs x).2 h = label (Clock123.inputs y).2 j → x = y ∧ h % 36 = j % 36)
  (i : Fin 150) (p : ℕ) (per : LM12.periodicWord label i p) : 36 ∣ p
```
'`LM12.forceThirtySix`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.twins._native.native_decide.ax_1_1]

### 123/ONE-030 123/ONE-031 123/ONE-032

```lean
LM12.endpoint44 (i : Fin 150) (k : ℕ) : Clock123.walk (LM12.time i + 4 * k) (LM12.start i) = 44
```
'`LM12.endpoint44`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1]

```lean
LM12.lower1350 {s : ℕ} (out : ℕ → ℕ → Fin s)
  (good :
    ∀ (x y h j l m : ℕ),
      x < 8192 →
        y < 8192 →
          7 ≤ h →
            7 ≤ j →
              l < 36 →
                m < 36 →
                  (l + h) % 36 = (m + j) % 36 →
                    Clock123.walk h x = Clock123.walk j y → out x h = out y j → x = y ∧ l = m) :
  1350 ≤ s
```
'`LM12.lower1350`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1, LM12.endpoint44._native.native_decide.ax_1_1]

```lean
LM12.packetWidth (b : Bool) (x h : ℕ) (hx : x < 8192) : LM12.packet b x h < if b = true then 1368 else 1350
```
'`LM12.packetWidth`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
LM12.packetRecovery {x y h j : ℕ} (hx : x < 8192) (hy : y < 8192) (b : Bool)
  (endpt : Clock123.walk h x = Clock123.walk j y) (eq : LM12.packet b x h = LM12.packet b y j) {u v : ZMod 27}
  {l m : ZMod 36} (hu : LM12.high h u = LM12.high j v) (hl : l + ↑h = m + ↑j) : x = y ∧ h % 36 = j % 36 ∧ u = v ∧ l = m
```
'`LM12.packetRecovery`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
LM12.autonomousReduced {ι : Type} [Fintype ι] {s : ℕ} (C : Finset ι) (p : ι → ℕ) (separate : 150 ≤ ∑ i ∈ C, p i)
  (fit : ∑ i ∈ C, p i ≤ s) (safe : ∀ i ∈ C, ∀ (k : ℕ), k * p i % 4 ≠ 2) : 152 ≤ s
```
'`LM12.autonomousReduced`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.autonomousFull {ι : Type} [Fintype ι] {s : ℕ} (C : Finset ι) (p : ι → ℕ) (separate : 1350 ≤ ∑ i ∈ C, p i)
  (fit : ∑ i ∈ C, p i ≤ s) (safe : ∀ i ∈ C, 36 ∣ p i) : 1368 ≤ s
```
'`LM12.autonomousFull`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.tickDial (x h : ℕ) : LM12.dial x (h + 1) = LM12.tick (LM12.dial x h)
```
'`LM12.tickDial`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.dialWidth (x h : ℕ) (hx : x < 8192) : LM12.dial x h < 1368
```
'`LM12.dialWidth`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
LM12.dialRecovery {x y h j : ℕ} (hx : x < 8192) (hy : y < 8192) (endpt : Clock123.walk h x = Clock123.walk j y)
  (eq : LM12.dial x h = LM12.dial y j) {u v : ZMod 27} {l m : ZMod 36} (hu : LM12.high h u = LM12.high j v)
  (hl : l + ↑h = m + ↑j) : x = y ∧ h % 36 = j % 36 ∧ u = v ∧ l = m
```
'`LM12.dialRecovery`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
LM12.tickReduced (x h : ℕ) :
  Clock123.report true x (h + 1) = Clock123.report true x h / 4 * 4 + (Clock123.report true x h + 1) % 4
```
'`LM12.tickReduced`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/ONE-034

```lean
LM12.fiberBound {s n a : ℕ} {w : Fin n → ℕ} {known : Bool} (f : LM12.fiber n w known a) {out : ℕ → Fin s}
  (good : LM12.separates known s out) : n ≤ s
```
'`LM12.fiberBound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.bound39 {s : ℕ} {out : ℕ → Fin s} (ok : LM12.separates false s out) : 39 ≤ s
```
'`LM12.bound39`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.bound39._native.native_decide.ax_1_1]

```lean
LM12.bound13 {s : ℕ} {out : ℕ → Fin s} (ok : LM12.separates true s out) : 13 ≤ s
```
'`LM12.bound13`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.bound13._native.native_decide.ax_1_1]

### 123/ONE-035

```lean
LM12.clockFiber :
  (∀ (i j : Fin 150), LM12.start i = LM12.start j → i = j) ∧
    ∀ (i : Fin 150), LM12.start i < 8192 ∧ 7 ≤ LM12.time i ∧ Clock123.walk (LM12.time i) (LM12.start i) = 44
```
'`LM12.clockFiber`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1]

```lean
LM12.lower150 {s : ℕ} (out : ℕ → ℕ → Fin s)
  (good :
    ∀ (x y h j : ℕ),
      x < 8192 → y < 8192 → 7 ≤ h → 7 ≤ j → Clock123.walk h x = Clock123.walk j y → out x h = out y j → x = y) :
  150 ≤ s
```
'`LM12.lower150`' depends on axioms: [propext, Classical.choice, Quot.sound, LM12.clockFiber._native.native_decide.ax_1_1]

```lean
LM12.noHalfCollision (p : ℕ) (h : ∀ (k : ℕ), k * p % 4 ≠ 2) : 4 ∣ p
```
'`LM12.noHalfCollision`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.cycleBudget {α : Type} [Fintype α] {m n s : ℕ} (cycles : Finset α) (period : α → ℕ)
  (separate : n ≤ ∑ i ∈ cycles, period i) (fit : ∑ i ∈ cycles, period i ≤ s) (tick : ∀ i ∈ cycles, m ∣ period i) :
  ∃ k, n ≤ m * k ∧ m * k ≤ s
```
'`LM12.cycleBudget`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.liftNineLower {s : ℕ} (out : Fin 150 → Fin 9 → Fin s)
  (recover : ∀ (i j : Fin 150) (a b : Fin 9), out i a = out j b → i = j ∧ a = b) : 1350 ≤ s
```
'`LM12.liftNineLower`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/ONE-034 123/ONE-035

```lean
LM12.undoHigh (h : ℕ) (u : ZMod 27) : 5 ^ h * LM12.high h u = u
```
'`LM12.undoHigh`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.highCycle (h : ℕ) (u : ZMod 27) : LM12.high (h + 18) u = LM12.high h u
```
'`LM12.highCycle`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.phaseHighCRT {a b : ℕ} (ha : a < 108) (hb : b < 108) (hp : a % 4 = b % 4) (hu : a % 27 = b % 27) : a = b
```
'`LM12.phaseHighCRT`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.liftCoordinates (h : ℕ) {u v : ZMod 27} {l m : ZMod 36} (hu : LM12.high h u = LM12.high h v)
  (hl : l + ↑h = m + ↑h) : u = v ∧ l = m
```
'`LM12.liftCoordinates`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.completeArchive {k x y h : ℕ} (hk : k < 3) (hx : x < 8192) (hy : y < 8192)
  (ph : k = 0 ∨ R123.phase x = R123.phase y) (endpt : R123.walk h x = R123.walk h y)
  (msg : (R123.run k x h).2 = (R123.run k y h).2) {u v : ZMod 27} {l m : ZMod 36} (hu : LM12.high h u = LM12.high h v)
  (hl : l + ↑h = m + ↑h) : x = y ∧ u = v ∧ l = m
```
'`LM12.completeArchive`' depends on axioms: [propext, Classical.choice, Quot.sound, R123.stableOK._native.native_decide.ax_1_1, R123.stepOK._native.native_decide.ax_1_1, R123.testOK._native.native_decide.ax_1_1]

```lean
LM12.freezeSeven (k x n : ℕ) (hk : k = 0 ∨ k = 2) : (R123.run k x (7 + n)).2 = (R123.run k x 7).2
```
'`LM12.freezeSeven`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.clockJoint {x y h j : ℕ} (hx : x < 8192) (hy : y < 8192) (b : Bool)
  (same : Clock123.combined b x h = Clock123.combined b y j) : x = y ∧ h % 4 = j % 4
```
'`LM12.clockJoint`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

```lean
LM12.extraNine (h j : ℕ) (h4 : h % 4 = j % 4) (h9 : h / 4 % 9 = j / 4 % 9) : h % 36 = j % 36
```
'`LM12.extraNine`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.clockLift {x y h j : ℕ} (hx : x < 8192) (hy : y < 8192) (b : Bool)
  (same : Clock123.combined b x h = Clock123.combined b y j) (h9 : h / 4 % 9 = j / 4 % 9) {u v : ZMod 27}
  {l m : ZMod 36} (hu : LM12.high h u = LM12.high j v) (hl : l + ↑h = m + ↑j) : x = y ∧ h % 36 = j % 36 ∧ u = v ∧ l = m
```
'`LM12.clockLift`' depends on axioms: [propext, Classical.choice, Quot.sound, Clock123.clockOK._native.native_decide.ax_1_1, Clock123.orbitOK._native.native_decide.ax_1_1, Clock123.stepOK._native.native_decide.ax_1_1]

### 123/FOUR-017 123/FOUR-018

```lean
LM12.momentInverse {n shift : ℕ} {q a b : Fin n → ℝ} (hq : Function.Injective q) (nz : ∀ (i : Fin n), q i ≠ 0)
  (h : ∀ (k : Fin n), ∑ i, a i * q i ^ (shift + ↑k) = ∑ i, b i * q i ^ (shift + ↑k)) : a = b
```
'`LM12.momentInverse`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-038

```lean
LM12.signedCertificate {ι : Type} [Fintype ι] (w gap : ι → ℝ) (hw : ∀ (i : ι), 0 < w i) (hg : ∀ (i : ι), 0 ≤ gap i) :
  ∑ i, w i * gap i = 0 ↔ ∀ (i : ι), gap i = 0
```
'`LM12.signedCertificate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.tangentGap {x y m : ℝ} (h : x < y) (h' : m < 0) : 0 < m * (x - y)
```
'`LM12.tangentGap`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-028

```lean
LM12.weightedRatio {ι : Type} [Fintype ι] (w x r : ι → ℝ) (hw : ∀ (i : ι), 0 ≤ w i)
  (h : ∀ (i j : ι), 0 ≤ (x i - x j) * (r i - r j)) :
  (∑ i, w i * x i) * ∑ i, w i * r i ≤ (∑ i, w i) * ∑ i, w i * x i * r i
```
'`LM12.weightedRatio`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/THREE-021

```lean
LM12.transcriptBudget {α : Type} [Fintype α] {k : ℕ} (code : α → Fin k → Bool) (ok : Function.Injective code) :
  Fintype.card α ≤ 2 ^ k
```
'`LM12.transcriptBudget`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM12.sixAndThree (k : ℕ) : (6 ≤ 2 ^ k ↔ 3 ≤ k) ∧ (3 ≤ 2 ^ k ↔ 2 ≤ k)
```
'`LM12.sixAndThree`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/ONE-030

```lean
LM12.clockRounding (s : ℕ) (n : 150 ≤ s) (d : 4 ∣ s) : 152 ≤ s
```
'`LM12.clockRounding`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/ONE-031

```lean
LM12.fullClockRounding (s : ℕ) (n : 1350 ≤ s) (d : 36 ∣ s) : 1368 ≤ s
```
'`LM12.fullClockRounding`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 123/TWO-024

```lean
LM12.hiddenSuffix {α β : Type} (J : α → ℕ) (clock : α → β) (encode : ℕ → β) (decode : β → ℕ) (good : α → Prop)
  (a : ∀ (x : α), good x → clock x = encode (J x)) (b : ∀ (x : α), good x → decode (clock x) = J x) {x y : α}
  (hx : good x) (hy : good y) : clock x = clock y ↔ J x = J y
```
'`LM12.hiddenSuffix`' does not depend on any axioms
