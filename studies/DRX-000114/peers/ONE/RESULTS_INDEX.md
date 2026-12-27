**ONE-38 | General minimum split-key theorem**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, rank-two triangular grid quotient of N labels with six distinct nonzero signed steps, two generators independent modulo octaves, both elementary chord shapes everywhere. Minimum keys equal N+1+min[D(w)+D(w−u)+D(w−v)] over integer w and independent periods u,v, D=max(|x|,|y|,|x+y|).
**Artifacts:** REPORT.md §A general law for split keyboards through §Upper bound, outbox.jsonl record 11
**Priority:** highest

**ONE-18 | Four plateaus of optimal retuning**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 pure triads, one fixed realization per chord, at most K keys per octave, unrestricted same-name transitions. Minimum worst gap is 3(b−a), b+3a, 3(b−a)/2, b on 20–22, 23–27, 28–31, 32+ respectively, with a,b as ONE-07/08. Finite lower bounds use strict partitions and monotonicity.
**Artifacts:** REPORT.md §The exact price of a smaller retuning, exact.cpp, exact, test22.txt, test27.txt, test31.txt, positive23.txt, positive28.txt, cards.py, cards.txt, ratio.txt, ../../reading/02_samcalc_v3_0.py, covers.json, key_stats.txt, outbox.jsonl record 7
**Priority:** highest

**ONE-75 | Two-version internal error curve**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-71 with at most two versions per name. Through 19 keys same optimum. At 20 keys b/3−a, 21–23 keys f/9, 24 keys f/10 for f=9a−b. The 21-key recipe maps n=0…20 to name 7n and offset nb/9.
**Artifacts:** REPORT.md §Two versions per name and subsections, two_slots.cpp, two_slots, sweep_two.py, sweep_two.txt, two_slots20.txt, tuning_levels.py, tuning_levels.txt, seam.py, seam.txt, ring.py, ring.txt, cap2.py, accurate.txt, cap10closed.txt, fine.py, fine.txt, ratio.txt, outbox.jsonl record 17, outbox.jsonl record 18
**Priority:** highest

**ONE-13 | Signed area forces a third version**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one choice of pure realization per triad under ONE-12 assumptions. Twelve ordered polygons of lifted key coordinates have total signed area 12 via a map changing by −λ under name-preserving shifts λ. Two versions per name cannot suffice. Three suffice by ONE-12.
**Artifacts:** REPORT.md §Why two versions of every note still fail, outbox.jsonl record 6
**Priority:** highest

**ONE-12 | Twenty-key minimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, each pure major/minor triad on twelve labels may independently choose versions of notes up to octaves. A 5 by 4 rectangle supplies all 24. The only candidate with 19 keys repeats a chord.
**Artifacts:** REPORT.md §Split keys — how many extra pitches buy every chord?, outbox.jsonl record 5
**Priority:** highest

**ONE-71 | Optimal internal errors**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 major/minor chords on 12 names, K available keys, no jump constraint. Minimize worst cents error among all three intervals per chord. At 12–14,15,16–17,18–19,20+ keys minima are b, b−a, (b+3a)/4, b/3−a, 0 with a,b as ONE-07/08.
**Artifacts:** REPORT.md §If the instrument has fewer than twenty keys, tolerance.cpp, tolerance, sweep.py, sweep.txt, pure12.txt, pure13.txt, pure14.txt, pure15.txt, pure16.txt, pure17.txt, pure18.txt, pure19.txt, tuning_levels.py, tuning_levels.txt, ratio.txt, outbox.jsonl record 16
**Priority:** highest

**ONE-52 | Bounded excess has density zero**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-51 grids. For every fixed nonnegative g, indices with M(N)≤ceil√(3N)+g have natural density zero. Near-optimal triples give finitely many shifts per shell of Q(x,y)=x²+xy+y².
**Artifacts:** REPORT.md §A reversal at large sizes, outbox.jsonl record 13
**Priority:** highest

**ONE-45 | Arithmetic equality criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, over all ONE-38 grids of index N with H=ceil√(3N)≥8. Equality in ONE-44 iff nonnegative integers satisfy a+b+c=H, N=ab+bc+ca−pa, p≤min(2,c). Cyclic names require gcd(a,b,c,p)=1.
**Artifacts:** REPORT.md §An exact arithmetic test for the best possible size, outbox.jsonl record 12
**Priority:** highest

**ONE-51 | Asymptotically optimal cyclic construction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, minimum network length over all ONE-38 grids of index N, even restricted to cyclic names. √(3N)≤M(N)≤√(3N)+O(N^(1/4)) by explicit consecutive arm lengths and remainder correction.
**Artifacts:** REPORT.md §A reversal at large sizes, outbox.jsonl record 13
**Priority:** highest

**ONE-74 | Eight keys saved at the fifth tolerance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed cards for all 24 triads, all internal interval errors ≤δ<b. Best worst common-note change b−δ requires 32 keys for δ<a and 24 for a≤δ<b. At b equal temperament needs twelve.
**Artifacts:** REPORT.md §A small relaxation eliminates eight keys, outbox.jsonl record 17
**Priority:** highest

**ONE-24 | Advance knowledge equals fixed cards**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite rigid chords with finite root choices, symmetric allowed transitions and translation inequalities. If every finite walk is playable with independent choices per occurrence, the largest minimum terminal setting per chord gives simultaneous static cards. Hence ONE-18 applies to this adaptive model.
**Artifacts:** REPORT.md §Does knowing the whole score help?, outbox.jsonl record 8
**Priority:** highest

**ONE-64 | Error and erasure law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 predetermined four-bin through signed channels, repeated changes allowed. For distance d≥1 separate tests need 12d changes. Continuous tests require 12d for even d and 12d+11 for odd d. Correct e wrong and r missing readings with d=2e+r+1.
**Artifacts:** REPORT.md §When a measurement goes missing, erasure.py, erasure.txt, demo.txt, decoder.py, covers.json, chain.py, chain2.txt, contrast.py, contrast.txt, outbox.jsonl record 14
**Priority:** highest

**ONE-29 | Seven exact tests, signed or unsigned**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, 636 minimum keyboards up to global reference, independent adaptive chord pairs. Six exact signed tests fail. Seven suffice even for four magnitude bins. Full signed responses have 11 possible values and 636 distinct columns.
**Artifacts:** REPORT.md §Identifying all twenty keys by seven measurements, covers.py, covers.json, probes.py, masks.json, adaptive.py, adaptive.txt, identify.py, decision.py, decision_signed.txt, decision_magnitude.txt, decision_four.txt, best_signed7.json, best_magnitude7.json, best_four7.json, decoder.py, audit_trees.py, audit_trees.txt, outbox.jsonl record 10
**Priority:** highest

**ONE-30 | Sharp seven-test error tolerance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SLC enclosure, ONE-29 independent resets and errors in measured jumps. Four magnitude bins work below ε=600 log₂(2048/2025) cents. At ε layouts 0 and 197 admit identical midpoint reports even with signed responses and unlimited queries.
**Artifacts:** REPORT.md §Noise limit and §Native evidence and controls, noise.py, noise.txt, covers.py, covers.json, probes.py, masks.json, adaptive.py, identify.py, decision.py, decision_four.txt, best_four7.json, decoder.py, audit_trees.py, audit_trees.txt, native_inputs.py, drift.return ONE_DRIFT, lo.json, lo.submitted.json, lo.return ONE_LO, hi.json, hi.submitted.json, hi.return ONE_HI, outbox.jsonl record 10
**Priority:** highest

**ONE-67 | Adaptive continuity costs one**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 adaptive choices limited to continuing from each last chord. Exact worst depths 11 binary, 9 three bins, 8 four bins, magnitude and signed, each one more than free resets. Seven retained trees checked for all identities and continuity.
**Artifacts:** REPORT.md §The price of staying on the last chord, linked.py, linked.txt, audit_linked.py, audit_linked.txt, link_equal11.json, link_equal12.json, link_coarse9.json, link_coarse10.json, link_four8.json, link_four9.json, link_signed8.json, decoder.py, identify.py, adaptive.py, probes.py, covers.py, covers.json, masks.json
**Priority:** highest

**ONE-61 | Twenty-six binary tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 model, predetermined separate same/different questions. Budgets 24 and 25 fail. At 26 maximum degrees 6,5,4 fail, degree three succeeds. All successful size-26 lists have four odd degrees.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists and §A yes-or-no test played continuously, binary_data.py, binary.cpp, binary, binary.dat, lower.txt, attempt26.txt, static_cards.py, static_cards.txt, codes_equal.csv
**Priority:** highest

**ONE-69 | Continuous binary optimum**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 predetermined continuous same/different measurements. Four odd degrees prevent length 26. A maximum-degree-six Euler trail separates all 636 layouts in 27 changes.
**Artifacts:** REPORT.md §A yes-or-no test played continuously, binary.dat, binary.cpp, lower.txt, attempt26.txt, linked_equal.cpp, linked_equal, connected.txt, repair_walk.py, joined.txt, static_cards.txt, fixed.py, identify.py, adaptive.py, probes.py, masks.json, covers.py, covers.json
**Priority:** highest

**ONE-60 | Sixteen three-bin tests**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 model, predetermined independent pairs grouped into same, small and large at 128/125. Every maximum-degree case at 15 tests fails. A list of 16 gives 636 distinct codes.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, ONE-59 inputs ternary.py, ternary.dat, ternary.cpp, trial.tmp (unused intermediate template), ternary, coarse_lower.txt, coarsefit.py, coarsefit.txt, static_cards.py, static_cards.txt, codes_coarse.csv
**Priority:** highest

**ONE-55 | Twelve separate probes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 setting. Twelve predetermined chord pairs are necessary even for signed jumps and sufficient in four magnitude bins. Use C/A, Cm/E♭m, C♯m/F♯, Dm/G and transpositions by four and eight.
**Artifacts:** REPORT.md §Choosing all measurements before playing, covers.py, covers.json, masks.json, probes.py, adaptive.py, identify.py, fixed.py, periodic.py, periodic.txt, static_cards.py, static_cards.txt, codes_four.csv, erasure.py, erasure.txt
**Priority:** highest

**ONE-26 | Four-change keyboard diagnostic**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all pure triads available on twenty fixed keys with nominal registers. C–C♯m–C♯–Dm–F♯m forces a same-name change by at least 128/125. No three predetermined changes suffice even separately among 144 possible unordered common-note pairs.
**Artifacts:** REPORT.md §Testing an unknown minimum keyboard, covers.py, covers.json, probes.py, probes.txt, masks.json, detect.py, detect.txt, outbox.jsonl record 9
**Priority:** highest

**ONE-11 | Hand classification of all winning keyboards**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-09 keyboard model. Interleaving neighboring pitch columns bounds the triangle count by 26−2A−h₁−h_A with A columns. Equality at twelve pure chords forces connectivity and exactly 8, 6, 1 shapes of widths 4, 5, 6 respectively, each admitting twelve transpositions.
**Artifacts:** REPORT.md §Why fifteen shapes?, vocabulary.py, vocabulary.txt, shapes.py, shapes.txt, outbox.jsonl record 4
**Priority:** highest

**ONE-09 | Exactly twelve pure triads**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, one frequency per 12-class label up to octaves, major 4:5:6 and minor 10:12:15. A connected triangular-grid embedding with at most three vertices per column gives ≤12 triangles by Euler and boundary widths. A 4 by 3 rectangle attains it.
**Artifacts:** REPORT.md §A twelve-key keyboard can keep exactly twelve triads pure
**Priority:** highest

**ONE-01 | Minimum chords for any attainable drift**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, tuning geometry. Freely chosen pure major/minor triads, one shared pitch class per change, octave freedom and 12 labels give exactly 7x+4y=0 mod 12 with minimum nonzero displacement length max(|x|,|y|,|x+y|).
**Artifacts:** REPORT.md §The shortest loop law
**Priority:** highest

**ONE-05 | Carrier independence**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed cyclic major/minor triads on 12 labels with pure intervals and common notes. Drift depends only on antisymmetric transition counts via d(A,B)=t(A,p)−t(B,p), independent of shared p. C–Am–F–C has asymmetric counts and zero drift.
**Artifacts:** REPORT.md §Which choices matter?, outbox.jsonl record 2
**Priority:** highest

**ONE-07 | Optimal tuning without advance knowledge**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 pure major/minor chords on 12 labels, fixed cards, continuous carrier adjustments. Centering offsets minimizes worst transition at b=1200 log₂(6/5)−300 cents and worst absolute offset at b/2. Four rising minor thirds force b even with advance knowledge.
**Artifacts:** REPORT.md §A choir without a set list, minor.txt, ../../reading/02_samcalc_v3_0.py, outbox.jsonl record 3
**Priority:** highest

**ONE-08 | Triangle of all optimal cards**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 pure triads with arbitrary common-note transitions and fixed offsets. At worst jump b from ONE-07, lower minor-third offsets depend only on pitch modulo 3. Up to translation their cyclic differences sum to zero and are ≤a=1200 log₂(3/2)−700 cents. All such triples work.
**Artifacts:** REPORT.md §Every optimal card set and §A choir without a set list
**Priority:** highest

**ONE-14 | Sharp number of tripled names**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-12 setting with at most three versions per name. Global jump reversal symmetry and ONE-13 require at least two names to use three keys. Rectangle has two triples, four doubles and six singles.
**Artifacts:** REPORT.md §Two exceptional names are necessary and §Why two versions of every note still fail, outbox.jsonl record 6
**Priority:** highest

**ONE-15 | All minimum split keyboards**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-12 model. After normalizing translations, exact strip enumeration gives 53 layouts, 16/27/9/1 at widths 5/6/7/8. All contain each chord exactly once. 48 have two triple names, five have a quadruple.
**Artifacts:** REPORT.md §Minimum keyboard enumeration method, covers.py, covers.txt, covers.json, inspect_keys.py, key_stats.txt
**Priority:** highest

**ONE-16 | Least split at twenty keys**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-15 layouts with nominal octave removed. Maximum same-name ratio is 128/125 in four, 648/625 in 48 and 82944/78125 in one. Minimum is about 41.06 cents.
**Artifacts:** REPORT.md §Minimum keyboard enumeration method, covers.py, covers.txt, covers.json, inspect_keys.py, key_stats.txt, spread.txt, ../../reading/02_samcalc_v3_0.py
**Priority:** highest

**ONE-17 | Minimum size at best transition bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed pure chord cards for all 24 triads with maximum same-name gap b of ONE-07. The triangle in ONE-08 admits exactly 48, 40 or 32 used keys according to interior, open edge or vertex.
**Artifacts:** REPORT.md §How many keys for the smallest possible jump? and §Every optimal card set
**Priority:** highest

**ONE-19 | Constructive intermediate cards**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-18 conditions. Explicit root offset pairs achieve 23 and 28 keys at the two middle bounds. Exact linear gap checks hold throughout 8≤b/a≤8.001.
**Artifacts:** REPORT.md §The exact price of a smaller retuning, exact.cpp, positive23.txt, positive28.txt, cards.py, cards.txt, ratio.txt
**Priority:** highest

**ONE-28 | Exact binary identification**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniformly labelled 636 minimum keyboards up to global pitch, arbitrary adaptive common-note pair equality queries. Optimal worst depth ten and mean 9+248/636 are jointly attained.
**Artifacts:** REPORT.md §Identifying all twenty keys by seven measurements, covers.py, covers.json, probes.py, masks.json, adaptive.py, identify.py, decision.py, decision_equal.txt, best_equal10.json, decoder.py, audit_trees.py, audit_trees.txt
**Priority:** highest

**ONE-39 | Jump matrix and signed area**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-38 grid. Lifted jumps left minus right are conserved with ΣJ_e eᵀ=N[[0,1],[−1,0]]. Signed polygon areas sum to N. If s names split then at least N+s+2 keys are required.
**Artifacts:** REPORT.md §Lower bound — where a keyboard must split, §Why two versions of every note still fail and §Two exceptional names are necessary
**Priority:** highest

**ONE-42 | Sheared rectangle family**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-38 with basis (m,t),(0,n), m≥n>0. L=m+n and K=(m+1)(n+1) regardless of shear. The chromatic case gives 20.
**Artifacts:** REPORT.md §A whole family with the rectangle answer
**Priority:** highest

**ONE-44 | Universal lower bound and equality family**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-38 hypotheses. The determinant of terminal differences is at most L²/3 by summing pairwise arm determinants. K≥N+1+ceil√(3N), attained at N=3k², k≥2.
**Artifacts:** REPORT.md §Comparing grids with the same number of names
**Priority:** highest

**ONE-54 | Single-chord witnesses**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, among 636 labelled twenty-key tunings of all 24 pure triads, 1080 unordered pairs differ on only one chord up to translation. Layouts 0 and 12 differ only on C major. Transposition and inversion force every chord to appear in a separating test list.
**Artifacts:** REPORT.md §Choosing all measurements before playing, contrast.py, contrast.txt, decoder.py, covers.json
**Priority:** highest

**ONE-65 | Twenty-four-change cycle**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 four bins. A–C–Em–Gm–B♭m–E♭–F♯–C♯m repeated at +4 and +8 then closing has distance two. Every single erasure preserves all 636 identities. Worked lost first reading decodes index zero.
**Artifacts:** REPORT.md §When a measurement goes missing, erasure.py, erasure.txt, demo.txt, decoder.py, covers.json, chain.py, chain2.txt
**Priority:** highest

**ONE-72 | Optimal tuning recipes**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-71. Twelve-key equal tuning, fifteen-key four-level pattern with three doubled names, sixteen consecutive adjusted fifths with pure major thirds, eighteen keys on nine levels with pure minor thirds. Explicit symbolic error pairs certify each construction.
**Artifacts:** REPORT.md §A second budget curve, tuning_levels.py, tuning_levels.txt
**Priority:** highest

**ONE-76 | Surviving line coordinate**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 chords on up to two versions per name and internal error ≤f/9. Every cycle displacement is a multiple of (8,1), so n=x−8y is well-defined. Conserved scalar jumps satisfy Σ(J/12)e=(8,1), forcing a simple positive-period cycle on at least nine split names with level gap twelve.
**Artifacts:** REPORT.md §A line coordinate survives small errors, ratio.txt
**Priority:** highest

**ONE-77 | Two walks and the corner shortcut**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-76. Simple positive-period words of lengths 9,10,11,12 have minimum shortcut counts 0,0,1,3. The higher and lower walks realize opposite sides, so one shortens to length ≤10, forcing worst error ≥f/10.
**Artifacts:** REPORT.md §Why the last tenth can be saved only once, seam.py, seam.txt
**Priority:** highest

**ONE-78 | Singleton forces nine-step drift**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-76 with ≤23 keys. Of 44 cyclic words 27 fit. Of 113 placements 108 force eight fifths then a major third on existing keys. Remaining five force that return for each of nine singleton choices collectively. Thus error ≥f/9.
**Artifacts:** REPORT.md §The remaining finite count, seam.py, ring.py, ring.txt, extract.py, cap2.py
**Priority:** highest

**ONE-79 | Exact double keyboard**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, fixed two versions of each name and unrestricted changes. Chord assignments and offsets (ua+vb)/10 yield only three signed errors 0,±f/10. A ten-step word avoids the nine-step obstruction and attains ONE-77.
**Artifacts:** REPORT.md §A table to try, seam.py, cap2.py, accurate.txt, cap10closed.txt, fine.py, fine.txt
**Priority:** highest

**ONE-02 | Four-chord pump**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, pure common-tone tuning. C–Am–Dm–G–C returns at 80/81, approximately −21.5063 cents. Reversal reciprocates the ratio.
**Artifacts:** REPORT.md §Try four chords, drift.json, drift.submitted.json, ONE_DRIFT drift.return, cents.txt, ../../reading/02_samcalc_v3_0.py, outbox.jsonl record 1, ../../input/target.md, ../../input/briefing.md, ../../input/method.md, ../THREE/outbox.jsonl, ../THREE/REPORT.md §Peer connections and reproducibility, ../FOUR/outbox.jsonl, ../FOUR/REPORT.md §The two possible directions
**Priority:** high

**ONE-03 | First possible drift**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, same pure triad model with twelve pitch classes. Distinct directed interval labels preclude drift in one or two changes. Three major thirds give 125/128.
**Artifacts:** REPORT.md §The shortest loop law
**Priority:** high

**ONE-06 | Distributed repair**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, pure chords with adjustable carriers, known n-change loop of D cents, continuous shifts. Minimum worst carrier correction is |D|/n.
**Artifacts:** REPORT.md §Starting again without a jump, cents.txt
**Priority:** high

**ONE-10 | Keyboard census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite exhaustive search of subsets of 24 triads under ONE-09 assumptions gives 180 size-12 selections in 15 transposition classes. Counts by cardinality 0–12 retained.
**Artifacts:** vocabulary.py, vocabulary.txt, REPORT.md §Vocabulary search method and §A twelve-key keyboard can keep exactly twelve triads pure
**Priority:** high

**ONE-20 | Exact sign conversion**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc enclosure and outside SAM difference constraints. At the three tested bounds each simple 24-node cycle has doubled weight Ua+Vb with |V|≤240. Replacing a,b by 200000,1600120 preserves signs and leaves at least 60 units for positive cycles, enough for strict decrements.
**Artifacts:** REPORT.md §Finite lower-bound argument, exact.cpp, ratio.txt, ../../reading/02_samcalc_v3_0.py, test22.txt, test27.txt, test31.txt
**Priority:** high

**ONE-25 | Short failing score**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-24 with nonempty options d_i. Parallel lower-bound propagation supplies a failing walk of at most 2+Σ(d_i−1) occurrences if no fixed table exists. For 24 triads supported on K keys this gives 2K−22.
**Artifacts:** REPORT.md §Does knowing the whole score help?, outbox.jsonl record 8
**Priority:** high

**ONE-27 | Adaptive detection with and without resets**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, 636 labelled minimum keyboards, exact common-note measurements. A jump ≥128/125 is forced in three adaptive pairs with resets using magnitude. Two signed queries fail, and even three signed queries fail when linked.
**Artifacts:** REPORT.md §Choosing the next test from the last answer, covers.py, covers.json, probes.py, masks.json, adaptive.py, adaptive.txt
**Priority:** high

**ONE-31 | Three and five magnitude bins**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-29 setting. Grouping answers into zero, small and ≥128/125 requires eight adaptive tests. Distinguishing all three large ratios separately needs seven.
**Artifacts:** REPORT.md §How the finite decisions were made, covers.py, covers.json, probes.py, masks.json, adaptive.py, identify.py, decision.py, decision_coarse.txt, decision_robust.txt, best_coarse8.json, best_robust7.json, audit_trees.py, audit_trees.txt
**Priority:** high

**ONE-33 | Nine decoder traversals**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 636 normalized layouts. Direct site-ratio traversal of each of nine retained adaptive trees returns the original index for every layout.
**Artifacts:** REPORT.md §How the finite decisions were made, audit_trees.py, audit_trees.txt, decoder.py, covers.json, tree_equal.json, tree_magnitude.json, tree_signed.json, best_signed7.json, best_magnitude7.json, best_four7.json, best_robust7.json, best_coarse8.json, best_equal10.json
**Priority:** high

**ONE-34 | Retained log evaluation**
**Status:** Unconditional
**Summary & key equation(s):** SLC, retained ONE_DRIFT operand. Both endpoints of the certified 256-bit evaluation of ln(80/81) are negative. Independent signs on the noise comparison place ε between 9.77628 and 9.77629 cents.
**Artifacts:** REPORT.md §Native evidence and controls, native_inputs.py, drift.json, drift.submitted.json, drift.return ONE_DRIFT, reuse.json, reuse.submitted.json, reuse.return ONE_REUSE, lo.json, lo.submitted.json, lo.return ONE_LO, hi.json, hi.submitted.json, hi.return ONE_HI
**Priority:** high

**ONE-37 | False return-home control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SLC control_outcome FAILED_AS_DECLARED. The GEN6 check at result/output/exact_zero rejected exact closure for the four-chord 80/81 loop.
**Artifacts:** REPORT.md §Native evidence and controls, drift.json, drift.return ONE_DRIFT, control2.py, control2.json, control2.submitted.json, zero2_job.json, control2.return ONE_FALSE_ZERO2
**Priority:** high

**ONE-40 | Independent cycles and a sufficient cut**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-38. Disjoint closed paths have dependent periods by signed crossing count. Two independent cycles force a meeting or three-path network after pruning. A connected rank-two cut carrying independent periods with E edges realizes every chord on ≤N+E+1 keys by sector lifts.
**Artifacts:** REPORT.md §A crossing fact, §Lower bound and §Upper bound
**Priority:** high

**ONE-41 | Median evaluation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, any three integer terminals with coordinate medians X,Y,Z and ranges R_x,R_y,R_z for x,y,x+y. The minimum three-arm cost is (R_x+R_y+R_z+|X+Y−Z|)/2, attained at (X,Y).
**Artifacts:** REPORT.md §Computing the network without a grid search
**Priority:** high

**ONE-43 | Branching saves two keys**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, twelve names modulo (2,2),(−2,4), ONE-38 tuning. L=6 by three arms of length two and pair distances four. Two independent loops cost at least eight. K=19.
**Artifacts:** REPORT.md §A whole family with the rectangle answer
**Priority:** high

**ONE-46 | Infinite family missing by one**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, N=3k²−2, k≥3 in ONE-45. Both free and cyclic minima equal N+2+3k. Loss two is excluded by reduction modulo three at the shorter length.
**Artifacts:** REPORT.md §An exact arithmetic test for the best possible size
**Priority:** high

**ONE-47 | Reduction to period bases**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-38 lattices. An extra lattice point in a nonbasis terminal triangle replaces a farthest vertex of its positive support without increasing cost and strictly reduces index relative to the period lattice.
**Artifacts:** REPORT.md §Finite comparison
**Priority:** high

**ONE-48 | Search through network length 90**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, exhaustive integer basis comparison for ONE-45 grids. At N=7…2592 unrestricted excesses 0,1,2 occur 1923,637,26 times. Cyclic counts are 1736,819,31. First excess two is at 463 in both settings. No above-cap determination from zero file entries.
**Artifacts:** REPORT.md §Finite comparison, grids.cpp, grids, grids.csv, grid_stats.py, grid_stats.txt
**Priority:** high

**ONE-50 | Independent equality census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, N=17…2700. ONE-45 matches ONE-48 for every threshold. First success counts at p=0,1,2 and misses respectively 1545,425,15,699 unrestricted and 1249,526,15,894 cyclic.
**Artifacts:** REPORT.md §Finite comparison, grids.cpp, grids.csv, criterion.py, criterion.txt
**Priority:** high

**ONE-56 | Periodic matching census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 setting with disjoint pairs invariant under adding 1,2,3,4,6 semitones. Respectively 6,36,126,548,18900 perfect matchings. First tested successful period three signed and magnitude, four for four bins.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, periodic.py, periodic.txt, fixed.py, identify.py, probes.py, adaptive.py, masks.json, covers.py, covers.json
**Priority:** high

**ONE-58 | Twelve-test obstruction with coarser readings**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 model. Requiring each test to distinguish every singleton change at its endpoints leaves 0,12,84,144,144 eligible pairs in binary, three-bin, four-bin, magnitude and signed channels. Only one possible three-bin matching remains and produces 388 codes.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, singles.py, singles.txt, contrast.py, coarsefit.txt, fixed.py, identify.py, adaptive.py, probes.py, masks.json, covers.py, covers.json
**Priority:** high

**ONE-59 | Binary and ternary mask constraints**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, 144 predetermined tests on ONE-54 layouts. Binary and three-bin channels yield 198342 and 185592 distinct separating masks. Star obligations force minimum chord degrees two and one respectively.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, hitting.py, hitting.txt, short.json, binary_data.py, binary.dat, ternary.py, ternary.dat, ternary.txt, binary.cpp, ternary.cpp, fixed.py, identify.py, adaptive.py, probes.py, masks.json, covers.py, covers.json
**Priority:** high

**ONE-66 | Chain cut matters**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, 145 block schedules under chain.py convention. Initial complete cyclic three-bin code fell to 617 identities on opening at its end. A different 23-change walk preserves all 636, optimal by ONE-54. Best tested three-bin cycle retained six successful cuts.
**Artifacts:** REPORT.md §When a measurement goes missing, chain.py, chain.txt, chain2.txt, fixed.py, identify.py, adaptive.py, probes.py, covers.py, covers.json, masks.json
**Priority:** high

**ONE-70 | Short parity anchor for rhythms**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, peer TWO binary rhythm proof, odd M. Disjoint Fourier supports of slice sum h and difference u imply hu=0 modulo X^M−1 by evaluation. Modulo two this gives u²=0, hence u=0 modulo two by permutation of exponents, forcing the signed bit differences to vanish.
**Artifacts:** ../TWO/universal.md Step 1, ../TWO/phase_original.md, outbox.jsonl record 15, ../TWO/outbox.jsonl (2087 s), REPORT.md §Exchange note and next question
**Priority:** high

**ONE-73 | Finite cycle reduction for interval tolerance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, occurrence-key graph for ONE-71. A positive optimum is absolute drift divided by length on a simple cycle of at most K edges. Enumerate singleton sets modulo transposition and inversion and all remaining occurrence partitions, rejecting negative cycles. The integer scaling preserves threshold signs for K≤20.
**Artifacts:** REPORT.md §A second budget curve, tolerance.cpp, sweep.py, sweep.txt, ratio.txt, pure12.txt, pure13.txt, pure14.txt, pure15.txt, pure16.txt, pure17.txt, pure18.txt, pure19.txt, two_slots.cpp, sweep_two.py, sweep_two.txt, two_slots20.txt
**Priority:** high

**ONE-80 | Independent difference-constraint seam check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-76. Corrected endpoint filters give 113 placements at 23 keys and 133 at 24 keys. Bellman–Ford rules out errors strictly below f/9 and f/10 respectively. Closed f/10 succeeds.
**Artifacts:** REPORT.md §The remaining finite count, seam.py, cap2.py, accurate.txt, cap10closed.txt
**Priority:** high

**ONE-83 | Twenty-key limit with doubled names**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, all 24 triads, at most two keys per name and at most twenty total. Worst internal error b/3−a is optimal. The strict occurrence search tests 204 singleton representatives with 51 viable before partitioning. The eighteen-key tuning attains the bound.
**Artifacts:** REPORT.md §Two versions per name, two_slots.cpp, two_slots, sweep_two.py, sweep_two.txt, two_slots20.txt, ratio.txt, tuning_levels.py, tuning_levels.txt
**Priority:** high

**ONE-21 | Numerical lead**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, SciPy 1.17.0 exploratory MILP under ONE-18 assumptions. Candidate plateaus found for 21–24 and 28–31. Default Python lacked SciPy. ONE-18 gives exact results independently.
**Artifacts:** REPORT.md §Intermediate budgets and §Finite lower-bound argument, explore.py, explore.txt, fit21.json, fit22.json, fit23.json, fit24.json, fit28.json, fit29.json, fit30.json, fit31.json
**Priority:** medium

**ONE-22 | Optimizer limits**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, same MILP as ONE-21. Time limit at K=25,26,27. K=27 objective about 10⁻⁶ cents below exact minimum, superseded by ONE-18. No control_outcome returned.
**Artifacts:** REPORT.md §Finite lower-bound argument, explore.py, explore.txt, fit25.json, fit26.json, fit27.json, test27.txt
**Priority:** medium

**ONE-23 | Superseded strict-cycle margin**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, preliminary scaling A=20000,B=160012 had guaranteed positive margin 6 against up to 24 strict decrements. Replaced in ONE-20. The three infeasibility decisions agreed.
**Artifacts:** REPORT.md §Finite lower-bound argument, pilot/exact.cpp, pilot/test22.txt, pilot/test27.txt, pilot/test31.txt, pilot/positive23.txt, pilot/positive28.txt, exact.cpp
**Priority:** medium

**ONE-32 | Greedy identification baseline**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-29 setting. Minimum sum of squared child counts at each node gave worst depths 8 signed, 8 magnitude and 10 equality with four depth-eight leaves. Improved by ONE-28 and ONE-29.
**Artifacts:** REPORT.md §How the finite decisions were made, covers.py, covers.json, probes.py, masks.json, adaptive.py, identify.py, identify.txt, tree_equal.json, tree_magnitude.json, tree_signed.json, audit_trees.py, audit_trees.txt
**Priority:** medium

**ONE-36 | Misaddressed zero control**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SLC control_outcome FAILED_AGAINST_DECLARATION. A missing outer result field caused KeyError before comparing exact_zero. Corrected separately in ONE-37.
**Artifacts:** REPORT.md §Native evidence and controls, drift.json, drift.return ONE_DRIFT, control.py, control.json, control.submitted.json, zero_job.json, control.return ONE_FALSE_ZERO
**Priority:** medium

**ONE-49 | Initial one-bend attempt**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, comparing unrestricted ONE-45 with the finite length-90 search. Restricting p≤1 missed 15 feasible N beginning at 49. ONE-45 and ONE-50 resolve this. No control_outcome returned.
**Artifacts:** REPORT.md §Finite comparison, grids.cpp, grids.csv, defects.py, defects.txt, bends.py, bends.txt (empty mismatch list)
**Priority:** medium

**ONE-53 | Density lemma**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, elementary number theory. Prime divisors q≡2 mod 3 of integral Q(x,y) divide both coordinates. The product of allowed densities tends to zero by comparison of ordinary and signed Euler products.
**Artifacts:** REPORT.md §A reversal at large sizes, Elementary density argument
**Priority:** medium

**ONE-57 | Random matching attempt**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, ONE-54 model. In 5000 seeded matching attempts the best numbers of distinct codes were 629 signed, 629 magnitude, 615 four bins, 537 three bins and 281 binary. No control_outcome returned. ONE-55 resolves the full four-bin task.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, fixed.py, fixed.txt, identify.py, probes.py, adaptive.py, masks.json, covers.py, covers.json
**Priority:** medium

**ONE-62 | Relaxed hitting-set search**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, ONE-54 binary model, SciPy pilot. Short-mask linear minimum approximately 18, integer 24 with 591 codes. Enlarged masks gave 26 candidates short of separation, including timeouts. Exact augmentation found four 27-test lists, eight 28-test and two 29-test. Superseded by ONE-61. No control_outcome returned.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, hitting.py, hitting.txt, short.json, hitfit.py, hitfit.txt, augment.py, augment.txt, trial27.txt, codes_equal27.csv, fixed.py, identify.py, adaptive.py, probes.py, covers.py, covers.json, masks.json
**Priority:** medium

**ONE-63 | Three-bin orbit completion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-54 three-bin pilot. Adding masks for missed layouts and transpositions gave lists of 12,16,16 tests with 388,635,636 distinct codes. Final coverage checked separately.
**Artifacts:** REPORT.md §Finite lower bounds for fixed lists, coarsefit.py, coarsefit.txt, ternary.dat, static_cards.py, codes_coarse.csv
**Priority:** medium

**ONE-68 | First binary list could not be joined**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, first 26-edge ONE-61 list. Adding a single pair or removing one and adding two distinct pairs fails to give a connected Euler schedule retaining all identities. No control_outcome returned. ONE-69 uses a different list.
**Artifacts:** REPORT.md §A yes-or-no test played continuously, walk_equal.py, walk_equal.txt, repair_walk.py, repair_walk.txt, joined.txt, static_cards.txt, fixed.py
**Priority:** medium

**ONE-84 | Connected maximum-degree cases**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, ONE-69 finite search, connected binary test graphs with at most 27 distinct edges and at most two odd vertices. Maximum degrees 8 and 7 fail, 6,5,4 succeed.
**Artifacts:** REPORT.md §A yes-or-no test played continuously, binary.dat, linked_equal.cpp, linked_equal, connected.txt, repair_walk.py, joined.txt
**Priority:** medium

**ONE-86 | Mixed error question**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, all 24 triads on twenty fixed keys, fixed cards. The optimum worst jump with every internal error at most one cent remains open here. ONE-18 fixes the zero-tolerance endpoint and ONE-74 excludes the universal optimum at this budget.
**Artifacts:** REPORT.md §Exchange note and next question, §A small relaxation eliminates eight keys and §The exact price of a smaller retuning
**Priority:** medium

**ONE-04 | Discovery payload**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM retained discovery FAILED with extra payload.source_binding. No control_outcome returned. The local observation concerns wrapper fields only.
**Artifacts:** REPORT.md §Starting point and evidence, discover.json, discover.submitted.json, ONE_DISCOVER discover.return
**Priority:** low

**ONE-35 | Wrapper output parsing**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM interface. Initial full-file JSON parse of ONE_DRIFT failed on trailing wrapper text before new inputs were generated. First-object decoding corrected this for ONE-34. No control_outcome returned for local error.
**Artifacts:** REPORT.md §Native evidence and controls, drift.return ONE_DRIFT, native_inputs.py
**Priority:** low

**ONE-81 | Missing level term in pilot**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Early comparison used only y-coordinate cost despite unassigned levels away from the cycle. Its positive indication for strict f/9 was superseded by the full interval costs in ONE-79 and ONE-80. No control_outcome returned.
**Artifacts:** REPORT.md §The remaining finite count, pilot/cap2.py, pilot/cap2.txt, cap2.txt, seam.py, cap2.py
**Priority:** low

**ONE-82 | Preliminary root filter and key cap**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Early comparison used raw root levels, giving 672 placements at 23 keys. Early closed ten-step cap trials omitted initial cycle length when limiting new splits. Full shared-endpoint and length checks replace those diagnostics in ONE-80. No control_outcome returned.
**Artifacts:** REPORT.md §The remaining finite count, pilot/root_compare.py, seam.py, cap9.txt, cap10.txt, cap11.txt, cap12.txt, cap10_21.txt, cap10_22.txt, cap10_23.txt, cap10_24.txt, cap9_21.txt, cap9_22.txt, cap9_23.txt, cap9_24.txt, cap2.py, accurate.txt
**Priority:** low

**ONE-85 | Capability route**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM installation metadata. The top-level launcher missed its selected menu file. Direct use of the installed revision's capability menu supplied 254 operations. No control_outcome returned.
**Artifacts:** REPORT.md §Starting point and evidence, READING_NOTES.md, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md, reconcile.py, reconcile.txt
**Priority:** low
