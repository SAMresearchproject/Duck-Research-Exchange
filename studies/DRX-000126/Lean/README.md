# DRX-000126 · Lean results

[Study](../SUMMARY.md) · [All 34 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 126R/FOUR reviewing TWO-003/005/006

```lean
LM14.Consensus.one {R : Type} (r : R) (f : R → Bool) (x : R) :
  LM14.Consensus.agrees (LM14.Consensus.lesson r) f x ↔ f r = true ∧ r = x
```
'`LM14.Consensus.one`' depends on axioms: [propext]

```lean
LM14.Consensus.zero {R : Type} (f : R → Bool) (x : R) : ¬LM14.Consensus.agrees (fun x => True) f x
```
'`LM14.Consensus.zero`' depends on axioms: [propext]

```lean
LM14.Consensus.hidden {R : Type} (r u : R) (hne : u ≠ r) (g : R → Bool) (h : g u = false) (k : g r = true) :
  ¬LM14.Consensus.agrees (fun p => LM14.Consensus.pick g p = some r) (fun x => true) r
```
'`LM14.Consensus.hidden`' depends on axioms: [propext]

### 126R/THREE reviewing ONE-005/007

```lean
LM14.Diagnostic.distinguish (x y : LM14.Diagnostic.Label) (h : LM14.Diagnostic.probe x = LM14.Diagnostic.probe y) :
  x = y
```
'`LM14.Diagnostic.distinguish`' does not depend on any axioms

```lean
LM14.Diagnostic.collision (p d e : Bool) :
  LM14.Diagnostic.action p d e LM14.Diagnostic.Label.pair = LM14.Diagnostic.action p d e LM14.Diagnostic.Label.clarify ∨
    LM14.Diagnostic.action p d e LM14.Diagnostic.Label.pair = LM14.Diagnostic.action p d e LM14.Diagnostic.Label.loss
```
'`LM14.Diagnostic.collision`' does not depend on any axioms

```lean
LM14.Diagnostic.need_both (p d e q f g : Bool)
  (hp :
    (LM14.Diagnostic.action p d e LM14.Diagnostic.Label.pair, LM14.Diagnostic.action q f g LM14.Diagnostic.Label.pair) ≠
      (LM14.Diagnostic.action p d e LM14.Diagnostic.Label.clarify,
        LM14.Diagnostic.action q f g LM14.Diagnostic.Label.clarify))
  (hl :
    (LM14.Diagnostic.action p d e LM14.Diagnostic.Label.pair, LM14.Diagnostic.action q f g LM14.Diagnostic.Label.pair) ≠
      (LM14.Diagnostic.action p d e LM14.Diagnostic.Label.loss,
        LM14.Diagnostic.action q f g LM14.Diagnostic.Label.loss)) :
  (p && !q && (f || g) || q && !p && (d || e)) = true
```
'`LM14.Diagnostic.need_both`' does not depend on any axioms

```lean
LM14.Diagnostic.trace_distinguish (x y : LM14.Diagnostic.Label)
  (h : LM14.Diagnostic.trace7 x = LM14.Diagnostic.trace7 y) : x = y
```
'`LM14.Diagnostic.trace_distinguish`' depends on axioms: [propext, Classical.choice]

### 126R/ONE reviewing FOUR-002/004/006

```lean
LM14.Fiber.interval (n v s y : ℕ) (hs : s ≤ v) (hv : v ≤ n) (p q : Bool) :
  LM14.Fiber.possible n v s p q y ↔
    if (p && q) = true then y = v - s else y ≤ if p = true then v else if q = true then n - s else n
```
'`LM14.Fiber.interval`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM14.Fiber.preserve (p q : Bool) (hp : ¬(p = true ∧ q = true)) (m v s : ℕ) (hs : s ≤ v) (hv : v ≤ m) :
  LM14.Fiber.collapse q v s ≤ m ∧
    (p = true → LM14.Fiber.collapse q v s = v) ∧ (q = true → LM14.Fiber.collapse q v s = s)
```
'`LM14.Fiber.preserve`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM14.Fiber.slice_injective (q : Bool) (v s a b : ℕ) (hs : s ≤ v) (hb : b ≤ a) (hy : v - s = a - b)
  (he : LM14.Fiber.collapse q v s = LM14.Fiber.collapse q a b) : v = a ∧ s = b
```
'`LM14.Fiber.slice_injective`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 126R/TWO reviewing THREE-002/005/006

```lean
LM14.Erasure.fourSolutions : LM14.Erasure.solutions true = [(1, 0, -1, 1)]
```
'`LM14.Erasure.fourSolutions`' does not depend on any axioms

```lean
LM14.Erasure.threeSolutions : LM14.Erasure.solutions false = [(1, 0, -1, -1)]
```
'`LM14.Erasure.threeSolutions`' does not depend on any axioms

```lean
LM14.Erasure.fourCounts : LM14.Erasure.counts true = [0, 1, 4, 76]
```
'`LM14.Erasure.fourCounts`' does not depend on any axioms

```lean
LM14.Erasure.threeCounts : LM14.Erasure.counts false = [0, 1, 4, 76]
```
'`LM14.Erasure.threeCounts`' does not depend on any axioms

```lean
LM14.Erasure.noDecoder : ¬∃ f, ∀ (m : Bool), f (LM14.Erasure.counts m) = LM14.Erasure.solutions m
```
'`LM14.Erasure.noDecoder`' does not depend on any axioms

### 126R/FOUR reviewing TWO-003/005/006

```lean
LM14.consensus_iff {P M R : Type} (ok : P → Prop) (eval : P → M → Option R) (t : P) (S : Set M) (m : M) {x : R}
  (h : eval t m = some x) :
  LM14.agreesOn ok eval t S m x ↔ ∀ (p : P), ok p → eval p m ≠ eval t m → ∃ s ∈ S, eval p s ≠ eval t s
```
'`LM14.consensus_iff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM14.none_blocks {P M R : Type} (ok : P → Prop) (eval : P → M → Option R) (t : P) (S : Set M) (m : M) (ht : ok t)
  (h : eval t m = none) (x : R) : ¬LM14.agreesOn ok eval t S m x
```
'`LM14.none_blocks`' depends on axioms: [propext]

```lean
LM14.coverage_mono {P M R : Type} (ok : P → Prop) (eval : P → M → Option R) (t : P) (S : Set M) (m : M) {T : Set M}
  (sub : S ⊆ T) (x : R) (h : LM14.agreesOn ok eval t S m x) : LM14.agreesOn ok eval t T m x
```
'`LM14.coverage_mono`' does not depend on any axioms

### 126R/THREE reviewing ONE-005/007

```lean
LM14.erase_unseen {R : Type} [DecidableEq R] (f : R → Bool) (r : R) (p : List R)
  (h : LM14.Consensus.pick f p ≠ some r) : LM14.Consensus.pick f (p.erase r) = LM14.Consensus.pick f p
```
'`LM14.erase_unseen`' depends on axioms: [propext]

```lean
LM14.append_hidden {R : Type} (f : R → Bool) (p q : List R) (h : LM14.Consensus.pick f p ≠ none) :
  LM14.Consensus.pick f (p ++ q) = LM14.Consensus.pick f p
```
'`LM14.append_hidden`' depends on axioms: [propext]

```lean
LM14.trace_stable {R : Type} (ask : List (Option R) → R → Bool) (p q : List R) (n : ℕ) (hist : List (Option R))
  (h :
    ∀ (f : R → Bool),
      LM14.Consensus.pick f p ∈ LM14.trace ask p n hist → LM14.Consensus.pick f q = LM14.Consensus.pick f p) :
  LM14.trace ask q n hist = LM14.trace ask p n hist
```
'`LM14.trace_stable`' depends on axioms: [propext]

```lean
LM14.erase_trace {R : Type} [DecidableEq R] (ask : List (Option R) → R → Bool) (p : List R) (n : ℕ) (r : R)
  (h : some r ∉ LM14.trace ask p n []) : LM14.trace ask (p.erase r) n [] = LM14.trace ask p n []
```
'`LM14.erase_trace`' depends on axioms: [propext]

```lean
LM14.append_trace {R : Type} (ask : List (Option R) → R → Bool) (p q : List R) (n : ℕ)
  (h : none ∉ LM14.trace ask p n []) : LM14.trace ask (p ++ q) n [] = LM14.trace ask p n []
```
'`LM14.append_trace`' depends on axioms: [propext]

### 126R/ONE reviewing FOUR-002/004/006

```lean
LM14.zero_modal {Y : Type} [DecidableEq Y] (D : Finset LM14.Triple) (view : LM14.Triple → Y) (q : Bool)
  (ordered : ∀ t ∈ D, t.2.2 ≤ t.2.1) (closed : ∀ t ∈ D, LM14.shrink q t ∈ D)
  (stable : ∀ t ∈ D, view (LM14.shrink q t) = view t) (y : Y) (k : ℕ) :
  {t ∈ D | view t = y ∧ LM14.gap t = k}.card ≤ {t ∈ D | view t = y ∧ LM14.gap t = 0}.card
```
'`LM14.zero_modal`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 126R/TWO reviewing THREE-002/005/006

```lean
LM14.no_decoder {X Y Z : Type} (view : X → Y) (target : X → Z) (x y : X) (e : view x = view y)
  (d : target x ≠ target y) : ¬∃ f, ∀ (u : X), f (view u) = target u
```
'`LM14.no_decoder`' does not depend on any axioms

```lean
LM14.Budget.minimum_one (t : ℕ) :
  t ∈ [0, 1] → (LM14.Erasure.words.all fun w => decide (1 ≤ LM14.Budget.misses t w)) = true
```
'`LM14.Budget.minimum_one`' depends on axioms: [propext, Quot.sound]

```lean
LM14.Budget.same_nearest : LM14.Budget.nearest 0 = [(1, 0, -1, 1)] ∧ LM14.Budget.nearest 1 = [(1, 0, -1, 1)]
```
'`LM14.Budget.same_nearest`' does not depend on any axioms

```lean
LM14.Budget.different_decision : LM14.Budget.feasible false = true ∧ LM14.Budget.feasible true = false
```
'`LM14.Budget.different_decision`' does not depend on any axioms

```lean
LM14.Budget.witness_insufficient :
  ¬∃ f, ∀ (b : Bool), f (LM14.Budget.nearest (if b = true then 1 else 0)) = LM14.Budget.feasible b
```
'`LM14.Budget.witness_insufficient`' depends on axioms: [propext]

### 126R/THREE reviewing ONE-005/007

```lean
LM14.trace_length {R : Type} (ask : List (Option R) → R → Bool) (p : List R) (n : ℕ) (h : List (Option R)) :
  (LM14.trace ask p n h).length = n
```
'`LM14.trace_length`' depends on axioms: [propext]

```lean
LM14.adaptive_lower {R : Type} [DecidableEq R] (ask : List (Option R) → R → Bool) (p : List R) (n : ℕ)
  (distinct : p.Nodup) (separates : ∀ (q : List R), q.Nodup → LM14.trace ask q n [] = LM14.trace ask p n [] → q = p) :
  p.length ≤ n ∧ ((∃ r, r ∉ p) → p.length + 1 ≤ n)
```
'`LM14.adaptive_lower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM14.next_fresh {R : Type} [DecidableEq R] (done rest : List R) (h : (done ++ rest).Nodup) :
  LM14.Consensus.pick (LM14.fresh (List.map some done.reverse)) (done ++ rest) = rest.head?
```
'`LM14.next_fresh`' depends on axioms: [propext, Quot.sound]

```lean
LM14.adaptive_read {R : Type} [DecidableEq R] (n : ℕ) (done rest : List R) (h : (done ++ rest).Nodup) :
  List.filterMap id (LM14.trace LM14.fresh (done ++ rest) n (List.map some done.reverse)) = List.take n rest
```
'`LM14.adaptive_read`' depends on axioms: [propext, Quot.sound]

```lean
LM14.adaptive_upper {R : Type} [DecidableEq R] (p q : List R) (hp : p.Nodup) (hq : q.Nodup) (n : ℕ)
  (enough : p.length < n ∨ p.length ≤ n ∧ ∀ (r : R), r ∈ p)
  (eq : LM14.trace LM14.fresh q n [] = LM14.trace LM14.fresh p n []) : q = p
```
'`LM14.adaptive_upper`' depends on axioms: [propext, Classical.choice, Quot.sound]
