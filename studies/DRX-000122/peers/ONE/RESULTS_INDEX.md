**ONE-001 | Mean-assisted recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Binary ring plus adjacent (1,3)/9. With mean, 9(C−P) mod 9 gives two mirror sums.  
**Artifacts:** REPORT.md ONE-001. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-002 | Oriented recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Adjacent (1,−2)/11, no mean. All nonconstant binary rings recovered up to MSE errors strictly below 1/352 by ONE-003/005. 1020 exact round trips.  
**Artifacts:** REPORT.md ONE-002 and Evidence, demo.py, demo.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-003 | Optimal residue denominator**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Minimum universal common denominator 11 for adjacent pilots retaining only scaled autocorrelation difference residues, q≥2 up to constants.  
**Artifacts:** REPORT.md ONE-003, graph.py, graph.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-004 | Dirichlet inverse**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. 2π²V(m)=Σ Jhat(nm)/n². All q invertible. Gain bound 30 sharpened by ONE-005.  
**Artifacts:** REPORT.md ONE-004. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-005 | Sharp universal gain**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Sup over lengths of nonzero lag inverse max norm is 16. Midpoint 16−8/q on powers of two q≥4. Native maximum through 64 is 191/12.  
**Artifacts:** REPORT.md opening, gains.py, gains.log, sweep.py, sweep.log, norm.py, norm.log, certificate.py, certificate.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-006 | Smaller pilot collision**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Denominator nine ratio three residues fail exactly on multiples of 3 or 5. Full collision 00011 vs 10000. Successor ONE-002.  
**Artifacts:** REPORT.md ONE-006, scan.py, scan.log, graph.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-007 | Retained lookup**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. ONE_DISC and ONE_DISC2 FAILED declared fields validation. ONE_LOOKUP FAILED outside adapter. No control_outcome. Direct SAMcalc used.  
**Artifacts:** disc.json, disc2.json, lookup.json, lookup_task.json, corresponding *.submitted.json, disc.return, disc2.return, lookup.return, menu.txt, reconcile.py, reconcile.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** low

**ONE-008 | Full denominator optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Minimum universal denominator retaining complete marked MSEs remains unknown.  
**Artifacts:** REPORT.md ONE-006. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** medium

**ONE-009 | Bounded pilot optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. With magnitudes ≤1/2, common denominator 8 is minimal for full data. (1,4)/8 works by residues and one sum. Successor to bounded part of ONE-008.  
**Artifacts:** REPORT.md opening, paths.py, paths.log, full.py, full.log, eighth.py, eighth.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-010 | Smaller peak**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. (1,3)/8 works, optimal peak at denominator eight. Both designs tolerate errors <1/256, checked on 2044 words each.  
**Artifacts:** REPORT.md opening, smaller.py, smaller.log, full.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-011 | Sharp noise radius**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For nonzero integral jump differences profile distance ≥2/25, equality only order five. For (1,3)/8 exact universal decoding radius 1/200.  
**Artifacts:** REPORT.md ONE-011, near.py, near.log, sharp.py, sharp.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-012 | Order-five lift**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For (1,4)/8 lifting lattice equality through binary rings is open. Ternary paths with sum filter and real least-squares diagnostics.  
**Artifacts:** equality.py, equality.log, lift.py, lift.log, showlift.py, showlift.log, exact.cpp, exact.log, extended.log, exact_control.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** medium

**ONE-013 | Even length gain**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Exact worst-row gain 16−(c/q) product p/(p+1) over odd prime divisors. Corrected draft variable reuse.  
**Artifacts:** REPORT.md ONE-013, even_draft.py, even.py, even.log, gains.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-014 | Fast inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Dyadic filtering and convolution in powers-of-five order give O(q log q) real arithmetic and O(q) space, block condition ≤3/2. Corrects speculative condition in outbox.  
**Artifacts:** REPORT.md ONE-014/015, fast.md, fast.py, fast.log, fast.time. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-015 | Noisy four-million-bit reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Recovered all 4194304 bits in 1.67 seconds in binary64 on synthetic ±1/257 clipped data. Fixed double phase-zero addition, then reflected sine argument.  
**Artifacts:** REPORT.md ONE-014/015, fast_draft.py, fast_draft.log, stable.py, endtoend.py, endtoend.log, endtoend.time. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-016 | Full-profile native verification**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. All 2097152 sizes at 2^22 passed exact comparisons with SAMcalc packed convolution, as did smaller trials.  
**Artifacts:** REPORT.md ONE-016, certify.py, certify.log, certify.time, certification.md. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-017 | Arbitrary levels**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Modulo M S, M=4B−3, S least power of two ≥2B, adjacent (1,M) recovers B levels up to uniform shift.  
**Artifacts:** REPORT.md ONE-017, alphabet.md, generic.py, generic.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-018 | Shorter powers-of-two pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. M=2B−1, S=2B works for B=2 through 2048 powers of two at every length. Fails when B has odd factor.  
**Artifacts:** REPORT.md ONE-018, alpha.cpp, alpha.log, powers.log, seeds.py. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-019 | Optimal residue denominators**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For B=2..8 minima 11,33,56,87,141,203,240. General k≥3B²−3B+1.  
**Artifacts:** REPORT.md ONE-019, alph.py, alph.log, opt.py, opt.log, optimum.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-020 | Alphabet extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For larger powers, shorter pilot theorem and 2B−2 termination bound remain open. So does general formula for minimum denominator.  
**Artifacts:** REPORT.md ONE-018/019, powers.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** medium

**ONE-021 | Lean multilevel uniqueness**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. LM-10 accepted exact centered marked-autocorrelation uniqueness up to constant for M>4L, S>2L power of two. Earlier name and simplification failures corrected.  
**Artifacts:** REPORT.md ONE-021, Unique.lean, Unique.log, LEAN_INDEX.md. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-022 | Erased prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Uniform recovery at M≤q^(1/2−ε) asymptotically, or q>180M³ with midpoint fill.  
**Artifacts:** REPORT.md ONE-022, erasure.md, erase_decode.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-023 | Denominator erasure criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Size one dispensable for both pilots q≥17. Any single loss at primes 17..180. Binary enumeration q=4..18.  
**Artifacts:** REPORT.md ONE-023, erase.py, erase.log, missing.py, missing.log, missing.err, columns/*.json, verify_columns.py, verify_columns.log, erase_decode.py, erase_decode.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-024 | Zero-fill divisor signature**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. M=floor(c√q). Fair bits give scaled bias limit −4π²c² Σ_{n|d} μ(n)/n².  
**Artifacts:** REPORT.md ONE-024, loc.py, loc.log, iid.py, iid.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-025 | Random erased prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Fair bits, mean fill, M≤q^(3/4−ε), probability of simultaneous correct rounding tends to one. Supersedes preliminary 3/5 exponent.  
**Artifacts:** REPORT.md ONE-025, erasure.md, outbox.jsonl, iid.py, iid.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-026 | Sharp exponent for rounding**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For 16≤M≤q/8 with M≥q^(3/4)/2 failure probability ≥1/324. Optimal information recovery remains open.  
**Artifacts:** REPORT.md ONE-026, iid.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-027 | Mean-fill trials**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. 352 seeded rings, M=floor(q^.75/32) all met rounding tolerance. At twice that prefix only 3/32 passed at 2^22.  
**Artifacts:** REPORT.md ONE-027, cohort.py, cohort.log, cohort.time, trials{12,16,20,22}.jsonl. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-028 | Blind histogram**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For uniformly shuffled arbitrary fixed finite-alphabet multisets, blind plug-in mean fill achieves q^(.75−ε) erased prefix with failure O(q^(−A)) for every fixed A.  
**Artifacts:** REPORT.md ONE-028, blind.py, blind.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-029 | Block marker**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Unit block at 4n gives consecutive differences and O(log n) noise gain for real payloads.  
**Artifacts:** REPORT.md ONE-029, analog.md, analog.py, analog.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-030 | Uniform real recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. At q=4n markers in [0,1] give bounded absolute gain for unbounded real inputs, all n. Uses dyadic signs and window cancellation.  
**Artifacts:** REPORT.md ONE-030, analog.md, outbox.jsonl. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-031 | Real marker trials**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. At n=4096 gain 54.01 for stretched sine, 48.06 for adjusted design trained at 128. Finite candidate search.  
**Artifacts:** REPORT.md ONE-031, analog.py, analog.log, analog.time, design.py, design.json, design.log, valdesign.py, valdesign.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-032 | Blind fill trials**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. 516 Bernoulli trials, all within rounding tolerance for M=floor(q^.75/32).  
**Artifacts:** REPORT.md ONE-032, blind.py, blind.log, blind.time, blind*.json. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-033 | Lean binary theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Accepted Pilot8.measured and potential-difference verification of ONE-010, including the marked autocorrelation bridge.  
**Artifacts:** REPORT.md ONE-033, Binary.lean, Binary.log, LEAN_INDEX.md. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** highest

**ONE-034 | Grouped sign solve**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For (1,4)/8 the order-five equality search uses one joint parity system per support. Gray traversal checks affine families. Supersedes ONE-012 search method. No equality through q=320 or at 330. q=325 timed out. Exact coverage check_lifts.log.  
**Artifacts:** REPORT.md ONE-034, compressed.cpp, compressed.log, longer.log, run_compressed.sh, compressed_runtime.log, check_even.sh, even_runtime.log, gray.part, gray.cpp, gray.log, run_gray.sh, gray_more.log, gray_runtime.log, short.cpp, short.log, short.time, sixtyone.log, sixtyone.time, medium.cpp, sixtyfive.log, sixtyfive.time, even_lifts.log, check_lifts.py, check_lifts.log. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** high

**ONE-035 | Covariance and payload distinction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For q≥6n, sizes 1..2n miss C1−C2 covariance directions. Withdrawn claim this obstructs payload recovery. DRX-000122 TWO corrected the nuisance rank argument.  
**Artifacts:** REPORT.md ONE-035, sparse.py, sparse.log, sparse_grid.py, sparse_grid.log, outbox.jsonl, ../TWO/REPORT.md. See CONNECTIONS.md and outbox.jsonl.  
**Priority:** medium

