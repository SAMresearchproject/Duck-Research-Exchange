**FOUR-001 | Redundant aligned fold**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 arithmetic. For n≥3, D=2^(64n−p), 1≤64n−p≤63, fold L+DH=Y+cB to Y+cD with wrap correction. Canonical shift length corrected to n+1 before executing.  
**Artifacts:** REPORT.md FOUR-001, ll.c, build.sh, edge.c, edge.py, edge.log, check.py, check.log.  
**Priority:** high

**FOUR-002 | Full residue comparison**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000121 FOUR-001 versus canonical. 461 residues matched independent replay, 1930 state pairs and 14553 edge checks passed. Speed prediction reversed on both fresh ranges. No declared native control.  
**Artifacts:** REPORT.md FOUR-002 table, freeze.md, freeze.sha256, bench.py, bench.log, b1009.json, b2501.json, b5003.json, b10007.json, replay.py, replay.log, env.log, price.py, price.json, price.submitted.json, price.return FOUR_LOG_1 COMPLETED EXACT_LOG_EXPRESSION.  
**Priority:** high

**FOUR-003 | Minimum sign representation**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 sign quotient. At p=64k+1, B=2^(64k), k≥2, exactly B sign classes. Step via L+floor(H/2)+B(H mod 2)−2. If M prime, these classes coincide with full next-residue fibers. 378 checkpoint tests.  
**Artifacts:** REPORT.md FOUR-003, sign.c, sign.sh, signed.py, signed.log.  
**Priority:** highest

**FOUR-004 | Two-step width dichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-003 all-state quotient. Odd p≥3, |im f²|=3·2^(p−3) for prime M, <2^(p−2) for composite M. Local size (3q+2+χ(−1)+2χ(2))/8 corrects board constant 6. Checked 563 odd primes and odd p through 21. Composite p=11 modulus still needs p−1 bits at step one.  
**Artifacts:** REPORT.md lead, Width.lean, Width.initial.log, Width.log, circle.py, circle.log, board correction.  
**Priority:** highest

**FOUR-005 | Exact j-step information**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-004. Prime M and 1≤j≤p−1 imply |im f^j|=2^(p−2)+2^(p−j−1). Composite M inherits two-step bound for j≥2.  
**Artifacts:** REPORT.md FOUR-005, image.py, image.log.  
**Priority:** highest

**FOUR-006 | Cheap access to the width bit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000121 FOUR-004 counting by full enumeration takes 2^p−1 inputs. Can one read the threshold without enumeration more cheaply than LL?  
**Artifacts:** circle.py, REPORT.md lead.  
**Priority:** high

**FOUR-007 | Full sign benchmark**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-003, sign fastest at 75/105. Fresh 66 aggregate 14.944063 s vs 14.959250 canonical, 14.976923 redundant, all outputs matched.  
**Artifacts:** REPORT.md FOUR-007, freeze2.md, freeze2.sha256, sb.py, sb.log, signed.jsonl, summarize.py, summary.log, signed.py, signed.log, Lemma.lean, Lemma.initial.log, Lemma.log.  
**Priority:** high

**FOUR-008 | Affine screen pricing and minimax contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 THREE historical price model with FOUR-001 GMP. Minimize a+bL across 16 nested plans with b survivors. Worst-case LL forced on six profiles, 671 certificates, selector worst overhead 224886 model units.  
**Artifacts:** REPORT.md FOUR-008, ../THREE/price.log, mixed.py, cert.py, cert.log, policycert.jsonl.  
**Priority:** high

**FOUR-009 | Four price thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-008 model. L breakpoints 18,121,372,3496 choose 1,3,5,11 from initial 0. K256 leaves and reenters. Lean first unsplit tactic failed, explicit split closed all sixteen.  
**Artifacts:** REPORT.md FOUR-009, inspect_model.py, inspect_model.log, thresholds.py, Depth.initial.lean, Depth.initial.log, Depth.lean, Depth.log.  
**Priority:** highest

**FOUR-010 | Timed screen selection**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000121 FOUR-008 prediction beat direct but missed best fixed on 671 cases. 5.231042 s vs 10.288723 and 5.155392. Six identical zero exponents. No declared native control.  
**Artifacts:** REPORT.md FOUR-010, freeze3.md, freeze3.sha256, mixed.py, mixed.log, mixed.jsonl, historical.py, aggregate.py, aggregate.log.  
**Priority:** highest

**FOUR-011 | Paired accounting and actual repeats**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000121 FOUR-010. Matched LL charge favors variable 5.179807 vs fixed 5.198586. Integrated follow-up medians 5.172441 vs 5.171078. Sign replay matches all 105.  
**Artifacts:** REPORT.md FOUR-011, paired.md, paired.py, pairedLL.json, paired.jsonl, paired.log, psum.py, psum.log, repeat.md, repeat.py, repeat.log, independent.py, independent.log, compare.py, compare.log, ../ONE/full_reference.jsonl, ../THREE/residues4001.jsonl.  
**Priority:** high

**FOUR-012 | Replacement radius and regret**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-008,010. Exact worst gap by moving smallest row differences to largest. All 602 mask-11 choices can lose within two changes, yet minimax-regret choices unchanged for R=1,5,10.  
**Artifacts:** REPORT.md FOUR-012, shock.md, shock.py, shock.log, shock.json.  
**Priority:** high

**FOUR-013 | Thousand-case transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-010/012. Keep K32 before K256 iff hit fraction ≥5/18, with tie optional. Updated mask 10 optimal among sixteen on first 1000 primes >30000 at model L=100000. 447 exclusions and 553 untested survivors.  
**Artifacts:** REPORT.md FOUR-013, transfer.md, transfer.sha256, transfer.py, transfer.jsonl, transfer.log.  
**Priority:** highest

**FOUR-014 | Frontier-size transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-013 first 1000 primes >225000000. Mask 10 lowest quoted bill, mask 11 fastest measured fixed, 295 exclusions, 705 survivors.  
**Artifacts:** REPORT.md FOUR-014, frontier.md, frontier.sha256, frontier.py, frontier.log, frontier.jsonl.  
**Priority:** high

**FOUR-015 | Mixture decision intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-010,013,014. All mixtures of these three profiles have envelope 0,1,2,5,10. Above 59087/11 no population input needed for mask 10. One comparison within each band.  
**Artifacts:** REPORT.md FOUR-015, envelopes.py, envelopes.log, mixture.py, mixture.log.  
**Priority:** highest

**FOUR-016 | All thresholds from first divisor**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-010/013/014. k=(q−1)/(2p) recovers skipped thresholds. Single deepest screen minimizes modular tests for these equal-terminal cascades. All 96 runs agree.  
**Artifacts:** REPORT.md FOUR-016, richer.py, richer.log, historical.py.  
**Priority:** highest

**FOUR-017 | Price of label recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-016. Five labels, b substitutions. Binary 350(2b+1)+68 vs rich 350(2b+1).  
**Artifacts:** REPORT.md FOUR-017, richer.py, richer.log, binary0.json, binary1.json, binary2.json, rich0.json, rich1.json, rich2.json, Budget.lean, Budget.log.  
**Priority:** highest

**FOUR-018 | Clean optimum under worst cap**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-017 ordered rich queries. At fixed slack over (2b+1)H the same best increasing cascade applies for all b. 453 history checks.  
**Artifacts:** REPORT.md FOUR-018, richfront.py, richfront.log.  
**Priority:** highest

**FOUR-019 | Rotated frontier comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-014/016. First 1000 primes >225025000, 306 exclusions. Model mask10, elapsed mask8 2.194582 s vs selector 2.246894. Summary initially rejected eight passes, final nine.  
**Artifacts:** REPORT.md FOUR-019, cross.md, cross.sha256, cross.py, cross.log, cross.jsonl, crossrows.json, crosssum.py, crosssum.log.  
**Priority:** high

**FOUR-020 | Rich controller replay**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-018. 73,487 full histories with b≤3, all exact. Price formula checked through b=10^100 at selected budgets.  
**Artifacts:** REPORT.md FOUR-020 and Evidence map, verify.py, verify.log, label_controller.py, audit_labels.py, audit_labels.log.  
**Priority:** high

**FOUR-021 | Conditional information and denominator control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** DRX-000121 FOUR-016/019. Hit depth entropy 1.310490990319 nats per hit. Denominator 1000 instead of 306 gave FAILED_AS_DECLARED.  
**Artifacts:** REPORT.md FOUR-021, label_entropy.py, FOUR_HIT_DEPTH.json, FOUR_HIT_DEPTH.submitted.json, FOUR_HIT_DEPTH.return.json COMPLETED CERTIFIED_ENTROPY, FOUR_WRONG_DEN.json, FOUR_WRONG_DEN.submitted.json, FOUR_WRONG_DEN.return.json FAILED_AS_DECLARED.  
**Priority:** high

**FOUR-022 | One-pass holdout**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-016/019 first 1000 primes >225050000. Single deep screen 2.211495 s vs full cascade 2.627911 s, same 287 verified hits. 8/8 rotations fastest.  
**Artifacts:** REPORT.md FOUR-022, last.md, last.sha256, make_last.py, last.py, last.log, last.jsonl, lastrows.json, lastsum.py, lastsum.log.  
**Priority:** highest

**FOUR-023 | Universal pricing code**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-016. For fixed N,d, all first-hit histograms and arbitrary strictly increasing screen costs, minimum fixed summary length ceil(log₂ binomial(N+d,d)). 36 bits at 1000,4.  
**Artifacts:** REPORT.md FOUR-023, profile_rank.py, profile.log.  
**Priority:** highest

**FOUR-024 | Inverse policy**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 FOUR-009/015/023. With each depth active, drop d=Δ/L*. Integer (t−1)d≤Δ<td plus all-line checks recovers six unique histograms. Inactive depths and a scaled integer alias supply counterexamples to general uniqueness.  
**Artifacts:** REPORT.md FOUR-024, price_inverse.py, price_inverse.log, integer_inverse.py, integer_inverse.log, alias.py, alias.log.  
**Priority:** highest

**FOUR-025 | Histogram restoration**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-002 weighted endpoint join FOUR-016/023. N independent unresolved rows, b global substitutions. Exact (b+1)ΣC+b max(C_k−suffix). Initial suffix omission predicted 69 vs 72 at (20,7,5), corrected. Seventeen price replays agree.  
**Artifacts:** REPORT.md FOUR-025, batchprice.py, batchprice.log, panel1_2_1.json, panel2_2_0.json, panel2_2_1.json, panel2_2_2.json, panel2_5_0.json, panel2_5_1.json, panel3_2_1.json, panel3_2_2.json, panel4_2_1.json, weighted_initial.py, weighted_initial.log, weighted_replay.py, weighted_replay.log, weighted.py, weighted.log, weighted20_19_1b1.json, weighted20_19_1b2.json, weighted20_7_5b1.json, weighted20_7_5b2.json, weighted4_3_2_1b1.json, weighted4_3_2_1b2.json, weighted9_7_5b1.json, weighted9_7_5b2.json.  
**Priority:** high
