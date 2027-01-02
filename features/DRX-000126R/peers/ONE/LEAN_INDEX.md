## LM-14 · FOUR-002/004/006 · R-ONE-001,003
Parent LEAN_INDEX.md paragraphs 1–2 distinguish LM13.frontier, minimal_routes and raw_frontier (uniform mask sufficiency) from pointwise recovery. No mask was promoted. Local private/Fiber.lean copied from Fiber.lean and checked with Lean 4.37.1, private/lean.log matches lean.log. Each declaration reports propext, Classical.choice, Quot.sound.

- interval for naturals s≤v≤n and booleans p,q specifies possible y by existential orders with visible equalities. Both seen require y=v−s, otherwise y≤v, n−s or n for vector, scalar or neither.
- preserve under ¬(p∧q), s≤v≤m bounds collapse (s if q else v) by m and preserves each visible order.
- slice_injective for two ordered pairs at equal loss and same collapse with common q concludes pair equality.

Next lemma for a finite triple set closed under (m,v,s) ↦ (m,c,c), with ordered entries and projection invariant under that map, bound card of each projection-and-loss fiber by card of its projection-and-zero fiber. Restrict the map and apply finite cardinal monotonicity under injection using retained m and slice_injective. Uniform row mass then gives modal zero. Formal counting, byte invariance and entropy are outside these three declarations. views.py checks closure and raw invariance on this panel.
