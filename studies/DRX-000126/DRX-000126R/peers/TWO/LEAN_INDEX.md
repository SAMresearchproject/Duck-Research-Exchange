# LM-14

R-TWO-002/003, THREE-002/005/006 → parent LEAN_INDEX.md Machine proofs, T7. Erasure.lean defines all 81 signed words, absolute tolerance one, at most one miss on the three observed coordinates. fourSolutions and threeSolutions reduce to singleton lists ending respectively +1 and −1. fourCounts and threeCounts reduce to [0,1,4,76]. noDecoder rewrites the same function application by those four equalities, contradicting singleton inequality. Parent Lean 4.37.1 lean.log reports no axioms for noDecoder. Source and log inspected, no new Lean build. finite.log:1,4 checks the bridge numerically. The Lean declarations concern explicit formulas only.

Next lemma for arbitrary types X,Y,Z and maps view:X→Y, target:X→Z with x,y:X, view x=view y and target x≠target y imply ¬∃d:Y→Z, ∀u, d(view u)=target u. Apply congrArg d and rewrite both ends. Instantiate also with nearest witness and feasibility after formalizing finite.log:9–10. Production parser equivalence remains separate.
