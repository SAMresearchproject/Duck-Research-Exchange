# DRX-000120 · Lean results

[Study](../SUMMARY.md) · [All 58 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 120/THREE-122

```lean
RunBound.check0 : RunBound.check 0 = true
```
'`RunBound.check0`' depends on axioms: [propext, Classical.choice]

```lean
RunBound.check1 : RunBound.check 1 = true
```
'`RunBound.check1`' depends on axioms: [propext, Classical.choice]

```lean
RunBound.check2 : RunBound.check 2 = true
```
'`RunBound.check2`' depends on axioms: [propext, Classical.choice]

```lean
RunBound.check3 : RunBound.check 3 = true
```
'`RunBound.check3`' depends on axioms: [propext, Classical.choice]

```lean
RunBound.start : ((List.range 4).all fun s => RunBound.bound s 0 == 0) = true
```
'`RunBound.start`' does not depend on any axioms

```lean
RunBound.cert (s b x : ℕ) (hs : s < 1024) (hb : b < 4) (hx : x < 4) : RunBound.safe s b x = true
```
'`RunBound.cert`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RunBound.pushAdd (bc : ℕ × ℕ) (x d : ℕ) :
  RunBound.push (bc.1, bc.2 + d) x = ((RunBound.push bc x).1, (RunBound.push bc x).2 + d)
```
'`RunBound.pushAdd`' depends on axioms: [propext]

```lean
RunBound.updateAdd (s b c x d : ℕ) :
  RunBound.update s b (c + d) x = ((RunBound.update s b c x).1, (RunBound.update s b c x).2 + d)
```
'`RunBound.updateAdd`' depends on axioms: [propext, Classical.choice]

```lean
RunBound.invariant (s b c x : ℕ) (hs : s < 1024) (hb : b < 4) (hx : x < 4) (hne : ¬(s = 0 ∧ x = 0))
  (hc : RunBound.bound s b ≤ c) (hc4 : c ≤ 4) (hu : (RunBound.update s b c x).2 ≤ 4) :
  (4 * s + x) % 1024 % 256 ≠ 0 ∧
    (RunBound.update s b c x).1 < 4 ∧
      RunBound.bound ((4 * s + x) % 1024) (RunBound.update s b c x).1 ≤ (RunBound.update s b c x).2
```
'`RunBound.invariant`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RunBound.noExit (xs : List ℕ) (s b c : ℕ) (hs : s < 1024) (hb : b < 4) (hc : RunBound.bound s b ≤ c) (hc4 : c ≤ 4) :
  ¬RunBound.cheapExit s b c xs
```
'`RunBound.noExit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
RunBound.fromFirst (s : ℕ) (hs : s < 4) (xs : List ℕ) : ¬RunBound.cheapExit s 0 0 xs
```
'`RunBound.fromFirst`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/TWO-019

```lean
Observer.subheight {I A : Type} (k : Bool → Observer.Tree I A) (a : Bool) :
  Observer.height (k a) ≤ max (Observer.height (k false)) (Observer.height (k true))
```
'`Observer.subheight`' depends on axioms: [propext]

```lean
Observer.mono {I A : Type} {f : Observer.X I → A} {v w : Observer.X I → ℕ} {T : Observer.Tree I A}
  (g : Observer.Good f v T) (h : ∀ (x : Observer.X I), w x ≤ v x) : Observer.Good f w T
```
'`Observer.mono`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.truthful {I A : Type} {f : Observer.X I → A} {v : Observer.X I → ℕ} {T : Observer.Tree I A}
  (g : Observer.Good f v T) (x : Observer.X I) (hx : 0 < v x) : Observer.value x T = f x
```
'`Observer.truthful`' depends on axioms: [propext]

```lean
Observer.force {I A : Type} {f : Observer.X I → A} (b : ℕ) (T : Observer.Tree I A)
  (g : Observer.Good f (fun x => b + 1) T) :
  ∃ U, Observer.height U ≤ Observer.height T - b ∧ ∀ (x : Observer.X I), Observer.value x U = f x
```
'`Observer.force`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.chainVal {I A : Type} [DecidableEq I] (i : I) (a : Bool) (K : A → Observer.Tree I A) (T : Observer.Tree I A)
  (x : Observer.X I) :
  Observer.value x (Observer.chain i a K T) = Observer.value x (K (Observer.value (Observer.put x i a) T))
```
'`Observer.chainVal`' depends on axioms: [propext]

```lean
Observer.chainH {I A : Type} [DecidableEq I] (i : I) (a : Bool) (K : A → Observer.Tree I A) (T : Observer.Tree I A)
  (m : ℕ) (h : ∀ (z : A), Observer.height (K z) ≤ m) : Observer.height (Observer.chain i a K T) ≤ Observer.height T + m
```
'`Observer.chainH`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.chainM {I A : Type} [DecidableEq I] (i : I) (a : Bool) (K : A → Observer.Tree I A) (T : Observer.Tree I A)
  (x y : Observer.X I) (e : ∀ (j : I), j ≠ i → x j = y j)
  (h : Observer.meetPath x y (K (Observer.value (Observer.put x i a) T))) :
  Observer.meetPath x y (Observer.chain i a K T)
```
'`Observer.chainM`' depends on axioms: [propext]

```lean
Observer.chooseH {I A : Type} [DecidableEq A] (i : I) (u v : A) : Observer.height (Observer.choose i u v) ≤ 1
```
'`Observer.chooseH`' depends on axioms: [propext]

```lean
Observer.chooseV {I A : Type} [DecidableEq A] (i : I) (u v : A) (x : Observer.X I) :
  Observer.value x (Observer.choose i u v) = if x i = true then v else u
```
'`Observer.chooseV`' depends on axioms: [propext]

```lean
Observer.defer {I A : Type} [DecidableEq I] [DecidableEq A] (i : I) (x y : Observer.X I) (ex : x i = false)
  (ey : y i = true) (e : ∀ (j : I), j ≠ i → x j = y j) (T : Observer.Tree I A)
  (h : Observer.value x T = Observer.value y T) :
  ∃ U,
    Observer.height U ≤ 2 * Observer.height T - 1 ∧
      (∀ (z : Observer.X I), Observer.value z U = Observer.value z T) ∧ Observer.meetPath x y U
```
'`Observer.defer`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.clean {I A : Type} {T : Observer.Tree I A} {v : Observer.X I → ℕ} {f : Observer.X I → A}
  (g : ∀ (x : Observer.X I), 0 < v x → Observer.value x T = f x) (h : ∀ (x : Observer.X I), v x ≤ 1) :
  Observer.Good f v T
```
'`Observer.clean`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.cleanSame {I A : Type} {x y : Observer.X I} {T : Observer.Tree I A} (g : Observer.meetPath x y T) :
  Observer.Same x y 1 1 T
```
'`Observer.cleanSame`' depends on axioms: [propext]

```lean
Observer.tieH {I A : Type} (i : I) (R U : Observer.Tree I A) (n : ℕ) :
  Observer.height (Observer.tie i R U n) ≤ 2 * n + max (Observer.height R) (Observer.height U)
```
'`Observer.tieH`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.tieG {I A : Type} (i : I) (R U : Observer.Tree I A) (n : ℕ) (f : Observer.X I → A)
  (g : Observer.Good f (fun x => n + 1) R) (h : Observer.Good f (fun x => 1) U) :
  Observer.Good f (fun x => n + 1) (Observer.tie i R U n)
```
'`Observer.tieG`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.tieS {I A : Type} (i : I) (R U : Observer.Tree I A) (n : ℕ) (x y : Observer.X I)
  (g : Observer.Same x y 1 1 U) : Observer.Same x y (n + 1) (n + 1) (Observer.tie i R U n)
```
'`Observer.tieS`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.distinct {I A : Type} {f : Observer.X I → A} {T : Observer.Tree I A} {v : Observer.X I → ℕ}
  (x y : Observer.X I) (e : f x ≠ f y) (g : Observer.Good f v T) (hx : 0 < v x) (hy : 0 < v y) :
  v x + v y ≤ Observer.height T + 1
```
'`Observer.distinct`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Observer.preserveEdge {I A : Type} [DecidableEq I] [DecidableEq A] (b : ℕ) (i : I) (x y : Observer.X I)
  (ex : x i = false) (ey : y i = true) (e : ∀ (j : I), j ≠ i → x j = y j) {f : Observer.X I → A} (h : f x = f y)
  (u v : Observer.X I) (ne : f u ≠ f v) (T : Observer.Tree I A) (g : Observer.Good f (fun x => b + 1) T) :
  ∃ U,
    Observer.height U ≤ 2 * Observer.height T - 1 ∧
      Observer.Good f (fun x => b + 1) U ∧ Observer.Same x y (b + 1) (b + 1) U
```
'`Observer.preserveEdge`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/TWO-048

```lean
WeightedObservation.savedReply {X I A : Type} [DecidableEq A] {read : I → X → A} {r : X → ℕ} {x y : X} (i : I)
  (hx : 0 < r x) (hy : 0 < r y) (hs : 3 ≤ r x + r y) :
  ∃ a,
    0 < WeightedObservation.update read r i a x ∧
      0 < WeightedObservation.update read r i a y ∧
        r x + r y ≤ WeightedObservation.update read r i a x + WeightedObservation.update read r i a y + 1
```
'`WeightedObservation.savedReply`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
WeightedObservation.pairCost {X I A Y : Type} [DecidableEq A] {read : I → X → A} {goal : X → Y} {cost : I → ℕ}
  {r : X → ℕ} {B m : ℕ} (h : WeightedObservation.Plan read goal cost r B) (floorCost : ∀ (i : I), m ≤ cost i) {x y : X}
  (op : goal x ≠ goal y) (hx : 0 < r x) (hy : 0 < r y) : m * (r x + r y - 1) ≤ B
```
'`WeightedObservation.pairCost`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
WeightedObservation.pairPrune {X I A Y : Type} [DecidableEq A] {read : I → X → A} {goal : X → Y} {cost : I → ℕ}
  {r s : X → ℕ} {B m D : ℕ} [Nonempty Y] (h : WeightedObservation.Plan read goal cost r B)
  (floorCost : ∀ (i : I), m ≤ cost i) (le : ∀ (x : X), s x ≤ r x)
  (drop : ∀ (x y : X), goal x ≠ goal y → 0 < s x → 0 < s y → D + s x + s y ≤ r x + r y) :
  WeightedObservation.Plan read goal cost s (B - m * D)
```
'`WeightedObservation.pairPrune`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/TWO-035

```lean
LM09.truncate {I Q A : Type} {p : Q → ℕ} {d : Q → A → LM09.Score I} {x : LM09.Score I} (n m : ℕ) (h : n ≤ m)
  (s : LM09.Safe p d m x) : LM09.Safe p d n x
```
'`LM09.truncate`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.liftScore {I Q A : Type} {p : Q → ℕ} {d : Q → A → LM09.Score I} {x : LM09.Score I} (n : ℕ) (s : LM09.Safe p d n x)
  {z : LM09.Score I} (h : x ≤ z) : LM09.Safe p d n z
```
'`LM09.liftScore`' does not depend on any axioms

```lean
LM09.persistentMove {I Q A : Type} {p : Q → ℕ} {d : Q → A → LM09.Score I} {x : LM09.Score I} [Finite Q]
  (w : LM09.Wins p d x) : ∃ q, ∀ (a : A), ∃ y, (∀ (i : I), y i + p q ≤ x i + d q a i) ∧ LM09.Wins p d y
```
'`LM09.persistentMove`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.finiteController {I Q A : Type} {p : Q → ℕ} {d : Q → A → LM09.Score I} {x : LM09.Score I} [Finite I] [Finite Q]
  (w : LM09.Wins p d x) : Nonempty (LM09.Controller p d x)
```
'`LM09.finiteController`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120R/R-THREE-147

```lean
LM09.Table.pairFloor {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y : LM09.Score I}
  (ok : T.Can b B x y) (i : I) (u : x i ≤ b) (v : y i ≤ b) : T.c * (2 * b + 1) ≤ B + T.c * (x i + y i)
```
'`LM09.Table.pairFloor`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.safePrefix {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y : LM09.Score I}
  (ok : T.Can b B x y) [Nonempty I] (n : ℕ) (live : ∀ (i : I), x i + n ≤ b ∧ y i + n ≤ b) (s : LM09.Score I)
  (eq : ∀ (i : I), T.c * (2 * b + 1) + s i = B + T.c * (x i + y i)) : LM09.Safe T.price T.gain n s
```
'`LM09.Table.safePrefix`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.followController {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y s : LM09.Score I}
  (P : LM09.Controller T.price T.gain s) (t : P.S)
  (inv : ∀ (i : I), T.c * (2 * b + 1) + P.value t i ≤ B + T.c * (x i + y i)) : LM09.Table.Follows P b t B x y
```
'`LM09.Table.followController`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.useController {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {b B : ℕ} {x y s : LM09.Score I}
  (P : LM09.Controller T.price T.gain s) (t : P.S)
  (inv : ∀ (i : I), T.c * (2 * b + 1) + P.value t i ≤ B + T.c * (x i + y i)) : T.Can b B x y
```
'`LM09.Table.useController`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.uniformPolicy {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} {k : ℕ}
  (P : LM09.Controller T.price T.gain fun x => k) (b : ℕ) : LM09.Table.Follows P b P.start (T.c * (2 * b + 1) + k) 0 0
```
'`LM09.Table.uniformPolicy`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/FOUR-024

```lean
LM09.Table.changeMass {Q A : Type} [Fintype Q] [DecidableEq Q] (u : Q → ℕ) (a : Q → A) (w : Q → A → ℕ) (q : Q) (v : A)
  (n : ℕ) :
  LM09.Table.mass (LM09.Table.put u q n) (Function.update a q v) w + u q * w q (a q) = LM09.Table.mass u a w + n * w q v
```
'`LM09.Table.changeMass`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.spend {I Q A : Type} [DecidableEq A] [Fintype Q] [DecidableEq Q] {t : ℕ} {u : Q → ℕ} {a : Q → A}
  {f : I → Q → A} {X x : LM09.Score I} (h : LM09.Table.Track t u a f X x) (q : Q) (n : ℕ) (e : u q = n + 1) :
  LM09.Table.Track t (LM09.Table.put u q n) (Function.update a q (a q)) f (LM09.Table.bump f q (a q) X) x
```
'`LM09.Table.spend`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.buy {I Q A : Type} [DecidableEq A] [Fintype Q] [DecidableEq Q] {t : ℕ} {u : Q → ℕ} {a : Q → A}
  {f : I → Q → A} {X x : LM09.Score I} (h : LM09.Table.Track t.succ u a f X x) (q : Q) (v : A) (e : u q = 0) :
  LM09.Table.Track t.succ (LM09.Table.put u q t) (Function.update a q v) f (LM09.Table.bump f q v X)
    (LM09.Table.bump f q v x)
```
'`LM09.Table.buy`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.downward {I Q A : Type} [DecidableEq A] [Fintype Q] [DecidableEq Q] {T : LM09.Table I Q A} {b t V B : ℕ}
  {X Y x y : LM09.Score I} (ok : T.Can (t.succ * b) V X Y) (u : Q → ℕ) (a : Q → A) (cap : ∀ (j : Q), u j ≤ t)
  (fund : V + t * ∑ j, T.price j ≤ t.succ * B + LM09.Table.mass u a fun j x => T.price j)
  (l : LM09.Table.Track t.succ u a T.left X x) (r : LM09.Table.Track t.succ u a T.right Y y) : T.Can b B x y
```
'`LM09.Table.downward`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120R2/R2-FOUR-001

```lean
LM09.Table.scaledWitness {I Q A : Type} {T : LM09.Table I Q A} (C : ℕ → ℕ)
  (rate : Filter.Tendsto (fun n => ↑(C n) / ↑n) Filter.atTop (nhds (2 * ↑T.c))) (b : ℕ) (hb : 0 < b) :
  ∃ t, C (t.succ * b) ≤ t.succ * T.base b
```
'`LM09.Table.scaledWitness`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.bounded {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} [Fintype Q] [Nonempty A] (C : ℕ → ℕ)
  (ok : ∀ (b : ℕ), T.Solves b (C b)) (rate : Filter.Tendsto (fun n => ↑(C n) / ↑n) Filter.atTop (nhds (2 * ↑T.c)))
  (b : ℕ) (hb : 0 < b) : T.Solves b (T.base b + ∑ j, T.price j)
```
'`LM09.Table.bounded`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.starts {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} [Nonempty I] {b k : ℕ}
  (h : T.Solves b (T.base b + k)) : LM09.Safe T.price T.gain b fun x => k
```
'`LM09.Table.starts`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.optimal {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} [Nonempty I] [Finite I] [Finite Q] (bound : ℕ)
  (h : ∀ (b : ℕ), 0 < b → T.Solves b (T.base b + bound)) :
  ∃ k N,
    Nonempty (LM09.Controller T.price T.gain fun x => k) ∧
      (∀ (b : ℕ), T.Solves b (T.base b + k)) ∧ ∀ b ≥ N, ∀ (B : ℕ), T.Solves b B → T.base b + k ≤ B
```
'`LM09.Table.optimal`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.Table.critical {I Q A : Type} [DecidableEq A] {T : LM09.Table I Q A} [Nonempty I] [Finite I] [Fintype Q]
  [Nonempty A] (C : ℕ → ℕ) (ok : ∀ (b : ℕ), T.Solves b (C b)) (least : ∀ (b B : ℕ), T.Solves b B → C b ≤ B)
  (rate : Filter.Tendsto (fun n => ↑(C n) / ↑n) Filter.atTop (nhds (2 * ↑T.c))) :
  ∃ k N, Nonempty (LM09.Controller T.price T.gain fun x => k) ∧ ∀ b ≥ N, C b = 2 * T.c * b + (T.c + k)
```
'`LM09.Table.critical`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/TWO-001,012

```lean
LM09.transcript {I A : Type} [Fintype I] [DecidableEq I] {f : Observer.X I → A} {x y : Observer.X I}
  {v : Observer.X I → ℕ} {T : Observer.Tree I A} (g : Observer.Good f v T) (h : Observer.Same x y (v x) (v y) T) :
  ∃ w, LM09.total w x < v x ∧ LM09.total w y < v y ∧ ∀ (z : Observer.X I), LM09.total w z < v z → f z = f x
```
'`LM09.transcript`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.connected {I A D : Type} [Fintype I] [DecidableEq I] {f : Observer.X I → A} {d : Observer.X I → D}
  (h : LM09.EdgeRule f d) (w : I → Bool → ℕ) (b : ℕ) (x : Observer.X I) (hx : LM09.total w x ≤ b)
  (mono : ∀ (z : Observer.X I), LM09.total w z ≤ b → f z = f x) (y : Observer.X I) (hy : LM09.total w y ≤ b) : d x = d y
```
'`LM09.connected`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.unavoidable {I A D : Type} [Fintype I] [DecidableEq I] {f : Observer.X I → A} (d : Observer.X I → D) (b : ℕ)
  (u v : Observer.X I) (ne : f u ≠ f v) (T : Observer.Tree I A) (g : Observer.Good f (fun x => b + 1) T) :
  LM09.Forced f d b (2 * Observer.height T - 1) ↔ LM09.EdgeRule f d
```
'`LM09.unavoidable`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/THREE-008

```lean
LM09.tagUnique {n : ℕ} : Function.Injective LM09.word
```
'`LM09.tagUnique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.outside {n : ℕ} (x : LM09.Tagged n) (i : Fin (n + 1)) (h : i ∉ LM09.marks x) : ↑(LM09.word x i) < 2
```
'`LM09.outside`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.fourLower {n : ℕ} {D : Type} [Fintype D] (msg : LM09.Word (n + 1) → D)
  (separate : ∀ (x y : LM09.Word (n + 1)), LM09.SparsePair x y → msg x = msg y → x = y) :
  2 ^ (n + 1) + (n + 1) * 2 ^ n ≤ Fintype.card D
```
'`LM09.fourLower`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 120/ONE-021,022

```lean
LM09.resonance (c b S k : ℕ) (hc : 0 < c) : LM09.advance (2 * c) c b S k = min (b - S / c) (k + (1 + S / (2 * c)))
```
'`LM09.resonance`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.rounds (c b S r : ℕ) (hc : 0 < c) : (LM09.advance (2 * c) c b S)^[r] 0 = min (b - S / c) (r * (1 + S / (2 * c)))
```
'`LM09.rounds`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM09.feedback (c b S r : ℕ) (hc : 0 < c) :
  (LM09.advance (2 * c) c b S)^[r] 0 = b - S / c ↔ b ≤ S / c + r * (1 + S / (2 * c))
```
'`LM09.feedback`' depends on axioms: [propext, Classical.choice, Quot.sound]
