**R-THREE-001 | Overlapping intervals cannot save updates**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-005 (checked). Last threshold on clean deterministic XOR path, ONE-002. Every other bit has b+1 covers including impending ties. After b old zero covers and b singleton replies both words spend b, forcing another cover. Summing multiplicities gives (b+1)n+b even for n=1. See REPORT.md §A.  
**Artifacts:** REVIEW.tsv row 1, REPORT.md §A, check.py, check.log, parent ONE/REPORT.md:53-55, leads.txt entry ONE-005. control_outcome none returned.  
**Priority:** high

**R-THREE-002 | Skip exhausted checkpoints**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-006 (checked). ONE-002,005 committed lengths with integer setup, adaptive bypass. For suffix sum S paid length x ranges h+1..S+D, adjacent total intervals overlap for D≥h+1. Thus k blocks span k(h+1)..(2^k−1)D. r true then r false forces exhaustion, fewer false then truth attains each continuation. check.py v and §A.  
**Artifacts:** REVIEW.tsv row 2, REPORT.md §A, check.py, check.log, parent ONE/REPORT.md:57-73, leads.txt entry ONE-006. control_outcome none returned.  
**Priority:** high

**R-THREE-003 | Unrestricted price certificates**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-007 (checked). ONE-005,006 restriction lower and transferable prefix upper. check.py and check.log reconstruct inputs and replay 44 star and 28 full certificates. Every limited full case has matching star bound and v. Three strict gains listed there.  
**Artifacts:** REVIEW.tsv row 3, REPORT.md §A, check.py, check.log, parent ONE/REPORT.md:75-79, leads.txt entry ONE-007. control_outcome none returned.  
**Priority:** high

**R-THREE-004 | Inverse planning**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-008 (checked). ONE-006 inverse excess for h positive, r=1,2. Subtract (r+1)n to get clean suffix cap u and exhaustion r(n−2s)+(2r+1)h. One dissent adds n−2s+4h+F1(s). §A handles jump at zero. fast.log row 224872319 2 1.  
**Artifacts:** REVIEW.tsv row 4, REPORT.md §A, check.py, check.log, parent ONE/REPORT.md:81-92, leads.txt entry ONE-008. control_outcome none returned.  
**Priority:** high

**R-THREE-005 | Exact synchronized price**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-017 (checked). ONE-016 free synchronization, identical block per wave. Refinement bounds both wave counts by unsplit count using total dissent. Quotient induction in REPORT.md §B includes n=1 and P=1.  
**Artifacts:** REVIEW.tsv row 5, REPORT.md §B, measures.py, measures.log, parent ONE/REPORT.md:172-182, leads.txt entry ONE-017. control_outcome none returned.  
**Priority:** high

**R-THREE-006 | Parallel arithmetic benchmark**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018 (checked). ONE-009,016 first block single corruption, 14 exponents. Independent nine-pass medians measures.py → measures.log, parallel.py:17-30 checks residues before logging. §B separates CPU and depth.  
**Artifacts:** REVIEW.tsv row 6, REPORT.md §B, measures.py, measures.log, parent ONE/REPORT.md:184-197, leads.txt entry ONE-018. control_outcome none returned.  
**Priority:** high

**R-THREE-007 | Executable shared-budget verifier**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-019 (checked). ONE-011..014 trusted controller, shared substitutions. verifier.py verify and exercise.py walk enforce dissent and branch on next error. exercise.log 670 states 98614 paths plus 992 synthetic-screen LL. measures.log rechecks all 1990 historical verdicts, §B.  
**Artifacts:** REVIEW.tsv row 7, REPORT.md §B, measures.py, measures.log, parent ONE/REPORT.md:199-205, leads.txt entry ONE-019. control_outcome none returned.  
**Priority:** high

**R-THREE-008 | Screen-first clean frontier**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-020 (checked). THREE-011, ONE-012 cheap nested screen-first profiles. Substitute anchor b−h in base cost. Positive adds C twice and removes n+1, miss spends C. §B checks confirmation boundary and frontier.log panel 1.  
**Artifacts:** REVIEW.tsv row 8, REPORT.md §B, measures.py, measures.log, parent ONE/REPORT.md:207-215, leads.txt entry ONE-020. control_outcome none returned.  
**Priority:** high

**R-THREE-009 | Halving and positive setup boundaries**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-029 (context). ONE-003,006,007 partition and menu controls. At D=1 floor 1 leaves 2 needing two singles vs [2,1]. relax.py path charges 5+5+4+2 clean, max 18 including disagreement vs certificate 19 for intervals.  
**Artifacts:** REVIEW.tsv row 9, REPORT.md §C, REPORT.md §C, parent ONE/REPORT.md:162-164; relax.log:1, leads.txt entry ONE-029. control_outcome none returned.  
**Priority:** high

**R-THREE-010 | Fixed threshold and anchor corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-030 (context). Replaced by ONE-012,013. §C independent screen recursion recovers 9,4,23 in place of 10,3,24.  
**Artifacts:** REVIEW.tsv row 10, REPORT.md §C, REPORT.md §C, parent ONE/REPORT.md:162-164; nested_initial.log:1; nested.log:1, leads.txt entry ONE-030. control_outcome none returned.  
**Priority:** high

**R-THREE-011 | Historical pairing correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-031 (context). ONE-014 corrects K-only pairing. L filter added at 97 for K256. Matched vector changes only second entry 24→18, so each visit saves 6 modeled units.  
**Artifacts:** REVIEW.tsv row 11, REPORT.md §C, REPORT.md §C, parent ONE/historical_initial.py:9; historical.py:9; historical.log:2, leads.txt entry ONE-031. control_outcome none returned.  
**Priority:** high

**R-THREE-012 | Asymmetric price failure**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** ONE-032 (context). ONE-021 replaces remainder rule. For P=3,D=5,a=3,n=2 spend 1 then 2. Waves 3+3=6, first dissent 0,1,2,3 yield totals 5,6,5,4 respectively. §C.  
**Artifacts:** REVIEW.tsv row 12, REPORT.md §C, REPORT.md §C, parent ONE/asym_initial.log:1; REPORT.md:217-225, leads.txt entry ONE-032. control_outcome none returned.  
**Priority:** high

**R-THREE-013 | Redundant aligned fold**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-001 (checked). 64-bit limbs n≥3, redundant modulus. Since (B−1)(1+D)<B(D+1), carry ≤D. Two-limb correction ≤2^126 and wrap plus D fits. Underflow subtracts D because artificial B represents D. §D.  
**Artifacts:** REVIEW.tsv row 13, REPORT.md §D, panels.py, panels.log, parent FOUR/REPORT.md:33-40; ll.c:11-32, leads.txt entry FOUR-001. control_outcome none returned.  
**Priority:** high

**R-THREE-014 | Full residue comparison**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-002 (context). FOUR-001 measured reversal. panels.py → panels.log lines 1–4 recompute all eight-pair medians. Fresh redundant slower by 0.871 and 5.836 ms approximately. Retained 461 replays, 1930 state pairs, 14553 edge checks.  
**Artifacts:** REVIEW.tsv row 14, REPORT.md §D, panels.py, panels.log, parent FOUR/REPORT.md:42-54; replay.log; edge.log; check.log, leads.txt entry FOUR-002. control_outcome none returned.  
**Priority:** high

**R-THREE-015 | Minimum sign representation**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-003 (checked). Odd M=2B−1, p=64k+1, k≥2. Zero singleton plus B−1 pairs. Product of difference and sum forces sign equivalence over a field. Split and boundaries §D, signed.log 378 checks.  
**Artifacts:** REVIEW.tsv row 15, REPORT.md §D, panels.py, panels.log, parent FOUR/REPORT.md:56-61; sign.c:fold, leads.txt entry FOUR-003. control_outcome none returned.  
**Priority:** high

**R-THREE-016 | Two-step width dichotomy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-004 (checked). Odd p≥3, full image, corrected local constant. §D derives count via inverse pairs and CRT. q=7 gives 3 vs noninteger with old constant 6. p=11 gives 12×45 then 9×34.  
**Artifacts:** REVIEW.tsv row 16, REPORT.md §D, panels.py, panels.log, parent FOUR/REPORT.md:13-29; circle.log, leads.txt entry FOUR-004. control_outcome none returned.  
**Priority:** high

**R-THREE-017 | Exact j-step information**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-005 (checked). FOUR-004 prime trace, 1≤j≤p−1. §E counts inversion orbits including intersection. At j=p−1 the second group still has −1. At j=p it disappears.  
**Artifacts:** REVIEW.tsv row 17, REPORT.md §E, panels.py, panels.log, parent FOUR/REPORT.md:29-31; image.log, leads.txt entry FOUR-005. control_outcome none returned.  
**Priority:** high

**R-THREE-018 | Cheap access to the width bit**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** FOUR-006 (context). FOUR-004 access problem. One bit of width distinguishes cases, full enumeration uses M starts. §E explains why querying one trajectory gives a different statistic.  
**Artifacts:** REVIEW.tsv row 18, REPORT.md §E, panels.py, panels.log, parent FOUR/REPORT.md:19-21, leads.txt entry FOUR-006. control_outcome none returned.  
**Priority:** high

**R-THREE-019 | Full sign benchmark**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-007 (checked). FOUR-003 full p−2 steps, no screens. panels.log:5-6 yields 75/105 fastest, fresh 39/66, saving 0.015187 seconds summed medians vs canonical, setup once.  
**Artifacts:** REVIEW.tsv row 19, REPORT.md §E, panels.py, panels.log, parent FOUR/REPORT.md:63-72; signed.jsonl, leads.txt entry FOUR-007. control_outcome none returned.  
**Priority:** high

**R-THREE-020 | Affine screen pricing and minimax contrast**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-008 (checked). THREE/price.log historical profile, zero substitutions. §E miss-only spine gives 16 lines, all-miss pair forces L. panels.log:7 verifies 671 certificates, sum overhead 224886, maximum 373.  
**Artifacts:** REVIEW.tsv row 20, REPORT.md §E, panels.py, panels.log, parent FOUR/REPORT.md:74-78; cert.py:1-16, leads.txt entry FOUR-008. control_outcome none returned.  
**Priority:** high

**R-THREE-021 | Thousand-case transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-013 (checked). FOUR-010,012 equal downstream schedule. 5N−18H=914 with 227 hits, tie at 5/18. panels.log:10-12 reproduces 447 exclusions, mask 10 at L=100000 and fixed 9 best median.  
**Artifacts:** REVIEW.tsv row 21, REPORT.md §F, panels.py, panels.log, parent FOUR/REPORT.md:104-108; transfer.jsonl, leads.txt entry FOUR-013. control_outcome none returned.  
**Priority:** high

**R-THREE-022 | Frontier-size transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-014 (checked). FOUR-013 fixed transfer, screening only. 5N−18H=2552, 295 exclusions. panels.log:13-15 verifies mask 10 model 70800100 vs fastest fixed 11 at 2.351914 s.  
**Artifacts:** REVIEW.tsv row 22, REPORT.md §F, panels.py, panels.log, parent FOUR/REPORT.md:109-113; frontier.jsonl, leads.txt entry FOUR-014. control_outcome none returned.  
**Priority:** high

**R-THREE-023 | Mixture decision intervals**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-015 (checked). FOUR-010,013,014 nonnegative mixture of positive mass. panels.py lines and Fraction checks every same-slope alternative and all 12 crossings. §F derives uniform choice including equality.  
**Artifacts:** REVIEW.tsv row 23, REPORT.md §F, panels.py, panels.log, parent FOUR/REPORT.md:114-125; mixture.py, leads.txt entry FOUR-015. control_outcome none returned.  
**Priority:** high

**R-THREE-024 | All thresholds from first divisor**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-016 (checked). FOUR-010,013,014 ordered candidates with nested sieves. §F order and smaller divisor argument, panels.py validates first q, depth and modular-test dominance in 36+30+30 runs.  
**Artifacts:** REVIEW.tsv row 24, REPORT.md §F, panels.py, panels.log, parent FOUR/REPORT.md:126-130; historical.py:1-16; mixed.py:7-10, leads.txt entry FOUR-016. control_outcome none returned.  
**Priority:** high

**R-THREE-025 | Histogram restoration**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-025 (checked). TWO-002, FOUR-016,023 independent tail choices, global substitutions. §G mandatory suffix and debit identity. panels.log:16-17 verifies 9 panel and 8 weighted certificates. (20,7,5) gives 64+8=72 replacing 69.  
**Artifacts:** REVIEW.tsv row 25, REPORT.md §G, panels.py, panels.log, parent FOUR/REPORT.md:193-204; weighted_replay.log; batchprice.py; weighted.py, leads.txt entry FOUR-025. control_outcome none returned.  
**Priority:** high

**R-THREE-026 | Stabilization**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-005 prime M, odd p≥3. At j≥p only the split odd subgroup contributes, giving 2^(p−2) values.  
**Artifacts:** REVIEW.tsv row 17, REPORT.md §E, FOUR/REPORT.md:29-31. control_outcome none returned.  
**Priority:** highest

**R-THREE-027 | Remaining joins and local diagnostics**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-007 unrestricted setup beyond tables, FOUR-006 efficient access and FOUR-025 constrained tails remain open. Local table offset, verdict column, mask and price grouping mistakes corrected before final checks.  
**Artifacts:** REVIEW.tsv rows 3,7,18,24,25, REPORT.md §§A,B,E–G, CONNECTIONS.md, check.py, measures.py, panels.py. control_outcome none returned.  
**Priority:** medium
