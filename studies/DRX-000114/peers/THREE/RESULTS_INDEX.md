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

