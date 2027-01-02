# DRX-000117 · Lean results

[Study](../SUMMARY.md) · [All 3 declarations with signatures and axioms](objects.json) · [Check file](Check.lean) · [Checksums](SHA256SUMS)

These are results from the Lean Machine LM18 audit with Lean 4.37.1. Each check covers the exact type shown in the audit. The parent study can make additional claims. Supporting lemmas and finite cases are counted separately.

The origin field identifies the study, review or related source. Paths in the JSON are archival provenance. The line field refers to the original LM18 audit log. To repeat the type and axiom queries, run `lean Check.lean` with the compiled LM18 library and its dependencies on the Lean search path. The recorded output is available here without that environment.

LM18 objects.json SHA-256 `b579797b929303e702a0e18fafbfc08af709ddfaddc6aa4dd41b7e6761d33b29`  
LM18 audit.log SHA-256 `b339c203c27f255a9b30d2a7be160e5081b42a1344d23738f1b123006b7142f3`

### 117R/TWO

```lean
LM119.relative_frame.{u_1, u_2} {I : Type u_1} {G : Type u_2} [Group G] (x y : I → G) (r : I) :
  (∀ (i : I), (x r)⁻¹ * x i = (y r)⁻¹ * y i) ↔ ∃ g, ∀ (i : I), y i = g * x i
```
'`LM119.relative_frame`' depends on axioms: [propext]

### 117/ONE-24 117R/R-TWO-008

```lean
Catchup.translate {I G : Type} [Group G] (x y : I → G) (i j : I) :
  (x i)⁻¹ * x j = (y i)⁻¹ * y j ↔ y i * (x i)⁻¹ = y j * (x j)⁻¹
```
'`Catchup.translate`' depends on axioms: [propext]

```lean
Catchup.connected {I G : Type} [Group G] (x y : I → G) (E : I → I → Prop)
  (h : ∀ (i j : I), E i j → (x i)⁻¹ * x j = (y i)⁻¹ * y j) (i j : I) (p : Relation.ReflTransGen E i j) :
  (x i)⁻¹ * x j = (y i)⁻¹ * y j
```
'`Catchup.connected`' depends on axioms: [propext]
