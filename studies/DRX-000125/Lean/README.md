# DRX-000125 · Lean results

[Study](../SUMMARY.md) · [All 29 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 125R/ONE reviewing FOUR-012 FOUR-013

```lean
LM13.cube_cancel_three {a c : ℤ} {j : ℕ} (hc : ¬3 ∣ c) (h : 3 * 3 ^ j ∣ a ^ 3 - c ^ 3) : 3 ^ j ∣ a - c
```
'`LM13.cube_cancel_three`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.recoverNum {a c b : ℤ} {s t : LM13.Stage} {j : ℕ} (hb : b = 3 ^ j) (h3 : 3 ∣ b) (ha : ¬3 ∣ a) (hc : ¬3 ∣ c)
  (pa : 0 < a) (pc : 0 < c) (la : a < b) (lc : c < b) (h : LM13.num s a b = LM13.num t c b) : a = c ∧ s = t
```
'`LM13.recoverNum`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.State.mult (p : LM13.State) : 3 ∣ 3 ^ p.k
```
'`LM13.State.mult`' depends on axioms: [propext]

```lean
LM13.interior (s : LM13.Stage) {a b : ℤ} (pa : 0 < a) (la : a < b) : 0 < LM13.num s a b ∧ LM13.num s a b < b ^ 3
```
'`LM13.interior`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.value_step (s : LM13.Stage) (p : LM13.State) :
  LM13.value (LM13.step s p) =
    match s with
    | 0 => LM13.value p ^ 3
    | 1 => LM13.value p ^ 2 * (3 - 2 * LM13.value p)
    | x => 1 - (1 - LM13.value p) ^ 3
```
'`LM13.value_step`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.unique_den {p q : LM13.State} (h : LM13.value p = LM13.value q) : p.k ≤ q.k
```
'`LM13.unique_den`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.value_injective : Function.Injective LM13.value
```
'`LM13.value_injective`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.growth (p : LM13.State) (w : List LM13.Stage) : (LM13.run p w).k = p.k * 3 ^ w.length
```
'`LM13.growth`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.recover (p : LM13.State) (w v : List LM13.Stage) (h : LM13.run p w = LM13.run p v) : w = v
```
'`LM13.recover`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.program_injective (p : LM13.State) : Function.Injective fun w => LM13.value (LM13.run p w.reverse)
```
'`LM13.program_injective`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 125R/THREE reviewing ONE-002 ONE-003

```lean
LM13.factor_iff {X Y Z : Type} [Inhabited Z] (o : X → Y) (f : X → Z) : (∃ g, f = g ∘ o) ↔ LM13.Sufficient o f
```
'`LM13.factor_iff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.collision {X Y Z : Type} {o : X → Y} {f : X → Z} {x y : X} (e : o x = o y) (d : f x ≠ f y) (g : Y → Z) :
  g (o x) ≠ f x ∨ g (o y) ≠ f y
```
'`LM13.collision`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.cache_safe {X Y Z I : Type} (o : X → Y) (f : I → X → Z) (g : I → Y → Z) (ok : ∀ (i : I) (x : X), g i (o x) = f i x)
  (i : I) : LM13.Sufficient o (f i)
```
'`LM13.cache_safe`' does not depend on any axioms

### 125R/ONE reviewing FOUR-009 FOUR-010

```lean
LM13.teaching_iff {H X Y : Type} (f : H → X → Y) (h : H) (s : Set X) :
  LM13.Teaches f h s ↔ ∀ (g : H), g ≠ h → ∃ x ∈ s, f g x ≠ f h x
```
'`LM13.teaching_iff`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.policy_count : Fintype.card LM13.Policy = 96
```
'`LM13.policy_count`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.positive_unique (m : Fin 6) (r d : Bool) :
  LM13.positive (m, r, d, true, true) = [1, 0, 0] ↔ m = 0 ∧ r = true ∧ d = true
```
'`LM13.positive_unique`' depends on axioms: [propext]

```lean
LM13.three_lessons (s : Set (Fin 3)) : LM13.Teaches LM13.lesson LM13.ideal s ↔ s = Set.univ
```
'`LM13.three_lessons`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.witness_bound {H X Y : Type} [DecidableEq X] (f : H → X → Y) (h : H) (s : Finset X) (t : LM13.Teaches f h ↑s)
  (g : Fin 3 → H) (diff : ∀ (i : Fin 3), g i ≠ h)
  (disjoint : ∀ (i j : Fin 3) (x : X), f (g i) x ≠ f h x → f (g j) x ≠ f h x → i = j) : 3 ≤ s.card
```
'`LM13.witness_bound`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.two_with_default (s : Set (Fin 3)) : LM13.unanimous s 0 ∧ LM13.unanimous s 1 ↔ 0 ∈ s ∧ 1 ∈ s
```
'`LM13.two_with_default`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.choice_unresolved : ¬LM13.unanimous {0, 1} 2
```
'`LM13.choice_unresolved`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 125R/THREE reviewing ONE-002 ONE-003

```lean
LM13.antichain : LM13.routes.length = 9 ∧ LM13.routes.Nodup ∧ ∀ a ∈ LM13.routes, ∀ b ∈ LM13.routes, a ⊆ b → a = b
```
'`LM13.antichain`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.frontier (s : LM13.Mask) : LM13.Sufficient (LM13.view s) LM13.loss ↔ ∃ r ∈ LM13.routes, r ⊆ s
```
'`LM13.frontier`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.minimal_routes (s : LM13.Mask) :
  (LM13.Sufficient (LM13.view s) LM13.loss ∧ ∀ t ⊆ s, LM13.Sufficient (LM13.view t) LM13.loss → t = s) ↔ s ∈ LM13.routes
```
'`LM13.minimal_routes`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.raw_frontier {X Y : Type} (s : LM13.Mask) (raw : X → Y) (orders : X → LM13.Orders)
  (extract : ∀ (x y : X), raw x = raw y → LM13.view s (orders x) = LM13.view s (orders y))
  (ties :
    ∀ w ∈ LM13.Witnesses, LM13.view s w.1 = LM13.view s w.2 → ∃ x y, raw x = raw y ∧ orders x = w.1 ∧ orders y = w.2) :
  LM13.Sufficient raw (LM13.loss ∘ orders) ↔ ∃ r ∈ LM13.routes, r ⊆ s
```
'`LM13.raw_frontier`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 125R/ONE reviewing FOUR-012 FOUR-013

```lean
LM13.fixed_width {X Y : Type} [Fintype X] [Inhabited Y] (f : X → Y) (inj : Function.Injective f) (b : ℕ) :
  LM13.Encodes f b ↔ Fintype.card X ≤ 2 ^ b
```
'`LM13.fixed_width`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.stage_budget (p : LM13.State) (n b : ℕ) : LM13.Encodes (LM13.outcome p n) b ↔ 3 ^ n ≤ 2 ^ b
```
'`LM13.stage_budget`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.eight_stages : LM13.Encodes (LM13.outcome LM13.third 8) 13 ∧ ¬LM13.Encodes (LM13.outcome LM13.third 8) 12
```
'`LM13.eight_stages`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.six_orders (f : Equiv.Perm (Fin 3) → ℚ) (h : Function.Injective f) : LM13.Encodes f 3 ∧ ¬LM13.Encodes f 2
```
'`LM13.six_orders`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
LM13.no_uniform_budget (p : LM13.State) (b : ℕ) : ¬LM13.Encodes (LM13.outcome p (b + 1)) b
```
'`LM13.no_uniform_budget`' depends on axioms: [propext, Classical.choice, Quot.sound]
