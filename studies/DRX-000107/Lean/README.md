# DRX-000107 · Lean results

[Study](../SUMMARY.md) · [All 4 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

These are related results from the fifteen-theorem companion. The LM-RH-01 dependency map connects sections 3–5 to Runs 107 and 108 and sections 9–15 to Run 108. Shared entries can appear under both studies.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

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

### Companion 3–4,15

```lean
Radial.run_route (runs : ℕ → List ℕ)
  (lower : 0 < Radial.excess → ∀ᶠ (n : ℕ) in Filter.atTop, n < 64 * BinaryRH.Sp (runs n) 2)
  (hits : ∃ᶠ (n : ℕ) in Filter.atTop, 128 * BinaryRH.W (runs n) ≤ n) : RiemannHypothesis
```
'`Radial.run_route`' depends on axioms: [propext, Classical.choice, Quot.sound]
