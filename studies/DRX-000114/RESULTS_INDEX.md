# DRX-000114 · Music Mathematics

[Study guide](SUMMARY.md) · [Reproduction and evidence](../../features/DRX-000114/README.md)

All 310 entries preserve the original result IDs, priorities and assessments. Resolve artifact paths under the matching peer folder in Evidence.zip.

Keywords · mathematics of music, just intonation, syntonic comma, split keys, rhythm reconstruction, cyclic autocorrelation, stencil, spectral twins, vibrating strings, inverse vibration, Fourier phase, stereo localization, signal processing.

## Harmony · [ONE report](peers/ONE/REPORT.md)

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

## Rhythm · [TWO report](peers/TWO/REPORT.md)

**TWO-51 | Exact universal binary tap thresholds**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known finite cyclic period, binary identical hits, exact coincidence counts at every offset list through indicated order. Four directed taps identify up to translation. Eight taps summed over both orientations identify up to translation and reflection. TWO-48 attains both lower bounds even with known adjacent waits and allowing one global reflection.
**Artifacts:** REPORT.md §§The sharp universal answer, An upper bound for every loop, Odd loops have exact universal thresholds, universal.md, compact.py, compact.txt, compact_section.md, odd.py, odd.txt, layers.py, half.py, outbox.jsonl lines 27–31 and 38
**Priority:** highest

**TWO-56 | Weighted universal upper bound sharpened**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known cyclic period and rational weights with translated products allowing repeated positions. Directed orders through six suffice. Five-factor lower power-of-two comparisons with six-factor top comparisons orient from ten unordered taps, improving TWO-46. One common factor cancellation reduces 5+6 to 9.
**Artifacts:** REPORT.md §What changes when hits carry accents?, accents_section.md, outbox.jsonl lines 32–34
**Priority:** highest

**TWO-58 | Three levels attain both weighted limits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Gate 11 selects TWO-57 at residue zero, otherwise TWO-48 private four-tap construction with primes 13,17,19,23. Reversing the first only leaves directed products through five and unoriented through nine unchanged on period 223092870. Ten distinct offsets in accents.txt give difference −4. Hence rational-weight thresholds six and ten are sharp.
**Artifacts:** REPORT.md §§A three-level lower bound, Eight are sometimes required, accents_section.md, accents.py, accents.txt, odd.py, layers.py, half.py, outbox.jsonl lines 34
**Priority:** highest

**TWO-59 | Arbitrarily many categorical marks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Exact translated counts of prescribed symbols on a known cyclic grid over any finite alphabet allowing ≥2 labels. Mixed pair spectra force one shared phase per frequency. Binary proof extends across indicator channels, giving sharp universal orders four directed and eight summed over orientations.
**Artifacts:** REPORT.md §Why the kind of accent measurement matters, real_section.md, universal.md, odd.py, odd.txt, layers.py, half.py, outbox.jsonl lines 36
**Priority:** highest

**TWO-61 | Unrestricted real marks need a whole period**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. On any N≥3 cyclic grid with unrestricted real marks and repeated-position translated products, worst-case threshold is N for directed or direction-blind readings. A strictly positive cosine-phase family forces N. Centered subgroup relations and pairwise trigonometric alignment achieve the generated subgroup order n≤N.
**Artifacts:** REPORT.md §§Why the kind of accent measurement matters, Upper bound for unrestricted levels, real_section.md, outbox.jsonl lines 35–36
**Priority:** highest

**TWO-52 | Binary moment shortcut to torsion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Equal directed binary four-decks imply every integer power of the Fourier ratio preserves all four-products. Every inverse word u satisfies Σu²(u−1)²=0, so all are bits. Finiteness forces roots of unity, reducing the odd part to characters times signs. This shortens TWO-50.
**Artifacts:** REPORT.md §§Step 2 and Step 3, universal.md, phase_original.md, simplify.py.txt, outbox.jsonl lines 31
**Priority:** highest

**TWO-49 | Binary parity anchor**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For a binary loop on Z/L × Z/M, L>1 a power of two and M odd, with some odd first frequency present, even and odd first frequencies share an odd-clock projection. Opposite slice sum and difference agree mod two. Disjoint support would force both zero there. Equal four-decks therefore normalize all first-coordinate phases by translation.
**Artifacts:** REPORT.md §Step 1. Match the power-of-two coordinate, universal.md, outbox.jsonl lines 25–31
**Priority:** highest

**TWO-48 | Odd-period sharpness**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Odd clocks on CRT coordinates (5,7,11,13) and (17,19,23,29) as defined in REPORT.md, interleaved by a ternary gate on 3234846615 ticks. Reverse one clock only. Adjacent waits, directed probes ≤3 and separately unoriented probes ≤7 agree. Eight offsets in odd.txt give summed difference one.
**Artifacts:** REPORT.md §Eight are sometimes required, odd.py, odd.txt, layers.py, half.py, outbox.jsonl lines 24, 28
**Priority:** highest

**TWO-62 | An eight-hole discriminator within 30 ticks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Interleave U={0,1,3,4,5,6,7,10} mod 16 and V mod 135 defined in REPORT.md by residue lifts modulo 27 and 5. Reversing U preserves all waits and all unoriented ≤7 taps. At 0,1,2,3,6,7,14,29 summed counts are 3 versus 2 on 4320 ticks. Exact singleton proof and full private triple check.
**Artifacts:** REPORT.md §An eight-tap example with a 30-tick test, compact_section.md, compact.py, compact.txt, layers.py, half.py, outbox.jsonl line 37
**Priority:** highest

**TWO-64 | Minimum eight taps within the minimum span**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for TWO-62. Probe 0,1,2,3,5,6,9,14 gives 2 vs 1. All full unoriented clips match through span 13. Positive multiplicity difference sums are 224 at span 14 and 512 at span 15. Private reversal asymmetry starts at spans 4 and 7, so the slower onset on the 135-clock controls the lower bound.
**Artifacts:** REPORT.md §Fifteen ticks suffice, chance_section.md, privateclips.py, privateclips.txt, localwords.py, localwords.txt, randomprobe.py, shortscan.py, shortscan.txt, reach.py, odd.py, layers.py, half.py, outbox.jsonl line 37
**Priority:** highest

**TWO-67 | Exact adaptive error law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM with SAM native log. TWO-62, equal priors, T independent hidden uniform translations and fair directions, ≤8 all-rest taps per trial. Coupling and a one-sided optimum give minimum error (2159/2160)^T/2 even with adaptive settings. Mean 2160 trials to fire on first loop. TWO_WAIT EXACT_LOG_EXPRESSION.
**Artifacts:** REPORT.md §Repeating the test, chance_section.md, randomprobe.py, randomprobe.txt, odd.py, layers.py, half.py, wait.json, wait.submitted.json, TWO_WAIT TWO_WAIT.return TWO_WAIT.json, outbox.jsonl line 37
**Priority:** highest

**TWO-53 | Adaptive direction recovery**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary period N, s count plus reverse and d count minus reverse. For |A|,|B|≤4, d(A)d(B)=2Σ_t s(A∪(B+t))−s(A)s(B). One nonzero reference recovers a global orientation with O(N⁴) direction-blind settings using ≤8 taps.
**Artifacts:** REPORT.md §From identifiability to an actual recorder, decoder_section.md, recover.py align, recover.txt, outbox.jsonl lines 30
**Priority:** highest

**TWO-54 | Phase equations and period**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For nonempty binary loops with exact consistent directed data through order four, integer triangular reduction of supported phase equations has full column rank, any solution recovers a translate, and positive pivot product equals minimal period.
**Artifacts:** REPORT.md §Solving for the rhythm, decoder_section.md, recover.py directed, recover.txt
**Priority:** highest

**TWO-24 | Correlations of every order from varied waits**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, sampling. For integer r≥2, known width w, repeated cells and known spacing inventory >w with at least r distinct values, all r-tap counts of span ≤w recover the corresponding internal counts, directed or summed under reversal. Cyclic square identity followed by det(x_i^k)≠0. For r=3 this removes the fold from TWO-15 and TWO-17.
**Artifacts:** REPORT.md §A simpler proof and a higher-order sampling law, arrangement.py matrices and known, outbox.jsonl lines 13–14
**Priority:** highest

**TWO-30 | Full linear nullity formula**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For r≥2 and any nonempty finite spacing inventory >w, arbitrary real internal gap arrays of order r spanning ≤w, directed or reversal-summed. Nullity is the coefficient in REPORT.md §General rank formula from permutation traces on the determinantal complex, depending only on distinct spacings. For s<r distinct k_j, Σ(k_j−w−1)>w−r+1 suffices for zero nullity.
**Artifacts:** REPORT.md §§General rank formula for any spacing inventory, Proof of the counting formula, ranklaw.py count, outbox.jsonl lines 16
**Priority:** highest

**TWO-36 | Sharp stability power**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For fixed order r≥2, w≥r−1, r spacings w+1+jh for j=0…r−1 and integer h≥1, raw ordered gap map or reversal-symmetric restriction in inherited Euclidean norm. Least eigenvalue ≍_r (1+w/h)^(−2r+2), by coefficient differences and a smooth alternating cofactor trial.
**Artifacts:** REPORT.md §How much should the waits vary?, stability.py, stability.txt, arrangement.py, ranklaw.py, outbox.jsonl lines 19–20
**Priority:** highest

**TWO-37 | Best order at fixed tick budget**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, same linear measurement norms, r distinct waits >w with total excess over r(w+1) at most B₀≥r(r−1)/2. Best minimum eigenvalue ≍_r min(1,(B₀/w)^(2r−2)). Arithmetic progression achieves the order and determinant expansion bounds every design.
**Artifacts:** REPORT.md §No design of the same length improves the power, outbox.jsonl lines 20
**Priority:** highest

**TWO-28 | Linear nullity with one fewer spacing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, linear sampling of real gap arrays of order r≥2 and width w. With exactly r−1 distinct integer spacings k_j>w, nullity equals cyclic (directed) or dihedral (reversal-summed) exponent orbits of degree rw−Σk_j with only even stabilizers. Cofactors generate all relations.
**Artifacts:** REPORT.md §One fewer spacing value gives an exact nullity law, outbox.jsonl lines 15
**Priority:** highest

**TWO-29 | Sharp spacing diversity threshold**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under TWO-28. Directed failure begins at degree D=0 for odd r, 1 for even r. Direction-blind thresholds for r mod 4 = 0,1,2,3 are 2,0,1,3. At w=r(r−1), k_j=w+j an alternating orbit gives failure. Best uniform count r for linear identification. No binary-realizability implication.
**Artifacts:** REPORT.md §Exact thresholds, outbox.jsonl lines 15
**Priority:** highest

**TWO-17 | Sharp orientation threshold for many copies**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For m≥3 identical endpoint-containing width-w cells at known cyclic spacings all distinct >w, unoriented three taps through s−w with s the smallest neighboring sum suffice for identification. Endpoint fold recovers H up to reflection at 2min(k)−w. The first adjacency polynomial is nonzero even with ties. For asymmetric H shorter clips and all echoes coincide with the cell mirror.
**Artifacts:** REPORT.md §From three copies to a whole arrangement, §Three taps suffice for known geometry even at close spacing, outbox.jsonl lines 11
**Priority:** highest

**TWO-18 | Four-tap arrangement recovery**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For m≥3 identical rest cells containing endpoints at 0,w with known distinct spacing inventory >w, unoriented histograms up to four taps recover cell and order up to reflection and rotation by increasing spacing sums, span at most sum of two largest labels minus w. At each tied sum two interior taps separate the translated cells.
**Artifacts:** REPORT.md §When the order is unknown, outbox.jsonl lines 11–12
**Priority:** highest

**TWO-19 | Blind four-tap sweep**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. With m≥3 and period known, unknown endpoint-containing width-w rest cell and unknown distinct spacings >2w, short echo divisibility recovers w. At each d<N interior taps distinguish adjacent pairs summing to d from a single spacing d, permitting complete dihedral recovery.
**Artifacts:** REPORT.md §Without the spacing list in the wide case
**Priority:** highest

**TWO-20 | Fourth tap necessary at first distinguishing span**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For the two listed 13-copy orders of H={0,1,3}, all shorter clips agree below span 29. At span 29 every direction-blind histogram of ≤3 taps agrees by FJ=JF, while summed four-rest counts at 0,4,5,29 differ by one.
**Artifacts:** REPORT.md §Why a fourth tap can be necessary at the first informative span, outbox.jsonl lines 12
**Priority:** highest

**TWO-15 | Positive square identities and endpoint recovery**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Given w<a<b<c integral and three identical endpoint-containing rest cells of width w, all unoriented coincidence histograms with ≤3 taps and span ≤S=a+b−w reconstruct up to dihedral symmetry. Sum-of-squares identities isolate internal pair counts and triangle sums. At 2a−w they recover f+mirror, leaving only the mirror test TWO-14.
**Artifacts:** REPORT.md §§Three taps suffice for known geometry even at close spacing, Removing the wide separation assumption, outbox.jsonl lines 9–10
**Priority:** highest

**TWO-13 | Sharp span down to adjacent cells**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Given period and three copies of H⊂{0,…,w} containing endpoints at unknown distinct integer spacings w<a<b<c, unoriented clips through S=a+b−w identify the loop. Gap multiplicities modulo three and unequal gaps q positions apart identify U in U A U B U C, q=|H|. Shorter clips fail for asymmetric cells.
**Artifacts:** REPORT.md §Removing the wide separation assumption, outbox.jsonl lines 8
**Priority:** highest

**TWO-11 | Sharp adaptive identification by three taps**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Given period and three copies of unknown rest cell H⊂{0,…,w} containing endpoints with unknown integer spacings a<b<c and a>2w, first E(r) indivisible by 3 gives a−w, last earlier positive gives w, subtraction of shifted internal echo gives b−w. Three taps of span ≤a+b−w suffice up to reflection and rotation. Both resources are necessary in worst case whenever asymmetric H exists.
**Artifacts:** REPORT.md §§Echoes themselves reveal the spacing, Recovering an unknown cell from one loop, A general rule for any repeated rest pattern, outbox.jsonl lines 7
**Priority:** highest

**TWO-33 | Sharp binary two-spacing ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For integer u<p<q, asymmetric U⊂{0,…,u} containing endpoints, V={0,p,p+q}, H=U+V versus K=U+mirror(V), w=p+q+u. Any common cyclic order using both a=2p+q and b=p+2q only has equal echoes and directed clips below span 2a−w. At that span the summed triple difference polynomial is −h z^(a−w)(U−mirror(U))(V−mirror(V)) with h the number of a-runs.
**Artifacts:** REPORT.md §A binary ambiguity and an exact two-spacing repair, switch.py, switch.txt, outbox.jsonl lines 17–18
**Priority:** highest

**TWO-35 | Orientation-free recovery from repeated spacings**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known width w and inventory of start spacings >w with at least two distinct values, minimum a, unknown order. Direction-blind ≤3 taps through 2a−w recover any binary endpoint-containing cell up to reflection. Pair counts give number of aa transitions and endpoint fold coefficient becomes minus the number of a-runs.
**Artifacts:** REPORT.md §General run-count correction, §Three taps suffice for known geometry even at close spacing, outbox.jsonl lines 18
**Priority:** highest

**TWO-02 | Almost two thirds of the loop**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, combinatorics. For integer d≥3 concatenate B(j)=23 followed by j−2 ones in the orders (d,d+1,d+2) and (d,d+2,d+1). All cyclic echoes and directed gap clip inventories through length 2d agree on 3d+3 hits. A single unoriented clip separates at 2d+1.
**Artifacts:** REPORT.md §How long can the order stay hidden?, outbox.jsonl lines 3–4
**Priority:** highest

**TWO-05 | Jointly shortest and sparsest probe**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary rhythms TWO-02 for integer d≥3. Uniformly translated tick clips agree through span 2d+3 including direction. Equally spaced rests at 0,d+2,2d+4 distinguish once versus never, attaining minimum span and cardinality.
**Artifacts:** REPORT.md §Shortest possible reach, triples.py, triples.txt shape (−1,−1,5), outbox.jsonl lines 6
**Priority:** highest

**TWO-42 | First global triple collisions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Complete dihedral census of nonempty binary rhythms through 24 ticks, equal waits and echoes required. First separately unoriented triple collisions at 18 (three pairs), first with globally aligned direction at 24 (two pairs). Displayed 18 pair separates at 0,1,2,5 with sums 2 vs 1.
**Artifacts:** REPORT.md §§Small periods and Enumeration detail, global4.py, global4.txt, half.py, half.txt, outbox.jsonl lines 21
**Priority:** highest

**TWO-43 | Interleaved chirality law**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. On 2pq ticks for coprime p,q put U on even and V on odd positions, compare with −U,V. For tap offsets 2A and 2B+1 unoriented difference is Δ_U(A)Δ_V(B)+Δ_V(A)Δ_U(B). Individual chirality orders j,k force at least j+k taps.
**Artifacts:** REPORT.md §Interleaved clocks, layers.py, eight.py, outbox.jsonl lines 22–23
**Priority:** highest

**TWO-45 | Eight necessary with unrestricted reach**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. TWO-43 with same p,U as TWO-44 and q=5005. V uses t=b(t) mod 7 if 13 divides t, t=b(t−1) mod 11 otherwise, b on mod 5 residues 1,4 gives 1,−1 respectively and zero elsewhere. Same waits, all ≤7 unoriented probes agree. Taps 0,1,2,6,10,21,23,177 sum to 2 versus 1.
**Artifacts:** REPORT.md §Eight taps, eight.py, eight.txt, layers.py, half.py, outbox.jsonl lines 23
**Priority:** highest

**TWO-65 | Random placement ceiling**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for TWO-62, ≤8 all-rest taps, independent uniform hidden translation and fair direction. Private four-tap contrast maxima 1 and 2 give sharp probability difference 1/2160. Initial long CRT stencil achieves 4 vs 0, as does 0,1,2,3,14,15,42,43.
**Artifacts:** REPORT.md §Fifteen ticks suffice, chance_section.md, randomprobe.py, randomprobe.txt, reach.py, reach.txt, odd.py, layers.py, half.py, outbox.jsonl line 37
**Priority:** highest

**TWO-50 | Odd Fourier ratios become translations modulo two**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For directed four-deck equality after TWO-49 or with L=1, generator ratios on an odd subgroup H of order d are a character times signs or norm-one conjugates in Q(ζ₃), constant on generator residues modulo 3H. Their denominators are odd and reduction yields compatible subgroup characters over the binary field extension.
**Artifacts:** REPORT.md §§Step 2 and Step 3, phase_original.md, universal.md, outbox.jsonl lines 27–29
**Priority:** highest

**TWO-09 | Single-loop reconstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Three copies of rest set H⊂[0,w] on integer ticks containing both endpoints, known integer spacings a<b<c with a>2w. Short echoes and unoriented three-hole sums at S=a+b−w determine H oriented by abc. They give product and sum coefficients of F and G=z^(w+b−a)F(1/z), with G₀=0.
**Artifacts:** REPORT.md §Recovering an unknown cell from one loop, outbox.jsonl lines 7
**Priority:** highest

**TWO-10 | Geometry from singleton gaps**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Given period N and three identical rest cells of unknown width w with occupied endpoints and unknown distinct integer spacings a<b<c, a>2w, the first two singleton consecutive-rest gaps give a−w,b−w. Earlier gap lengths counted with multiplicity sum to 3w. Unoriented clips through S=a+b−w therefore reconstruct up to rotation and reflection.
**Artifacts:** REPORT.md §Learning the geometry without labels
**Priority:** highest

**TWO-03 | Minimal sparse observation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, cyclic correlation. For TWO-02 with integer d≥3 the translated three-rest stencil (0,d,2d+6) occurs once versus zero. All one- and two-hole hit/rest histograms over uniform translations agree.
**Artifacts:** REPORT.md §Three taps against a long clip, triples.py, triples.txt, outbox.jsonl lines 5
**Priority:** highest

**TWO-07 | Arbitrary asymmetric rest pattern**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, three copies of H⊂{0,…,w} with endpoints present, spacings a<b<c integers, a>2w, compared in orders abc and bac. Symmetric H gives reflections. Otherwise equal echoes and all clips below span S=a+b−w coexist with an unoriented three-rest discriminator at S.
**Artifacts:** REPORT.md §A general rule for any repeated rest pattern, outbox.jsonl lines 7
**Priority:** highest

**TWO-34 | Playable 27-tick test**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. TWO-33 with U={0,1,3}, p=4,q=5, spacings 13,14. All directed 14-tick clips and all echoes agree. Equal-spacing rest test 0,7,14 gives 9 versus 8 placements (summed directions 18 versus 16).
**Artifacts:** REPORT.md §A binary ambiguity and an exact two-spacing repair, switch.py, switch.txt, outbox.jsonl lines 18
**Priority:** highest

**TWO-01 | Earliest simultaneous collision**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, cyclic rhythm combinatorics. Among nonempty binary pulse sets modulo rotation and reflection the first equal adjacent multiset and ordered delay counts occur at period 12. One adjacency bit separates the exhibited pair.
**Artifacts:** REPORT.md §First collision, census.py, census.txt, evidence.py, sam.txt, echo.json, echo.submitted.json, TWO_ECHO echo.return, echo.full.json, ../../reading/02_samcalc_v3_0.py, outbox.jsonl line 1
**Priority:** high

**TWO-63 | Shortest tap demonstration at twelve ticks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For TWO-01, positions 0,2,4 hit together once versus never. All pair histograms coincide and both smaller-span triple shapes 0,1,2 and 0,1,3 have identical counts. Minimum three taps with span four.
**Artifacts:** REPORT.md §First collision, census.py, census.txt, TWO_ECHO echo.full.json
**Priority:** high

**TWO-46 | Rational upper bounds before binary sharpening**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite Fourier analysis. On a known cyclic period rational-valued signals with repeated-offset product probes are determined by directed order six up to translation or unoriented order twelve up to dihedral action. Sharpened for binary signals in TWO-51.
**Artifacts:** REPORT.md §An upper bound for every loop, outbox.jsonl lines 23
**Priority:** high

**TWO-47 | Odd-order phase extension**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known odd cyclic period, binary signals or rational signals with repetitions allowed. Directed four suffices by generator sums and doubling at the mod-three exception, and unoriented eight by real-part products.
**Artifacts:** REPORT.md §Four suffice with direction, outbox.jsonl lines 24
**Priority:** high

**TWO-08 | Differential recovery**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, same three-copy geometry with known a<b<c, a>2w and H containing endpoints 0,w. Directional count differences at S recover f=1_H by f(x)−f(x−(b−a)). Summed orientations recover D=f−mirror(f) by the same recurrence, leaving symmetric occupancies unspecified by D.
**Artifacts:** REPORT.md §A general rule for any repeated rest pattern
**Priority:** high

**TWO-12 | Independent decoder sweep**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. 24,576 exact recoveries for all endpoint-containing rest cells of widths 0–10, a−2w∈{1,3}, b−a in (1,2,w+2), c−b∈{1,w+4}, both signs and translation by 2. Includes repeated parameters at w=0.
**Artifacts:** REPORT.md §Independent finite decoder check, decode.py, decode.txt
**Priority:** high

**TWO-14 | Sparse mirror test for close cells**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For specified endpoint-containing H of width w and w<a<b<c, relative order abc versus bac, one- and two-group assignments cancel in the summed three-tap difference D(x)−D(x−(b−a)) at span S. Any asymmetric cell is separable by three taps at this sharp span.
**Artifacts:** REPORT.md §§Removing the wide separation assumption, A general rule for any repeated rest pattern, outbox.jsonl lines 8
**Priority:** high

**TWO-16 | Census through 60 ticks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For 6≤N≤60 and all endpoint-containing binary cells of width 0≤w<a<b<c with integer start spacings summing to N, 5,591,440 candidates yield 2,744,744 equal full echo pairs. None differ in geometry or remain indistinguishable by unoriented triples through S=a+b−w.
**Artifacts:** REPORT.md §Census of the close-spacing question, overlap.py, overlap.txt, overlap2.txt, outbox.jsonl lines 10
**Priority:** high

**TWO-21 | Response mixture recovered**
**Status:** Unconditional
**Summary & key equation(s):** SAM native solve and cyclic rhythm combinatorics. For TWO-20's 303-tick loops all 239 summed probes through span 29 match. With linear averaging of counts, rows (1,1),(1,0) map weights (2/3,1/3) to (1,2/3). Native status CERTIFIED_SOLVE.
**Artifacts:** REPORT.md §Measuring a mixture, tie.py, tie.txt, READ.json, READ.submitted.json, TWO_READ TWO_READ.return TWO_READ.json
**Priority:** high

**TWO-22 | Triple mixture blind control**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM native. TWO-20 summed triple counts for 0,4,29 and 0,5,29 form identical rows (1,1). TWO_BLIND observed INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED.
**Artifacts:** REPORT.md §Measuring a mixture, tie.py, tie.txt, BLIND.json, BLIND.submitted.json, TWO_BLIND TWO_BLIND.return TWO_BLIND.json
**Priority:** high

**TWO-25 | Coefficient decoder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Binary endpoint-containing H of width w, sum and product of F and its width-w mirror known. Square-root recursion on their squared difference through degree w recovers H up to reflection, since first and last degrees of a nonzero difference sum to w.
**Artifacts:** REPORT.md §Runnable arrangement decoder, arrangement.py split, fold.py split
**Priority:** high

**TWO-26 | Executable SAMcalc arrangement checks**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc exact rational arithmetic. Both implementations recover both TWO-20 orders and all 1,536 tests with w=0…8, all binary endpoint-containing H, m=3,4,6, seed 114 permutations of consecutive spacings from w+1 known or 2w+1 blind. For w=8 known-list maximum distinct calls fell from 137 to 130.
**Artifacts:** REPORT.md §Runnable arrangement decoder, arrangement.py, exercise.py, exercise.txt, fold.py, exercise_fold.py, fold.txt, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**TWO-31 | Exact graded rank checks**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Formula and independent integer elimination agree in 918 tests for orders 2≤r≤7, widths r−1…min(9,r+4), both directions and all subsets of sizes 1…min(4,r) from w+1,…,w+4.
**Artifacts:** REPORT.md §Rank checks, ranklaw.py, ranklaw.txt, outbox.jsonl lines 16
**Priority:** high

**TWO-32 | Rank restored by a third spacing**
**Status:** Unconditional
**Summary & key equation(s):** SAM native. At r=3,w=6 reversal-summed gap coordinates, 9×9 rank 8 for spacings 7,8 and rank 9 for 7,8,9. Both EXACT_RANK. No control_outcome returned.
**Artifacts:** REPORT.md §Rank checks, ranklaw.py, ranklaw.txt, LOSS.json, LOSS.submitted.json, TWO_LOSS TWO_LOSS.return TWO_LOSS.json, GAIN.json, GAIN.submitted.json, TWO_GAIN TWO_GAIN.return TWO_GAIN.json, outbox.jsonl lines 16
**Priority:** high

**TWO-38 | Exact pair spectrum at the lower edge**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. r=2, spacings w+1,w+1+h, integer h,w≥1. Under reflection p↦w+1−p modulo h, paired residue classes of size l give minimum 2−2cos(π/(2l+1)), fixed classes 2−2cos(2π/(2l+1)). Take smallest.
**Artifacts:** REPORT.md §Exact spectrum for pair observations, stability.py, stability.txt, arrangement.py, ranklaw.py
**Priority:** high

**TWO-39 | Certified eigenvalue brackets**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc. Exact ordered-array matrices for r=2,3,4, widths and h in stability.txt, 20 bisections. At r=3,w=14, h=1 gives [5172645/2147483648,646581/268435456], h=7 gives [4194303/4194304,2097153/2097152].
**Artifacts:** REPORT.md §Certified numerical examples, stability.py, stability.txt, arrangement.py, ranklaw.py, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**TWO-40 | Exact best-conditioning threshold**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Any m≥1 copies, r≥2, w≥r, integer spacings >w. Raw ordered map has λ_min≤m, equality exactly when every spacing ≥2w−r+3 for directed r≥3, or ≥2w−r+2 on reversal classes or r=2. For w=r−1 only one coordinate, eigenvalue m plus (r−1) times the multiplicity of w+1.
**Artifacts:** REPORT.md §Exactly when the best possible minimum is attained
**Priority:** high

**TWO-41 | Half-complement reduction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Half-period complementation cancels odd sign correlations, so pair counts determine binary triples. Among nonempty binary half-complement loops modulo dihedral symmetry the first simultaneous wait and echo collisions occur at 24 ticks, two pairs. Tap set 0,1,2,5 separates by summed counts 4 vs 3 and 1 vs 2.
**Artifacts:** REPORT.md §Small periods, half.py, half.txt, outbox.jsonl lines 21
**Priority:** high

**TWO-44 | Seven taps necessary and sufficient**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. TWO-43 with p=12,U={0,1,3,4,5,8}, q=7,V={0,1,3}. Same adjacent waits, all unoriented ≤6 probes agree, 0,1,2,3,6,7,10 sums 1 versus 0. First U found by half-period search 3 through 6.
**Artifacts:** REPORT.md §Seven taps, layers.py, layers.txt, half.py, outbox.jsonl lines 22
**Priority:** high

**TWO-55 | Seven numerical proposals with exact replay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Seven inputs in recover.py use exact adaptive orientation, floating NumPy FFT and phase solve followed by exact directed count and orbit checks. All pass. Period-24 pair each uses 3,137 direction-blind settings for 544 translated stencil classes. Floating support cutoff 10^−5 is local.
**Artifacts:** REPORT.md §Try it, decoder_section.md, recover.py, half.txt, global4.txt, recover.txt
**Priority:** high

**TWO-57 | Six-point private clock**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. On 210 ticks U=1+(−1)^t times gate-selected zero-mean sign A(t mod 5) for 3|t or B(t mod 7) otherwise, A(±1)=1,A(±2)=−1,A(0)=0,B(±1)=±1, zero elsewhere. No directional contrast below six. Probe 0,0,126,70,70,100 gives 748 vs 752.
**Artifacts:** REPORT.md §A three-level lower bound, accents_section.md, accents.py, accents.txt, odd.py, layers.py, half.py, outbox.jsonl lines 32
**Priority:** high

**TWO-60 | Interpolation for fixed real levels**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Known set of s≥2 distinct real levels, repeated-position translated products allowed. Indicator interpolation gives upper orders 4(s−1) directed, 8(s−1) unoriented. Through-order information survives a common invertible affine recoding.
**Artifacts:** REPORT.md §Why the kind of accent measurement matters, real_section.md, outbox.jsonl lines 36
**Priority:** high

**TWO-66 | Reach versus contrast frontier**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for TWO-62, ≤8 unoriented all-rest taps. Maximum summed differences first reach 1,2,3,4 at spans 14,15,42,43 respectively. With zero count on one side maxima jump to 2 and 4 at 15 and 43. Simultaneous private maximum requires span 21 on the private grid.
**Artifacts:** REPORT.md §Tradeoff for at most eight all-rest taps, chance_section.md, shortscan.py, shortscan.txt, reach.py, reach.txt, randomprobe.py, odd.py, layers.py, half.py, outbox.jsonl line 37
**Priority:** high

**TWO-68 | Parity is optimal for the full eight-bit output**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. TWO-62 equal priors and one uniform hidden tick and fair direction, at most eight tapped bits observed. Inclusion-exclusion yields maximum total variation 8/135 and minimum error 127/270 by parity.
**Artifacts:** REPORT.md §Keeping all eight bits, chance_section.md, randomprobe.py, randomprobe.txt, odd.py, layers.py, half.py, outbox.jsonl line 37
**Priority:** high

**TWO-72 | Phase doubling diagnostic and parity shortcut**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. After binary normalization the four-factor relation gives β(4y)β(−2y)=β(y)² on each supported odd generator class. The first phase and parity proof was exchanged for checks. Convolution squaring permutes coefficients mod two on odd cycles, now used in both parity steps.
**Artifacts:** REPORT.md §What the intermediate approaches supplied, development.md, universal.md, phase_original.md, outbox.jsonl lines 29–31, ../ONE/outbox.jsonl line 15, ../THREE/outbox.jsonl line 26, ../FOUR/outbox.jsonl line 19, ../FOUR/REPORT.md §The two possible directions
**Priority:** high

**TWO-73 | Unknown close geometry from pairs alone**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. For three repeated endpoint-containing cells of unknown width w with w<a<b<c and a≤2w, does the period and full cyclic pair vector alone determine w,a,b,c? No differing geometry in TWO-16 through period 60. TWO-13 uses clip counts.
**Artifacts:** REPORT.md §§Census of the close-spacing question and What the intermediate approaches supplied, development.md, overlap.py, overlap.txt, overlap2.txt, outbox.jsonl line 10
**Priority:** high

**TWO-74 | Least period requiring eight**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM. Least period of a dihedrally inequivalent binary pair sharing adjacent waits and all direction-blind coincidence counts through order seven remains open. TWO-64 supplies period 4320 with a distinguishing stencil of span 14.
**Artifacts:** REPORT.md §A question to take forward, compact.py, compact.txt, compact_section.md, layers.py, half.py, shortscan.py, shortscan.txt, randomprobe.py, reach.py, odd.py, outbox.jsonl line 37
**Priority:** high

**TWO-06 | Endpoint-biased tap fails**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Outside SAM, TWO-02 for d≥3. Local observation only, no control_outcome returned. At span S=2d+4 the rest stencil 0,d,S allowing reflection occurs in both loops because S−d=L+1. Midpoint repair in TWO-05.
**Artifacts:** REPORT.md §Shortest possible reach
**Priority:** medium

**TWO-27 | Short matrix checks leading to TWO-24**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc. Short pair and triple matrices invert for spacing triples w+1+(0,h,2h), widths 1–12 with h=1 and widths 2–14 with h=2…5.
**Artifacts:** REPORT.md §Runnable arrangement decoder, fold.py matrices, arrangement.py matrices, ../../reading/02_samcalc_v3_0.py
**Priority:** medium

**TWO-70 | Initial two-spacing variant**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For U={0,1,3}, V={0,4,9}, spacings 13,14, reflecting U only in U+V preserves unoriented clips of span <14 by constant-spacing reflections. TWO-33 instead reflects V to preserve directed clips.
**Artifacts:** REPORT.md §What the intermediate approaches supplied, development.md, outbox.jsonl lines 17–18, switch.py, switch.txt
**Priority:** medium

**TWO-71 | Superseded five-tap binary bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary cyclic signals with exact coincidences. TWO-49 supplies a two-factor pure reference even at top valuation, giving five directed and ten unoriented by the comparison method. Superseded by TWO-51.
**Artifacts:** REPORT.md §§What the intermediate approaches supplied and Why ten suffice, development.md, accents_section.md, outbox.jsonl lines 25–28
**Priority:** medium

**TWO-04 | Return format and launcher recovery**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM tooling. Missing launcher target resolved by installed menu entry point. Default show footer caused JSON extra-data error and full view truncated. Used leading object and retained complete native file. No control_outcome returned.
**Artifacts:** REPORT.md §§Methods and Evidence handling, TWO_ECHO echo.return, echo.full.json, echo.submitted.json, READING_NOTES.md, ../../input/target.md, ../../input/briefing.md, ../../input/method.md, ../../reading/01_README.md, ../../reading/03_F-P2.md, ../../reading/04_F-P3.md, ../../reading/text/05_SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf.txt, ../../reading/06_CONTRIBUTING.md, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low

**TWO-23 | Input generation repair**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM tooling. Missing list bracket stopped task generation locally, hence no engine return or control_outcome. Bracket corrected before TWO-21 and TWO-22.
**Artifacts:** REPORT.md §Measuring a mixture, tie.py line 19, BLIND.json, READ.json
**Priority:** low

**TWO-69 | Ordered neighbor reversal**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For cyclic gap lists, reversing swaps counts of adjacent (a,b) and (b,a). Inequality is a sufficient chirality test. Exchanged with tuning peer.
**Artifacts:** REPORT.md §What the intermediate approaches supplied, development.md, outbox.jsonl line 2
**Priority:** low

## Resonance · [THREE report](peers/THREE/REPORT.md)

# Run 114 · THREE · Result index

Each numbered reference to another entry imports its stated model and hypotheses. Binary chains have fixed walls, equal spacing and unit massless links, masses 1 or 2, linear lossless transverse motion, orientation retained. The frequency variable x is dimensionless squared angular frequency. A driver reading is signed steady particular compliance at the first bead under unit force there. Complete data use both end drives and both end pickups. A pole-free tone excludes resonance on every finite binary chain. All mathematical results concern this model unless another domain is specified.

Paths refer to this peer folder. REPORT.md section names identify derivations. Run sources are ../../input/target.md, ../../input/briefing.md, ../../input/method.md and READING_NOTES.md. Native descriptions are ../../reading/00a_NATIVE_ENGINE.md and ../../reading/00b_CAPABILITY_MENU.md. For a native key the .json file is the task, .submitted.json is the bound input, .txt is the engine display, and .return.json where listed is the complete return used in place of the shortened display. Files containing original machine-specific metadata are evidence, separate from the public prose. Generate this inventory with index.py. The cross-reference check reconcile.py reads the retained files and writes to standard output (reconcile.txt).

**THREE-66 | All frequencies and many hidden tones**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Nonpalindromic binary block W or its reversal at each slot, common light separators, integer k≥1. If W and reversal share complete signed endpoint data on selected pole-free tones, recursive column gives 2^k labelled strings on 3^k blocks sharing all eigenfrequencies and all those data.  
**Artifacts:** REPORT.md, All the natural frequencies and The doubling rule, ../../reading/04_F-P3.md §18, grid.py, grid.txt, outbox.jsonl lines 27–28  
**Priority:** highest

**THREE-68 | Sharp k pickup count**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-66 with different first and last labels of W. For a known column and nonempty selected tone set, exactly k distinct interior sites identify the row under selectable endpoint drives. Bit supports 3^(k−1),4·3^(k−j) for j=2…k.  
**Artifacts:** REPORT.md, Why one sensor reads one bit, grid.py, grid.txt, outbox.jsonl line 29  
**Priority:** highest

**THREE-69 | 80-bead native spectra**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. THREE-66 at k=2 block 21212211. All four full polynomials agree coefficientwise, simple factors 1,7,72 in degree. Sites 2,11 resolve the rows at THREE-45 tone.  
**Artifacts:** REPORT.md, An 80-bead experiment, grid.py, grid.txt, gridcheck.py, gridcheck.txt, GRID0.return.json, GRID1.return.json, GRID2.return.json, GRID3.return.json, THREE_GRID0 (GRID0.json, GRID0.submitted.json, GRID0.txt), THREE_GRID1 (GRID1.json, GRID1.submitted.json, GRID1.txt), THREE_GRID2 (GRID2.json, GRID2.submitted.json, GRID2.txt), THREE_GRID3 (GRID3.json, GRID3.submitted.json, GRID3.txt), block.py, block.txt  
**Priority:** highest

**THREE-42 | Four changes hide all endpoint responses**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite fixed-wall binary chains at equal length with full two-end forcing and pickup. Four changes suffice densely in (0,4) at tones free of every pole. W=2 1^n M 1^n vs reversal, M=21221 or 22121. Positive quarter discriminant on compact interval gives THREE-40 count there.  
**Artifacts:** REPORT.md, Four changes and The construction and its count, four.py, four.txt, reverse.py, outbox.jsonl lines 20–21  
**Priority:** highest

**THREE-43 | Up to three changes cannot hide**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite fixed-wall binary chains at pole-free x>0. One, two or three changed beads cannot preserve full response by traces and determinant one.  
**Artifacts:** REPORT.md, Why full transfer, outbox.jsonl line 21  
**Priority:** highest

**THREE-52 | Nearly maximal simultaneous coincidences**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite fixed-wall binary chains with unit links, complete two-end responses. For every k≥1, n=11^k+1, 2212 followed by n lights and its reversal have exactly n=N−4 pole-free complete endpoint coincidences.  
**Artifacts:** REPORT.md, How many tones and Effective completion, mahler.py, mahler.txt, effective.py, effective.txt, finite.py, finite.txt, outbox.jsonl lines 22–24  
**Priority:** highest

**THREE-53 | Irreducible continuant family**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, algebraic number theory. For n=11^k+1 and k≥1, F_n=4(t−1)(t²−t−1)U_(n−1)−U_(n−2) is irreducible with n real roots in (−2,2), one nonreal pair. U monic light path.  
**Artifacts:** REPORT.md, How many tones and Effective completion, mahler.py, mahler.txt, effective.py, effective.txt, finite.py, finite.txt, outbox.jsonl lines 22–24  
**Priority:** highest

**THREE-73 | Spectral moments nearly coincide**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-66 with either featured N-bead block, light separator and L=(N+1)3^k−1. Two columns share exactly N eigenvalues. Power sums of normalized squared frequencies agree through L−3N−1 and first differ at L−3N.  
**Artifacts:** REPORT.md, Seventy-two frequencies, moments.py, moments.txt, grid.py, GRID0.return.json, GRID4.return.json, THREE_GRID0 (GRID0.json, GRID0.submitted.json, GRID0.txt), THREE_GRID4 (GRID4.json, GRID4.submitted.json, GRID4.txt), outbox.jsonl lines 31–32  
**Priority:** highest

**THREE-77 | Best two pickups**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-69 signed unit left drive at smallest quintic root. Independent absolute errors, unique optimal sites 5 and 14 with sharp radius 0.10589700969… vs 0.03968320001… for 2 and 11.  
**Artifacts:** REPORT.md, Where to fasten, placement.py, placement.txt, grid.py, ../../reading/02_samcalc_v3_0.py, outbox.jsonl line 34  
**Priority:** highest

**THREE-78 | One-cent allowance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-77 varying drive within ±1 cent. Fixed thresholds −0.324 and 0.3633 recover both bits with errors ≤0.095. At a common tone first-site mismatch ≤0.00007857.  
**Artifacts:** REPORT.md, A one-cent tuning allowance, drift.py, drift.txt, drift_bounds.py, drift_bounds.txt, grid.py, block.py, block.txt, ../../reading/02_samcalc_v3_0.py, outbox.jsonl line 34  
**Priority:** highest

**THREE-82 | Pickup budget curve**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-80, two sites selected from fixed bank after tone known. Exact subset union and interval optimization for budgets 2…13. Five guarantee 80.7078% rounded, four 47.9448%, thirteen needed and sufficient for every optimum.  
**Artifacts:** REPORT.md, Twelve tones and Reproduce placement, placement.py, placement.txt, grid.py, ../../reading/02_samcalc_v3_0.py, place12.py, place12.txt, dozen_task.py, dozen.py, dozen.txt, fixed.py, fixed.txt, radii.csv, bank.py, bank.txt, frontier.py, frontier.txt, outbox.jsonl line 33  
**Priority:** highest

**THREE-1 | One-tone ternary decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and inverse vibration. Finite fixed-wall binary masses, unit links, lossless signed first-site compliance at x=4/3 identifies arbitrary oriented words including length by 3/G=±2−3G_tail modulo three.  
**Artifacts:** REPORT.md, Why it always works, outbox.jsonl lines 3–4, ../../reading/text/05_SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf.txt p2,4  
**Priority:** highest

**THREE-19 | Universal rational tones**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. All nonempty oriented finite fixed-wall unit-link binary chains of unknown length. Signed first-site compliance finite and injective for rational x>0 iff x outside {j/2:1≤j≤7}.  
**Artifacts:** REPORT.md, Which tones work, half.py, half.txt, outbox.jsonl line 8  
**Priority:** highest

**THREE-20 | Phase-free universal tones**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite fixed-wall binary strings of unknown length, x positive rational. Magnitude loses universality at precisely two more x, 4/3 and 7/3. Three tail digits suffice to exclude the final six candidates by modular recursion.  
**Artifacts:** REPORT.md, Losing the sign, modular.py, modular.txt, outbox.jsonl line 9  
**Priority:** highest

**THREE-29 | Known length classification**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite fixed-wall binary model with known n. First failures for both readings at x=1,2 are n=1, at 1/2,3/2,3 n=2, at 5/2 n=4 and 7/2 n=26. Persist thereafter. Only extra magnitude failure 4/3 every n. Resolves THREE-28.  
**Artifacts:** REPORT.md, Known bead count, short.py, short.txt, sign.cpp, sign.txt, equal.cpp, equal.txt, modular.py, modular.txt, deep.cpp, deep.txt, recover.cpp, recover.txt, recover28.cpp, recover28.txt, witnesses.py, witnesses.txt, extra.py, extra.txt, corrected.py, U.return.json, V.return.json, THREE_U (U.json, U.submitted.json, U.txt), THREE_V (V.json, V.submitted.json, V.txt)  
**Priority:** highest

**THREE-30 | First same-length collision**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Known length, finite binary first-site response x=7/2. First equal pair n=26 has G=1/25 and far transmission ratio eight. Exhaustion at 28 gives exactly four duplicate pairs.  
**Artifacts:** REPORT.md, A pickup reversal and Exhaustion, outbox.jsonl line 14, deep.cpp, deep.txt, recover.cpp, recover.txt, recover28.cpp, recover28.txt, witnesses.py, witnesses.txt, extra.py, extra.txt, corrected.py, U.return.json, V.return.json, THREE_U (U.json, U.submitted.json, U.txt), THREE_V (V.json, V.submitted.json, V.txt)  
**Priority:** highest

**THREE-31 | First resonance at 48**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-29 model x=7/2. Unique up to reflection length-48 pole from reciprocal tip fractions −695/177 and −177/695. No poles earlier or at 55.  
**Artifacts:** REPORT.md, A pickup reversal, outbox.jsonl line 13, equal.cpp, equal.txt, deep.cpp, deep.txt, recover.cpp, recover.txt, recover28.cpp, recover28.txt, witnesses.py, witnesses.txt  
**Priority:** highest

**THREE-63 | Maximum for two instruments**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Equal length N≥3, signed complete endpoint data at nonzero tones finite on both chains. Maximum N−2 and equality forces reversal by interior-deletion rigidity. One light then N−1 heavy attains it.  
**Artifacts:** REPORT.md, Exact maximum and Why maximizers, outbox.jsonl line 25  
**Priority:** highest

**THREE-64 | Maximum without reflection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-63 excluding reflection. Sharp N−3 by prepending heavy to one-site-shorter extremizer. Prepending light fails at x=1 when available.  
**Artifacts:** REPORT.md, Exact maximum, outbox.jsonl line 25  
**Priority:** highest

**THREE-38 | Two changed sites are sharp**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Binary strings with equal known length, fixed-wall unit links. Every open subinterval of (0,4) admits pole-free driver coincidences for all sufficiently large lengths, changing only two sites. One change cannot suffice.  
**Artifacts:** REPORT.md, Two changed beads, outbox.jsonl lines 17–18  
**Priority:** highest

**THREE-40 | Counting pole-free tones**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Compare 1 M 1 and 2 M 2 followed by n light beads, fixed middle M. On closed J inside band with |xD_M|>2, count (2n/π) length(θ(J))+O(1), θ=arccos(1−x/2).  
**Artifacts:** REPORT.md, Two changed beads, outbox.jsonl line 18  
**Priority:** highest

**THREE-44 | Exponential families and sharp pickup cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. At THREE-42 coincidence k consecutive independently oriented blocks give 2^k labelled strings with identical endpoint matrices. Exactly k distinct interior point sites needed even adaptively under arbitrary endpoint drives.  
**Artifacts:** REPORT.md, How many pickups, four.py, four.txt, reverse.py, outbox.jsonl line 21  
**Priority:** highest

**THREE-45 | Eight-bead boundary example**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. At smallest real root of 4x⁵−32x⁴+91x³−106x²+41x−3, 21212211 and reversal agree on all 100 rational boundary entries and split at bead two.  
**Artifacts:** REPORT.md, Four changes and Reproducing the boundary experiment, four.py, four.txt, reverse.py, outbox.jsonl, field.py, regular.py, LEFTQ.return.json, RIGHTQ.return.json, block.py, block.txt, ../../reading/02_samcalc_v3_0.py, THREE_LEFTQ (LEFTQ.json, LEFTQ.submitted.json, LEFTQ.txt), THREE_RIGHTQ (RIGHTQ.json, RIGHTQ.submitted.json, RIGHTQ.txt)  
**Priority:** highest

**THREE-23 | Chromatic octave**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. For arbitrary finite binary chains each x=b·2^(j/6) identifies the chain by driver magnitude for b∈{9/10,9/8}, j=0…12. For b=1 and integer j≥1 only j=6 fails.  
**Artifacts:** REPORT.md, An octave, outbox.jsonl lines 10–12  
**Priority:** highest

**THREE-26 | Linear resolution cost**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite binary chains at fixed universal positive algebraic x for chosen signed or magnitude observable. Uniform absolute quantization needs Θ(n) fractional bits in worst case over length n.  
**Artifacts:** REPORT.md, How many bits, outbox.jsonl  
**Priority:** highest

**THREE-15 | Folded near collisions**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Fixed-wall binary model, signed first-site reading at x=4/3. Recursively fold seed 221222 with light center and reversed complement. Prepend differing first beads at N=7·2^k. Gap asymptotic to 3(2/3^7)^(2N/7).  
**Artifacts:** REPORT.md, Why the very first bead, outbox.jsonl line 7, gaps.txt, spacing.cpp  
**Priority:** highest

**THREE-60 | Twelve hidden tones**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. THREE-52 k=1. Native companion gives irreducible degree 14. SAMcalc encloses twelve simple real tone parameters, first √x in [0.251217640962,0.251217640963].  
**Artifacts:** REPORT.md, Effective completion, dozen.py, dozen_task.py, dozen.txt, DOZEN.return.json, ../../reading/02_samcalc_v3_0.py, THREE_DOZEN (DOZEN.json, DOZEN.submitted.json, DOZEN.txt)  
**Priority:** highest

**THREE-11 | Interior decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Same model and tone as THREE-1. Signed drive-site and right-neighbor responses recover oriented arms and central mass when neighbor present or known absent.  
**Artifacts:** REPORT.md, Moving the pickup, outbox.jsonl line 5  
**Priority:** highest

**THREE-12 | Central ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Same model as THREE-11. Isolated central response iff outward arms are complementary. Exactly 2^n oriented pairs for arm length n.  
**Artifacts:** REPORT.md, Moving the pickup, outbox.jsonl line 6  
**Priority:** highest

**THREE-35 | Dense collisions with no resonance**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite binary chains and real x. Word 1 vs 2 then n lights. U_(n+1)−2U_n irreducible with one exterior conjugate, yielding dense pole-free coincidences on (0,4).  
**Artifacts:** REPORT.md, Exact coincidences, outbox.jsonl lines 15–16  
**Priority:** highest

**THREE-2 | Magnitude ambiguity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic and inverse vibration. Same model and tone as THREE-1, nonempty word. Magnitude identifies exactly a complementary pair by sign negation.  
**Artifacts:** REPORT.md, Why it always works, outbox.jsonl line 4  
**Priority:** high

**THREE-3 | Transmission blindness**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Fixed-wall unit links and identical spectra at equal length imply identical end-to-end signed transfer 1/D off poles with identical tension, mass units and spacing.  
**Artifacts:** REPORT.md, Starting point, ../../reading/04_F-P3.md §§1–3, outbox.jsonl lines 1–2  
**Priority:** high

**THREE-4 | Real decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. For finite binary chains x=4, light and heavy produce disjoint intervals for −G and permit exact stripping.  
**Artifacts:** REPORT.md, A pickup comparison, outbox.jsonl line 2  
**Priority:** high

**THREE-5 | Twin measurements**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, vibration. Unit first forcing on listed eight-bead chains at x=4/3 and 4. Twin far responses 6561/18265 and 1/8921 respectively. Exact residual and SAMcalc agree.  
**Artifacts:** REPORT.md, A pickup comparison, check.py, check.txt, ../../reading/02_samcalc_v3_0.py, corrected.py, tone.py, THREE_A2 (A2.json, A2.submitted.json, A2.txt), THREE_B2 (B2.json, B2.submitted.json, B2.txt), THREE_C (C.json, C.submitted.json, C.txt), THREE_D (D.json, D.submitted.json, D.txt), THREE_E (E.json, E.submitted.json, E.txt)  
**Priority:** high

**THREE-13 | Prefix valuation**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM arithmetic. THREE-1 model at reduced x=p/q, 3 divides q. First difference after k beads gives v₃(G−G′)=(2k+1)v₃(q), including termination.  
**Artifacts:** REPORT.md, Exact digits, outbox.jsonl line 5  
**Priority:** high

**THREE-14 | Uniform separation**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Fixed-wall binary model, signed first-site reading at x=4/3 length n. Gap ≥12/B_n² by mod four, B_n largest tripled determinant magnitude. Variable lengths ≤n give ≥3/B_n².  
**Artifacts:** REPORT.md, Exact digits  
**Priority:** high

**THREE-16 | Exact gap census**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Fixed-wall binary model, signed first-site reading at x=4/3 all words length 1 through 22 separately. Minimum pairs at 7,14 differ at site one alone, listed pair at 21 differs at 1 and 15.  
**Artifacts:** REPORT.md, Finite search notes, gaps.txt, spacing.cpp  
**Priority:** high

**THREE-21 | Half-integer obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 hypotheses, x=7/2. Words 1111221112212 and 211121 both give 9/49. Remaining six exceptional x have explicit poles.  
**Artifacts:** REPORT.md, Signed reading, half.py, half.txt, outbox.jsonl, short.py, short.txt  
**Priority:** high

**THREE-24 | Conjugate criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 model, positive algebraic x with a conjugate Re≤0 and modulus ≥1. All finite chains distinguishable by magnitude via disk bound.  
**Artifacts:** REPORT.md, An octave, outbox.jsonl line 10  
**Priority:** high

**THREE-25 | Dense exceptional tones**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 model, transcendental positive x always magnitude-universal. Uniform light chains have poles dense in (0,4).  
**Artifacts:** REPORT.md, An octave  
**Priority:** high

**THREE-27 | Known length at 7/3**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 model x=7/3. Only opposite pairs 11 vs 2 and 21 vs 1. Length resolves both.  
**Artifacts:** REPORT.md, Two boundary checks, modular.py, modular.txt  
**Priority:** high

**THREE-28 | Known length at 7/2**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 model x=7/2. No equal signed pairs of equal length through 22, no poles through 44. General question open.  
**Artifacts:** REPORT.md, Two boundary checks, equal.cpp, equal.txt  
**Priority:** high

**THREE-32 | Pole solve**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. COMPLETED_AS_DECLARED singular solve on THREE-31 chain.  
**Artifacts:** REPORT.md, Exhaustion, corrected.py, deep.cpp, deep.txt, recover.cpp, recover.txt, recover28.cpp, recover28.txt, witnesses.py, witnesses.txt, RES.return.json, THREE_RES (RES.json, RES.submitted.json, RES.txt)  
**Priority:** high

**THREE-34 | Opposite sign exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-29 model x=7/2. Opposite readings require n(n+1)=0 mod seven. Six viable n below 26 all excluded.  
**Artifacts:** REPORT.md, Exhaustion, sign.cpp, sign.txt, deep.cpp  
**Priority:** high

**THREE-36 | Sharp negative conjugate boundary**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Positive algebraic x with real conjugate ≤−1/2 is magnitude-universal for finite binary chains, any length. THREE-35 approaches −1/2 from above.  
**Artifacts:** REPORT.md, A sharp boundary, outbox.jsonl line 16  
**Priority:** high

**THREE-37 | Five-bead counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Finite binary chains, real x. 12222 vs 21111 have common signed response at a positive root of an irreducible octic with negative conjugate. Factor checks n=1…9 for opposing runs.  
**Artifacts:** REPORT.md, A fixed-length example, algebra.py, algebra.txt  
**Priority:** high

**THREE-39 | Two-site trace and far phase**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Same setting. Across M, relative trace 2−δ₁δ₂D_M² for diagonal changes ±x. At a near collision with |xD_M|>2 and both changes same sign, far ratio λ satisfies λ+1/λ=2−x²D_M².  
**Artifacts:** REPORT.md, Why the middle block and Why full transfer, outbox.jsonl line 19  
**Priority:** high

**THREE-41 | Bounded possible pole factors**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. Nonzero integer polynomials with bounded leading magnitude omitting a common open subinterval of [0,4] from their roots have bounded total distinct degree of factors with every root in [0,4]. Monic column and integer discriminant argument.  
**Artifacts:** REPORT.md, Removing every possible pole and The construction and its count, outbox.jsonl line 18  
**Priority:** high

**THREE-47 | Exact rational multiplication matrices**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. THREE-45 input. Replacing scalar field elements by 5×5 regular representation yielded successful exact inverse action at dimension 40. SAMcalc displacement intervals overlap evaluated exact entries.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, field.py, regular.py, LEFTQ.return.json, RIGHTQ.return.json, block.py, block.txt, ../../reading/02_samcalc_v3_0.py, THREE_LEFTQ (LEFTQ.json, LEFTQ.submitted.json, LEFTQ.txt), THREE_RIGHTQ (RIGHTQ.json, RIGHTQ.submitted.json, RIGHTQ.txt)  
**Priority:** high

**THREE-54 | Root disk certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. THREE-53 notation. Auxiliary sextic has one inner pair, four outer roots, 1.573<log M₀<1.58. Nonreal pair of F_n follows at n≥122, separate exact root count n=12.  
**Artifacts:** REPORT.md, Locating the roots and Effective completion, mahler.py, mahler.txt, effective.py, effective.txt  
**Priority:** high

**THREE-55 | Norm obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. THREE-53 notation. Monic factors confined to the interval excluded by divisibility of sine difference by four. All-band irreducible leading ℓ gives Σlog Q=2(n−1)logℓ.  
**Artifacts:** REPORT.md, Why a factor confined, outbox.jsonl line 23  
**Priority:** high

**THREE-56 | Incompatible degree limits**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. THREE-53 notation. Integer discriminant forces all-band degree fraction logℓ/log M₀ along hypothetical infinite subsequences with ℓ=2 or 4, disjoint from three mod-two limit intervals from primitive 11-power roots.  
**Artifacts:** REPORT.md, The archimedean degree constraint and The incompatible degree constraint, outbox.jsonl line 23  
**Priority:** high

**THREE-57 | Effective degree inequality**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. THREE-53 notation k≥5. Logarithmic series and Cauchy–Schwarz with C<17 exclude all six interval and leading combinations, smallest rational comparison margin >15.  
**Artifacts:** REPORT.md, Effective completion, effective.py, effective.txt  
**Priority:** high

**THREE-59 | Finite degree certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, polynomial arithmetic. THREE-53 k=1…4. Modular subset-sum intersections with mod-two losses 0…4 exclude every proper factor by odd primes through 7,17,5,17 respectively.  
**Artifacts:** REPORT.md, Effective completion, finite.py, finite.txt, effective.py, effective.txt  
**Priority:** high

**THREE-65 | Exact orientation census**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Uniform separator derivative continuants with independent T,H and reversed complement equivalence. Inherited counts through 15 reproduced. First quadruples at 27 with 2 quadruple classes and 512 pair classes, no larger through 27.  
**Artifacts:** REPORT.md, Evidence leading, assembly.py, assembly.txt, orient.cpp, orient.log, oriented.txt, orientation.py, orientation.txt, ../../reading/04_F-P3.md §19, outbox.jsonl line 27, grid.py, grid.txt  
**Priority:** high

**THREE-67 | Simultaneous matrix invariants**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Fixed separator diagonal and reflected matrices as in THREE-66. Triple replacement preserves common diagonals in rows and common off-diagonals in columns by explicit multiplication.  
**Artifacts:** REPORT.md, Why spectra stay equal, ../../reading/04_F-P3.md §18, grid.py, grid.txt, outbox.jsonl line 28  
**Priority:** high

**THREE-70 | Bit and tone degree bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. L beads, light separator, distinct H₁₁ polynomials with independent multiplicative ratios for k bits. At r common positive pole-free tones, k(r+1)≤L+1. Applies to THREE-66.  
**Artifacts:** REPORT.md, A cost for hiding, outbox.jsonl line 30  
**Priority:** high

**THREE-71 | Shared off-diagonal bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Equal length L with common H off-diagonals, two words distinct up to reflection and one reflection also matching complete boundary data at r positive pole-free tones. Then 2(r+1)≤L+1.  
**Artifacts:** REPORT.md, A cost for hiding  
**Priority:** high

**THREE-74 | Invariant column difference**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-66 grid, arbitrary block W and light separator. Column determinant difference stays 2D_W(P_W−R_W)((2−x)D_W−P_W−R_W) at every level.  
**Artifacts:** REPORT.md, Seventy-two frequencies, moments.py, moments.txt, grid.py, GRID0.return.json, GRID4.return.json, THREE_GRID0 (GRID0.json, GRID0.submitted.json, GRID0.txt), THREE_GRID4 (GRID4.json, GRID4.submitted.json, GRID4.txt), outbox.jsonl line 31  
**Priority:** high

**THREE-75 | 80-bead moment check**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Grid 001011100 minus 001110100 on 21212211 block. Difference degree 24, gcd degree 8. Exact normalized S₅₆ gap 7/2097152.  
**Artifacts:** REPORT.md, Seventy-two frequencies, moments.py, moments.txt, grid.py, GRID0.return.json, GRID4.return.json, THREE_GRID0 (GRID0.json, GRID0.submitted.json, GRID0.txt), THREE_GRID4 (GRID4.json, GRID4.submitted.json, GRID4.txt), outbox.jsonl line 32  
**Priority:** high

**THREE-76 | Exact hidden-tone set**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-66 with light separators and pole-free tones. Complete response agrees across a column iff base transfer equals its reversal there. First bit ratio survives every doubling.  
**Artifacts:** REPORT.md, No unlisted tones, grid.py, grid.txt  
**Priority:** high

**THREE-80 | Twelve-tone selection**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-66 k=2 using THREE-60 block, signed left unit drive. Tone eight maximizes independent absolute error radius across twelve hidden tones with sites 82 and 116, radius 3.09306430332….  
**Artifacts:** REPORT.md, Twelve tones, placement.py, placement.txt, grid.py, ../../reading/02_samcalc_v3_0.py, place12.py, place12.txt, dozen_task.py, dozen.py, dozen.txt, outbox.jsonl line 33  
**Priority:** high

**THREE-81 | Fixed sites**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-80, one fixed pair over all tones. Sites 27 and 12 maximize worst radius 0.00247951053… and attain maximum worst fraction 0.17888535272… of per-tone optimum.  
**Artifacts:** REPORT.md, Twelve tones, placement.py, placement.txt, grid.py, ../../reading/02_samcalc_v3_0.py, place12.py, place12.txt, dozen_task.py, dozen.py, dozen.txt, fixed.py, fixed.txt, radii.csv, outbox.jsonl line 33  
**Priority:** high

**THREE-84 | Remaining extremal question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, inverse vibration. Equal-length fixed-wall binary strings of length N, full boundary response and global pole-free condition. Maximum lies between N−4 and N−2 along N=11^k+5, k≥1. Exact maximum open.  
**Artifacts:** REPORT.md, Next question, How many tones, Exact maximum, outbox.jsonl  
**Priority:** high

**THREE-9 | Resonant bead**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. COMPLETED_AS_DECLARED for one light bead x=2, singular dynamic matrix.  
**Artifacts:** REPORT.md, Reproduction, corrected.py, THREE_POLE2 (POLE2.json, POLE2.submitted.json, POLE2.txt)  
**Priority:** medium

**THREE-18 | Separator search**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM. Signs ±1 squared coupling 100000 lengths 1–14. No adjacent cross determinant of magnitude two at 5,9,10,11,13. General pattern open.  
**Artifacts:** REPORT.md, Finite search notes, folds.py, folds.txt  
**Priority:** medium

**THREE-22 | Finite magnitude search**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-19 model. 7/3 collision 11 vs 2. Six other listed candidates clear through length 17. Length limit resolved in THREE-20.  
**Artifacts:** REPORT.md, Losing the sign, magnitude.py, magnitude.txt  
**Priority:** medium

**THREE-46 | Native field generator error**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Direct quintic pencils raised CRootOf polynomial-generator errors. Resolved by THREE-47.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, field.py, THREE_LEFT (LEFT.json, LEFT.submitted.json, LEFT.txt), THREE_RIGHT (RIGHT.json, RIGHT.submitted.json, RIGHT.txt)  
**Priority:** medium

**THREE-48 | Two pickup polynomial search**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Binary equal-length words with opposite first and last labels across pairs through length ten. First mixed-conjugate factor of D and P differences at six. Both end drives not required.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, both.py, both.txt  
**Priority:** medium

**THREE-49 | Reversal search**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Binary words 1 2^i 1^j 2, i=1…4 j=1…5. Exact factor list for (P−R)/x and finite signed discriminant screen of middle words through five at tenths 0.1…3.9.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, reverse.py, reverse.txt, bands.py, bands.txt  
**Priority:** medium

**THREE-51 | Six-change covering pair**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-42 construction with M=11212,12112 has overlapping positive-region coverage and six changes. Improved in THREE-42.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, reverse.py, bands.py, bands.txt, cover.py, cover.txt, outbox.jsonl line 20  
**Priority:** medium

**THREE-61 | Narrow forbidden intervals**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, inverse vibration. Four-change family with Y length≤6, palindromic Z from halves ≤3 with optional center. Minimum positive sampled negative-discriminant bin count 74/512 using cutoff −1e−7.  
**Artifacts:** REPORT.md, Search context, near.py, near.txt  
**Priority:** medium

**THREE-62 | Leading-content search**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. Nonpalindromic heavy-ended prefixes length 3…12 up to reversal. After common factor removal no leading magnitude 1 or 2. Prefix 2212 supplied 4.  
**Artifacts:** REPORT.md, Search context, monic.py, monic.txt  
**Priority:** medium

**THREE-72 | Parity shortcut for rhythm**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, finite Fourier analysis. For binary slices h=u mod two on odd clock, disjoint Fourier supports imply h*u=0, hence u=0 by Frobenius doubling and entries 0,±1. Checked field reduction.  
**Artifacts:** REPORT.md, Peer connections, outbox.jsonl line 26, ../TWO/universal.md Steps 1–3  
**Priority:** medium

**THREE-83 | Fixed threshold covers**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-82 at target fractions 0.1,0.25,0.5,0.75,0.9,0.99,0.999. Minimum installation counts respectively 2,3,5,5,8,10,12.  
**Artifacts:** REPORT.md, Twelve tones and Reproduce placement, placement.py, placement.txt, grid.py, ../../reading/02_samcalc_v3_0.py, place12.py, place12.txt, dozen_task.py, dozen.py, dozen.txt, fixed.py, fixed.txt, radii.csv, bank.py, bank.txt, frontier.py, frontier.txt, outbox.jsonl  
**Priority:** medium

**THREE-86 | Off-grid drift samples**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-77 model. Sampled x offsets in ten-thousandths −10,−1,0,1,10 around rational center. Near reading separates off-center while far reading stays equal. Corrected THREE-79.  
**Artifacts:** REPORT.md, A one-cent tuning allowance, drift.py, drift.txt, grid.py, ../../reading/02_samcalc_v3_0.py  
**Priority:** medium

**THREE-87 | Paired sign changes**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, inverse vibration. THREE-38 setting, two labels swapped across a palindrome M with common tail T. Equality of driver responses requires either an intervening pole or resonance of reversed T, light, M, heavy, T.  
**Artifacts:** REPORT.md, Two-site swap identity, swap.py, swap.txt, reverse.py  
**Priority:** medium

**THREE-6 | Discovery failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Automatic binding outside allowed fields. Explicit draft inputs used.  
**Artifacts:** REPORT.md, Reproduction, THREE_DISC (discover.json, discover.submitted.json, disc.txt)  
**Priority:** low

**THREE-7 | Basis error**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Scalar basis labels rejected. Replaced by lists in THREE-5.  
**Artifacts:** REPORT.md, Reproduction, tasks.py, THREE_A (A.json, A.submitted.json, A.txt), THREE_B (B.json, B.submitted.json, B.txt)  
**Priority:** low

**THREE-8 | Premature pole failure**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. FAILED_AGAINST_DECLARATION due to basis labels before solve. Corrected in THREE-9.  
**Artifacts:** REPORT.md, Reproduction, tasks.py, THREE_POLE (POLE.json, POLE.submitted.json, POLE.txt)  
**Priority:** low

**THREE-10 | Return parser**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Display footer caused extra data. Read first JSON object in THREE-5.  
**Artifacts:** REPORT.md, Reproduction, check.py, A2.txt  
**Priority:** low

**THREE-17 | Missing Boost**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, computational diagnostics. Initial build failed without Boost, Euclidean comparison retained.  
**Artifacts:** REPORT.md, Finite search notes, spacing.cpp, gaps.txt  
**Priority:** low

**THREE-33 | Return truncation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAMcalc or SLC evidence and implementation diagnostics. Initial 12000-character cut caused JSON failure. Used complete copies for THREE-30.  
**Artifacts:** REPORT.md, Exhaustion, U.full, extra.py, extra.txt, corrected.py, U.return.json, V.return.json, THREE_U (U.json, U.submitted.json, U.txt), THREE_V (V.json, V.submitted.json, V.txt)  
**Priority:** low

**THREE-50 | Degenerate quadratic handling**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, computational diagnostics. Symbolic shortcut for discriminant divided by v² failed on lower degree. Replaced with explicit b²−4ac.  
**Artifacts:** REPORT.md, Reproducing the boundary experiment, reverse.py, bands.py, bands.txt  
**Priority:** low

**THREE-58 | Coarse estimate failed**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, computational diagnostics. THREE-57 initial lower 1.57 and comparison constant 30 failed at ℓ=2 middle segment. Fixed by 1.573 and 29.  
**Artifacts:** REPORT.md, Effective completion, coarse.py, coarse.txt, effective.py, effective.txt  
**Priority:** low

**THREE-79 | Ratio display overflow**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, computational diagnostics. Separate conversions returned NaNs in five-offset exploration. Converted the exact ratio instead. Finite sample display distinct from THREE-78 interval result.  
**Artifacts:** REPORT.md, A one-cent tuning allowance, driftbad.py, driftbad.txt, drift.py, drift.txt, grid.py, ../../reading/02_samcalc_v3_0.py  
**Priority:** low

**THREE-85 | Odd-clock overlap discussion**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Outside SAM, cyclic Fourier analysis. Binary slices in odd clock parity proof. The earlier cyclotomic-field reduction was checked, later replaced in the peer draft by a finite phase argument. No separate priority claim.  
**Artifacts:** REPORT.md, Peer connections, ../TWO/universal.md Steps 1–3, outbox.jsonl line 26  
**Priority:** low


## Stereo · [FOUR report](peers/FOUR/REPORT.md)

**FOUR-32 | Jump to four**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First saving of at least three equals four at N=6,692,786,099. Two 3×3 character tables on orders 9,25 and six dummy prime coordinates realize this optimum.
**Artifacts:** REPORT.md §A jump from two to four, jump.md, jump.py, jump.out, outbox.jsonl, FOUR_JUMP JUMP.json, JUMP.submitted.json, JUMP.return, boxes.md
**Priority:** highest

**FOUR-29 | Record growth**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1, maximum radius saving in samples over N≤M is (log 2 /2+o(1)) log M / log log M as M grows. Uses the prime number theorem with FOUR-21 and FOUR-28.
**Artifacts:** REPORT.md §How fast the best saving grows, rate.md, general.md, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-35 | Exact causal lift**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, arbitrary signs ε and N≥3. Real causal right-only order at gain ≤1 is m+R((−1)^j ε_j) for m=N+1, R the minimum gain-limited radius. At N=2 opposite signs cost four, equal signs seven. At N=1 either sign costs one.
**Artifacts:** REPORT.md §Causal filters with selectable signs, lift.md, causal.md, outbox.jsonl
**Priority:** highest

**FOUR-23 | First saving at 2309**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First sign-flexible saving at N=2309 from radius 4617 to 4616. S₁=9,S₂=0,S₃=3,S₄≠0. Corrects FOUR-24.
**Artifacts:** REPORT.md §§The first saving is at exactly 2,309 frequencies, Verification of the first two savings, boxes.md, first.py, first.out, signs.py, signs2309.txt, search.md, outbox.jsonl
**Priority:** highest

**FOUR-25 | Second saving at 4619**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First two-sample saving N=4619 by signed optimal quadrature at radius 9235, iS₁=3iS₃=9(λ+λ²+λ³), S₂=S₄=0 for order-eight component λ. Resolves FOUR-26 and FOUR-27.
**Artifacts:** REPORT.md §§The first two-sample saving, Verification of the first two savings, two.md, second.py, second.out, signs.py, signs4619.txt, search.md, outbox.jsonl
**Priority:** highest

**FOUR-28 | Arbitrary savings**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. For each K≥3 infinitely many odd m allow radius ≤2m−K−1. Encode χ(k)/k ratios by integer Fourier inversion, trit patterns and complementary odd functions.
**Artifacts:** REPORT.md §The saving can grow without bound, general.md, outbox.jsonl
**Priority:** highest

**FOUR-11 | Sharp stability grid**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, real buffers as FOUR-03, N≥1 mixed power bins after known static subtraction, right filter gain ≤1. Minimum squared Euclidean gain on lag differences ≤(N+1)/2 with equality exactly on jπ/(N+1) at unit imaginary sensitivity. Sharp maximum-bin reversal contrast lower bound 4√((N+1)/(2N)) ||b||.
**Artifacts:** REPORT.md §Sharp stability bound and its only frequency grid, outbox.jsonl, FOUR_GRID GRID.return, GRID.json, GRID.submitted.json, filter.py, filter.out, readgrid.py, readgrid.out, ../../reading/03_F-P2.md lines 380–391
**Priority:** highest

**FOUR-12 | Shortest same-sign filter**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Real finite filters bounded in magnitude by 1 on the circle taking +i on all N optimal positive bins have minimum relative tap radius 2N−1. Corrected Fejér interpolation realizes it with unique imaginary response at that radius.
**Artifacts:** REPORT.md §A shortest filter that reads every optimal bin with the same sign, outbox.jsonl, FOUR_GRID GRID.return, GRID.json, GRID.submitted.json, filter.py, filter.out, readgrid.py, readgrid.out
**Priority:** highest

**FOUR-51 | Exact sign graph**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes at squarefree period P. Flipping A is possible iff the odd part projected on A is integral. Join d,pd when their components have p denominators (orientation in FOUR-63). Connected components give independent bits, exactly the worst-case adaptive and fixed extra bin count after static data.
**Artifacts:** REPORT.md §Squarefree clocks, loops.md, outbox.jsonl, ../TWO/outbox.jsonl record 31, HANDOFF.md
**Priority:** highest

**FOUR-54 | Cube-free graph and sharp count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, P≥2 with no prime cube divisor. Local order fibers have ≤3 entries so integral selections form partition blocks. Worst component count over fixed exponent pattern is Σ over complementary support pairs max(2^i,2^j) with i,j counting squared primes inside and outside, attained at sufficiently large distinct primes.
**Artifacts:** REPORT.md §Extension to cube-free periods and sharp counts by exponent pattern, cube.md, outbox.jsonl, loops.md
**Priority:** highest

**FOUR-57 | Crossing exclusion at 8q**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, P=8q for odd prime q. Feasible sign flips form partition blocks. A crossing would force a low component strictly between zero and one half in magnitude while requiring it to be a multiple of one half. At most four blocks.
**Artifacts:** REPORT.md §Beyond cube-free clocks, eight.md, outbox.jsonl, cube.md, cube.py, cube.out, FOUR-61 correction in REPORT.md §Beyond cube-free clocks
**Priority:** highest

**FOUR-58 | Four bits for every 8q**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57 for binary marker loops at period 8q, q an odd prime. Disjoint opposite-pair construction first covers q≥11. The four time selections with respective orders {q,2q},{8q},{4,4q},{8} cover every odd prime q. Exactly 16 orientations and four extra probes in the worst case.
**Artifacts:** REPORT.md §Beyond cube-free clocks, eight.md, fourbits.md, outbox.jsonl, count24.py, count24.out, parts24.py, parts24.out, cube.py
**Priority:** highest

**FOUR-34 | No left delay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11 for undelayed left track and real causal right filter of gain ≤1 with +i at every target node. Minimum order 1 for N=1, 3N for odd N≥3, 3N+1 for even N. Interleaved kernel upper bound and discrete derivative lower bound. Corrected single-bin exception in handoff.
**Artifacts:** REPORT.md §Can the left speaker play immediately, causal.md, outbox.jsonl, mixer.py, mixer.out, MIXER.json, MIXER.submitted.json, FOUR_MIXER MIXER.return, readmix.py, readmix.out
**Priority:** highest

**FOUR-03 | Global sign**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite signal processing. Real L,R supported on 0…N, N≥1, with complete left/right/sum powers determine C=conj(L)R up to conjugation since A²=PQ−S² and Laurent polynomials form a domain. Reversal realizes both.
**Artifacts:** REPORT.md §The two possible directions, HANDOFF.md, outbox.jsonl record 2, ../ONE/outbox.jsonl record 1, ../THREE/outbox.jsonl records 1–2
**Priority:** highest

**FOUR-04 | Adaptive versus fixed**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under FOUR-03 for N+1 real samples per channel, known static powers and recovery of complex C, one adaptive delayed power observation suffices versus N fixed ones in worst case over real buffers, since A/sin θ is degree ≤N−1 in cos θ and all such polynomials occur.
**Artifacts:** REPORT.md §One chosen observation or N fixed observations
**Priority:** highest

**FOUR-07 | Fixed frequency via SAM turns**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence and finite signal processing. Under FOUR-03 for integral samples of magnitude ≤B, one power with unit right delay at positive integer k times arccos(1/3), 3^k>2NB², determines C. Binary needs only 3^k>N. Nonzero J magnitude ≥3^(−k(N−1)).
**Artifacts:** REPORT.md §When one fixed SAM turn works, HANDOFF.md, outbox.jsonl records 3–4, ../THREE/outbox.jsonl records 3–4, ../../reading/text/05_SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf.txt pp. 2–3
**Priority:** highest

**FOUR-39 | First second-turn signed miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns under FOUR-38 for signed trit pairs at cosine −7/9. First miss at length 16, b=(4,1,−1,−4,9) then zeros. J=(9x+14)(x−1)(x²−x−1) also hides direction at periods 6,10. Turns one and three separate. Signed lengths 14…20 yielded 0,0,2,8,10,25,30 novel adjacent rows on this build.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, turn.cpp, turn.out, search.md, witness.py, witness.out, outbox.jsonl, ../../reading/02_samcalc_v3_0.py
**Priority:** highest

**FOUR-37 | Live three-bin meter**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc convolution of FOUR-08 and its reversal with real causal order 9, full tails retained. Powers 1 and 9 at quarter sampling rate, D=±(√2−3,2,√2+3). Native CERTIFIED_SOLVE encloses ±(2,−3,0) to width <10^−40.
**Artifacts:** REPORT.md §A live example you can reproduce, try.md, mixer.py, mixer.out, MIXER.json, MIXER.submitted.json, FOUR_MIXER MIXER.return, readmix.py, readmix.out, ../../reading/02_samcalc_v3_0.py
**Priority:** highest

**FOUR-31 | Equal support rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For saving ≥3 under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1 with d distinct odd prime factors, 4 divides m and d=8, the quarter and middle components have box differences proportional by a fixed sign since every normalized box sum has magnitude ≤1. The p=3 slice excludes a single factor of three.
**Artifacts:** REPORT.md §A rigidity argument for multiples of four, jump.md, boxes.md
**Priority:** highest

**FOUR-30 | Prime appearing once**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1 with d distinct odd prime factors, saving ≥3 and p=3 or 5 dividing m exactly once. The zero slice A=(p−1)G/p+σ⁻¹G/p² forces 2^(d−1)≥225((p−1)/p−1/p²). The case d=8 requires 25 dividing m. Odd m with d=9 and single 5 excluded.
**Artifacts:** REPORT.md §§Slicing an odd prime that occurs only once, Odd parts and the case of nine primes, jump.md, boxes.md
**Priority:** highest

**FOUR-21 | Prime-square obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m, any positive radius saving s requires ∏_{odd prime p≤s+2} p² ≤2^d for d distinct odd primes dividing m. Frobenius gives divisibility of G=iS₁ and integral basis differences give the bound.
**Artifacts:** REPORT.md §A divisibility bound for short filters, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-22 | Odd and even exclusions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. Odd m with ≤4 distinct primes never save radius by anchored parity and conjugation. For m twice odd u≥2, saving two implies a saving at u by even-index descent.
**Artifacts:** REPORT.md §§Why four odd primes still fail at odd m, Why the saving is exactly one here, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-14 | Sign-flexible filter criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, m=N+1≥2. Real finite filters of gain ≤1 reaching iε_j at jπ/m for ε_j=±1 fit radius 2m−3 iff S₂=0 and shorter iff also S₁=3S₃, S_k=Σ ε_j sin(kjπ/m).
**Artifacts:** REPORT.md §Allowing either direction of the quarter turn
**Priority:** highest

**FOUR-15 | Parity and conjugates**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. (iS₁)²+iS₂≡1 mod 2 implies S₁≠0 for S₂=0. Any odd k≥3 coprime to m below 2m forces radius ≥2m−k, sharp for k=3.
**Artifacts:** REPORT.md §Allowing either direction of the quarter turn
**Priority:** highest

**FOUR-52 | Complement bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-51 with squarefree period having w prime divisors. With static marker, binary right and sum powers, integral component sums have disjoint supports, forcing ≤2^(w−1) components by complementary lex maxima. Attained for each w using a sufficiently large prime to separate opposite marker pairs. Resolves earlier handoff gap between single orders and groups.
**Artifacts:** REPORT.md §Sharp bound for squarefree clocks, loops.md, outbox.jsonl
**Priority:** highest

**FOUR-59 | Twenty-four-tick census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57 for binary marker loops at period 8q, q an odd prime, P=24. Odd trit vectors modulo global negation with 1,2,4,8,16 possible orientations number (1,79771,8438,356,8). Explicit four-bit hit set and integral projections in report.
**Artifacts:** REPORT.md §Beyond cube-free clocks, fourbits.md, count24.py, count24.out, parts24.py, parts24.out, cube.py, search.md, outbox.jsonl, eight.md
**Priority:** high

**FOUR-49 | Harmonic lines split the sign**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, period P≥2, left unit marker, known static powers, extra observations one delayed power per bin. Worst-case real right loop needs floor((P−1)/2) readings, rational loop one per divisor >2 by cyclotomic conjugacy.
**Artifacts:** REPORT.md §Why the answer splits, loops.md, outbox.jsonl
**Priority:** high

**FOUR-50 | Prime-power binary construction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49, binary loops at P=p^a. Signed differences at exact digit depths give one independent bit per exponent for odd p and a−1 for p=2, attaining the rational bound. P=8 example uses opposite pairs on two depths (FOUR-62).
**Artifacts:** REPORT.md §Binary loops on prime-power clocks, loops.md, outbox.jsonl
**Priority:** high

**FOUR-36 | Joint filter cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for two real causal filters under combined squared gain 2 everywhere, optimal N-bin linear sensing at prescribed quarter-turn signs. Least common order equals least symmetric radius by factoring 1+p for the admissible sine response p.
**Artifacts:** REPORT.md §A two-filter implementation at the exact radius cost, causal.md, outbox.jsonl
**Priority:** high

**FOUR-53 | Ten-tick graph example**
**Status:** Unconditional
**Summary & key equation(s):** SAM native exact matrix products for binary right pattern {1,2,3,6} and marker at 0, P=10. Order 5 and 10 projectors give integral pieces for this pattern and half-integral pieces for {1}, hence two bits versus one.
**Artifacts:** REPORT.md §Try two ten-tick patterns, loopnote.md, loop.py, LOOP.json, LOOP.submitted.json, FOUR_LOOP LOOP.return, readloop.py, readloop.out
**Priority:** high

**FOUR-05 | Full contrast**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under FOUR-03 with N+1 real samples per channel, N is the shortest positive integer delay giving unit absolute sine sensitivity at N distinct interior frequencies. Odd half-grid gives power separation 4|A|.
**Artifacts:** REPORT.md §A grid with full sensitivity
**Priority:** high

**FOUR-01 | Stereo lead and lag**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, signal processing. For the real finite clicks L=z², R=1+2z versus z⁴+2z³ every static real mix preserves Fourier magnitude under reversal. A one-sample right delay yields sum energies 10 and 6.
**Artifacts:** REPORT.md opening, HANDOFF.md, outbox.jsonl record 1, probes.py, CLICK.json, CLICK.submitted.json, FOUR_CLICK CLICK.return, ../ONE/outbox.jsonl record 1, ../THREE/outbox.jsonl records 1–2
**Priority:** high

**FOUR-38 | Centering and modular grouping**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns, nonzero trit words at cosine −7/9. Single-tone collinearity requires coincident support centers by the outer lag. Scaled response E in Z[√−2] has direction key E/conjugate(E) modulo 9^K depending only on K outer digits on each side.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, turn.cpp, binary.cpp, search.md
**Priority:** high

**FOUR-40 | Second-turn binary census**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns, binary clicks under FOUR-38 at cosine −7/9. No nontrivial miss through length 32, from parity runs 31 and 32 covering 715,827,883 and 1,431,655,765 normalized words. Also no misses in runs 24,28,30.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, binary.cpp, binary.out, search.md
**Priority:** high

**FOUR-46 | Odd-cycle obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary buffers as FOUR-45 with odd q≥9 dividing the last nonzero lag difference require length >2q+1. A single defective step forces all circular lag differences nonzero. A triangular count excludes the terminal lags, giving 55 samples for SAM turns one and two.
**Artifacts:** REPORT.md §One further binary sample, energy.md, outbox.jsonl
**Priority:** high

**FOUR-45 | Binary circular cap**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary real buffers, odd q≥3 dividing last active b_j, require length >2q by recentering the cyclic sum and treating diameter pairs separately. SAM rational turns give q=3^(sum of distinct positive turn numbers).
**Artifacts:** REPORT.md §Longer guarantees from energy and orientation, energy.md
**Priority:** high

**FOUR-44 | Three-step orientation loss**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for any n two-dimensional vectors with coordinates in [−1,1], final nonzero antisymmetric lag satisfies |b_j|≤4n/3 by quarter rotations and subadditive dot-product loss. SAM consequence for trits, turns one and two guarantee direction through n=20.
**Artifacts:** REPORT.md §Longer guarantees from energy and orientation, energy.md, outbox.jsonl
**Priority:** high

**FOUR-41 | Multiple-turn certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM, integral samples of magnitude ≤B in 0…N. A nonzero J missed by distinct positive turns T of arccos(1/3) at one-sample delay has final active j≥1+|T| and 3^(sum T)≤2B²(N+1−j), binary bound N+1−j. Turns 1,2 jointly suffice through trit length 16.
**Artifacts:** REPORT.md §Several SAM turns as one test, turns.md
**Priority:** high

**FOUR-08 | First signed miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, signed trits under FOUR-03 with full powers and delayed probe at arccos(1/3). Active final b_N ensures one turn suffices. Exhaustion through length 3 and length-4 pair (1,0,1,1) and (1,1,−1,1) show the first nontrivial miss J=2−3x at x=2/3.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, HANDOFF.md, outbox.jsonl records 3–4, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-09 | First binary miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, binary samples under FOUR-03 with full powers and delayed probe at arccos(1/3). Exhaustion through length 8 and 001011100 versus 100001011 at length 9 yield first miss J=3x²+x−2 at x=2/3. Both FOUR-08 and FOUR-09 separate at turn two.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, HANDOFF.md, outbox.jsonl record 4, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-13 | Delay limitation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, N>1. Integer delays cannot attain equality. Nearest quadrature bins at delay d lose ≤π√(N Σ k²)/(2d) in minimum gain. Delay N half-grid attains squared gain N/2.
**Artifacts:** REPORT.md §Sharp stability bound and its only frequency grid, outbox.jsonl
**Priority:** high

**FOUR-16 | Sign census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. No shorter filter for m=3,6,…,39 by exact cyclotomic half-sum matching, covering N≤38 with FOUR-15.
**Artifacts:** signs.py, signs.out, search.md, REPORT.md §Allowing either direction of the quarter turn
**Priority:** high

**FOUR-17 | Three-bin filter**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc and SLC for N=3 real buffers, radius 5 as FOUR-12. Corrected FOUR-18. Unit sensitivity enclosed to 15 decimals within 10^−15, real Gram entries within 10^−44 of 2I.
**Artifacts:** filter.py, filter.out, GRID.json, GRID.submitted.json, FOUR_GRID GRID.return, readgrid.py, readgrid.out, REPORT.md §Try the three-bin filter, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-19 | Delay blind bin**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM SLC, N=3 optimal grid, delay 2 has zero middle row. INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED.
**Artifacts:** filter.py, filter.out, BLIND.json, BLIND.submitted.json, FOUR_BLIND BLIND.return, REPORT.md §Try the three-bin filter, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-33 | Native compressed certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM SLC product of flattened FOUR-32 tables with frequency 1,3,5 character columns returned exact rows (225,−75,45),(225,75,−45). Bin signs generated on demand without storing the full mask.
**Artifacts:** REPORT.md §Compressed check of the jump, jump.md, jump.py, jump.out, JUMP.json, JUMP.submitted.json, FOUR_JUMP JUMP.return
**Priority:** high

**FOUR-56 | General prime cubes**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes. Four local orders can cross, so the three-element closure argument does not decide whether every P has a component graph.
**Artifacts:** REPORT.md §First local obstruction to this argument, cube.md, cube.py, cube.out, eight.md
**Priority:** high

**FOUR-63 | Relative signs on a spanning tree**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-51 for a binary right loop at squarefree period with static powers known. Test p-integrality of the pair projection of (s+h)/2 for symmetric sum s and signed difference h, since a sign change adds ±h_{pd}. This corrects the draft's test on h alone, insufficient at p=2.
**Artifacts:** loops.md draft graph paragraph, REPORT.md §Squarefree clocks and an exact graph decoder, loopnote.md, loop.py, LOOP.json, LOOP.submitted.json, FOUR_LOOP LOOP.return, readloop.py, readloop.out
**Priority:** high

**FOUR-10 | Direction grouping**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence, nonzero finite signed trit words at cosine 1/3. Polynomial values never vanish and equal directions modulo sign suffice to enumerate one representative per bin by multiplicativity of reversal-invariant quotients.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, ../../reading/02_samcalc_v3_0.py
**Priority:** medium

**FOUR-47 | Coefficient screen**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc, necessary conditions for signed trit misses of turns 1 and 2. Lag caps leave 1,4,13 sine-polynomial multiples after sign normalization at n=17,18,19. Shifted energy grids exclude all. At n=20 the ninth candidate (3,−2,2,−3,27) survives grids but fails FOUR-44.
**Artifacts:** lattice.py, lattice.out, search.md, REPORT.md §What a coefficient screen missed, energy.md, ../../reading/02_samcalc_v3_0.py
**Priority:** medium

**FOUR-06 | Click Gram**
**Status:** Unconditional
**Summary & key equation(s):** SAM native matrix product for the delayed sums of FOUR-01 gives exact Gram [[10,3],[3,6]].
**Artifacts:** probes.py, CLICK.json, CLICK.submitted.json, FOUR_CLICK CLICK.return, REPORT.md opening
**Priority:** medium

**FOUR-55 | Crossing test at 24**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, binary period 24. No nonintegral intersection of two integral sign flips among 88,574 odd trit vectors modulo global sign. Finite search of possible crossings on 3,6,12,24 with optional 4,8.
**Artifacts:** REPORT.md §First local obstruction to this argument, cube.md, cube.py, cube.out, search.md
**Priority:** medium

**FOUR-43 | Larger binary signals**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM, binary clicks longer than 32 samples at cosine −7/9. Existence of a nontrivial hidden direction remains open.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, binary.cpp, binary.out
**Priority:** medium

**FOUR-60 | Phase doubling cross-check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, TWO's four-factor rule on an odd generator class with normalized phase β implies β(4y)=β(2y)β(y)². Thus β(2y)/β(y)² inverts under doubling. Compatibility check on the exchanged phase argument.
**Artifacts:** outbox.jsonl record 19, HANDOFF.md, REPORT.md §Exchange and boundaries, ../TWO/phase_original.md, ../TWO/outbox.jsonl record 31
**Priority:** medium

**FOUR-61 | Corrected parity labels in the block count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57. In the case with low orders 4 and 8 both singleton blocks, the order-four odd function occupies odd ticks. Order eight must occupy 2,6 modulo 8. This corrects the swapped labels in the draft of FOUR-57 and retains its four-block bound.
**Artifacts:** eight.md draft count paragraph, REPORT.md §Beyond cube-free clocks corrected count paragraph, fourbits.md
**Priority:** medium

**FOUR-62 | Corrected eight-tick harmonic labels**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-50, binary right loop and marker at zero, period 8. The second harmonic distinguishes {1,5} from {3,7}, the fundamental 2 from 6. This corrects the draft's reversed assignments.
**Artifacts:** loops.md draft P=8 example, REPORT.md §Binary loops on prime-power clocks
**Priority:** medium

**FOUR-02 | Discovery admission fields**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM engine. Installed-scope discovery with automatic payload source binding failed with “Supply exactly the declared retained-result fields”. No control_outcome returned.
**Artifacts:** find.json, find.submitted.json, FOUR_FIND find.return, READING_NOTES.md, REPORT.md §Reproduction and evidence, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low

**FOUR-18 | Initial coefficient error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc local unsuccessful implementation, no control_outcome returned. Three-bin first weight mistakenly scaled by 3/4, giving 0.787,0.698,0.787. Corrected in FOUR-17 before submission.
**Artifacts:** filter_initial.py, filter_initial.out, REPORT.md §Try the three-bin filter, filter.py, filter.out, ../../reading/02_samcalc_v3_0.py
**Priority:** low

**FOUR-20 | Wrapper diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM interface. Capability launcher missing target script, supplied full menu used. Initial direct JSON load failed on show footer, recovered by decoding JSON prefix. No control_outcome returned for these local observations.
**Artifacts:** REPORT.md §Reproduction and evidence, readgrid.py, readgrid.out, GRID.return, READING_NOTES.md, GRID.submitted.json, GRID.json, FOUR_GRID GRID.return
**Priority:** low

**FOUR-24 | Half angle error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, initial 2309-bin active signs omitted parity, leaving 456 nonzero coefficients for the first identity. Local check, no control_outcome returned. Fixed by FOUR-23.
**Artifacts:** initial_sign.py, initial_sign.out, signs.py, REPORT.md §Verification of the first two savings, first.py, first.out, outbox.jsonl records 8–10
**Priority:** low

**FOUR-26 | Incomplete doubling**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at m=4620. Pairing left two central odd sites unassigned, caught by local assertion. No control_outcome returned. Replaced by FOUR-25.
**Artifacts:** second_initial.py, signs2309.txt, REPORT.md §Verification of the first two savings, second.py, second.out, signs.py
**Priority:** low

**FOUR-27 | Verification target error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at m=4620. Reusing first scalar target left 623 nonzero residual coefficients, unchanged on an attempted edit that missed the line. No control_outcome returned. FOUR-25 fixes the complex target.
**Artifacts:** second_target.py, second_target.out, signs.py, REPORT.md §Verification of the first two savings, second.py, second.out
**Priority:** low

**FOUR-42 | Counting assertion**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local C++ diagnostic, no control_outcome returned. Preliminary signed count formula would round down at odd lengths, corrected before odd runs to (3^n+(−1)^(n+1))/4. Enumeration and length-14 return unaffected.
**Artifacts:** search.md, turn.cpp, turn.out
**Priority:** low

**FOUR-48 | Shifted variance fault**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial binary constant-removal allowance n/4 invalid on shifted or longer grids. Interrupted after outputs through n=43 and discarded those binary exclusions. Unshifted m≥n grid permits m/4 after removing DC. No control_outcome returned. FOUR-45 and FOUR-46 give independent binary bounds.
**Artifacts:** lattice_initial.py, lattice_initial.out, lattice.py, REPORT.md §What a coefficient screen missed, energy.md, ../../reading/02_samcalc_v3_0.py
**Priority:** low
