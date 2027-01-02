# DRX-000123 FOUR
All paths relative to FOUR. REPORT.md reproduces hidden.md, drift.md, pulse_report.md and ring.md, with result-numbered sections. For prior sources see CONNECTIONS.md. SAMcalc 4.1.0 calls were direct Python library calls as specified in reading/01_FIELD.md. No controller keys or control_outcome were generated. menu.txt retains installed menu. Z3 and exact enumeration supply local congruence checks unavailable in the menu.

**FOUR-001 | One marked scan**  
**Status:** Unconditional  
**Summary & key equation(s):** Cyclic binary record, uniform phase, exact profile. DRX-000122 ONE-002–004 to simultaneous pilots. Radix 5 recovers every centered reflection. Universal additive recovery up to constants possible iff gcd(q,2B)≤2.  
**Artifacts:** ring.md FOUR-001, check.py, case9_1.json, case9_2.json, outbox.jsonl.  
**Priority:** high

**FOUR-002 | Dyadic compression**  
**Status:** Unconditional  
**Summary & key equation(s):** Resolving k≥2 sites, denominator 2^(k+1) for 4∤q, otherwise 2^(k+2) with odd second site, by odd subgroup parity.  
**Artifacts:** ring.md FOUR-002, check.py design.  
**Priority:** high

**FOUR-003 | Constructive inverse and repair**  
**Status:** Unconditional  
**Summary & key equation(s):** O(k²q) residue decoder. First q30 and q105 failures led to subtracting a graph solution only over the translated coset. All 8188 words of lengths 2–12 on selected layouts recovered modulo constants.  
**Artifacts:** ring.md FOUR-003, first.log, attempt2.py, debug.py, check.py, check.log, case15_0.json, case30_0.json, case60_0.json, case105_0.json. SAMcalc jump_correlations exact out in each case.  
**Priority:** high

**FOUR-004 | Subset obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Equal numerator subset sums give opposite-indicator collisions except empty/full. Initial note omitted exception. M≥2^k−1 strengthened by FOUR-005.  
**Artifacts:** ring.md FOUR-004, outbox.jsonl.  
**Priority:** medium

**FOUR-005 | Optimal dyadic precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Universal fixed numerator tuples for odd generating layouts and centered residues need M>2^k by three-class collisions including total zero. Minimum binary precision k+1.  
**Artifacts:** ring.md FOUR-005, audit.py.  
**Priority:** high

**FOUR-006 | Elevenths at arbitrary spacing**  
**Status:** Unconditional  
**Summary & key equation(s):** F₀+3F_b≡0 mod 11 implies both vanish. Combining with parity gives M=11·2^(k−2) with labeling in report.  
**Artifacts:** ring.md FOUR-006 five-row derivation.  
**Priority:** high

**FOUR-007 | Even extension fails**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Mathematical counterexample q12 at (0,3,1) to M16 weights 1,4,8. Even subgroup averaging loses parity. Successor FOUR-008.  
**Artifacts:** ring.md FOUR-007, no declared native control.  
**Priority:** medium

**FOUR-008 | Sharp three-site denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** M16 odd rings, M19 when 4|q and second site odd, gcd(q,b,c)=1. All ordered triples below these bounds excluded by explicit witnesses and algebra. 13 finite stencils plus subgroup argument establish upper certificate.  
**Artifacts:** ring.md FOUR-008, verify.cpp, verify.log, local.cpp, local{2,3,4,5}.log, local.log, patch.py, patch.cpp, patch{2,3,4,5,6}.log, lower.py, lower.log, odd.json, even.json, extend.py, extend.log, final_even.json, audit.py, audit.log. First period list missed M17 (1,2,11), corrected by period ten. optimal.py, optimal.log, case12_0.json, case60_opt.json include jump_correlations data.  
**Priority:** highest

**FOUR-009 | Linear decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** O(q) word operations after residues. Deduce parity of C and fill unknown A,B entries by eight seed guesses. Exhaustive through q11 for admissible layouts.  
**Artifacts:** ring.md FOUR-009, linear.py, linear.log.  
**Priority:** high

**FOUR-010 | Three-use reversal**  
**Status:** Unconditional  
**Summary & key equation(s):** Split-refusal pulse in DRX-000095 Theorem 11 setting. Derivative rational OGF forces all optima interior from r=3, where f=1/(2+√(4+3p)).  
**Artifacts:** pulse_report.md FOUR-010, pulse.py direct sum.  
**Priority:** high

**FOUR-011 | Finite convexity**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact tensor through 30 uses all 0<p<1, four fixed p through 80. Extended by FOUR-020. SAMcalc brackets at three probabilities, six sizes.  
**Artifacts:** tensor.py, tensor.log, convex.py, convex.log, pulse.py, pulse.log find_root.  
**Priority:** high

**FOUR-012 | Odd subset median**  
**Status:** Unconditional  
**Summary & key equation(s):** Optimal miss equals L^r E[H_N R_N]. Tilted order count is the median of a uniform odd subset minus one.  
**Artifacts:** pulse_report.md FOUR-012, outbox.jsonl.  
**Priority:** high

**FOUR-013 | Uniform conditional width**  
**Status:** Unconditional  
**Summary & key equation(s):** For tilted mean m=o(r), mA→∞, miss ∼ L^r(α/A)/√(1+m/(rA)). Uniform comparison (1) handles boundary regimes.  
**Artifacts:** pulse_report.md FOUR-013 equations (1)–(3).  
**Priority:** highest

**FOUR-014 | Two length transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** δ=1−p→0. For δ√r→λ positive finite optimal √r h solves a(2a+λ)=4 in limit. If δ√r→∞ and rδ³→K finite optimal rδh solves s²+(K/2−4)s−K=0 in limit; K infinite gives 2. Initial peer approximations superseded by α/A and m∼rδ/2.  
**Artifacts:** pulse_report.md FOUR-014, outbox.jsonl; FOUR-020 diagnostics.  
**Priority:** highest

**FOUR-015 | Very weak defect regime**  
**Status:** Unconditional  
**Summary & key equation(s):** For δ√r→0 through positive values optimal √r h→√2. Relative correction λ_r/√2. Tilt variance identity and conditional coupling.  
**Artifacts:** pulse_report.md FOUR-015 equation (4).  
**Priority:** high

**FOUR-016 | Hidden affinity moments**  
**Status:** Unconditional  
**Summary & key equation(s):** Common law, stable phases and scalar type misses from DRX-000095 §§4–6. Full panel through R equals moments Σd^l q^m, d=q²(1−A²), l≥1,2l+m≤R. Riccati signs and interval expansion.  
**Artifacts:** hidden.md FOUR-016, tomography.py constants and direct.  
**Priority:** highest

**FOUR-017 | Exact measurement count**  
**Status:** Unconditional  
**Summary & key equation(s):** Known public law. Exactly s scalar type probabilities necessary and sufficient, even adaptive. t=l, r=2l through 2l+k_l−1.  
**Artifacts:** hidden.md FOUR-017 and demonstration, tomography.py, tomography.log exact SAMcalc _inverse returns.  
**Priority:** highest

**FOUR-018 | Sharp maximum length**  
**Status:** Unconditional  
**Summary & key equation(s):** Worst over fixed multiplicity profile, R*=max_l(2l+k_l−1). Matched Chebyshev nodes hide opposite polynomial perturbations.  
**Artifacts:** hidden.md FOUR-018.  
**Priority:** highest

**FOUR-019 | Blind public law**  
**Status:** Unconditional  
**Summary & key equation(s):** With at most s displays, 2s uses sharp for identifying positive-defect pairs and residual transparent mass. Transparent splitting invisible.  
**Artifacts:** hidden.md FOUR-019.  
**Priority:** high

**FOUR-020 | Pulse checks and extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Exact Bernstein test through 154. Floating diagnostics through 2^26, including slow convergence at δ=r^(−2/5). No all-length convexity conclusion.  
**Artifacts:** pulse_report.md FOUR-020, sweep.cpp, sweep.log, bern.cpp, limbs.h, bern.log. Missing gmpxx.h replaced by bounded limb operations.  
**Priority:** high

**FOUR-021 | Blind adaptive count**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000123 FOUR-016–019, two-label model of DRX-000095 reading 07. For at most s displays and exact adaptive types without length cap, 2s−1 necessary, 2s sufficient. Eventual separation of finite lists by one type and successive algebraic dimension cuts replace a multiplicity-blind exponential fit.  
**Artifacts:** hidden.md FOUR-021.  
**Priority:** high

**FOUR-022 | Two displays with length five**  
**Status:** Unconditional  
**Summary & key equation(s):** With unknown probabilities the panel (2,1),(5,1),(4,2) attains three by a monotone scalar equation. 216 inputs and 166 visible spectra. Superseded in maximum length by FOUR-023.  
**Artifacts:** hidden.md FOUR-022, twin.py, twin.log. Failed factor 2 corrected to 3 and artificial padded mass excluded from division in conditional calculation, twin_first.log and twin_second.log.  
**Priority:** medium

**FOUR-023 | Simultaneous two-display optima**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-019,021,022. Unknown law, at most two displays. (3,1),(4,1),(4,2) recover all visible spectra via unique feasible S solving Y²=XW. Both number and length minimal.  
**Artifacts:** hidden.md FOUR-023.  
**Priority:** highest

**FOUR-024 | Fixed five impossible for three**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016. Unknown law, s=3. Through length 20, 100 types yield 160732 distinct derivative hyperplanes. A local minimum contradicts open image for five outputs except one-zero panels, which merge equal q. Six adaptive and seven fixed suffice through length six. Strengthened by FOUR-026.  
**Artifacts:** hidden.md FOUR-024, hess.py, hess.log, panels.py, panels.log, witness.json, jac.py, jac.log. Jacobian sign changes for 125 of 126 panels through length six and the final two lengths at s=3,4,5.  
**Priority:** high

**FOUR-025 | Sharp inverse continuity**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016–019. Known law maximum multiplicity n gives optimal defect exponent 1/n and affinity exponent 1/(2n). Blind full panel with e_(s−1)(d)≥η>0 gives 1/s for pairs by extracting pure powers via e_(s+1)=0. Affinities require positive lower bound on q. Cubic gap 144h³/5.  
**Artifacts:** hidden.md FOUR-025, stability.py, stability.log (eight devices, six cubic scales), stability_first.log (irrelevant high powers filtered).  
**Priority:** highest

**FOUR-026 | Sharp adaptive count for three**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-024. For 6≤R≤20 exactly six deterministic adaptive scalar type readings in the worst case. A common adversary for the first four queries retains a circle or two intersecting answer intervals. 161700 independent triples and 3876 nonzero Taylor determinants.  
**Artifacts:** hidden.md FOUR-024 upper bound and FOUR-026 lower bound, adaptive.py, adaptive.log.  
**Priority:** highest

**FOUR-027 | Polynomial phase and a nonuniform optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000095 FOUR F1–F2. Single display and degree d polynomial phase per label. Charge C=Σx_j v_j with binomial v_j. First collisions at 2,4,7,12 uses for d=0,1,2,3. For d=2, r=10, A=1/2 the minimum 685/2008 improves on uniform 131/384 in the winning fiber.  
**Artifacts:** drift.md FOUR-027, drift.py, drift.log (SAMcalc _inverse).  
**Priority:** high

**FOUR-028 | Two contributions to the drift cost**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-027, fixed d≥1, k=d+1. Minimum miss asymptotic to 2^(−r)/P* for bounded rA. Add L^r(1−ρ²)^(−k/2) for rA→∞. Transition rA=d(d+1)log(r)/2+(k/2)log log r+O(1). Central fiber, lattice concentration and energy lower bound.  
**Artifacts:** drift.md FOUR-028, equations (5)–(6), including lattice estimates and upper and lower proofs.  
**Priority:** highest

**FOUR-029 | Linear phase return series**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-028. Square Gaussian-binomial coefficients and strip intersections to count disjoint pairs. Exact enumeration through 12. At r=32768, zero shifted displacement, partial normalized return 1.81632440965, tail below 4.5×10^(−31), limit 2.  
**Artifacts:** drift.md FOUR-029, rare.py, rare.log.  
**Priority:** medium

**FOUR-030 | Switch parity staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-027 and Foundations p.2, Fifteen p.1. Cyclic switch mod 4 leaves one pair for linear drift on multiples of four and none for higher degree. Mod 2, r=4n, H=2^ν₂(n), fixed k≥2 and sufficiently large n, largest sizes 8,6,4,2,1 separated at k=H,4H/3,2H,4H. Other lengths give 1. Miss t+(1−t)²/c for c≥2, t=A^(r/2).  
**Artifacts:** drift.md FOUR-030, truncated series and lattice construction.  
**Priority:** highest

**FOUR-031 | Exact cubic staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030, k=4. Size 2 at 16 and r≡8 mod16 from 24, 6 at 32 and r≡16 mod32 from 48, 8 at multiples of 32 from 64, otherwise 1.  
**Artifacts:** drift.md FOUR-031, parity.py, parity.log through 64, parity32.json and parity48.json (SAMcalc face_scan).  
**Priority:** highest

**FOUR-032 | Exact linear and quadratic staircase**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030, r=4n. For odd n, n≡2 mod4, 4|n respectively, linear gives 2,6,8 and quadratic 2,4,8 except n=1,2,4 giving 1,2,6 for quadratic. Otherwise size 1 for 4∤r.  
**Artifacts:** drift.md FOUR-032, blocks in FOUR-031.  
**Priority:** high

**FOUR-033 | Fixed six obstruction by winding**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-024,026. For unknown three-display law, length cap six, 77 six-type panels have opposite cubic orientation witnesses, five fail at equal q. Two of 84 remain open, see FOUR-038.  
**Artifacts:** hidden.md FOUR-033, cubic.py, cubic.log, cubics.json, auditcubic.py, auditcubic.log.  
**Priority:** high

**FOUR-034 | Bernoulli minimax scaling**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025. Fixed known law, multiplicity n, fixed length bound ≥R*, N adaptive fresh miss bits. Expected minimax matching losses Θ(N^(−1/(2n))) for defects and Θ(N^(−1/(4n))) for affinities. Keeping tags gives affinity upper rate N^(−1/4).  
**Artifacts:** hidden.md FOUR-034.  
**Priority:** highest

**FOUR-035 | Executed Lean inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-008 upper implication formalized. For positive q, Bézout witness for b,2c,q, equal centered read19 of periodic binary inputs implies constant difference. Native-decide scope and assumptions in LEAN_INDEX.md.  
**Artifacts:** ring.md FOUR-035, Cyclic19.lean, cyclic.log, Pilot19.lean, Lean19.log, trace.cpp and trace.log. Earlier failures FOUR-039.  
**Priority:** highest

**FOUR-036 | Unequal private overlaps**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-030–032 and DRX-000123 ONE variable-overlap question. At fixed site product P the minimum over allocations and protected inputs is √P+(1−√P)²/c for c≥2. Complement averaging and the remaining singleton simplex bound.  
**Artifacts:** drift.md FOUR-036.  
**Priority:** high

**FOUR-037 | Four marked positions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-005,008. First surviving denominators 26 on odd and 32 on 4|q layouts after periods through 18. Two and six respective representatives. The six M32 tuples also clear through period 25. The first two clear 26, four deferred. Universal sufficiency open.  
**Artifacts:** ring.md FOUR-037, screen.cpp, screen.log, even.log, long.cpp, mitm.inc, odd4.log, k4.log, fourth.cpp, fourth.sh, fourth_*.log.  
**Priority:** medium

**FOUR-038 | Open fixed designs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-033 leaves (3,1) or (4,1) alongside all nontrivial types at lengths 5 and 6. Residual-only apparent collisions near transparent spectra were inconclusive. In 10000 folds per choice both determinant sets stayed positive. Global fixed count six versus seven unresolved. General blind adaptive count gap in FOUR-021 also open beyond the stated special cases.  
**Artifacts:** hidden.md FOUR-033. folds.py, folds.log, orientscan.py, orientscan.log, tentative.py, tentative.log, pair1.npy, pair2.npy, searchpair.py, searchpair.log, interior.py, interior.log (empty), norm.py, norm_first.log, norm.log, norm1.npy, norm2.npy, boundary.py, boundary.log.  
**Priority:** high

**FOUR-039 | Lean certificate repairs**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Historical trial errors and slow elaboration. Incorrect sheet labels failed edge check. Use ±1 and wrap domain lookup in a structure. Superseded by FOUR-035. No controller declaration.  
**Artifacts:** LEAN_INDEX.md trial list and cyclic1.log, pilot19.log, pilot19_final.log, trace.py, assemble.py, boxdom.py.  
**Priority:** medium

**FOUR-040 | Incomplete congruence routes**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-008 precursor pair projection and Z3 torus checks (periods 19–90, no collision) replaced by local proof. Four-site box tests reached node caps, homogeneous patches allowed local configurations and did not imply cyclic extension. Restriction to a small index range risked excluding legitimate configurations. Only FOUR-037 finite period screen used for four-site counts.  
**Artifacts:** seed.py, seed.log, k3.log, torus.cpp, torus.log, box.cpp and box_*.log, tight.cpp, tight.log, tight2.log, model.cpp, homogeneous.cpp, homogeneous{3,4,5,6,7}.log, imply.cpp, imply.py, imply.log.  
**Priority:** low

**FOUR-041 | Scope and open extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Convexity for r>154, explicit size threshold for the general staircase beyond degrees 1–3, and the sampling cost of coherent lengths growing with the trial budget remain open. Proposed tests require the phase access, tag availability or pilot calibration identified in each model.  
**Artifacts:** pulse_report.md FOUR-020, drift.md FOUR-027–032, hidden.md FOUR-034, ring.md FOUR-008.  
**Priority:** medium

**FOUR-042 | Reproducibility check**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc 4.1.0, 52 registered experiments. Lean and seven scripted reruns matched retained outputs byte for byte. This checks repeatability of selected cases.  
**Artifacts:** reconcile.py, replay.sh, replay_status.txt and replay/{cyclic,audit,auditcubic,adaptive,tomography,twin,stability,drift}.log.  
**Priority:** medium
