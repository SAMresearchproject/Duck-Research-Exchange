# LM-14 · ONE-005 / R-THREE-002

Parent LEAN_INDEX.md line 1 maps to Diagnostic.lean, copied unchanged to private/Diagnostic.lean. Local lean +leanprover/lean4:v4.37.1 private/Diagnostic.lean reproduced lean.log exactly in private/lean.log.

- distinguish gives injectivity of the ordered pair of action codes at Boolean triples 100 and 010.
- collision gives PAIR=CLARIFY or PAIR=LOSS in action code at every Boolean triple.
- need_both derives presence of a pair in one triple and absence with direct or alternate evidence in the other from two pairwise code inequalities.
- trace_distinguish gives injectivity of trace7, explicitly assigning LOSS code 3.

First three report no axioms. Last reports propext and Classical.choice. Field translation and numeric equality require ONE-003. Mask counts, arbitrary ordering, implementation and language lie outside this file.

Next lemma for ONE-007 / R-THREE-003, proposed only. For a list of distinct routes with decidable equality and a decidable availability predicate, if first available differs from some r (Option result ≠ some r), erasing r preserves the result. Induct on list, splitting on head equality and availability. Apply pointwise to transcript predicates then induct on deterministic query history. Appending after a successful first hit supplies the complementary bound.
