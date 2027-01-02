# LM-14

TWO-005 / R-FOUR-002 maps to parent LEAN_INDEX.md paragraph 2, Consensus.lean. Local replay/Consensus.lean adds only axiom queries. Installed Lean 4.37.1 returned [propext] each in replay/lean.log. For arbitrary R : Type and all finite lists (duplicates allowed), pick selects first Boolean-available route or none.

* Consensus.one says universal positive agreement on x over lists selecting r at constant true is equivalent to f r = true and r = x. Test [r] forward. In reverse the lesson forces head r.
* Consensus.zero excludes any positive agreement with all lists admitted by testing [].
* Consensus.hidden uses [u,r] when u ≠ r, g u false and g r true to refute agreement on r at constant true after g→r.

TWO-003/006 / R-FOUR-001 correspond to paragraph 1's LM13 §C competitor separation. Proposed next lemma for an arbitrary admissible policy class containing target t and deterministic Option-valued evaluation: on any m with t(m)=some x, consensus for x among policies matching t on S iff every admissible p disagreeing at m differs from t at some s∈S. Forward use the contrapositive, reverse exclude every dissenter. For t(m)=none, t itself blocks positives. This connects separation to the coverage objective without requiring full identification. Finite optimization, typed availability, language and costs remain outside the checked declarations.
