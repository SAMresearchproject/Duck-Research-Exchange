# DRX-000121 · Lean results

[Study](../SUMMARY.md) · [All 55 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 121/FOUR_Budget

```lean
Threshold.richLower (b m h : ℕ) (m0 : m = b) (h0 : b < h) : 2 * b + 1 ≤ m + h
```
'`Threshold.richLower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Threshold.tailMiss (b m h : ℕ) (a : m = b + 1) (c : h ≤ b) : 68 + 350 * (m + h) ≤ (2 * b + 1) * 350 + 68
```
'`Threshold.tailMiss`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Threshold.tailHit (b m h e : ℕ) (a : m ≤ b) (c : h + e = b + 1) (d : 1 ≤ b - m + e) :
  68 + 350 * (m + h) + (2 * (b - m) + 1) * (5 + 18 + 68) ≤ (2 * b + 1) * 350 + 68
```
'`Threshold.tailHit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Threshold.exactLast (b m h e : ℕ) (a : m ≤ b) (c : h + e = b + 1) (d : b - m + e = 0) :
  m = b ∧ e = 0 ∧ m + h = 2 * b + 1
```
'`Threshold.exactLast`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/FOUR_Depth

```lean
Depth.lower0 (L : ℕ) : Depth.envelope L ≤ 0 + 199 * L
```
'`Depth.lower0`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower1 (L : ℕ) : Depth.envelope L ≤ 995 + 141 * L
```
'`Depth.lower1`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower2 (L : ℕ) : Depth.envelope L ≤ 3582 + 120 * L
```
'`Depth.lower2`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower3 (L : ℕ) : Depth.envelope L ≤ 3533 + 120 * L
```
'`Depth.lower3`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower4 (L : ℕ) : Depth.envelope L ≤ 13532 + 101 * L
```
'`Depth.lower4`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower5 (L : ℕ) : Depth.envelope L ≤ 10583 + 101 * L
```
'`Depth.lower5`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower6 (L : ℕ) : Depth.envelope L ≤ 11742 + 101 * L
```
'`Depth.lower6`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower7 (L : ℕ) : Depth.envelope L ≤ 11693 + 101 * L
```
'`Depth.lower7`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower8 (L : ℕ) : Depth.envelope L ≤ 69650 + 91 * L
```
'`Depth.lower8`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower9 (L : ℕ) : Depth.envelope L ≤ 50345 + 91 * L
```
'`Depth.lower9`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower10 (L : ℕ) : Depth.envelope L ≤ 45582 + 91 * L
```
'`Depth.lower10`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower11 (L : ℕ) : Depth.envelope L ≤ 45533 + 91 * L
```
'`Depth.lower11`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower12 (L : ℕ) : Depth.envelope L ≤ 48882 + 91 * L
```
'`Depth.lower12`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower13 (L : ℕ) : Depth.envelope L ≤ 45933 + 91 * L
```
'`Depth.lower13`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower14 (L : ℕ) : Depth.envelope L ≤ 47092 + 91 * L
```
'`Depth.lower14`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Depth.lower15 (L : ℕ) : Depth.envelope L ≤ 47043 + 91 * L
```
'`Depth.lower15`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/FOUR_Lemma

```lean
SignFold.bounds (B t : ℤ) (b : 3 ≤ B) (lo : -2 ≤ t) (hi : 2 * t < 5 * B - 4) :
  0 ≤ SignFold.mag B t ∧
    SignFold.mag B t < B ∧
      (t = -SignFold.mag B t ∨
        t = SignFold.mag B t ∨ t = 2 * B - 1 - SignFold.mag B t ∨ t = 2 * B - 1 + SignFold.mag B t)
```
'`SignFold.bounds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
SignFold.splitSq (B L q e : ℤ) : L + B * (2 * q + e) - 2 = L + q + B * e - 2 + (2 * B - 1) * q
```
'`SignFold.splitSq`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
SignFold.unique (B x y : ℤ) (hx : 0 ≤ x ∧ x < B) (hy : 0 ≤ y ∧ y < B) (h : x = y ∨ x + y = 2 * B - 1) : x = y
```
'`SignFold.unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
SignFold.cover (B x : ℤ) (hx : 0 ≤ x ∧ x < 2 * B - 1) : ∃ y, 0 ≤ y ∧ y < B ∧ (x = y ∨ x + y = 2 * B - 1)
```
'`SignFold.cover`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/FOUR_Width

```lean
ImageWidth.localCount (q pairs size : ℕ) (u v : ℤ) (h : 8 * ↑pairs = ↑q - u - 4 - 2 - 2 * v)
  (h2 : 2 * (size + 1 + pairs) = q + 1) : 8 * ↑size = 3 * ↑q + 2 + u + 2 * v
```
'`ImageWidth.localCount`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
ImageWidth.density (q size : ℕ) (u v : ℤ) (h : 8 * ↑size = 3 * ↑q + 2 + u + 2 * v) (hu : u ≤ 1) (hv : v ≤ 1)
  (hq : 7 ≤ q) : 28 * size ≤ 13 * q
```
'`ImageWidth.density`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
ImageWidth.twoFactors (x y q r k total M : ℕ) (u : 28 * x ≤ 13 * q) (v : 28 * y ≤ 13 * r) (hc : total ≤ x * y * k)
  (hm : M = q * r * k) (hp : 0 < M) : 4 * total < M
```
'`ImageWidth.twoFactors`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
ImageWidth.primeCase (q size h : ℕ) (a : 8 * size = 3 * q + 3) (b : q + 1 = 8 * h) :
  size = 3 * h ∧ 2 * h < size ∧ size ≤ 4 * h
```
'`ImageWidth.primeCase`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/ONE_Cost

```lean
Chain.bound {D b n cost : ℕ} (p : Chain.Bill D b n cost) : cost ≤ (b + 1) * n + b * D
```
'`Chain.bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Chain.debit (r replies top correct : ℕ) (h : replies = r + top) (hc : correct ≤ top) (hf : replies ≤ correct + r) :
  correct = top ∧ replies = correct + r
```
'`Chain.debit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Chain.win (r replies top correct : ℕ) (hw : r < top) (hf : replies ≤ correct + r)
  (hd : correct ≠ top → correct + top ≤ replies) : correct = top
```
'`Chain.win`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/ONE_Hybrid

```lean
Hybrid.bound {r n c : ℕ} (h : Hybrid.Bill r n c) : (r = 0 → c ≤ 3 * n + 4) ∧ (r = 1 → c ≤ 2 * n + 3) ∧ (r = 2 → c = n)
```
'`Hybrid.bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Hybrid.lower (n l prior final : ℕ) (last : 1 ≤ l) (fits : l ≤ n) (h : 3 * (n - l) ≤ prior) (hf : 7 * l ≤ final) :
  3 * n + 4 ≤ prior + final
```
'`Hybrid.lower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Hybrid.capped (f e u v w z x y c : ℕ) (badA : u + w ≤ f) (badB : v + w ≤ f)
  (calls : c ≤ z + x + y + u * (e + 1) + v * (e + 1) + w * (2 * e + 1)) (disagreements : z + x + y ≤ 2 * e) :
  c + 1 ≤ 2 * f * (e + 1) + 2 * e + 1
```
'`Hybrid.capped`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/ONE_Lemma

```lean
Recovery.capacity (D : ℕ) (ls : List ℕ) (h : Recovery.Good D ls) : ls.sum + D ≤ 2 ^ ls.length * D
```
'`Recovery.capacity`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Recovery.attain (D k n : ℕ) (hd : 0 < D) (hl : k ≤ n) (hu : n + D ≤ 2 ^ k * D) :
  ∃ ls, Recovery.Good D ls ∧ ls.length = k ∧ ls.sum = n
```
'`Recovery.attain`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/ONE_Separation

```lean
Separation.spare {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y : LM09.Score I} (q : Q)
  (next : ∀ (a : A), T.Can b (B - T.price q) (LM09.Table.bump T.left q a x) (LM09.Table.bump T.right q a y)) (i : I)
  (hx : x i ≤ b) (hy : y i ≤ b) : b - x i ≤ B - T.price q
```
'`Separation.spare`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Separation.last {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y : LM09.Score I}
  (ok : T.Can b B x y) (alive : ∃ i, x i ≤ b ∧ y i ≤ b) {S : Type} (X Y : S → LM09.Score I) (V : S → ℕ)
  (step :
    ∀ (s : S) (q : Q),
      ∃ a t, X t = LM09.Table.bump T.left q a (X s) ∧ Y t = LM09.Table.bump T.right q a (Y s) ∧ V s ≤ T.price q + V t)
  (terminal : ∀ (s : S), LM09.Table.Done b (X s) (Y s) → ∀ (i : I), V s ≤ b - X s i) (s : S) (ex : x = X s)
  (ey : y = Y s) : V s ≤ B
```
'`Separation.last`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Separation.screens {J K Q : Type} [Fintype K] {T : LM09.Table (J × K) Q Bool} {b B a : ℕ} {d : LM09.Score J}
  (P : ℕ → LM09.Score J → ℕ)
  (endBound :
    ∀ (x : ℕ) (y : LM09.Score J) (z : LM09.Score K),
      LM09.Table.Done b (Separation.L { x := x, y := y, z := z }) (Separation.R { x := x, y := y, z := z }) →
        P x y ≤ ∑ k, z k + (b - x))
  (left : ∀ (i : J × K) (q : Q), T.left i q = false)
  (menu :
    ∀ (q : Q),
      (∃ f, (∀ (i : J × K), T.right i q = f i.2) ∧ (∑ k, if f k = true then 1 else 0) ≤ T.price q) ∨
        ∃ g,
          (∀ (i : J × K), T.right i q = g i.1) ∧
            ∀ (x : ℕ) (y : LM09.Score J),
              ∃ r, P x y ≤ T.price q + P (x + if false = r then 0 else 1) fun j => y j + if g j = r then 0 else 1)
  (ok : T.Can b B (fun x => a) fun i => d i.1) (live : ∃ i, a ≤ b ∧ d i.1 ≤ b) : P a d ≤ B
```
'`Separation.screens`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Separation.coverage {J K : Type} [Fintype K] (P : ℕ → LM09.Score J → ℕ) (b : ℕ)
  (gone : ∀ (x : ℕ) (y : LM09.Score J), b < x → P x y = 0)
  (stop : ∀ (x : ℕ) (y : LM09.Score J), x ≤ b → ∃ j, P x y ≤ Fintype.card K * (b + 1 - y j) + (b - x)) (x : ℕ)
  (y : LM09.Score J) (z : LM09.Score K)
  (h : LM09.Table.Done b (Separation.L { x := x, y := y, z := z }) (Separation.R { x := x, y := y, z := z })) :
  P x y ≤ ∑ k, z k + (b - x)
```
'`Separation.coverage`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/THREE_Residual

```lean
MP.fixed {I Q : Type} (T : LM09.Table I Q Bool) {b B : ℕ} {x y : LM09.Score I}
  (zero : ∀ (i : I) (q : Q), T.left i q = false) (qs : List Q) (pay : MP.bill T qs ≤ B)
  (sep : ∀ (i : I), 2 * b + 1 ≤ x i + y i + MP.hits T i qs) : T.Can b B x y
```
'`MP.fixed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
MP.extract {I Q : Type} (T : LM09.Table I Q Bool) {b B : ℕ} {x y : LM09.Score I}
  (zero : ∀ (i : I) (q : Q), T.left i q = false) (z : I)
  (common : ∀ (q : Q), T.right z q = true → ∀ (i : I), T.right i q = true) (ok : T.Can b B x y)
  (same : ∀ (i : I), x i = x z) (live : x z ≤ b) (anchor : x z < b → y z ≤ b) :
  ∃ qs, MP.bill T qs ≤ B ∧ ∀ (i : I), 2 * b + 1 ≤ x i + y i + MP.hits T i qs
```
'`MP.extract`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
MP.priceSum {I Q : Type} (T : LM09.Table I Q Bool) (rows : Finset I) (w : I → ℕ) (qs : List Q)
  (upper : ∀ q ∈ qs, (∑ i ∈ rows, w i * if T.right i q = true then 1 else 0) ≤ T.price q) :
  ∑ i ∈ rows, w i * MP.hits T i qs ≤ MP.bill T qs
```
'`MP.priceSum`' depends on axioms: [propext, Quot.sound]

```lean
MP.tightSum {I Q : Type} (T : LM09.Table I Q Bool) (rows : Finset I) (w : I → ℕ) (qs : List Q)
  (tight : ∀ q ∈ qs, (∑ i ∈ rows, w i * if T.right i q = true then 1 else 0) = T.price q) :
  ∑ i ∈ rows, w i * MP.hits T i qs = MP.bill T qs
```
'`MP.tightSum`' depends on axioms: [propext, Quot.sound]

```lean
MP.extras {I Q : Type} (T : LM09.Table I Q Bool) (i : I) (qs : List Q) (q : Q) (n : ℕ)
  (full : ∀ (a : I), T.right a q = true) :
  MP.hits T i (qs ++ List.replicate n q) = MP.hits T i qs + n ∧
    MP.bill T (qs ++ List.replicate n q) = MP.bill T qs + n * T.price q
```
'`MP.extras`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
MP.cleanPrice {I Q : Type} (T : LM09.Table I Q Bool) (b h : ℕ) (hb : h ≤ b) (y : LM09.Score I)
  (zero : ∀ (i : I) (q : Q), T.left i q = false) (z : I)
  (common : ∀ (q : Q), T.right z q = true → ∀ (i : I), T.right i q = true) (q : Q)
  (full : ∀ (i : I), T.right i q = true) (pos : List Q) (rows : Finset I) (w : I → ℕ)
  (consistent : ∀ (i : I), h ≤ y i + MP.hits T i pos) (anchor : y z ≤ b) (rowEq : ∀ i ∈ rows, h = y i + MP.hits T i pos)
  (upper : ∀ (r : Q), (∑ i ∈ rows, w i * if T.right i r = true then 1 else 0) ≤ T.price r)
  (tight : ∀ r ∈ q :: pos, (∑ i ∈ rows, w i * if T.right i r = true then 1 else 0) = T.price r) (B : ℕ) :
  T.Can b B (fun x => h) y ↔ MP.bill T pos + (2 * b + 1 - 2 * h) * T.price q ≤ B
```
'`MP.cleanPrice`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/TWO_Lemma

```lean
Endpoint.twoRoots {R : Type} [CommRing R] [IsDomain R] (p k : ℕ) (hk : 2 * k = p + 1) (hm : 2 ^ p = 1) (x : R) :
  x ^ 2 - 2 = 0 ↔ x = 2 ^ k ∨ x = -2 ^ k
```
'`Endpoint.twoRoots`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/EndpointFull

```lean
Endpoint121.shortcut (p : ℕ) (h : 3 ≤ p) (odd : Odd p) :
  Nat.Prime (mersenne p) ↔
    LucasLehmer.sZMod p (p - 3) = 2 ^ ((p + 1) / 2) ∨ LucasLehmer.sZMod p (p - 3) = -2 ^ ((p + 1) / 2)
```
'`Endpoint121.shortcut`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 121/Checkpoint121

```lean
Checkpoint121.peak_le {xs : List ℕ} (pos : ∀ j ∈ xs, 0 < j) (D : ℕ) : Checkpoint121.peak xs ≤ D ↔ Recovery.Good D xs
```
'`Checkpoint121.peak_le`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Checkpoint121.clean (xs : List ℕ) (b : ℕ) : Checkpoint121.Charge xs b ((b + 1) * xs.sum)
```
'`Checkpoint121.clean`' depends on axioms: [propext]

```lean
Checkpoint121.worst (xs : List ℕ) (b : ℕ) : Checkpoint121.Charge xs b ((b + 1) * xs.sum + b * Checkpoint121.peak xs)
```
'`Checkpoint121.worst`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Checkpoint121.upper {xs : List ℕ} {b cost D : ℕ} (c : Checkpoint121.Charge xs b cost) (g : Recovery.Good D xs) :
  cost ≤ (b + 1) * xs.sum + b * D
```
'`Checkpoint121.upper`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Checkpoint121.minimax (n k b D : ℕ) (hk : 0 < k) (hn : k ≤ n) (cap : n + D ≤ 2 ^ k * D)
  (tight : ∀ d < D, 2 ^ k * d < n + d) : IsLeast {W | Checkpoint121.feasible n k b W} ((b + 1) * n + b * D)
```
'`Checkpoint121.minimax`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Checkpoint121.exactPrice (n k b : ℕ) (hk : 0 < k) (hn : k ≤ n) :
  IsLeast {W | Checkpoint121.feasible n k b W} ((b + 1) * n + b * ((n - 1) / (2 ^ k - 1) + 1))
```
'`Checkpoint121.exactPrice`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Checkpoint121.unitGap (n k b : ℕ) (hk : 0 < k) (hn : k ≤ n) (fits : n < 2 ^ k) :
  IsLeast {W | Checkpoint121.feasible n k b W} ((b + 1) * n + b)
```
'`Checkpoint121.unitGap`' depends on axioms: [propext, Classical.choice, Quot.sound]
