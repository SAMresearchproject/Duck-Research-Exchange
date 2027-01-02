# DRX-000119 · Lean results

[Study](../SUMMARY.md) · [All 140 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 119/ONE-046

```lean
Catchup.undo (x y z : Bool) : (x ^^ y ^^ z ^^ y ^^ z) = x
```
'`Catchup.undo`' does not depend on any axioms

```lean
Catchup.decode_gray (b : ℕ → Bool) : Catchup.unpack (Catchup.gray b) = b
```
'`Catchup.decode_gray`' depends on axioms: [Quot.sound]

```lean
Catchup.encode_gray (y : ℕ → Bool) : Catchup.gray (Catchup.unpack y) = y
```
'`Catchup.encode_gray`' depends on axioms: [propext, Quot.sound]

```lean
Catchup.gray_prefix (x y : ℕ → Bool) (n : ℕ) : (∀ i < n, Catchup.gray x i = Catchup.gray y i) ↔ ∀ i < n, x i = y i
```
'`Catchup.gray_prefix`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/ONE-043

```lean
Catchup.floorcarry (x y p : ℕ) (hp : 0 < p) : (x + y) / p = x / p + y / p + if p ≤ x % p + y % p then 1 else 0
```
'`Catchup.floorcarry`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-034

```lean
Catchup.walk (a b : ℤ) (ha : Catchup.trit a) :
  (∃ x, Catchup.trit x ∧ Catchup.trit (2 * a + x) ∧ b = a + x) ↔ Catchup.trit b ∧ (a = 0 ∨ b = 0)
```
'`Catchup.walk`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.pair (a b c d : ℤ) (ha : Catchup.trit a) (hb : Catchup.trit b) :
  (∃ x y,
      Catchup.trit x ∧ Catchup.trit y ∧ Catchup.trit (2 * a + x) ∧ Catchup.trit (2 * b + y) ∧ c = b + y ∧ d = -a - x) ↔
    (Catchup.trit c ∧ (b = 0 ∨ c = 0)) ∧ Catchup.trit d ∧ (a = 0 ∨ d = 0)
```
'`Catchup.pair`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.step (n : ℕ) : Catchup.M (n + 2) = Catchup.M (n + 1) + 2 * Catchup.M n
```
'`Catchup.step`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.closed (n : ℕ) : 3 * Catchup.M n = 2 ^ (n + 2) - (-1) ^ n
```
'`Catchup.closed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.adjacent (n : ℕ) : Catchup.M (n + 1) + Catchup.M n = 2 ^ (n + 2)
```
'`Catchup.adjacent`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.messages {n : ℕ} {A : Type} [Fintype A] (f : Catchup.Word n × Fin 3 → A) (h : Function.Injective f) :
  2 ^ (n + 2) - (-1) ^ n ≤ ↑(Fintype.card A)
```
'`Catchup.messages`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/FOUR-025

```lean
Catchup.same_size {A B : Type} [Fintype A] [Fintype B] (f : A → B) (hs : Function.Surjective f)
  (h : Fintype.card A = Fintype.card B) : Function.Injective f
```
'`Catchup.same_size`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.forced {A B Q : Type} [Fintype A] [Fintype B] [Nonempty Q] (drop : A → B) (read : A → Q)
  (hs : Function.Surjective drop) (q r : ℕ) (ha : Fintype.card A = q ^ r) (hb : Fintype.card B = q ^ r) :
  ∃ g, ∀ (a : A), g (drop a) = read a
```
'`Catchup.forced`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.free {A B Q : Type} [Fintype A] [Fintype B] [Fintype Q] (drop : A → B) (read : A → Q)
  (hi : Function.Injective fun a => (drop a, read a)) (r : ℕ) (ha : Fintype.card A = Fintype.card Q ^ (r + 1))
  (hb : Fintype.card B = Fintype.card Q ^ r) (b : B) (q : Q) : ∃! a, (drop a, read a) = (b, q)
```
'`Catchup.free`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Catchup.split {A B Q : Type} (drop : A → B) (read : A → Q) (hi : Function.Injective fun a => (drop a, read a)) {a b : A}
  (h : drop a = drop b) (hne : a ≠ b) : read a ≠ read b
```
'`Catchup.split`' does not depend on any axioms

### 119/TWO-034

```lean
Fiber.length_alt (n : ℕ) (b : Bool) : (Fiber.alt n b).length = n
```
'`Fiber.length_alt`' depends on axioms: [propext]

```lean
Fiber.path_inj (n : ℕ) (b : Bool) (u v : Catchup.Word n) (z t : Fin 3) :
  Fiber.path n b u z = Fiber.path n b v t → u = v ∧ z = t
```
'`Fiber.path_inj`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.legal (n : ℕ) (b : Bool) (u : Catchup.Word n) (z : Fin 3) :
  (Fiber.path n b u z).length = n + 1 ∧ ∀ a ∈ Fiber.path n b u z, Fiber.valid a
```
'`Fiber.legal`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.reset (b : Bool) (i : Fin 2) :
  Fiber.nextC (Fiber.nextC (0, 0) (Fiber.hide b (Fiber.sign i))) (Fiber.hide (!b) (Fiber.back b (Fiber.sign i))) =
      (0, 0) ∧
    Fiber.reading b (0, 0) (Fiber.hide b (Fiber.sign i)) = (0, 0) ∧
      Fiber.reading (!b) (Fiber.nextC (0, 0) (Fiber.hide b (Fiber.sign i)))
          (Fiber.hide (!b) (Fiber.back b (Fiber.sign i))) =
        (0, 0)
```
'`Fiber.reset`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.silent (n : ℕ) (b : Bool) (u : Catchup.Word n) (z : Fin 3) :
  Fiber.trace (0, 0) (Fiber.alt (n + 1) b) (Fiber.path n b u z) = List.replicate (n + 1) (0, 0)
```
'`Fiber.silent`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.lower {A : Type} [Fintype A] (n : ℕ) (enc : List Fiber.D → A) (dec : List Bool → List Fiber.D → A → List Fiber.D)
  (ok : Fiber.correct (n + 1) enc dec) : 2 ^ (n + 2) - (-1) ^ n ≤ ↑(Fintype.card A)
```
'`Fiber.lower`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.step_iff (s u v t : Fiber.D) : Fiber.stepLaw s u v t ↔ v = Fiber.output s u ∧ t = Fiber.nextC s u
```
'`Fiber.step_iff`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-054

```lean
Fiber.row0 :
  (Fiber.nextC (0, 0) (-1, -1) = (-2, 2) ∧
      Fiber.code (Fiber.reading true (0, 0) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (0, 0) (-1, -1)) = 2) ∧
    (Fiber.nextC (0, 0) (-1, 0) = (0, 2) ∧
        Fiber.code (Fiber.reading true (0, 0) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (0, 0) (-1, 0)) = 4) ∧
      (Fiber.nextC (0, 0) (-1, 1) = (2, 2) ∧
          Fiber.code (Fiber.reading true (0, 0) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (0, 0) (-1, 1)) = 6) ∧
        (Fiber.nextC (0, 0) (0, -1) = (-2, 0) ∧
            Fiber.code (Fiber.reading true (0, 0) (0, -1)) = 4 ∧ Fiber.code (Fiber.reading false (0, 0) (0, -1)) = 2) ∧
          (Fiber.nextC (0, 0) (0, 0) = (0, 0) ∧
              Fiber.code (Fiber.reading true (0, 0) (0, 0)) = 4 ∧ Fiber.code (Fiber.reading false (0, 0) (0, 0)) = 4) ∧
            (Fiber.nextC (0, 0) (0, 1) = (2, 0) ∧
                Fiber.code (Fiber.reading true (0, 0) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (0, 0) (0, 1)) = 6) ∧
              (Fiber.nextC (0, 0) (1, -1) = (-2, -2) ∧
                  Fiber.code (Fiber.reading true (0, 0) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (0, 0) (1, -1)) = 2) ∧
                (Fiber.nextC (0, 0) (1, 0) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (0, 0) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, 0) (1, 0)) = 4) ∧
                  Fiber.nextC (0, 0) (1, 1) = (2, -2) ∧
                    Fiber.code (Fiber.reading true (0, 0) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, 0) (1, 1)) = 6
```
'`Fiber.row0`' does not depend on any axioms

```lean
Fiber.row1 :
  (Fiber.nextC (-2, 2) (-1, -1) = (-1, 1) ∧
      Fiber.code (Fiber.reading true (-2, 2) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 2) (-1, -1)) = 0) ∧
    (Fiber.nextC (-2, 2) (-1, 0) = (-2, 2) ∧
        Fiber.code (Fiber.reading true (-2, 2) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 2) (-1, 0)) = 5) ∧
      (Fiber.nextC (-2, 2) (-1, 1) = (0, 2) ∧
          Fiber.code (Fiber.reading true (-2, 2) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 2) (-1, 1)) = 7) ∧
        (Fiber.nextC (-2, 2) (0, -1) = (-1, -1) ∧
            Fiber.code (Fiber.reading true (-2, 2) (0, -1)) = 5 ∧
              Fiber.code (Fiber.reading false (-2, 2) (0, -1)) = 0) ∧
          (Fiber.nextC (-2, 2) (0, 0) = (-2, 0) ∧
              Fiber.code (Fiber.reading true (-2, 2) (0, 0)) = 5 ∧
                Fiber.code (Fiber.reading false (-2, 2) (0, 0)) = 5) ∧
            (Fiber.nextC (-2, 2) (0, 1) = (0, 0) ∧
                Fiber.code (Fiber.reading true (-2, 2) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (-2, 2) (0, 1)) = 7) ∧
              (Fiber.nextC (-2, 2) (1, -1) = (0, 0) ∧
                  Fiber.code (Fiber.reading true (-2, 2) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (-2, 2) (1, -1)) = 0) ∧
                (Fiber.nextC (-2, 2) (1, 0) = (-1, 1) ∧
                    Fiber.code (Fiber.reading true (-2, 2) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, 2) (1, 0)) = 5) ∧
                  Fiber.nextC (-2, 2) (1, 1) = (1, 1) ∧
                    Fiber.code (Fiber.reading true (-2, 2) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, 2) (1, 1)) = 7
```
'`Fiber.row1`' does not depend on any axioms

```lean
Fiber.row2 :
  (Fiber.nextC (0, 2) (-1, -1) = (0, 2) ∧
      Fiber.code (Fiber.reading true (0, 2) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (0, 2) (-1, -1)) = 0) ∧
    (Fiber.nextC (0, 2) (-1, 0) = (-1, 3) ∧
        Fiber.code (Fiber.reading true (0, 2) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (0, 2) (-1, 0)) = 5) ∧
      (Fiber.nextC (0, 2) (-1, 1) = (1, 3) ∧
          Fiber.code (Fiber.reading true (0, 2) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (0, 2) (-1, 1)) = 7) ∧
        (Fiber.nextC (0, 2) (0, -1) = (0, 0) ∧
            Fiber.code (Fiber.reading true (0, 2) (0, -1)) = 4 ∧ Fiber.code (Fiber.reading false (0, 2) (0, -1)) = 0) ∧
          (Fiber.nextC (0, 2) (0, 0) = (-1, 1) ∧
              Fiber.code (Fiber.reading true (0, 2) (0, 0)) = 4 ∧ Fiber.code (Fiber.reading false (0, 2) (0, 0)) = 5) ∧
            (Fiber.nextC (0, 2) (0, 1) = (1, 1) ∧
                Fiber.code (Fiber.reading true (0, 2) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (0, 2) (0, 1)) = 7) ∧
              (Fiber.nextC (0, 2) (1, -1) = (0, -2) ∧
                  Fiber.code (Fiber.reading true (0, 2) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (0, 2) (1, -1)) = 0) ∧
                (Fiber.nextC (0, 2) (1, 0) = (-1, -1) ∧
                    Fiber.code (Fiber.reading true (0, 2) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, 2) (1, 0)) = 5) ∧
                  Fiber.nextC (0, 2) (1, 1) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (0, 2) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, 2) (1, 1)) = 7
```
'`Fiber.row2`' does not depend on any axioms

```lean
Fiber.row3 :
  (Fiber.nextC (2, 2) (-1, -1) = (0, 0) ∧
      Fiber.code (Fiber.reading true (2, 2) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (2, 2) (-1, -1)) = 0) ∧
    (Fiber.nextC (2, 2) (-1, 0) = (-1, 1) ∧
        Fiber.code (Fiber.reading true (2, 2) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (2, 2) (-1, 0)) = 5) ∧
      (Fiber.nextC (2, 2) (-1, 1) = (1, 1) ∧
          Fiber.code (Fiber.reading true (2, 2) (-1, 1)) = 2 ∧ Fiber.code (Fiber.reading false (2, 2) (-1, 1)) = 7) ∧
        (Fiber.nextC (2, 2) (0, -1) = (1, 1) ∧
            Fiber.code (Fiber.reading true (2, 2) (0, -1)) = 3 ∧ Fiber.code (Fiber.reading false (2, 2) (0, -1)) = 0) ∧
          (Fiber.nextC (2, 2) (0, 0) = (0, 2) ∧
              Fiber.code (Fiber.reading true (2, 2) (0, 0)) = 3 ∧ Fiber.code (Fiber.reading false (2, 2) (0, 0)) = 5) ∧
            (Fiber.nextC (2, 2) (0, 1) = (2, 2) ∧
                Fiber.code (Fiber.reading true (2, 2) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (2, 2) (0, 1)) = 7) ∧
              (Fiber.nextC (2, 2) (1, -1) = (1, -1) ∧
                  Fiber.code (Fiber.reading true (2, 2) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (2, 2) (1, -1)) = 0) ∧
                (Fiber.nextC (2, 2) (1, 0) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (2, 2) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, 2) (1, 0)) = 5) ∧
                  Fiber.nextC (2, 2) (1, 1) = (2, 0) ∧
                    Fiber.code (Fiber.reading true (2, 2) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, 2) (1, 1)) = 7
```
'`Fiber.row3`' does not depend on any axioms

```lean
Fiber.row4 :
  (Fiber.nextC (-2, 0) (-1, -1) = (-3, 1) ∧
      Fiber.code (Fiber.reading true (-2, 0) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 0) (-1, -1)) = 2) ∧
    (Fiber.nextC (-2, 0) (-1, 0) = (-1, 1) ∧
        Fiber.code (Fiber.reading true (-2, 0) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 0) (-1, 0)) = 4) ∧
      (Fiber.nextC (-2, 0) (-1, 1) = (1, 1) ∧
          Fiber.code (Fiber.reading true (-2, 0) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (-2, 0) (-1, 1)) = 6) ∧
        (Fiber.nextC (-2, 0) (0, -1) = (-3, -1) ∧
            Fiber.code (Fiber.reading true (-2, 0) (0, -1)) = 5 ∧
              Fiber.code (Fiber.reading false (-2, 0) (0, -1)) = 2) ∧
          (Fiber.nextC (-2, 0) (0, 0) = (-1, -1) ∧
              Fiber.code (Fiber.reading true (-2, 0) (0, 0)) = 5 ∧
                Fiber.code (Fiber.reading false (-2, 0) (0, 0)) = 4) ∧
            (Fiber.nextC (-2, 0) (0, 1) = (1, -1) ∧
                Fiber.code (Fiber.reading true (-2, 0) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (-2, 0) (0, 1)) = 6) ∧
              (Fiber.nextC (-2, 0) (1, -1) = (-2, 0) ∧
                  Fiber.code (Fiber.reading true (-2, 0) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (-2, 0) (1, -1)) = 2) ∧
                (Fiber.nextC (-2, 0) (1, 0) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (-2, 0) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, 0) (1, 0)) = 4) ∧
                  Fiber.nextC (-2, 0) (1, 1) = (2, 0) ∧
                    Fiber.code (Fiber.reading true (-2, 0) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, 0) (1, 1)) = 6
```
'`Fiber.row4`' does not depend on any axioms

```lean
Fiber.row5 :
  (Fiber.nextC (2, 0) (-1, -1) = (-2, 0) ∧
      Fiber.code (Fiber.reading true (2, 0) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (2, 0) (-1, -1)) = 2) ∧
    (Fiber.nextC (2, 0) (-1, 0) = (0, 0) ∧
        Fiber.code (Fiber.reading true (2, 0) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (2, 0) (-1, 0)) = 4) ∧
      (Fiber.nextC (2, 0) (-1, 1) = (2, 0) ∧
          Fiber.code (Fiber.reading true (2, 0) (-1, 1)) = 2 ∧ Fiber.code (Fiber.reading false (2, 0) (-1, 1)) = 6) ∧
        (Fiber.nextC (2, 0) (0, -1) = (-1, 1) ∧
            Fiber.code (Fiber.reading true (2, 0) (0, -1)) = 3 ∧ Fiber.code (Fiber.reading false (2, 0) (0, -1)) = 2) ∧
          (Fiber.nextC (2, 0) (0, 0) = (1, 1) ∧
              Fiber.code (Fiber.reading true (2, 0) (0, 0)) = 3 ∧ Fiber.code (Fiber.reading false (2, 0) (0, 0)) = 4) ∧
            (Fiber.nextC (2, 0) (0, 1) = (3, 1) ∧
                Fiber.code (Fiber.reading true (2, 0) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (2, 0) (0, 1)) = 6) ∧
              (Fiber.nextC (2, 0) (1, -1) = (-1, -1) ∧
                  Fiber.code (Fiber.reading true (2, 0) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (2, 0) (1, -1)) = 2) ∧
                (Fiber.nextC (2, 0) (1, 0) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (2, 0) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, 0) (1, 0)) = 4) ∧
                  Fiber.nextC (2, 0) (1, 1) = (3, -1) ∧
                    Fiber.code (Fiber.reading true (2, 0) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, 0) (1, 1)) = 6
```
'`Fiber.row5`' does not depend on any axioms

```lean
Fiber.row6 :
  (Fiber.nextC (-2, -2) (-1, -1) = (-2, 0) ∧
      Fiber.code (Fiber.reading true (-2, -2) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (-2, -2) (-1, -1)) = 1) ∧
    (Fiber.nextC (-2, -2) (-1, 0) = (0, 0) ∧
        Fiber.code (Fiber.reading true (-2, -2) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (-2, -2) (-1, 0)) = 3) ∧
      (Fiber.nextC (-2, -2) (-1, 1) = (-1, 1) ∧
          Fiber.code (Fiber.reading true (-2, -2) (-1, 1)) = 1 ∧
            Fiber.code (Fiber.reading false (-2, -2) (-1, 1)) = 8) ∧
        (Fiber.nextC (-2, -2) (0, -1) = (-2, -2) ∧
            Fiber.code (Fiber.reading true (-2, -2) (0, -1)) = 5 ∧
              Fiber.code (Fiber.reading false (-2, -2) (0, -1)) = 1) ∧
          (Fiber.nextC (-2, -2) (0, 0) = (0, -2) ∧
              Fiber.code (Fiber.reading true (-2, -2) (0, 0)) = 5 ∧
                Fiber.code (Fiber.reading false (-2, -2) (0, 0)) = 3) ∧
            (Fiber.nextC (-2, -2) (0, 1) = (-1, -1) ∧
                Fiber.code (Fiber.reading true (-2, -2) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (-2, -2) (0, 1)) = 8) ∧
              (Fiber.nextC (-2, -2) (1, -1) = (-1, -1) ∧
                  Fiber.code (Fiber.reading true (-2, -2) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (-2, -2) (1, -1)) = 1) ∧
                (Fiber.nextC (-2, -2) (1, 0) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (-2, -2) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, -2) (1, 0)) = 3) ∧
                  Fiber.nextC (-2, -2) (1, 1) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (-2, -2) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (-2, -2) (1, 1)) = 8
```
'`Fiber.row6`' does not depend on any axioms

```lean
Fiber.row7 :
  (Fiber.nextC (0, -2) (-1, -1) = (-1, 1) ∧
      Fiber.code (Fiber.reading true (0, -2) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (0, -2) (-1, -1)) = 1) ∧
    (Fiber.nextC (0, -2) (-1, 0) = (1, 1) ∧
        Fiber.code (Fiber.reading true (0, -2) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (0, -2) (-1, 0)) = 3) ∧
      (Fiber.nextC (0, -2) (-1, 1) = (0, 2) ∧
          Fiber.code (Fiber.reading true (0, -2) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (0, -2) (-1, 1)) = 8) ∧
        (Fiber.nextC (0, -2) (0, -1) = (-1, -1) ∧
            Fiber.code (Fiber.reading true (0, -2) (0, -1)) = 4 ∧
              Fiber.code (Fiber.reading false (0, -2) (0, -1)) = 1) ∧
          (Fiber.nextC (0, -2) (0, 0) = (1, -1) ∧
              Fiber.code (Fiber.reading true (0, -2) (0, 0)) = 4 ∧
                Fiber.code (Fiber.reading false (0, -2) (0, 0)) = 3) ∧
            (Fiber.nextC (0, -2) (0, 1) = (0, 0) ∧
                Fiber.code (Fiber.reading true (0, -2) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (0, -2) (0, 1)) = 8) ∧
              (Fiber.nextC (0, -2) (1, -1) = (-1, -3) ∧
                  Fiber.code (Fiber.reading true (0, -2) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (0, -2) (1, -1)) = 1) ∧
                (Fiber.nextC (0, -2) (1, 0) = (1, -3) ∧
                    Fiber.code (Fiber.reading true (0, -2) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, -2) (1, 0)) = 3) ∧
                  Fiber.nextC (0, -2) (1, 1) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (0, -2) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (0, -2) (1, 1)) = 8
```
'`Fiber.row7`' does not depend on any axioms

```lean
Fiber.row8 :
  (Fiber.nextC (2, -2) (-1, -1) = (-1, -1) ∧
      Fiber.code (Fiber.reading true (2, -2) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (2, -2) (-1, -1)) = 1) ∧
    (Fiber.nextC (2, -2) (-1, 0) = (1, -1) ∧
        Fiber.code (Fiber.reading true (2, -2) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (2, -2) (-1, 0)) = 3) ∧
      (Fiber.nextC (2, -2) (-1, 1) = (0, 0) ∧
          Fiber.code (Fiber.reading true (2, -2) (-1, 1)) = 2 ∧ Fiber.code (Fiber.reading false (2, -2) (-1, 1)) = 8) ∧
        (Fiber.nextC (2, -2) (0, -1) = (0, 0) ∧
            Fiber.code (Fiber.reading true (2, -2) (0, -1)) = 3 ∧
              Fiber.code (Fiber.reading false (2, -2) (0, -1)) = 1) ∧
          (Fiber.nextC (2, -2) (0, 0) = (2, 0) ∧
              Fiber.code (Fiber.reading true (2, -2) (0, 0)) = 3 ∧
                Fiber.code (Fiber.reading false (2, -2) (0, 0)) = 3) ∧
            (Fiber.nextC (2, -2) (0, 1) = (1, 1) ∧
                Fiber.code (Fiber.reading true (2, -2) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (2, -2) (0, 1)) = 8) ∧
              (Fiber.nextC (2, -2) (1, -1) = (0, -2) ∧
                  Fiber.code (Fiber.reading true (2, -2) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (2, -2) (1, -1)) = 1) ∧
                (Fiber.nextC (2, -2) (1, 0) = (2, -2) ∧
                    Fiber.code (Fiber.reading true (2, -2) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, -2) (1, 0)) = 3) ∧
                  Fiber.nextC (2, -2) (1, 1) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (2, -2) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (2, -2) (1, 1)) = 8
```
'`Fiber.row8`' does not depend on any axioms

```lean
Fiber.row9 :
  (Fiber.nextC (-1, 1) (-1, -1) = (-2, 0) ∧
      Fiber.code (Fiber.reading true (-1, 1) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 1) (-1, -1)) = 1) ∧
    (Fiber.nextC (-1, 1) (-1, 0) = (0, 0) ∧
        Fiber.code (Fiber.reading true (-1, 1) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 1) (-1, 0)) = 3) ∧
      (Fiber.nextC (-1, 1) (-1, 1) = (-1, 1) ∧
          Fiber.code (Fiber.reading true (-1, 1) (-1, 1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 1) (-1, 1)) = 8) ∧
        (Fiber.nextC (-1, 1) (0, -1) = (-1, 1) ∧
            Fiber.code (Fiber.reading true (-1, 1) (0, -1)) = 3 ∧
              Fiber.code (Fiber.reading false (-1, 1) (0, -1)) = 1) ∧
          (Fiber.nextC (-1, 1) (0, 0) = (1, 1) ∧
              Fiber.code (Fiber.reading true (-1, 1) (0, 0)) = 3 ∧
                Fiber.code (Fiber.reading false (-1, 1) (0, 0)) = 3) ∧
            (Fiber.nextC (-1, 1) (0, 1) = (0, 2) ∧
                Fiber.code (Fiber.reading true (-1, 1) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (-1, 1) (0, 1)) = 8) ∧
              (Fiber.nextC (-1, 1) (1, -1) = (-1, -1) ∧
                  Fiber.code (Fiber.reading true (-1, 1) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (-1, 1) (1, -1)) = 1) ∧
                (Fiber.nextC (-1, 1) (1, 0) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (-1, 1) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, 1) (1, 0)) = 3) ∧
                  Fiber.nextC (-1, 1) (1, 1) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (-1, 1) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, 1) (1, 1)) = 8
```
'`Fiber.row9`' does not depend on any axioms

```lean
Fiber.row10 :
  (Fiber.nextC (-1, -1) (-1, -1) = (-1, -1) ∧
      Fiber.code (Fiber.reading true (-1, -1) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, -1) (-1, -1)) = 0) ∧
    (Fiber.nextC (-1, -1) (-1, 0) = (-2, 0) ∧
        Fiber.code (Fiber.reading true (-1, -1) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (-1, -1) (-1, 0)) = 5) ∧
      (Fiber.nextC (-1, -1) (-1, 1) = (0, 0) ∧
          Fiber.code (Fiber.reading true (-1, -1) (-1, 1)) = 2 ∧
            Fiber.code (Fiber.reading false (-1, -1) (-1, 1)) = 7) ∧
        (Fiber.nextC (-1, -1) (0, -1) = (0, 0) ∧
            Fiber.code (Fiber.reading true (-1, -1) (0, -1)) = 3 ∧
              Fiber.code (Fiber.reading false (-1, -1) (0, -1)) = 0) ∧
          (Fiber.nextC (-1, -1) (0, 0) = (-1, 1) ∧
              Fiber.code (Fiber.reading true (-1, -1) (0, 0)) = 3 ∧
                Fiber.code (Fiber.reading false (-1, -1) (0, 0)) = 5) ∧
            (Fiber.nextC (-1, -1) (0, 1) = (1, 1) ∧
                Fiber.code (Fiber.reading true (-1, -1) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (-1, -1) (0, 1)) = 7) ∧
              (Fiber.nextC (-1, -1) (1, -1) = (0, -2) ∧
                  Fiber.code (Fiber.reading true (-1, -1) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (-1, -1) (1, -1)) = 0) ∧
                (Fiber.nextC (-1, -1) (1, 0) = (-1, -1) ∧
                    Fiber.code (Fiber.reading true (-1, -1) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, -1) (1, 0)) = 5) ∧
                  Fiber.nextC (-1, -1) (1, 1) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (-1, -1) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, -1) (1, 1)) = 7
```
'`Fiber.row10`' does not depend on any axioms

```lean
Fiber.row11 :
  (Fiber.nextC (1, 1) (-1, -1) = (-1, 1) ∧
      Fiber.code (Fiber.reading true (1, 1) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (1, 1) (-1, -1)) = 1) ∧
    (Fiber.nextC (1, 1) (-1, 0) = (1, 1) ∧
        Fiber.code (Fiber.reading true (1, 1) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (1, 1) (-1, 0)) = 3) ∧
      (Fiber.nextC (1, 1) (-1, 1) = (0, 2) ∧
          Fiber.code (Fiber.reading true (1, 1) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (1, 1) (-1, 1)) = 8) ∧
        (Fiber.nextC (1, 1) (0, -1) = (-1, -1) ∧
            Fiber.code (Fiber.reading true (1, 1) (0, -1)) = 5 ∧ Fiber.code (Fiber.reading false (1, 1) (0, -1)) = 1) ∧
          (Fiber.nextC (1, 1) (0, 0) = (1, -1) ∧
              Fiber.code (Fiber.reading true (1, 1) (0, 0)) = 5 ∧ Fiber.code (Fiber.reading false (1, 1) (0, 0)) = 3) ∧
            (Fiber.nextC (1, 1) (0, 1) = (0, 0) ∧
                Fiber.code (Fiber.reading true (1, 1) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (1, 1) (0, 1)) = 8) ∧
              (Fiber.nextC (1, 1) (1, -1) = (0, 0) ∧
                  Fiber.code (Fiber.reading true (1, 1) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (1, 1) (1, -1)) = 1) ∧
                (Fiber.nextC (1, 1) (1, 0) = (2, 0) ∧
                    Fiber.code (Fiber.reading true (1, 1) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, 1) (1, 0)) = 3) ∧
                  Fiber.nextC (1, 1) (1, 1) = (1, 1) ∧
                    Fiber.code (Fiber.reading true (1, 1) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, 1) (1, 1)) = 8
```
'`Fiber.row11`' does not depend on any axioms

```lean
Fiber.row12 :
  (Fiber.nextC (-1, 3) (-1, -1) = (-3, 1) ∧
      Fiber.code (Fiber.reading true (-1, 3) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 3) (-1, -1)) = 2) ∧
    (Fiber.nextC (-1, 3) (-1, 0) = (-1, 1) ∧
        Fiber.code (Fiber.reading true (-1, 3) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 3) (-1, 0)) = 4) ∧
      (Fiber.nextC (-1, 3) (-1, 1) = (1, 1) ∧
          Fiber.code (Fiber.reading true (-1, 3) (-1, 1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, 3) (-1, 1)) = 6) ∧
        (Fiber.nextC (-1, 3) (0, -1) = (-2, 2) ∧
            Fiber.code (Fiber.reading true (-1, 3) (0, -1)) = 3 ∧
              Fiber.code (Fiber.reading false (-1, 3) (0, -1)) = 2) ∧
          (Fiber.nextC (-1, 3) (0, 0) = (0, 2) ∧
              Fiber.code (Fiber.reading true (-1, 3) (0, 0)) = 3 ∧
                Fiber.code (Fiber.reading false (-1, 3) (0, 0)) = 4) ∧
            (Fiber.nextC (-1, 3) (0, 1) = (2, 2) ∧
                Fiber.code (Fiber.reading true (-1, 3) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (-1, 3) (0, 1)) = 6) ∧
              (Fiber.nextC (-1, 3) (1, -1) = (-2, 0) ∧
                  Fiber.code (Fiber.reading true (-1, 3) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (-1, 3) (1, -1)) = 2) ∧
                (Fiber.nextC (-1, 3) (1, 0) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (-1, 3) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, 3) (1, 0)) = 4) ∧
                  Fiber.nextC (-1, 3) (1, 1) = (2, 0) ∧
                    Fiber.code (Fiber.reading true (-1, 3) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, 3) (1, 1)) = 6
```
'`Fiber.row12`' does not depend on any axioms

```lean
Fiber.row13 :
  (Fiber.nextC (1, 3) (-1, -1) = (-2, 2) ∧
      Fiber.code (Fiber.reading true (1, 3) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (1, 3) (-1, -1)) = 2) ∧
    (Fiber.nextC (1, 3) (-1, 0) = (0, 2) ∧
        Fiber.code (Fiber.reading true (1, 3) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (1, 3) (-1, 0)) = 4) ∧
      (Fiber.nextC (1, 3) (-1, 1) = (2, 2) ∧
          Fiber.code (Fiber.reading true (1, 3) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (1, 3) (-1, 1)) = 6) ∧
        (Fiber.nextC (1, 3) (0, -1) = (-2, 0) ∧
            Fiber.code (Fiber.reading true (1, 3) (0, -1)) = 5 ∧ Fiber.code (Fiber.reading false (1, 3) (0, -1)) = 2) ∧
          (Fiber.nextC (1, 3) (0, 0) = (0, 0) ∧
              Fiber.code (Fiber.reading true (1, 3) (0, 0)) = 5 ∧ Fiber.code (Fiber.reading false (1, 3) (0, 0)) = 4) ∧
            (Fiber.nextC (1, 3) (0, 1) = (2, 0) ∧
                Fiber.code (Fiber.reading true (1, 3) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (1, 3) (0, 1)) = 6) ∧
              (Fiber.nextC (1, 3) (1, -1) = (-1, 1) ∧
                  Fiber.code (Fiber.reading true (1, 3) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (1, 3) (1, -1)) = 2) ∧
                (Fiber.nextC (1, 3) (1, 0) = (1, 1) ∧
                    Fiber.code (Fiber.reading true (1, 3) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, 3) (1, 0)) = 4) ∧
                  Fiber.nextC (1, 3) (1, 1) = (3, 1) ∧
                    Fiber.code (Fiber.reading true (1, 3) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, 3) (1, 1)) = 6
```
'`Fiber.row13`' does not depend on any axioms

```lean
Fiber.row14 :
  (Fiber.nextC (1, -1) (-1, -1) = (0, 0) ∧
      Fiber.code (Fiber.reading true (1, -1) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (1, -1) (-1, -1)) = 0) ∧
    (Fiber.nextC (1, -1) (-1, 0) = (-1, 1) ∧
        Fiber.code (Fiber.reading true (1, -1) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (1, -1) (-1, 0)) = 5) ∧
      (Fiber.nextC (1, -1) (-1, 1) = (1, 1) ∧
          Fiber.code (Fiber.reading true (1, -1) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (1, -1) (-1, 1)) = 7) ∧
        (Fiber.nextC (1, -1) (0, -1) = (0, -2) ∧
            Fiber.code (Fiber.reading true (1, -1) (0, -1)) = 5 ∧
              Fiber.code (Fiber.reading false (1, -1) (0, -1)) = 0) ∧
          (Fiber.nextC (1, -1) (0, 0) = (-1, -1) ∧
              Fiber.code (Fiber.reading true (1, -1) (0, 0)) = 5 ∧
                Fiber.code (Fiber.reading false (1, -1) (0, 0)) = 5) ∧
            (Fiber.nextC (1, -1) (0, 1) = (1, -1) ∧
                Fiber.code (Fiber.reading true (1, -1) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (1, -1) (0, 1)) = 7) ∧
              (Fiber.nextC (1, -1) (1, -1) = (1, -1) ∧
                  Fiber.code (Fiber.reading true (1, -1) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (1, -1) (1, -1)) = 0) ∧
                (Fiber.nextC (1, -1) (1, 0) = (0, 0) ∧
                    Fiber.code (Fiber.reading true (1, -1) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, -1) (1, 0)) = 5) ∧
                  Fiber.nextC (1, -1) (1, 1) = (2, 0) ∧
                    Fiber.code (Fiber.reading true (1, -1) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, -1) (1, 1)) = 7
```
'`Fiber.row14`' does not depend on any axioms

```lean
Fiber.row15 :
  (Fiber.nextC (-3, 1) (-1, -1) = (-2, 2) ∧
      Fiber.code (Fiber.reading true (-3, 1) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (-3, 1) (-1, -1)) = 1) ∧
    (Fiber.nextC (-3, 1) (-1, 0) = (0, 2) ∧
        Fiber.code (Fiber.reading true (-3, 1) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (-3, 1) (-1, 0)) = 3) ∧
      (Fiber.nextC (-3, 1) (-1, 1) = (-1, 3) ∧
          Fiber.code (Fiber.reading true (-3, 1) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (-3, 1) (-1, 1)) = 8) ∧
        (Fiber.nextC (-3, 1) (0, -1) = (-2, 0) ∧
            Fiber.code (Fiber.reading true (-3, 1) (0, -1)) = 4 ∧
              Fiber.code (Fiber.reading false (-3, 1) (0, -1)) = 1) ∧
          (Fiber.nextC (-3, 1) (0, 0) = (0, 0) ∧
              Fiber.code (Fiber.reading true (-3, 1) (0, 0)) = 4 ∧
                Fiber.code (Fiber.reading false (-3, 1) (0, 0)) = 3) ∧
            (Fiber.nextC (-3, 1) (0, 1) = (-1, 1) ∧
                Fiber.code (Fiber.reading true (-3, 1) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (-3, 1) (0, 1)) = 8) ∧
              (Fiber.nextC (-3, 1) (1, -1) = (-2, -2) ∧
                  Fiber.code (Fiber.reading true (-3, 1) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (-3, 1) (1, -1)) = 1) ∧
                (Fiber.nextC (-3, 1) (1, 0) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (-3, 1) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (-3, 1) (1, 0)) = 3) ∧
                  Fiber.nextC (-3, 1) (1, 1) = (-1, -1) ∧
                    Fiber.code (Fiber.reading true (-3, 1) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (-3, 1) (1, 1)) = 8
```
'`Fiber.row15`' does not depend on any axioms

```lean
Fiber.row16 :
  (Fiber.nextC (-3, -1) (-1, -1) = (-1, 1) ∧
      Fiber.code (Fiber.reading true (-3, -1) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (-3, -1) (-1, -1)) = 0) ∧
    (Fiber.nextC (-3, -1) (-1, 0) = (-2, 2) ∧
        Fiber.code (Fiber.reading true (-3, -1) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (-3, -1) (-1, 0)) = 5) ∧
      (Fiber.nextC (-3, -1) (-1, 1) = (0, 2) ∧
          Fiber.code (Fiber.reading true (-3, -1) (-1, 1)) = 0 ∧
            Fiber.code (Fiber.reading false (-3, -1) (-1, 1)) = 7) ∧
        (Fiber.nextC (-3, -1) (0, -1) = (-1, -1) ∧
            Fiber.code (Fiber.reading true (-3, -1) (0, -1)) = 4 ∧
              Fiber.code (Fiber.reading false (-3, -1) (0, -1)) = 0) ∧
          (Fiber.nextC (-3, -1) (0, 0) = (-2, 0) ∧
              Fiber.code (Fiber.reading true (-3, -1) (0, 0)) = 4 ∧
                Fiber.code (Fiber.reading false (-3, -1) (0, 0)) = 5) ∧
            (Fiber.nextC (-3, -1) (0, 1) = (0, 0) ∧
                Fiber.code (Fiber.reading true (-3, -1) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (-3, -1) (0, 1)) = 7) ∧
              (Fiber.nextC (-3, -1) (1, -1) = (-1, -3) ∧
                  Fiber.code (Fiber.reading true (-3, -1) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (-3, -1) (1, -1)) = 0) ∧
                (Fiber.nextC (-3, -1) (1, 0) = (-2, -2) ∧
                    Fiber.code (Fiber.reading true (-3, -1) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (-3, -1) (1, 0)) = 5) ∧
                  Fiber.nextC (-3, -1) (1, 1) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (-3, -1) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (-3, -1) (1, 1)) = 7
```
'`Fiber.row16`' does not depend on any axioms

```lean
Fiber.row17 :
  (Fiber.nextC (3, 1) (-1, -1) = (0, 2) ∧
      Fiber.code (Fiber.reading true (3, 1) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (3, 1) (-1, -1)) = 1) ∧
    (Fiber.nextC (3, 1) (-1, 0) = (2, 2) ∧
        Fiber.code (Fiber.reading true (3, 1) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (3, 1) (-1, 0)) = 3) ∧
      (Fiber.nextC (3, 1) (-1, 1) = (1, 3) ∧
          Fiber.code (Fiber.reading true (3, 1) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (3, 1) (-1, 1)) = 8) ∧
        (Fiber.nextC (3, 1) (0, -1) = (0, 0) ∧
            Fiber.code (Fiber.reading true (3, 1) (0, -1)) = 4 ∧ Fiber.code (Fiber.reading false (3, 1) (0, -1)) = 1) ∧
          (Fiber.nextC (3, 1) (0, 0) = (2, 0) ∧
              Fiber.code (Fiber.reading true (3, 1) (0, 0)) = 4 ∧ Fiber.code (Fiber.reading false (3, 1) (0, 0)) = 3) ∧
            (Fiber.nextC (3, 1) (0, 1) = (1, 1) ∧
                Fiber.code (Fiber.reading true (3, 1) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (3, 1) (0, 1)) = 8) ∧
              (Fiber.nextC (3, 1) (1, -1) = (0, -2) ∧
                  Fiber.code (Fiber.reading true (3, 1) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (3, 1) (1, -1)) = 1) ∧
                (Fiber.nextC (3, 1) (1, 0) = (2, -2) ∧
                    Fiber.code (Fiber.reading true (3, 1) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (3, 1) (1, 0)) = 3) ∧
                  Fiber.nextC (3, 1) (1, 1) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (3, 1) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (3, 1) (1, 1)) = 8
```
'`Fiber.row17`' does not depend on any axioms

```lean
Fiber.row18 :
  (Fiber.nextC (3, -1) (-1, -1) = (1, 1) ∧
      Fiber.code (Fiber.reading true (3, -1) (-1, -1)) = 0 ∧ Fiber.code (Fiber.reading false (3, -1) (-1, -1)) = 0) ∧
    (Fiber.nextC (3, -1) (-1, 0) = (0, 2) ∧
        Fiber.code (Fiber.reading true (3, -1) (-1, 0)) = 0 ∧ Fiber.code (Fiber.reading false (3, -1) (-1, 0)) = 5) ∧
      (Fiber.nextC (3, -1) (-1, 1) = (2, 2) ∧
          Fiber.code (Fiber.reading true (3, -1) (-1, 1)) = 0 ∧ Fiber.code (Fiber.reading false (3, -1) (-1, 1)) = 7) ∧
        (Fiber.nextC (3, -1) (0, -1) = (1, -1) ∧
            Fiber.code (Fiber.reading true (3, -1) (0, -1)) = 4 ∧
              Fiber.code (Fiber.reading false (3, -1) (0, -1)) = 0) ∧
          (Fiber.nextC (3, -1) (0, 0) = (0, 0) ∧
              Fiber.code (Fiber.reading true (3, -1) (0, 0)) = 4 ∧
                Fiber.code (Fiber.reading false (3, -1) (0, 0)) = 5) ∧
            (Fiber.nextC (3, -1) (0, 1) = (2, 0) ∧
                Fiber.code (Fiber.reading true (3, -1) (0, 1)) = 4 ∧
                  Fiber.code (Fiber.reading false (3, -1) (0, 1)) = 7) ∧
              (Fiber.nextC (3, -1) (1, -1) = (1, -3) ∧
                  Fiber.code (Fiber.reading true (3, -1) (1, -1)) = 8 ∧
                    Fiber.code (Fiber.reading false (3, -1) (1, -1)) = 0) ∧
                (Fiber.nextC (3, -1) (1, 0) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (3, -1) (1, 0)) = 8 ∧
                      Fiber.code (Fiber.reading false (3, -1) (1, 0)) = 5) ∧
                  Fiber.nextC (3, -1) (1, 1) = (2, -2) ∧
                    Fiber.code (Fiber.reading true (3, -1) (1, 1)) = 8 ∧
                      Fiber.code (Fiber.reading false (3, -1) (1, 1)) = 7
```
'`Fiber.row18`' does not depend on any axioms

```lean
Fiber.row19 :
  (Fiber.nextC (-1, -3) (-1, -1) = (-3, -1) ∧
      Fiber.code (Fiber.reading true (-1, -3) (-1, -1)) = 2 ∧ Fiber.code (Fiber.reading false (-1, -3) (-1, -1)) = 2) ∧
    (Fiber.nextC (-1, -3) (-1, 0) = (-1, -1) ∧
        Fiber.code (Fiber.reading true (-1, -3) (-1, 0)) = 2 ∧ Fiber.code (Fiber.reading false (-1, -3) (-1, 0)) = 4) ∧
      (Fiber.nextC (-1, -3) (-1, 1) = (1, -1) ∧
          Fiber.code (Fiber.reading true (-1, -3) (-1, 1)) = 2 ∧
            Fiber.code (Fiber.reading false (-1, -3) (-1, 1)) = 6) ∧
        (Fiber.nextC (-1, -3) (0, -1) = (-2, 0) ∧
            Fiber.code (Fiber.reading true (-1, -3) (0, -1)) = 3 ∧
              Fiber.code (Fiber.reading false (-1, -3) (0, -1)) = 2) ∧
          (Fiber.nextC (-1, -3) (0, 0) = (0, 0) ∧
              Fiber.code (Fiber.reading true (-1, -3) (0, 0)) = 3 ∧
                Fiber.code (Fiber.reading false (-1, -3) (0, 0)) = 4) ∧
            (Fiber.nextC (-1, -3) (0, 1) = (2, 0) ∧
                Fiber.code (Fiber.reading true (-1, -3) (0, 1)) = 3 ∧
                  Fiber.code (Fiber.reading false (-1, -3) (0, 1)) = 6) ∧
              (Fiber.nextC (-1, -3) (1, -1) = (-2, -2) ∧
                  Fiber.code (Fiber.reading true (-1, -3) (1, -1)) = 7 ∧
                    Fiber.code (Fiber.reading false (-1, -3) (1, -1)) = 2) ∧
                (Fiber.nextC (-1, -3) (1, 0) = (0, -2) ∧
                    Fiber.code (Fiber.reading true (-1, -3) (1, 0)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, -3) (1, 0)) = 4) ∧
                  Fiber.nextC (-1, -3) (1, 1) = (2, -2) ∧
                    Fiber.code (Fiber.reading true (-1, -3) (1, 1)) = 7 ∧
                      Fiber.code (Fiber.reading false (-1, -3) (1, 1)) = 6
```
'`Fiber.row19`' does not depend on any axioms

```lean
Fiber.row20 :
  (Fiber.nextC (1, -3) (-1, -1) = (-2, 0) ∧
      Fiber.code (Fiber.reading true (1, -3) (-1, -1)) = 1 ∧ Fiber.code (Fiber.reading false (1, -3) (-1, -1)) = 2) ∧
    (Fiber.nextC (1, -3) (-1, 0) = (0, 0) ∧
        Fiber.code (Fiber.reading true (1, -3) (-1, 0)) = 1 ∧ Fiber.code (Fiber.reading false (1, -3) (-1, 0)) = 4) ∧
      (Fiber.nextC (1, -3) (-1, 1) = (2, 0) ∧
          Fiber.code (Fiber.reading true (1, -3) (-1, 1)) = 1 ∧ Fiber.code (Fiber.reading false (1, -3) (-1, 1)) = 6) ∧
        (Fiber.nextC (1, -3) (0, -1) = (-2, -2) ∧
            Fiber.code (Fiber.reading true (1, -3) (0, -1)) = 5 ∧
              Fiber.code (Fiber.reading false (1, -3) (0, -1)) = 2) ∧
          (Fiber.nextC (1, -3) (0, 0) = (0, -2) ∧
              Fiber.code (Fiber.reading true (1, -3) (0, 0)) = 5 ∧
                Fiber.code (Fiber.reading false (1, -3) (0, 0)) = 4) ∧
            (Fiber.nextC (1, -3) (0, 1) = (2, -2) ∧
                Fiber.code (Fiber.reading true (1, -3) (0, 1)) = 5 ∧
                  Fiber.code (Fiber.reading false (1, -3) (0, 1)) = 6) ∧
              (Fiber.nextC (1, -3) (1, -1) = (-1, -1) ∧
                  Fiber.code (Fiber.reading true (1, -3) (1, -1)) = 6 ∧
                    Fiber.code (Fiber.reading false (1, -3) (1, -1)) = 2) ∧
                (Fiber.nextC (1, -3) (1, 0) = (1, -1) ∧
                    Fiber.code (Fiber.reading true (1, -3) (1, 0)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, -3) (1, 0)) = 4) ∧
                  Fiber.nextC (1, -3) (1, 1) = (3, -1) ∧
                    Fiber.code (Fiber.reading true (1, -3) (1, 1)) = 6 ∧
                      Fiber.code (Fiber.reading false (1, -3) (1, 1)) = 6
```
'`Fiber.row20`' does not depend on any axioms

### 119/TWO-034

```lean
Fiber.coordinates (s r u v t q : Fiber.D) (hs : Fiber.represents s r) (ht : Fiber.represents t q) :
  Fiber.gaussian r u v q ↔ v = Fiber.output s u ∧ t = Fiber.nextC s u
```
'`Fiber.coordinates`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.lift_state (s r u : Fiber.D) (hs : Fiber.represents s r) :
  ∃ q, Fiber.represents (Fiber.nextC s u) q ∧ Fiber.gaussian r u (Fiber.output s u) q
```
'`Fiber.lift_state`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-054

```lean
Fiber.decodable {A : Type} (n : ℕ) (enc : List Fiber.D → A) :
  (∃ dec, Fiber.correct n enc dec) ↔ Fiber.proper (Fiber.clash n) enc
```
'`Fiber.decodable`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-047

```lean
Fiber.sparse {X P A B : Type} (E : X → X → Prop) (pref : X → P) (old : P → A) (bit : X → B) (child : X → A × B)
  (edit : X → Prop) (bad : P → P → Prop) (clean : ∀ (x : X), ¬edit x → child x = (old (pref x), bit x))
  (siblings : ∀ (x y : X), E x y → pref x = pref y → bit x ≠ bit y)
  (complete : ∀ (x y : X), E x y → pref x ≠ pref y → old (pref x) = old (pref y) → bad (pref x) (pref y)) :
  Fiber.proper E child ↔ ∀ (x y : X), E x y → Fiber.touched pref edit bad x y → child x ≠ child y
```
'`Fiber.sparse`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-054

```lean
Fiber.schedule (s t : Fiber.D) (x y : List Fiber.D) (len : x.length = y.length) :
  Fiber.compatible s t x y ↔ ∃ bs, bs.length = x.length ∧ Fiber.trace s bs x = Fiber.trace t bs y
```
'`Fiber.schedule`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.exact_graph (n : ℕ) : Fiber.clash n = Fiber.edge n
```
'`Fiber.exact_graph`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.adaptive {A : Type} {n : ℕ} {enc : List Fiber.D → A} {dec : List Bool → List Fiber.D → A → List Fiber.D}
  (ok : Fiber.correct n enc dec) (choose : List Fiber.D → List Bool)
  (size : ∀ (x : List Fiber.D), Fiber.history n x → (choose x).length = n) (x : List Fiber.D) (hx : Fiber.history n x) :
  dec (choose x) (Fiber.trace (0, 0) (choose x) x) (enc x) = x
```
'`Fiber.adaptive`' depends on axioms: [propext, Classical.choice]

### 119/TWO-047

```lean
Fiber.certificate {P A B : Type} (n : ℕ) (pref : List Fiber.D → P) (old : P → A) (bit : List Fiber.D → B)
  (child : List Fiber.D → A × B) (edit : List Fiber.D → Prop) (bad : P → P → Prop)
  (clean : ∀ (x : List Fiber.D), ¬edit x → child x = (old (pref x), bit x))
  (siblings : ∀ (x y : List Fiber.D), Fiber.edge n x y → pref x = pref y → bit x ≠ bit y)
  (complete :
    ∀ (x y : List Fiber.D), Fiber.edge n x y → pref x ≠ pref y → old (pref x) = old (pref y) → bad (pref x) (pref y)) :
  (∃ dec, Fiber.correct n child dec) ↔
    ∀ (x y : List Fiber.D), Fiber.edge n x y → Fiber.touched pref edit bad x y → child x ≠ child y
```
'`Fiber.certificate`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-046

```lean
Fiber.different (s t : Fiber.D) (h : Fiber.neighbor s t) : Fiber.tag s ≠ Fiber.tag t
```
'`Fiber.different`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.final_pair (s t u v : Fiber.D) (b : Bool) (hu : Fiber.valid u) (hv : Fiber.valid v)
  (e : Fiber.reading b s u = Fiber.reading b t v) (f : Fiber.check u = Fiber.check v) : u = v
```
'`Fiber.final_pair`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.append_one (s : Fiber.D) (bs : List Bool) (us : List Fiber.D) (b : Bool) (u : Fiber.D)
  (len : bs.length = us.length) :
  Fiber.trace s (bs ++ [b]) (us ++ [u]) = Fiber.trace s bs us ++ [Fiber.reading b (Fiber.finish s us) u]
```
'`Fiber.append_one`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.terminal {A : Type} {n : ℕ} (f : List Fiber.D → A) (hf : Fiber.proper (Fiber.relaxed n) f) (x y : List Fiber.D)
  (hx : Fiber.history n x) (hy : Fiber.history n y) (bs : List Bool) (bl : bs.length = n) (b : Bool) (u v : Fiber.D)
  (hu : Fiber.valid u) (hv : Fiber.valid v)
  (obs : Fiber.trace (0, 0) (bs ++ [b]) (x ++ [u]) = Fiber.trace (0, 0) (bs ++ [b]) (y ++ [v])) (label : f x = f y)
  (bit : Fiber.tag (Fiber.finish (0, 0) x) = Fiber.tag (Fiber.finish (0, 0) y)) (tr : Fiber.check u = Fiber.check v) :
  x ++ [u] = y ++ [v]
```
'`Fiber.terminal`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.unsnoc {X : Type} (xs : List X) (n : ℕ) (len : xs.length = n + 1) : ∃ ys y, xs = ys ++ [y] ∧ ys.length = n
```
'`Fiber.unsnoc`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.decoder {A : Type} {n : ℕ} (f : List Fiber.D → A) (hf : Fiber.proper (Fiber.relaxed n) f) :
  ∃ dec, Fiber.correct (n + 1) (Fiber.finishCode f) dec
```
'`Fiber.decoder`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.sixfold {A : Type} {n : ℕ} (f : List Fiber.D → A) (hf : Fiber.proper (Fiber.relaxed n) f) :
  ∃ dec, Fiber.correct (n + 1) (Fiber.packed f) dec
```
'`Fiber.sixfold`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.relaxed_min {A : Type} [Fintype A] {n : ℕ} (f : List Fiber.D → A) (hf : Fiber.proper (Fiber.relaxed n) f) :
  2 ^ (n + 2) - (-1) ^ n ≤ 6 * ↑(Fintype.card A)
```
'`Fiber.relaxed_min`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Fiber.at_seven {A : Type} [Fintype A] (f : List Fiber.D → A) (hf : Fiber.proper (Fiber.relaxed 7) f) :
  86 ≤ Fintype.card A
```
'`Fiber.at_seven`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test0 : Extension.test (0, 0) = true
```
'`Extension.test0`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test1 : Extension.test (-2, 2) = true
```
'`Extension.test1`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test2 : Extension.test (0, 2) = true
```
'`Extension.test2`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test3 : Extension.test (2, 2) = true
```
'`Extension.test3`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test4 : Extension.test (-2, 0) = true
```
'`Extension.test4`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test5 : Extension.test (2, 0) = true
```
'`Extension.test5`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test6 : Extension.test (-2, -2) = true
```
'`Extension.test6`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test7 : Extension.test (0, -2) = true
```
'`Extension.test7`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test8 : Extension.test (2, -2) = true
```
'`Extension.test8`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test9 : Extension.test (-1, 1) = true
```
'`Extension.test9`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test10 : Extension.test (-1, -1) = true
```
'`Extension.test10`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test11 : Extension.test (1, 1) = true
```
'`Extension.test11`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test12 : Extension.test (-1, 3) = true
```
'`Extension.test12`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test13 : Extension.test (1, 3) = true
```
'`Extension.test13`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test14 : Extension.test (1, -1) = true
```
'`Extension.test14`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test15 : Extension.test (-3, 1) = true
```
'`Extension.test15`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test16 : Extension.test (-3, -1) = true
```
'`Extension.test16`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test17 : Extension.test (3, 1) = true
```
'`Extension.test17`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test18 : Extension.test (3, -1) = true
```
'`Extension.test18`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test19 : Extension.test (-1, -3) = true
```
'`Extension.test19`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.test20 : Extension.test (1, -3) = true
```
'`Extension.test20`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.tested (s : Fiber.D) (hs : s ∈ Extension.states) : Extension.test s = true
```
'`Extension.tested`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.input_mem (u : Fiber.D) (h : Fiber.valid u) : u ∈ Extension.inputs
```
'`Extension.input_mem`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.closed (s u : Fiber.D) (hs : s ∈ Extension.states) (hu : Fiber.valid u) : Fiber.nextC s u ∈ Extension.states
```
'`Extension.closed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.reachable (s : Fiber.D) (x : List Fiber.D) (hs : s ∈ Extension.states) (h : ∀ a ∈ x, Fiber.valid a) :
  Fiber.finish s x ∈ Extension.states
```
'`Extension.reachable`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.future (s t u v : Fiber.D) (b : Bool) (h : Fiber.reading b s u = Fiber.reading b t v) :
  Extension.possible s t = true
```
'`Extension.future`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.rule (s t u v : Fiber.D) (hs : s ∈ Extension.states) (ht : t ∈ Extension.states) (hu : Fiber.valid u)
  (hv : Fiber.valid v) (old : s = t ∨ Fiber.neighbor s t) (b : Bool) (obs : Fiber.reading b s u = Fiber.reading b t v)
  (fut : Extension.possible (Fiber.nextC s u) (Fiber.nextC t v) = true) (same : Extension.bit s u = Extension.bit t v)
  (hn : ¬Fiber.neighbor (Fiber.nextC s u) (Fiber.nextC t v)) : s = t ∧ u = v
```
'`Extension.rule`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.last_state (s : Fiber.D) (x : List Fiber.D) (u : Fiber.D) :
  Fiber.finish s (x ++ [u]) = Fiber.nextC (Fiber.finish s x) u
```
'`Extension.last_state`' does not depend on any axioms

```lean
Extension.inherit_edge {n : ℕ} (x y : List Fiber.D) (h : Fiber.relaxed (n + 1) x y)
  (hb : Extension.extra x = Extension.extra y) : Fiber.relaxed n x.dropLast y.dropLast
```
'`Extension.inherit_edge`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.one_more {A : Type} {n : ℕ} {f : List Fiber.D → A} (good : Fiber.proper (Fiber.relaxed n) f) :
  Fiber.proper (Fiber.relaxed (n + 1)) (Extension.extend f)
```
'`Extension.one_more`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-047

```lean
Extension.sparse_iff {A : Type} (n : ℕ) (f : List Fiber.D → A) (child : List Fiber.D → A × Bool)
  (edit : List Fiber.D → Prop) (bad : List Fiber.D → List Fiber.D → Prop)
  (unchanged : ∀ (x : List Fiber.D), ¬edit x → child x = Extension.extend f x)
  (cover : ∀ (p q : List Fiber.D), Fiber.relaxed n p q → f p = f q → bad p q) :
  Fiber.proper (Fiber.relaxed (n + 1)) child ↔
    ∀ (x y : List Fiber.D), Fiber.relaxed (n + 1) x y → Fiber.touched List.dropLast edit bad x y → child x ≠ child y
```
'`Extension.sparse_iff`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-046

```lean
Extension.repeat_bit {A : Type} {n : ℕ} {f : List Fiber.D → A} (hf : Fiber.proper (Fiber.relaxed n) f) (k : ℕ) :
  ∃ g, Fiber.proper (Fiber.relaxed (n + k)) g
```
'`Extension.repeat_bit`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.upper {A : Type} [Fintype A] {n : ℕ} {f : List Fiber.D → A} (hf : Fiber.proper (Fiber.relaxed n) f) (k : ℕ) :
  Extension.admits (n + k + 1) (Fintype.card A * 2 ^ k * 6)
```
'`Extension.upper`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Extension.from_seven (f : List Fiber.D → Fin 43 × Bool) (hf : Fiber.proper (Fiber.relaxed 7) f) (k : ℕ) :
  Extension.admits (8 + k) (516 * 2 ^ k)
```
'`Extension.from_seven`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/TWO-047

```lean
Extension.repaired (base : List Fiber.D → Fin 43) (child : List Fiber.D → Fin 43 × Bool) (edit : List Fiber.D → Prop)
  (bad : List Fiber.D → List Fiber.D → Prop)
  (unchanged : ∀ (x : List Fiber.D), ¬edit x → child x = Extension.extend base x)
  (cover : ∀ (p q : List Fiber.D), Fiber.relaxed 6 p q → base p = base q → bad p q)
  (checked : ∀ (x y : List Fiber.D), Fiber.relaxed 7 x y → Fiber.touched List.dropLast edit bad x y → child x ≠ child y)
  (k : ℕ) : Extension.admits (8 + k) (516 * 2 ^ k)
```
'`Extension.repaired`' depends on axioms: [propext, Classical.choice, Quot.sound]

### 119/FOUR-025

```lean
Planner.Table.restrict {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s t : Set I} (st : s ⊆ t) {x y : W}
  (h : m.view t x = m.view t y) : m.view s x = m.view s y
```
'`Planner.Table.restrict`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.repr {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) (s : Set I) (a : Fin (Fintype.card Q ^ m.r s)) :
  m.view s (m.rep s a) = a
```
'`Planner.Table.repr`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.rank_mono {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s t : Set I} (st : s ⊆ t) : m.r s ≤ m.r t
```
'`Planner.Table.rank_mono`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.recover {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s t : Set I} (st : s ⊆ t)
  (eq : m.r t = m.r s) {x y : W} (h : m.view s x = m.view s y) : m.view t x = m.view t y
```
'`Planner.Table.recover`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.join {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) (s : Set I) (i : I) (x y : W) :
  m.view (insert i s) x = m.view (insert i s) y ↔ m.view s x = m.view s y ∧ m.read x i = m.read y i
```
'`Planner.Table.join`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.fixed {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) (s : Set I) (i : I)
  (eq : m.r (insert i s) = m.r s) {x y : W} (h : m.view s x = m.view s y) : m.read x i = m.read y i
```
'`Planner.Table.fixed`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.growth {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) (s : Set I) (i : I) :
  m.r (insert i s) ≤ m.r s + 1 ∧
    (m.r (insert i s) ≠ m.r s → ∀ (x : W) (a : Q), ∃ y, m.view s y = m.view s x ∧ m.read y i = a)
```
'`Planner.Table.growth`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.equal_view {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {x y : W}
  (hx : m.fits s a x) (hy : m.fits s a y) : m.view s x = m.view s y
```
'`Planner.Table.equal_view`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.keep {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {x y : W}
  (hx : m.fits s a x) (e : m.view s y = m.view s x) : m.fits s a y
```
'`Planner.Table.keep`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.restore {I : Type} (s : Set I) {i : I} (hi : i ∈ s) : insert i (s \ {i}) = s
```
'`Planner.Table.restore`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.clean_stop {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {w : W}
  (hw : m.fits s a w) (z : I) :
  m.stop s a z ↔ m.r (insert z s) = m.r s ∧ ∀ i ∈ s, m.r (insert z (s \ {i})) = m.r (s \ {i})
```
'`Planner.Table.clean_stop`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.full_delete {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} (h : m.dirty s a)
  {i : I} (li : m.live s a i) : m.r (s \ {i}) = m.r s
```
'`Planner.Table.full_delete`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.wrong {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} (h : m.dirty s a)
  {i : I} {x : W} (hx : m.fits (s \ {i}) a x) : m.read x i ≠ a i
```
'`Planner.Table.wrong`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.one_prediction {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q}
  (h : m.dirty s a) {i : I} (hi : i ∈ s) {x y : W} (hx : m.fits (s \ {i}) a x) (hy : m.fits (s \ {i}) a y) :
  m.view s x = m.view s y
```
'`Planner.Table.one_prediction`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.partition {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} (h : m.dirty s a)
  {i j z : I} (hi : i ∈ s) (hj : j ∈ s) (ne : i ≠ j) {x y : W} (hx : m.fits (s \ {i}) a x) (hy : m.fits (s \ {j}) a y)
  (hz : m.r (insert z s) = m.r s) :
  m.read x z = m.read y z ↔ m.r (insert z (Planner.Table.cut s i j)) = m.r (Planner.Table.cut s i j)
```
'`Planner.Table.partition`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.dirty_stop {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} (h : m.dirty s a)
  (alive : ∃ i, m.live s a i) (z : I) :
  m.stop s a z ↔
    m.r (insert z s) = m.r s ∧
      ∀ (i j : I),
        m.live s a i → m.live s a j → i ≠ j → m.r (insert z (Planner.Table.cut s i j)) = m.r (Planner.Table.cut s i j)
```
'`Planner.Table.dirty_stop`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.fits_put {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e : I}
  (fresh : e ∉ s) (v : Q) (x : W) : m.fits (insert e s) (Planner.Table.put a e v) x ↔ m.fits s a x ∧ m.read x e = v
```
'`Planner.Table.fits_put`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.new_live {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e : I}
  (fresh : e ∉ s) (v : Q) : m.live (insert e s) (Planner.Table.put a e v) e ↔ ∃ x, m.fits s a x
```
'`Planner.Table.new_live`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.old_live {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e i : I}
  (fresh : e ∉ s) (hi : i ∈ s) (v : Q) :
  m.live (insert e s) (Planner.Table.put a e v) i ↔ ∃ x, m.fits (s \ {i}) a x ∧ m.read x e = v
```
'`Planner.Table.old_live`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.predict {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e : I}
  (fresh : e ∉ s) {x : W} (hx : m.fits s a x) (v : Q) :
  m.dirty (insert e s) (Planner.Table.put a e v) ↔ m.r (insert e s) = m.r s ∧ m.read x e ≠ v
```
'`Planner.Table.predict`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.mismatch {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e i : I}
  (fresh : e ∉ s) (hi : i ∈ s) {x : W} (hx : m.fits s a x) {v : Q} (ne : m.read x e ≠ v) :
  m.live (insert e s) (Planner.Table.put a e v) i ↔ m.r (insert e (s \ {i})) ≠ m.r (s \ {i})
```
'`Planner.Table.mismatch`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.dirty_stays {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e : I}
  (fresh : e ∉ s) (h : m.dirty s a) (v : Q) : m.dirty (insert e s) (Planner.Table.put a e v)
```
'`Planner.Table.dirty_stays`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Table.survivors {W I Q : Type} [Fintype Q] (m : Planner.Table W I Q) {s : Set I} {a : I → Q} {e i : I}
  (fresh : e ∉ s) (h : m.dirty s a) (hi : i ∈ s) {x : W} (hx : m.fits (s \ {i}) a x) (j : I) :
  m.live (insert e s) (Planner.Table.put a e (m.read x e)) j ↔
    m.live s a j ∧
      (j = i ∨ m.r (insert e s) ≠ m.r s ∨ m.r (insert e (Planner.Table.cut s i j)) = m.r (Planner.Table.cut s i j))
```
'`Planner.Table.survivors`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Sync.sym {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  {s : Set I} {a : I → Q} {b : I → R} (h : Planner.Sync m t s a b) : Planner.Sync t m s b a
```
'`Planner.Sync.sym`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Sync.finished {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  {s : Set I} {a : I → Q} {b : I → R} (h : Planner.Sync m t s a b) (z : I) : m.stop s a z ↔ t.stop s b z
```
'`Planner.Sync.finished`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.Sync.advance {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  {s : Set I} {a : I → Q} {b : I → R} (h : Planner.Sync m t s a b) {e : I} (fresh : e ∉ s) (v : Q)
  (hv : ∃ x, m.viable (insert e s) (Planner.Table.put a e v) x) :
  ∃ w, Planner.Sync m t (insert e s) (Planner.Table.put a e v) (Planner.Table.put b e w)
```
'`Planner.Sync.advance`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.transport {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  {s : Set I} {a : I → Q} {b : I → R} {g : Planner.Game I} {budget : ℕ} (h : Planner.Sync m t s a b)
  (p : Planner.Can m g s a budget) : Planner.Can t g s b budget
```
'`Planner.transport`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.budgets {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  {s : Set I} {a : I → Q} {b : I → R} (g : Planner.Game I) (h : Planner.Sync m t s a b) (budget : ℕ) :
  Planner.Can m g s a budget ↔ Planner.Can t g s b budget
```
'`Planner.budgets`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.initial {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  (r : m.r = t.r) (a : I → Q) (b : I → R) [Nonempty W] [Nonempty V] : Planner.Sync m t ∅ a b
```
'`Planner.initial`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.same_game {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  [Nonempty W] [Nonempty V] (r : m.r = t.r) (g : Planner.Game I) (a : I → Q) (b : I → R) :
  {n | Planner.Can m g ∅ a n} = {n | Planner.Can t g ∅ b n}
```
'`Planner.same_game`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.same_optimum {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  [Nonempty W] [Nonempty V] (r : m.r = t.r) (g : Planner.Game I) (a : I → Q) (b : I → R) (k : ℕ) :
  IsLeast {n | Planner.Can m g ∅ a n} k ↔ IsLeast {n | Planner.Can t g ∅ b n} k
```
'`Planner.same_optimum`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.same_impossible {W V I Q R : Type} [Fintype Q] [Fintype R] {m : Planner.Table W I Q} {t : Planner.Table V I R}
  [Nonempty W] [Nonempty V] (r : m.r = t.r) (g : Planner.Game I) (a : I → Q) (b : I → R) :
  (¬∃ n, Planner.Can m g ∅ a n) ↔ ¬∃ n, Planner.Can t g ∅ b n
```
'`Planner.same_impossible`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.project_eq {W I Q : Type} (f : W → I → Q) (s : Set I) (x y : W) :
  Planner.project f s x = Planner.project f s y ↔ ∀ i ∈ s, f x i = f y i
```
'`Planner.project_eq`' depends on axioms: [Quot.sound]

```lean
Planner.raw_game {W V I J Q R : Type} [Fintype Q] [Fintype R] [Finite W] [Finite V] [Nonempty W] [Nonempty V]
  (f : W → I → Q) (g : V → I → R) (r : Set I → ℕ) (q : 1 < Fintype.card Q) (u : 1 < Fintype.card R)
  (p : Planner.profile f r) (v : Planner.profile g r) (k : J → I) (rules : Planner.Game J) (a : J → Q) (b : J → R) :
  {n | Planner.Can ((Planner.fromRows f r q p).copies k) rules ∅ a n} =
    {n | Planner.Can ((Planner.fromRows g r u v).copies k) rules ∅ b n}
```
'`Planner.raw_game`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Planner.profile_unique {W I Q : Type} [Fintype Q] (f : W → I → Q) (q : 1 < Fintype.card Q) {r t : Set I → ℕ}
  (p : Planner.profile f r) (h : Planner.profile f t) : r = t
```
'`Planner.profile_unique`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.equal_counts (mask : Boundary.Row) : Boundary.size Boundary.star mask = Boundary.size Boundary.chain mask
```
'`Boundary.equal_counts`' does not depend on any axioms

```lean
Boundary.outside :
  Boundary.size Boundary.star (true, true, false) = 3 ∧ Boundary.size Boundary.chain (true, true, false) = 3
```
'`Boundary.outside`' does not depend on any axioms

```lean
Boundary.check (n : ℕ) (s : Boundary.State) : Boundary.feasible n s = true ↔ Boundary.Win n s
```
'`Boundary.check`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.star_yes : Boundary.Win 7 (Boundary.initial Boundary.star)
```
'`Boundary.star_yes`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.star_no : ¬Boundary.Win 6 (Boundary.initial Boundary.star)
```
'`Boundary.star_no`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.chain_yes : Boundary.Win 5 (Boundary.initial Boundary.chain)
```
'`Boundary.chain_yes`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.chain_no : ¬Boundary.Win 4 (Boundary.initial Boundary.chain)
```
'`Boundary.chain_no`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.monotone {n : ℕ} {s : Boundary.State} (h : Boundary.Win n s) (m : ℕ) : m ≥ n → Boundary.Win m s
```
'`Boundary.monotone`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.exact_costs (n : ℕ) :
  (Boundary.Win n (Boundary.initial Boundary.star) ↔ 7 ≤ n) ∧ (Boundary.Win n (Boundary.initial Boundary.chain) ↔ 5 ≤ n)
```
'`Boundary.exact_costs`' depends on axioms: [propext, Classical.choice, Quot.sound]

```lean
Boundary.survivors (rs : List Boundary.Row) (t : Boundary.Log) (r : Boundary.Row) (b : Bool) :
  (r, b) ∈ Boundary.replay rs t ↔ r ∈ rs ∧ Boundary.errors r t = if b = true then 1 else 0
```
'`Boundary.survivors`' depends on axioms: [propext, Classical.choice, Quot.sound]
