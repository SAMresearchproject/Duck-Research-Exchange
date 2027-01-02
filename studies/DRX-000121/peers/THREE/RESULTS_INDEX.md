**THREE-001 | Adaptive equals fixed with anchor**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121. For reports with an all-screen-miss composite and live prime, require hits_i≥a+d_i+1. One adversarial path forces all inequalities.  
**Artifacts:** REPORT.md THREE-001, Lemma.lean MP.extract and MP.fixed, Lemma.log, Lean.exit, first.lean and first.log (linter cleanup). LM09 Price.lean via 120R/R-THREE-147.  
**Priority:** highest

**THREE-002 | Linear nested sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001 on live nested rows, top up running maximum demand at minimum covering price.  
**Artifacts:** REPORT.md THREE-002, price.py greedy.  
**Priority:** high

**THREE-003 | Historical residual prices**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-002, 303 feasible b≤2 histories matched SAMcalc certificates. One hit at K32 leaves 2798 vs LL only 5586, one miss leaves 8379.  
**Artifacts:** env.sh $B/small.json, price.py, price.log, checks.json, cert82.json through cert92.json.  
**Priority:** high

**THREE-004 | Entropy comparison and invalid mass**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-003. Historical entropy maximum at K2048 differs from mandatory LL. Invalid split 200/199 returned FAILED, control_outcome FAILED_AS_DECLARED.  
**Artifacts:** REPORT.md THREE-004. Native GEN5_ENTROPY keys THREE_ENTROPY and THREE_SPLIT_{58,79,98,108,3,200}, exact KEY.submitted.json and KEY.return.json. First six CERTIFIED_ENTROPY.  
**Priority:** medium

**THREE-005 | Clean interval program**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-003 nested model. Minimum weighted clean cost with b substitutions allowed is F(0,m,b+1) via threshold splits and contradiction recovery.  
**Artifacts:** REPORT.md THREE-005, policy.py solve. Development score corrected in THREE-007.  
**Priority:** highest

**THREE-006 | Frozen comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005. 183 exponents, b=1, truthful elapsed medians 2.489 s vs 2.641 best single screen and 5.094 direct double LL. All return 3217.  
**Artifacts:** FREEZE.md, freeze.sha, sensors.py, old_policy.py, test.py, test.log, trial{0,1,2}_{0..5}.json, REPORT.md THREE-006.  
**Priority:** highest

**THREE-007 | General frontier and implementation correction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005 independent clipped-state DP. Singleton prime charge bLw_m replaces (b+1)L. Supersedes 557206 with 559999 for b=1. Unchanged trees b=0–2. Exact endpoints b=0–3.  
**Artifacts:** REPORT.md THREE-007, old_policy.py, fail.log, correction.log, policy.py, frontier.py, front.log, front{0..3}.json.  
**Priority:** high

**THREE-008 | Budget on one path**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001,005,007. If sum of nested screen prices ≤LL price L, constrain only hardest-composite screen spend E to attain worst cap (2b+1)L+E. Matched 1000 generated menus.  
**Artifacts:** REPORT.md THREE-008, spine.py, spine.log, frontier.py verify.  
**Priority:** highest

**THREE-009 | Affine compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-008. For b≥m use finite triples, MP weighted clean optimum 259623b+300376. 2004 matches.  
**Artifacts:** REPORT.md THREE-009, affine.py, affine.log.  
**Priority:** highest

**THREE-010 | Counterexample to unrestricted one-path pricing**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-008 without S≤L. At cap 293 clean minimum is 1523, not 1521. Early b=1 search found none. Prefix index bug gave 1556 before correction.  
**Artifacts:** REPORT.md THREE-010, relaxed.py, counter.py, counter.log (empty), boundary_old.py and .log, diag.py, boundary.py and .log, credit.log.  
**Priority:** high

**THREE-011 | Exact slack recursion**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-002,005,010. On ordered menus a splitting screen miss debits C, hit earns 2(L−C). Full frontier matches on 1500 menus and one-path MP matches through b=100.  
**Artifacts:** REPORT.md THREE-011, credit.py, credit.log.  
**Priority:** highest

**THREE-012 | General affine compiler**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-009,011. At most D=ceil(S/δ) useful early unanimous positive credits per path when δ is minimum positive credit, zero when absent. Compile at m+D. 1208 comparisons.  
**Artifacts:** REPORT.md THREE-012, compile_credit.py, compiled.log.  
**Priority:** highest

**THREE-013 | Lean weighted residual certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001,011. Under live anchor and weighted tightness hypotheses in REPORT.md, Can iff B≥bill(pos)+(2b+1−2h)L. Parser failure on reserved identifier corrected.  
**Artifacts:** Residual.lean MP.cleanPrice, residual_part.txt, Residual_first.log, Residual.log, Residual.exit.  
**Priority:** highest

**THREE-014 | Executable reusable controllers**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-009,011–013. 640-byte MP controller, 94721 paths at b=5, 9030 seeded edge trials at b=12. Both modified bills rejected.  
**Artifacts:** controller.py, controller.log, mp.controller.json, edge.controller.json, exercise.py, exercise.log, REPORT.md THREE-014.  
**Priority:** highest

**THREE-015 | Screen layer labels**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005. Exactly (b+2)^(m−1) normalized clean schedules. Corrected prime after negative LL. 30 full multiset checks, 200 minima.  
**Artifacts:** REPORT.md THREE-015, layers1.py, layers1.log, layers.py, layers.log, layercheck.py, layercheck.log.  
**Priority:** highest

**THREE-016 | Reuse on fresh panels**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-006,015. b=1 frozen labels (0,0,1,0) minimize modeled charge over all 81 schedules on development and both new panels. Winning bills 559999,533095,1198017. Development independent relative weight and price radii 31/5569 and 31/8877.  
**Artifacts:** REPORT.md THREE-016, compare.py, compare.log, layers.log, cone.py, cone.log, trial0_{0..4}.json, transfer/0_0_{0..4}.json.  
**Priority:** highest

**THREE-017 | Shared LL accounting**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-015–016 paired screening measurements plus identical per-p LL charges. 0010 trails fixed 0020 by 0.808 and 1.253 ms median differences.  
**Artifacts:** REPORT.md THREE-017, paired.py, paired.log, paired/ledger{2501,4001}.json, paired/{2501,4001}_{0..4}_{labels}.json, audit.py, audit.log.  
**Priority:** highest

**THREE-018 | Type prices and selector cost**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005,015–017. 69 prime exponents 11001–11700, only 11213 passes. Training 1.074 s, 1020 saves 0.585 ms screening vs 0010 but 1.260 ms enumeration. Same winner via 28 µs DP. 400 checks.  
**Artifacts:** REPORT.md THREE-018, FREEZE3.md, freeze3.sha, train.py, train.log, train.json, paired_lib.py, third.py, third.log, paired/ledger11001.json, paired/11001_{0..8}_{labels}.json, audit.log, typed.py, typed.log, typed_times.json.  
**Priority:** high

**THREE-019 | Transcript reuse and regret**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-015–016. s screens used give s+2 clean binary classes. 0010 recovers all. Mask 11 worst regret 68250 vs 0 for 15 on 400 rows.  
**Artifacts:** REPORT.md THREE-019, reuse.py, reuse.log, fibers.json, SAMcalc common_record and witness.  
**Priority:** highest

**THREE-020 | Joint robustness**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-019 and FOUR/richer.py. L≥3S gives worst (2b+1)L+deepest for binary or rich profiles plus LL. Separate clean linear slope via adjacent pairs. 1832 checks.  
**Artifacts:** REPORT.md THREE-020, joint.py, joint.log, joint{0,1}_{0,1,2}.json.  
**Priority:** highest

**THREE-021 | Adversarial cohort price**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007,016. Vector minimax over per-row substitution locations, 176 nondominated vectors. Development-optimal policy 1837848 on 400-row distribution, oracle 1837786 vs single-screen optimum 1901709.  
**Artifacts:** REPORT.md THREE-021, adversarial.py, adversarial.log, max.json, max_transfer.log.  
**Priority:** highest

**THREE-022 | Clean and first-flip execution**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007,016. 400 exponents, 42 executions. Clean 24.543 s vs fastest single-depth 24.510 s and direct 50.493 s. First flip 18.614 s vs direct 74.569 s. Conservative fallback audit removes two LL per fixed baseline.  
**Artifacts:** REPORT.md THREE-022, FREEZE2.md, freeze2.sha, transfer.py, transfer.log, transfer/{0..2}_{0,1}_{0..6}.json, replay_fixed.py, replay_fixed.log.  
**Priority:** highest

**THREE-023 | Full arithmetic cross-check**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-006,017,018,022. Direct integer remainders for 652 prime exponents, agreements with FOUR on 332 and TWO on 236 shared residues.  
**Artifacts:** independent.py, independent.log, residues{2501,4001,11001}.jsonl, cross.py, cross.log, ../FOUR/pairedLL.json, ../TWO/wide.jsonl.  
**Priority:** high

**THREE-024 | Worst-position execution**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-021 retrospective stress on 400 exponents. 37.482 s development adversarial vs 41.804 single-depth, 54.083 clean strategy and 75.053 direct. All 4800 records agree.  
**Artifacts:** REPORT.md THREE-024, STRESS.md, stress.py, stress.log, stress/{0..2}_{0..3}.json, endcheck.py, endcheck.log.  
**Priority:** highest

**THREE-025 | Reuse of conditional time estimates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-018,019,021,024. Pricing a skipped query from ordinary verification logs remains open, as does transfer of these timings to frontier sizes.  
**Artifacts:** REPORT.md THREE-025, train.json, typed.log, max.json.  
**Priority:** high

**THREE-026 | Receipt correction and reconciliation**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-004 display redirects truncated at 12000 characters. Replaced local display copies with exact original native returns. 17 stored SAMcalc replays, 7 native statuses including FAILED_AS_DECLARED, 3 freeze hashes.  
**Artifacts:** native_display/, THREE*.return.json, reconcile.py, reconcile.log, REPORT.md THREE-026.  
**Priority:** medium

**THREE-027 | Closing cross-peer reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-008 extends THREE-023 comparison from the 236 direct wide-file matches to 589 via the additional cohort joins. The mutable inbox cursor was excluded after a checksum change. 1769 fixed files verify.  
**Artifacts:** ../TWO/join.py, ../TWO/join.log, ../TWO/REPORT.md TWO-008, EVIDENCE.sha256, REPORT.md closing note.  
**Priority:** high
