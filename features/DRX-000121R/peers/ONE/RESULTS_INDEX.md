**R-ONE-001 | Complementary terminal roots**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-001 checked. Odd prime p, actual LL orbit. Either match forces final zero since r²=2M+2. LL then gives primality so domain factorization forces a match for any successful orbit. p=3 starts at r=4. Arbitrary composite inputs excluded. audit.py:5-9 checks retained endpoints.
**Artifacts:** REVIEW.tsv row 1. TWO/REPORT.md:5-9; TWO/Lemma.lean. control_outcome none returned
**Priority:** highest

**R-ONE-002 | Weighted endpoint reading**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002 checked. XOR with r makes complementary targets constant. All words n≥2, descending positive costs. On last prefix coordinate reaching read b+1 inject b opposite answers. Its flip survives until b+1 zeros, later bits each need one read. Prefix charge minus baseline ≥b(c_j−suffix). Each contrary answer saves suffix agreements, final rejection charged as agreement. Fixed one-bit neighbors require distance 2b+1. (9,3,2), b=2 gives 42+8=50. 16 logged successes. See REPORT.md §A.
**Artifacts:** REVIEW.tsv row 2. TWO/REPORT.md:11-31; TWO/prices.log. control_outcome none returned. cert.py, cert.log
**Priority:** highest

**R-ONE-003 | Full LL comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-003 checked. TWO-001 replaces last fold. For x<M, folded low+high−2 lies in [−2,2M), one correction suffices. audit.py:5-9 and audit.log line 1 reproduce all decisions from saved states and ten-pair medians. 1580205−353 squares, elapsed increased.
**Artifacts:** REVIEW.tsv row 3. TWO/REPORT.md:43-45; TWO/bench.py:test; TWO/bench.log; TWO/states.json. control_outcome none returned
**Priority:** high

**R-ONE-004 | Uniform entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-004 checked. TWO-002 b=0. Two constant words among 32 uniform words give mass 1/16. Any unread coordinate on constant input permits opposite label, five sufficient. REPORT.md §A.
**Artifacts:** REVIEW.tsv row 4. TWO/RESULTS_INDEX.md:19-23; TWO/entropy.json; TWO/entropy.return.json. control_outcome none returned
**Priority:** low

**R-ONE-005 | Clean interval program**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-005 checked. THREE-003 ordered binary thresholds. A clean composite needs b+1 hits against prime and prime needs b+1 LL misses against hardest composite. Each useful k adds interval mass times price then splits [i,k] with r−1 and [k+1,j] with r. Below i wastes work, above j dominated by j for composite interval. Same interval reduces r. Contradiction can restart LL majority for clean objective. m=1 costs b+1 LL either way. REPORT.md §B.
**Artifacts:** REVIEW.tsv row 5. THREE/REPORT.md:39-48; THREE/policy.py:solve. control_outcome none returned
**Priority:** highest

**R-ONE-006 | Frozen comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-006 checked. THREE-005 truthful b=1. All 18 transcripts of 183 candidates return only 3217. audit.py trial loop, audit.log:2-7 recompute work and medians. Timing predates THREE-007 correction, unchanged decisions.
**Artifacts:** REVIEW.tsv row 6. THREE/REPORT.md:50-63; THREE/trial{0,1,2}_{0..5}.json:rows,total. control_outcome none returned
**Priority:** highest

**R-ONE-007 | General frontier and implementation correction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-007 checked. THREE-005 correction already applied. Prime singleton visited once so delta (3b−b−1)2793 independent of tree. Clipped DP uses max child worst, adds child clean bills since clean rows partition, removes self-loops by taking unchanged child. audit.log:8-9,18-19 checks b=0..3 endpoints. At zero slack H forbids screens, so all rows pay b+1 LL clean. 557206 superseded by 559999.
**Artifacts:** REVIEW.tsv row 7. THREE/REPORT.md:65-69; THREE/correction.log:1-3; THREE/front.log:1-4. control_outcome none returned
**Priority:** high

**R-ONE-008 | Budget on one path**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-008 checked. THREE-005,007. H and prime separate only at LL. Switch after b LL hits to misses to force 2b+1 LL including prefix. Hence H screen spend ≤E. After each screen hit, misses strictly raise floor until next hit or recovery. Each such block costs ≤S including last probe, replaces one LL if S≤L. At S=L bound tight in accounting. REPORT.md §B. Four logged sets of 250.
**Artifacts:** REVIEW.tsv row 8. THREE/REPORT.md:71-79; THREE/spine.log:1-4. control_outcome none returned
**Priority:** highest

**R-ONE-009 | Lean weighted residual certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-013 checked. THREE-001,011. With hypotheses in LEAN_INDEX.md, adversary answers anchor until prime score b then misses. Selected rows need hits(pos)+2b+1−2h. Weight and sum to get exact bill, same fixed list suffices by pair separation. h=b leaves one full query beyond pos. REPORT.md §C.
**Artifacts:** REVIEW.tsv row 9. THREE/Residual.lean:MP.extract,MP.cleanPrice; THREE/REPORT.md:120-128. control_outcome none returned
**Priority:** highest

**R-ONE-010 | Executable reusable controllers**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-014 checked. THREE-009,011–013. First unanimous miss consumes an available copy of j from pos or full repeats. Remaining list separates. Prime branch has no earlier hits so LL majority works. Private replay/exercise.log:1-4 reproduces 94721 exhaustive MP b=5, 9030 sampled including clean edge b=12 and both altered charges rejected. 640 bytes MP.
**Artifacts:** REVIEW.tsv row 10. THREE/controller.py:43-103; THREE/exercise.py:check; THREE/REPORT.md:130-136. control_outcome none returned
**Priority:** highest

**R-ONE-011 | Screen layer labels**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-015 checked. THREE-005. First split removes boundary from both children. Left labels strictly higher, right weakly higher. Confirmation advances layer, unused=b+1. Own-row count b+1−label inverts encoding. Prime sees only layer zero screens since first LL miss isolates it. Old 11888→11466. m=1 one schedule. 30 logged matrix comparisons and THREE/layers.log:1 reports 200 minima. audit.py:matrix.
**Artifacts:** REVIEW.tsv row 11. THREE/REPORT.md:138-142; THREE/layers1.log; THREE/layercheck.log. control_outcome none returned
**Priority:** highest

**R-ONE-012 | Reuse on fresh panels**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-016 checked. THREE-006,015. Enumerate 81 labels at b=1. Each competitor gap loses at most radius times sum of weighted absolute differences, achieved by adverse signs separately for weights or prices. audit.py:matrix onward and audit.log:9-17 recover unique (0,0,1,0) and all bills from tabulated counts. Development radii 31/5569 and 31/8877. No joint perturbation claimed.
**Artifacts:** REVIEW.tsv row 12. THREE/REPORT.md:144-156; THREE/cone.log; THREE/compare.log. control_outcome none returned
**Priority:** highest

**R-ONE-013 | Price of label recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-017 checked. FOUR-016. Answer as 3 except b deep misses. 4 survives through 2b deep, 2 survives without penultimate since exactly b lies. Rich majority suffices. Binary first probe 2 saves e hits against 4. With r residual, 91(2r+1)≤350(r+e) for r+e≥1. Else label 3. b=0 prices 418/350. REPORT.md §D.
**Artifacts:** REVIEW.tsv row 13. FOUR/REPORT.md:131-140; FOUR/Budget.lean:3-10; FOUR/richer.log:5-10. control_outcome none returned. cert.py, cert.log
**Priority:** highest

**R-ONE-014 | Clean optimum under worst cap**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-018 checked. FOUR-017. Record highs through deepest on misses price a mandatory prefix by adjacent-row coupling, plus b cheapest separators each. Worst last pair forces prefix within slack. After t singleton replies and conflict any pair loses ≥min(t+1,2t)=t+1 for t≥1. Deepest repairs in ≤2b−t. n=1 reduces to repetition. REPORT.md §D.
**Artifacts:** REVIEW.tsv row 14. FOUR/REPORT.md:142-153; FOUR/richfront.log:453 matched. control_outcome none returned
**Priority:** highest

**R-ONE-015 | Rotated frontier comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-019 checked. FOUR-014,016. Model mask 10 costs 18000+807×350+694×100000=69700450. Constant charge ignores early exits. audit.log:20-24 from audit.py panel loop, nine rotations including setup. Mask 8 wins all nine, 24854 fewer tests than selector. Eight passes rejected by FOUR/crosssum.py:3.
**Artifacts:** REVIEW.tsv row 15. FOUR/REPORT.md:155-156; FOUR/cross.jsonl:1-9; FOUR/crossrows.json:8,-1. control_outcome none returned
**Priority:** high

**R-ONE-016 | Rich controller replay**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-020 checked. FOUR-018. Update each remaining allowance by disagreement with min(i,j+1). Only singleton live can stop. Conflict triggers full-depth separation. replay/labels.log final line checks 73487 histories through b=3. Large b tests arithmetic only. REPORT.md §D.
**Artifacts:** REVIEW.tsv row 16. FOUR/label_controller.py:decide; FOUR/audit_labels.py:test; FOUR/audit_labels.log:traces. control_outcome none returned
**Priority:** high

**R-ONE-017 | Conditional information and denominator control**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** FOUR-021 checked. FOUR-016,019. Divide hit counts by 306. Denominator 1000 yields sum 0.306 and FAILED_AS_DECLARED. audit.log:24-25 entropy 1.310490990318772 nats per hit. REPORT.md §D.
**Artifacts:** REVIEW.tsv row 17. FOUR/REPORT.md:161-162; FOUR/FOUR_WRONG_DEN.return.json; FOUR/FOUR_HIT_DEPTH.return.json. control_outcome FAILED_AS_DECLARED
**Priority:** high

**R-ONE-018 | One-pass holdout**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-022 checked. FOUR-016,019. First admissible q maps to k=(q−1)/(2p). Each cascade must cover at least candidates surviving strongest sieve up to first hit or limit. audit.py panel loop verifies 287 proper divisors and equal p,q across plans. audit.log:26-29 eight wins, 194938 fewer tests vs full. No LL.
**Artifacts:** REVIEW.tsv row 18. FOUR/REPORT.md:164-175; FOUR/last.jsonl:1-8; FOUR/lastrows.json:8,15. control_outcome none returned
**Priority:** highest

**R-ONE-019 | Universal pricing code**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-023 checked. FOUR-016. For unequal cumulatives a<b, N c0>aL and N c_j<bL since j+1≤d<d+1. Later prices exceed L, direct uniquely wins first and loses second. All histograms allowed, N,d fixed. Stars and bars gives 42084793751 codes hence 36 bits. audit.log:30-35 colex ranks. REPORT.md §E.
**Artifacts:** REVIEW.tsv row 19. FOUR/REPORT.md:177-184; FOUR/profile.log:1-8. control_outcome none returned. CONNECTIONS.md and UPDATE_INDEX.md for merged-row counterexample
**Priority:** highest

**R-ONE-020 | Inverse policy**  
**Status:** Unconditional  
**Summary & key equation(s):** FOUR-024 checked. FOUR-009,015,023. Next intercept depends only on prior survivors. Smaller mask wins ties so (t−1)d≤Δ<td. audit.py:switches intersects all 16 integer half-lines, audit.log:30-36 confirms six unique recoveries and both aliases. REPORT.md §E.
**Artifacts:** REVIEW.tsv row 20. FOUR/REPORT.md:186-191; FOUR/integer_inverse.log; FOUR/alias.log. control_outcome none returned
**Priority:** highest

