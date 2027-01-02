# DRX-000122 TWO

All TWO identifiers here belong to DRX-000122. Direct API evidence uses version.txt, env.sh and menu.txt. The fixed evidence manifest SHA256SUMS covers sources, logs and data, excluding mutable reports and indexes.

**TWO-001 | Shortest single-marker frame**  
**Status:** Unconditional  
**Summary & key equation(s):** Binary systematic sampling, n≥3, fixed one and contiguous payload, q=4n−4 necessary and sufficient by TWO-002 and reflected singleton or triple controls. All 1016 words and 763 shorter placements n=3…9 checked.  
**Artifacts:** REPORT.md TWO-001 and Evidence, verify.py, verify.log, version.txt, env.sh, menu.txt. Direct API sampling_error and jump_correlations, no controller keys.  
**Priority:** highest

**TWO-002 | Periodic inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000116 FOUR-01 implementation. Jump power A(m)=2π²Σ μ(a)V(am)/a² for uniform phases.  
**Artifacts:** REPORT.md TWO-002, verify.log, SAMcalc 4.0.0 lines 5009–5022 and 5429–5439.  
**Priority:** high

**TWO-003 | Error correction by parity**  
**Status:** Unconditional  
**Summary & key equation(s):** q²V≡qmw−m²w² modulo 2q. Known weight permits error <1/q. TWO-001 frame admits B/(2q²) strict radius, B=16 at n=5.  
**Artifacts:** REPORT.md TWO-003, separation.py, separation.log (n=3…40).  
**Priority:** high

**TWO-004 | Joint attainability and multiple markers**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Is B/q² attained by frame pairs? How much can multiple fixed ones reduce length? See TWO-005–018 for finite answers and symmetric optima.  
**Artifacts:** REPORT.md TWO-004, separation.log.  
**Priority:** medium

**TWO-005 | Arbitrary suffix enumeration**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002 profiles give minima 8 for n=3 and 2n+3 at n=4…10 by exhaustive binary suffix search. Advances TWO-004.  
**Artifacts:** REPORT.md TWO-005, frames.py, frames.log.  
**Priority:** highest

**TWO-006 | Reflection correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Preliminary two-overlap board argument failed because overlaps share the axis. Correct single-end criterion n−k+a≥2 for palindrome length a gives q≥2n+1. Superseded by TWO-007.  
**Artifacts:** REPORT.md TWO-006, TWO board correction, no native control.  
**Priority:** high

**TWO-007 | Shift with optional complement**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-006 plus matching constant pairs excludes k=n+1 for n≥3. Hence q≥2n+2.  
**Artifacts:** REPORT.md TWO-007.  
**Priority:** highest

**TWO-008 | Remaining length elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-007 and two-periodic obstruction leave 1,0,11,20 suffixes at n=11…14, all collide.  
**Artifacts:** REPORT.md TWO-008, survivors.py, survivors.log, check.py, check.log.  
**Priority:** high

**TWO-009 | Attainment**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-005 and TWO-008 with witnesses q=2n+3 for n=11…17 give exact minima at n=4…14 and gap one for n=15…17.  
**Artifacts:** REPORT.md TWO-009, upper.py, upper.log.  
**Priority:** highest

**TWO-010 | Exact minimum breaks pattern at 18**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-008 filters and TWO-009 upper bounds close n=15…17 at 2n+3. At n=18 q=38 is optimal by TWO-007. 18 normalized successes, witness 00010010010101110010 independently verified on all 262144 inputs. Supersedes gap in TWO-009. Larger n open under TWO-004.  
**Artifacts:** REPORT.md TWO-010, candidates.py, candidates.txt, test.cpp, test.log, frames_local.py, certify.py, certify.log. Direct API sampling_error and jump_correlations on four inputs.  
**Priority:** highest

**TWO-011 | One-bit extensions**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-010 extends to n=19 at q=40 by 2 of 388 candidates. All 46 children collide at n=20. General n=20 open under TWO-004.  
**Artifacts:** REPORT.md TWO-011, extend.py, extend.txt, extend.log, extend20.py, extend20.txt, extend20.log, test.cpp.  
**Priority:** high

**TWO-012 | Length 20 beyond insertion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-011 family exhausted. Wider search finds q=42 optimum at n=20 via TWO-007, suffix 0001010010000011001101.  
**Artifacts:** REPORT.md TWO-012, full20.py, full20.txt, first.cpp, full20.log line 440.  
**Priority:** highest

**TWO-013 | Count variance cancellation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-001 filled payload versus clearing first two bits gives ΔV=f(m/4+2m/q)−f(m/4), f(x)={x}(1−{x}). Sup distance 1/4 minus 1/[4(n−1)²] for even n, 1/4 for odd n.  
**Artifacts:** REPORT.md TWO-013, pair.py, pair.log.  
**Priority:** high

**TWO-014 | Sharp small-frame noise radii**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-004 minimum separation determined at n=3…10. TWO-013 pair fails optimality at n=9, 30 versus 510 gives 31/128. Strict error radius half separation.  
**Artifacts:** REPORT.md TWO-014, mindist.py, mindist.log.  
**Priority:** high

**TWO-015 | Noise distances to 17**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-014 extended with exact integer matrix. q² times distances at n=11…17 are 400,464,576,672,784,864,1024. More counterexamples n=12,16.  
**Artifacts:** REPORT.md TWO-015, distances.cpp, distances.log, jsparse.py, jsparse.log.  
**Priority:** high

**TWO-016 | Symmetric marker lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Every fixed marker set symmetric between its outermost ones needs q≥3n−2 by reflection of marker copies.  
**Artifacts:** REPORT.md TWO-016, collisions.py, collisions.log.  
**Priority:** highest

**TWO-017 | Optimal two-marker recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** n≥5, q=3n−2 attained using markers 0,n−2. Decode C(n)=x₂+2xₙ and S=B+R,H=BR. 65472 cases n=6…15.  
**Artifacts:** REPORT.md TWO-017, twofixed.py, twofixed.log, twodecode.py, twodecode.log, frames_local.py. Direct SAMcalc calls for integer 43.  
**Priority:** highest

**TWO-018 | Intermediate lengths and index repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** q=3n+5 and 3n−1 clean and overlapping designs for n≥5 superseded by TWO-017. q=3n−3 fails. Half-profile off-by-one caused empty weight search, corrected by excluding even antipode.  
**Artifacts:** REPORT.md TWO-017–018, double.py, double.log, badmirror.py, badmirror.log, twodecode.py.  
**Priority:** medium

**TWO-019 | Signed reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Extend TWO-017 to arbitrary real values. q=3n+3, C(n+1)=1 anchors all C. Optimal n≥12 by TWO-020–021, extended by TWO-023.  
**Artifacts:** REPORT.md TWO-019, signeddecode.py, signeddecode.log.  
**Priority:** highest

**TWO-020 | Midpoint collision test**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002 applied to signed frames. Solve high constant cross term, then PV*+VP* supplies the low residual if gcd(P,P*)=1, or z+1 with even q and alternating compatibility.  
**Artifacts:** REPORT.md TWO-020, signed.py, signed.log.  
**Priority:** highest

**TWO-021 | One-parameter collision family**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-016 and TWO-020 exclude q≤3n+2 at n≥12. Central pair variation has only ±1 nonzero candidate persistent roots.  
**Artifacts:** REPORT.md TWO-021, signed.py, signed.log.  
**Priority:** highest

**TWO-022 | Exact solves and corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Initial tail screen incomplete and decoder sign bug corrected by TWO-021 and D(1)=J(0)/2. 153 geometries n=12…20, 148 full solves and 5 minor solves. 20 signed round trips.  
**Artifacts:** REPORT.md TWO-022, analog.py, analog.log, wrongsign.py, wrongsign.log, signed.py, signed.log, signeddecode.py, signeddecode.log, version.txt. Direct SAMcalc _inverse and jump_correlations.  
**Priority:** high

**TWO-023 | Signed minimum at all lengths n≥3**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-019–022 plus rational collisions and recurrence propagation. q_min=3n+1 at n=3,4, 3n+2 at 5,6, 3n+3 thereafter. Unresolved initial trials replaced by explicit pairs or periodicity argument at required lengths.  
**Artifacts:** REPORT.md TWO-023, small.py, small.log, fill.py, fill.log, tiny.py, tiny.log.  
**Priority:** highest

**TWO-024 | Universal lower bound with arbitrary real pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002,020 and TWO-025–026. For n≥3 arbitrary real payloads in consecutive cells, no fixed arc on q<3n achieves injectivity. High kernel dimension ≥2n−floor(q/2).  
**Artifacts:** REPORT.md TWO-024–026.  
**Priority:** highest

**TWO-025 | Common reciprocal factor elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** Low image precisely palindromes divisible by G=gcd(P,P*). Nested compatibility costs c(G), with alternating evaluation automatic at even q.  
**Artifacts:** REPORT.md TWO-025.  
**Priority:** highest

**TWO-026 | Saturation forces a collision**  
**Status:** Unconditional  
**Summary & key equation(s):** In the extremal dimension case arbitrary odd-length palindrome S occurs in P=FS, forcing T(FS)=S T₀. Early indexing transcription corrected to R−t+i in L and R+m−1−t+i in Y.  
**Artifacts:** REPORT.md TWO-024–026.  
**Priority:** highest

**TWO-027 | Integer pilots attain 3n**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-023 propagation plus symmetric spikes and ramp or alternating quadratic background. Exact signed optimum 3n. Odd quadratic plus alternating pilot supersedes preliminary board layout using an extra ramp.  
**Artifacts:** REPORT.md TWO-027, optimum.py, optimum.log.  
**Priority:** highest

**TWO-028 | Binary pilots for signed signals**  
**Status:** Unconditional  
**Summary & key equation(s):** p=2 at even n, 3 at odd n. Comb at q=3n+p−1 forces h symmetric. Period p propagation excludes collision.  
**Artifacts:** REPORT.md TWO-028, alt.py, alt.log, odd.py, odd.log, optimum.py, optimum.log.  
**Priority:** highest

**TWO-029 | Direct decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002,027–028. High equations recover one reflection component, filtered polynomial square recovers the other. O(n²) field operations plus one root after jump inversion. 168 exact cases.  
**Artifacts:** REPORT.md TWO-029, optimum.py, optimum.log, version.txt, env.sh, native APIs jump_correlations and isqrt_floor.  
**Priority:** highest

**TWO-030 | Sparse marker and signed binary gaps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Three-marker binary-payload search n=5…14, simple extrapolation fails. The signed binary gap between TWO-024 and TWO-028 is resolved by TWO-060.  
**Artifacts:** REPORT.md TWO-030, sparseframes.py, sparseframes.log, three.py, three.log.  
**Priority:** high

**TWO-031 | Pilot classifier**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-020,024–026 yield exact injectivity test over all real payloads q≥3n. Iterate W←{h∈W:T(h)∈Σ im L(u)}. Fixed-ratio one-test rule simplified by TWO-039.  
**Artifacts:** REPORT.md TWO-031, decide.py, decide.log.  
**Priority:** highest

**TWO-032 | Odd binary comb improvement**  
**Status:** Unconditional  
**Summary & key equation(s):** q=3n+1 now all n≥3. Odd t→t+3 gives adjacent antisymmetric sums. 72 exact decoder tests n≥5. Earlier indexing failure corrected.  
**Artifacts:** REPORT.md TWO-032, odd_improve.py, old_improved.py, old_improved.log, improved.py, improved.log.  
**Priority:** highest

**TWO-033 | Short binary pilot optima**  
**Status:** Unconditional  
**Summary & key equation(s):** Signed real data, n=3…11 minimum 3n+1. Modular lift discards collision cases, exact remaining 12703 classifications.  
**Artifacts:** REPORT.md TWO-033, fast.py, fast.log, screen.cpp, screen.txt, screen.log, checkscreen.py, checkscreen.log.  
**Priority:** high

**TWO-034 | Two reserved radix slots**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 ONE residue idea, TWO-002. Finite B≥2 digit payload shortest q=n+2, p=B², pilots 1/p,B/p. Binary denominator 4 minimal within unit interval. Strict noise bound 1/(60p). 1724 noisy exact tests.  
**Artifacts:** REPORT.md TWO-034, radix.py, radix.log.  
**Priority:** highest

**TWO-035 | Second sweep resolves carries**  
**Status:** Unconditional  
**Summary & key equation(s):** B≥3 improves TWO-034 to p=B²−1 by lifting D modulo B−1. 4174 noisy exact tests.  
**Artifacts:** REPORT.md TWO-035, two_pass.py, two_pass.log.  
**Priority:** high

**TWO-036 | Finite denominator screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Pilot searches and failed p=2B extrapolations at n=7; sufficient carry screen p=B²−1 through B=21, explained by TWO-035. Minimum p for B>2 open.  
**Artifacts:** REPORT.md TWO-036, markers.py, markers.log, digits.py, digits.log, diglong.py, diglong.log, digits8.py, digits8.log, carry.py, carry.log.  
**Priority:** medium

**TWO-037 | Even widths attain the real optimum with binary pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** All even n≥12, q=3n by almost symmetric binary design with zero inverse sum, including finite n=14 certification.  
**Artifacts:** REPORT.md TWO-037, almost.cpp, almost.log, almost.txt, almost.py, almost_results.log, comb.py, comb.log, family.py, family.log.  
**Priority:** highest

**TWO-038 | Odd widths and center correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Every odd n≥17, q=3n by V=(1−z²)(1−z^b), degree ≤r−2, plus finite 17 and 21. Initial version fails 17,21,25 by center count.  
**Artifacts:** REPORT.md TWO-038, oddnear.cpp, oddnear.log, oddnear.txt, oddnear.py, oddnear_results.log, family_first.py, family_first.log, family.py, family.log.  
**Priority:** highest

**TWO-039 | Polynomial left inverse for every injective design**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-031 simplifies to W vanishes iff injective, using full span of shifted coprime factors. Polynomial inverse degree ≤2^dim K. Ten exact binary reference tests.  
**Artifacts:** REPORT.md TWO-039, generic.py, generic.log.  
**Priority:** highest

**TWO-040 | Branch-free optimal decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-029,032 stencil Taylor coefficients fixed by pilot. One polynomial square gives direct recovery without roots, O(n²) after inversion. 156 tests.  
**Artifacts:** REPORT.md TWO-040, polynomial_patch.py, polynomial.py, polynomial.log.  
**Priority:** highest

**TWO-041 | Stable minimax threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-020 density of low midpoint solves. Arbitrary positive noise on unbounded real data gives infinite worst-case error below 4n. Exact minimax Γη via extension of linear inverse.  
**Artifacts:** REPORT.md TWO-041, stability.py, stability.log.  
**Priority:** highest

**TWO-042 | Contrast lower bound and stable point/ramp markers**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-041 q=4n. C(n)−C(2n)=q(8V1−6V2+V4)/8. Γ≥15/4 for n≥2 pilot range≤1. Point row ≤15(k−k²/q), ramp inverse via jumps.  
**Artifacts:** REPORT.md TWO-042, gain.py, gain.log.  
**Priority:** highest

**TWO-043 | Finite minimax gains**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-042 point gain peak shifts to second cell at n=9, peak 43945/651. Exact n≤24 and paired midpoint perturbations.  
**Artifacts:** REPORT.md TWO-043, gain.py, gain.log, stability.py, stability.log.  
**Priority:** high

**TWO-044 | Binary pilots with constant gain**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 ONE-030 sine window plus TWO-045 rounding. At optimal stable length q=4n binary markers achieve uniform Θ(1) worst-case amplification.  
**Artifacts:** REPORT.md TWO-044, ../ONE/analog.md ONE-030, binary.py, binary.log.  
**Priority:** highest

**TWO-045 | Sine small-interval estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Independent biased signs, probabilities in [1/4,3/4]. Pr(|S_k−u|≤ρ)≤C(ρ+1/m)/√n for m=2n/gcd(k,2n). Expected truncated tail o(1).  
**Artifacts:** REPORT.md TWO-045.  
**Priority:** highest

**TWO-046 | Binary selection and tuning**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Exact small gains and numerical larger designs. At n=2048 measured Γ 293.18 versus 40.10. Tuned n=262144 round trip max error 2.74e−10. n=8 tuning worsens.  
**Artifacts:** REPORT.md TWO-046, binary.py, binary.log, tuned.py, tuned.log, stable.py, analog_peer.py, peer_hashes.txt.  
**Priority:** high

**TWO-047 | Signed binary length at 13**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-033 extended. All 28009 survivors of 25163776 normalized patterns collide. q=40 minimum.  
**Artifacts:** REPORT.md TWO-047, screen.cpp, width13.txt, width13.log, checkwide.py, check13.log.  
**Priority:** high

**TWO-048 | Bounded input threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** At centered radius R, q=2n with single pilot magnitude >(3n−2)R suffices by contraction. Fewer cells fail. Magnitude ≥nR necessary at this location.  
**Artifacts:** REPORT.md TWO-048, bounded.py, bounded.log.  
**Priority:** highest

**TWO-049 | Amplitude cost of shortest frames**  
**Status:** Unconditional  
**Summary & key equation(s):** At q=2n every pilot requires peak ≥R√((n+1)/4) via cancellation of any one nonconstant Fourier bin. Optimal order for arbitrary pilots open.  
**Artifacts:** REPORT.md TWO-049, TWO-002.  
**Priority:** high

**TWO-050 | Lean-checked propagation and radix inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** LM-10 checked nine declarations under stated assumptions. Corrected initial tactic/identifier failures.  
**Artifacts:** REPORT.md TWO-050, LEAN_INDEX.md, Propagate.lean, Propagate.log, Propagate_draft.lean, Propagate_draft.log, Radix.lean, Radix.log, Radix_draft.lean, Radix_draft.log, RadixFull.lean, RadixFull.log.  
**Priority:** high

**TWO-051 | Every size indispensable at 4n**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 ONE-013 midpoint parity, TWO-041. Every midpoint inverse coefficient nonzero. q=4n+2 one missing size recovered by a single marker.  
**Artifacts:** REPORT.md TWO-051, missing.py, missing.log, erasures.py, erasures.log.  
**Priority:** high

**TWO-052 | Schedule criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** Stable signed recovery possible iff s−rank(B_S)≥n. Simultaneous pilot M_j=z^(j²) by unique leading determinant.  
**Artifacts:** REPORT.md TWO-052, nuisance.py, nuisance.log.  
**Priority:** highest

**TWO-053 | Sharp erasure and error overhead**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-041,052. For all individual sizes, e known erasures, f arbitrary errors, finite worst-case gain iff length can reach 4n+2e+4f or above with suitable pilots.  
**Artifacts:** REPORT.md TWO-053, nuisance.py, nuisance.log.  
**Priority:** highest

**TWO-054 | Corrected nuisance rank argument**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Initial full low rank assertion replaced by TWO-052. At q=18 only internal lag difference lost. Full rank separately holds for two erasures q=4n+4. Single-marker two-erasure attempts fail, one-erasure indexing corrected.  
**Artifacts:** REPORT.md TWO-054 (jump degree corrected from <n to ≤n at q=4n+4), nuisance.py, nuisance.log, missing.py, missing.log, onehole.py, onehole.log, displaced.py, displaced.log, erasures.py, erasures.log. No controller control.  
**Priority:** high

**TWO-055 | Minimum individual read count**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-052,053. For n≥3 minimum s=n+2+e+2f first attained at q=ns, low hinge argument.  
**Artifacts:** REPORT.md TWO-055, shortread.py, shortread.log.  
**Priority:** highest

**TWO-056 | Construct sparse binary references**  
**Status:** Unconditional  
**Summary & key equation(s):** Any one feasible schedule admits ≤n binary ones via recursive determinant pivots. Exact constructions at n=3…21, original indexing issue repaired.  
**Artifacts:** REPORT.md TWO-056, sparsebuild.py, sparsebuild.log, shortmatrix.py, shifted.py, shifted.log.  
**Priority:** high

**TWO-057 | Necessary denominator coverage**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-055,056. For q=n(n+2), s=n+2 at least L−2 markers, L maximal with L(L−1)≤n. Exact minimum support open.  
**Artifacts:** REPORT.md TWO-057.  
**Priority:** high

**TWO-058 | Exact mean reduces the signed threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** n≥3, exact real payload reconstruction with supplied total at 3n−2, sharp. TWO-025 automatic mass compatibility and TWO-027 adjacent pair construction.  
**Artifacts:** REPORT.md TWO-058, mean.py, mean.log.  
**Priority:** highest

**TWO-059 | Stable mean side channel**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact total gives 4n−4 stable minimum; noisy total 4n−2. TWO-041 relative density in the zero-sum hyperplane explains the difference.  
**Artifacts:** REPORT.md TWO-059, mean.py, mean.log.  
**Priority:** highest

**TWO-060 | Binary pilots at every width**  
**Status:** Unconditional  
**Summary & key equation(s):** For n≥3 unbounded real entries, binary fixed reference, minimum q=3n at n=12,14 or n≥16 and 3n+1 otherwise. TWO-033,037–039,047 plus 402644992 normalized n=15 candidates, 138299 exact exclusions. Resolves TWO-030.  
**Artifacts:** REPORT.md TWO-060, screen.cpp, width15.txt, width15.log, exactfast.py, exact15.log, sample13.txt, preview15.txt, preview15.log, verify_screen.py, verify_screen.log, replay/exact15.log. The additional compiled binary rerun matched the original through 114,291 complete candidates (3,543,040 matching bytes including the partial line) at the closeout check. This repeat was still running. The original run and the repeated exact resolution of its entire candidate list are complete.  
**Priority:** highest

**TWO-061 | Sparse shortest references**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-037–038 constructions give ≤9 ones for n≥26 and ≤11 whenever binary achieves q=3n. Support minimum open.  
**Artifacts:** REPORT.md TWO-061, sparseodd.py, sparseodd.log, compact.py, compact.log, almost_results.log.  
**Priority:** high

**TWO-062 | Shortest integer reference spans**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-060 and TWO-039. At q=3n minimum b for fixed cells in {0,…,b−1} equals 5 for n=3, 4 for n=4,5,7,9, 3 for n=6,8,10,11,13,15 and 2 otherwise for n≥3. 25 exact signed round trips. Sequential n=7 search replaced by complete modular screen and exact elimination.  
**Artifacts:** REPORT.md TWO-062, few.py/.log, levels.cpp, ternary.cpp, screen.cpp, exactfast.py, {four3,levels5,four5,ternary,ternary9}{.txt,.log,_results.log}, smalllevels.py/.log, spaces.py/.log, framing.py/.log, generic.py, optimum.py, reconcile.py, reconcile.log, witnesses.py, witnesses0.log, witnesses1.log, witnesses2.log. Cross-check includes all 55664 rejected grid survivors, 4 successes and 3000 sampled width-15 collisions. REPORT.md Replay records links repeated classifications and the ternary9 screen in replay/.  
**Priority:** highest

**TWO-063 | Single-marker amplitude counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-048, n=4, q=8, bounded box. Collision for 0<A<(2+√5)R by a nonconstant midpoint. Sharp threshold open.  
**Artifacts:** REPORT.md TWO-063, amplitude.py, amplitude.log.  
**Priority:** high
