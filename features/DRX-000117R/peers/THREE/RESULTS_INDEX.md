# THREE • DRX-000117R

Rows refer to REVIEW.tsv, ordered so row k reviews DRX-000117/TWO-k. Parent paths there are relative to GEN7/Run_117/duck_run_20261228T223158Z/peers/TWO. Source classifications stay in the prepared inventory. All replay paths are local. No control_outcome returned for these checks, including the three completed native calls and the local controls.

**R-THREE-001 | Rotated confusion and fixed prices**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 1–5. Cyclic gcd, orbit 7 face and diagonal split, all 14 proper separating pairs and fixed costs 8b+6,8b+6,8b+7.  
**Artifacts:** REPORT.md §A, replay/census.py, census.txt, joint.py, joint.txt, RAB.submitted.json, RAA.submitted.json, AB.out, AA.out under replay/. THREE_R_AB and THREE_R_AA both COMPLETED.  
**Priority:** high

**R-THREE-002 | Lost reading**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Row 6. Delete one occurrence of a fixed site when present. Labels collapse to 1,1,4 for b=0..8.  
**Artifacts:** replay/census.py last loop, replay/census.txt:24.  
**Priority:** medium

**R-THREE-003 | Delayed face repairs the adversary**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 7,9,10,12. The edge argument merges rows 7 and 19. A face selected after the dark or antipodal prefix restores the diagonal lower 4b+5 for every b. Full inherits. Adaptive costs checked through b=9.  
**Artifacts:** REPORT.md §§B,B1, replay/joint.txt:1, costs.txt, deeper.txt, cube.in, export.py, quotient.cpp, quotient.txt under replay/.  
**Priority:** highest

**R-THREE-004 | Adaptive caps**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 8,11. Proper endpoint of symmetry search is b=9. For 7 the full and diagonal laws are now exact in R-THREE-032,036. Face bounds are in R-THREE-038.  
**Artifacts:** replay/costs.txt, replay/deeper.txt, replay/quotient.txt:11,22,33.  
**Priority:** high

**R-THREE-005 | Rotated mask lattice**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 13,14,16. Affordable down-sets and closure yield single masks, ten incomparable independent pairs and one bit of three-way dependence.  
**Artifacts:** REPORT.md §C, replay/lattice.py, replay/lattice.txt:25–37. Initial helper invocation missing b fixed at zero.  
**Priority:** high

**R-THREE-006 | Nonclosed observers**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Row 15. Counts 10,5,5,4 give determinant 15.  
**Artifacts:** replay/lattice.txt:36.  
**Priority:** medium

**R-THREE-007 | Product versus generation**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 17,18,20–22. Uniform transitive information ln(|G|/|HJ|), joint constraints use generated subgroup. Cube triples yield log₂(d/3) bits for d≥4. Direct component checks on 22 and 402 orbits give 0 and 32 new-join sources.  
**Artifacts:** REPORT.md §§C,D, CONNECTIONS.md, replay/groups.py, groups.txt, mixed.py, mixed.txt, gap.py, RGAP.submitted.json, GAP.out under replay/. THREE_R_GAP COMPLETED.  
**Priority:** highest

**R-THREE-008 | Sampling gap**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Row 19. Five shapes missed dependent records. Replaced by row 21 census.  
**Artifacts:** REPORT.md §D, replay/groups.txt.  
**Priority:** low

**R-THREE-009 | Exact fixed atlas**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 23–27. Level counting gives n(b+1)−α when independent sets have enough neighbors, constant weight and b≥1. Direct W8 checks include b=0 and parity obstruction.  
**Artifacts:** REPORT.md §E, replay/exchange.py, exchange.txt, support_check.py, support_check.txt under replay/.  
**Priority:** high

**R-THREE-010 | Residual localization and fixed comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 28–36,44. Disjoint private families have continuation ΣC−max(C−L)−1 at multiple live labels, extending to default-based finite alphabets. Fixed demands split across two regions. Equality and sharp upper bound in §G.  
**Artifacts:** REPORT.md §§F,G,H1, replay/regions.py, regions.jsonl, residual.py, residual.jsonl:665, ratios.py, ratios.txt under replay/.  
**Priority:** highest

**R-THREE-011 | Exceptional columns and addresses**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 37–40. Ratio suprema 2^t truthful, 2^(t+1) faulty. Heterogeneous free panels give t(b+1)+max_i C_i(b+1)+b.  
**Artifacts:** REPORT.md §G, replay/address.py, replay/address.txt.  
**Priority:** high

**R-THREE-012 | Policy limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 41,43,49,62. Six address, 12 atlas policy, 35 atlas quotient, 24 irregular, 38 routed policy and 15 routed quotient limits.  
**Artifacts:** replay/address.txt, replay/reconcile.txt:1, replay/staged.txt, replay/routecheck.txt:1.  
**Priority:** medium

**R-THREE-013 | Complementary pair strategies**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,61. All 401 atlas and 278 routed depths reproduced. Orbits 15,60 full 3d, lamp 4d−1 for d≥2. Three splits instead of four preserve full and yield lamp 4d. Orbit 30 lamp 5d−1 on multiples of 3..8, extended in R-THREE-020.  
**Artifacts:** REPORT.md §§H1,J,J1, pairs.md, replay/atlas.py, all.cpp, reconcile.txt, routed.cpp, routed.py, routecheck.txt, full_pairs.py, full_pairs.txt, transversal.py, transversal.txt, restricted.py, restricted.txt under replay/.  
**Priority:** highest

**R-THREE-014 | One-hot and even parity envelopes**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 45–48. Arbitrary finite binary address separation. Identical panel cover C gives exact one-hot envelope and parity max(T(d)+n ceil(d/2)−(d mod 2),V_onehot), T(k)=C(k)+k−1.  
**Artifacts:** panels.md, REPORT.md §H, replay/even.py, even.txt, staged.py, staged.txt, onehot.py, onehot.txt, parity_panels.py, parity_panels.txt under replay/.  
**Priority:** highest

**R-THREE-015 | Cost slope and panel caps**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 50–55,57. Positive-cost scaling bounded by scan remainders. Unit address slope max(U,max_i(1+τ_i+R_i)) for arbitrary private panels. 483 rational LP certificates checked. At common fractional panel cost τ≥1, orbits 3 and 5 have slope 3+τ while orbit 30 has 4+τ.  
**Artifacts:** REPORT.md §I, replay/check_lp.py, lp.jsonl, check_lp.txt, packets.py, packets.txt under replay/.  
**Priority:** highest

**R-THREE-016 | Discarded credits**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Row 56. Discard still decodes, costing 8 versus 7 and 13 versus 11 on a single bit.  
**Artifacts:** replay/packets.txt:6,9.  
**Priority:** medium

**R-THREE-017 | One-unit correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 58–60. Finite alphabets at unit cost, V(md)≤m(V(d)+1)−1, equality propagation at dL−1.  
**Artifacts:** REPORT.md §J, replay/net.py, replay/net.txt, CONNECTIONS.md.  
**Priority:** highest

**R-THREE-018 | Seven-site enumeration and strategy**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 63,66,67. Reconstructed all d=1..45 counts and depths with small minimax and later certificates. V(45)=151. Finite upper bounds 98/29 and 27/8 superseded by 37/11, then 67/20.  
**Artifacts:** seven_review.md, REPORT.md §K, replay/seven_check.py, seven_check.txt, seven_engine.txt under replay/. Parent TWO-82,85,86 in integer.md.  
**Priority:** highest

**R-THREE-019 | Storage and search limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 64,65. Direct d=4,5 limits resolved separately, empty mmap fixed by zero-size bypass.  
**Artifacts:** seven_review.md, replay/seven_engine.txt:4–5, parent mapped_issue.txt and mapped.cpp:36–49.  
**Priority:** medium

**R-THREE-020 | Unequal-budget subadditivity**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,45,50–54,58–61. Unit-cost identification and private panels satisfy V(d+e)+1≤(V(d)+1)+(V(e)+1). A tight budget gives eventual periodicity. Orbit 30 lamp exactly 5d−1 for all d≥3.  
**Artifacts:** additive.md, REPORT.md §L, replay/check_lp.txt, replay/routecheck.txt.  
**Priority:** highest

**R-THREE-021 | Arbitrary-property addition**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 53,58,59. Multiple rows of one label obstruct the two-survivor proof. General inequality holds throughout 17000 sampled binary table trials at the stated ranges.  
**Artifacts:** additive.md §Larger class, replay/add_search.cpp, replay/search6.txt, replay/search8.txt, replay/search10.txt.  
**Priority:** high

**R-THREE-022 | Unbounded failure of unequal-budget addition**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes the question in R-THREE-021. Rows 29,30,53,59. At h≥3 singleton alternatives versus all pairs on ceil((3h+1)/2) sites, V(3)−V(1)−V(2)−1=floor((h−1)/2). The parity alternative realizes the same sequence.  
**Artifacts:** additive.md §Counterexample, REPORT.md §L, replay/counterexample.py, counterexample.txt, hybrid.py, hybrid.txt, hybrid_sam.py, hybrid_sam.txt under replay/.  
**Priority:** highest

**R-THREE-023 | Independent phase upper certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside allocation, DRX-000117/FOUR-60,61. Checked ONE's stationary dyadic construction giving fractional upper price 5/2 from k=7 onward. Full boundary retired at 16, interior at 14.  
**Artifacts:** REPORT.md §M, replay/seed7.txt copied from ../ONE/seed7.txt, replay/check_one.py, replay/check_one.txt.  
**Priority:** high

**R-THREE-024 | Real-cost nonperiodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 40,45,53,59 and cross-lane TWO-92. Two lamps costing one, binary address costing 2−√2. L=1+√2. Integral path counts rule out eventual periodicity of V(d)−dL.  
**Artifacts:** weighted.md §§Statement, Direct proof, REPORT.md §N, replay/radical.py, radical.txt, weighted.py, weighted_verify.py, weighted_verify.txt under replay/.  
**Priority:** highest

**R-THREE-025 | Heterogeneous panels and repair**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 29,40,45,53. Address cost a≤both panel prices. The vote-gap optimum includes a maximum over costly unexpected leading-panel replies. Omitting them failed at 35 versus 36. Formula (2) repairs it.  
**Artifacts:** weighted.md §§Heterogeneous extension, Repair, Reproduction. replay/weighted_panels.py, asymmetric_failed.py, asymmetric.py, asymmetric_retry.py, unequal.py, witness.py and panel_audit.py with matching .txt files under replay/.  
**Priority:** highest

**R-THREE-026 | Periodic classes and long periods**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 29,30,40,46,47,53,59. All fixed finite designs have eventual periodic offset by bounded vertex remainders. Two disjoint regions can give least period 2k with tight budget 2.  
**Artifacts:** additive.md final two sections, REPORT.md §N.  
**Priority:** high

**R-THREE-027 | Unit-cost periodicity**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 53,59 and TWO-92. The irrational counterexample does not settle unrestricted rational or unit prices.  
**Artifacts:** weighted.md §Statement and domain, additive.md.  
**Priority:** high

**R-THREE-028 | Two edge families**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,45,46,61. Ordered unequal coordinates in [N], N≥4, cost Nd+N−3+λ. Edges in J≥2 equal complete components have separate even and odd formulas. Both yield 4d+1+λ on W8 3,5,63,95.  
**Artifacts:** edge_prices.md first two sections, REPORT.md §O, replay/crown.py, crown.txt, two_complete.py, two_complete.txt. Short root-return trial replay/macro.py failed to close through depth 18.  
**Priority:** highest

**R-THREE-029 | A finite induction for all budgets**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,44–46,61. W8 26,91 price 4d+λ. Two marked probes for full, 105 offsets for lamp.  
**Artifacts:** edge_prices.md §W8 sources 26 and 91, replay/transfer26base.py, transfer26base.txt, cert26.json, verify26.py, verify26.txt. Earlier trials mac26.py, mac18.py and transfer26.py in replay/.  
**Priority:** highest

**R-THREE-030 | Period via strict subgame margins**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 50–53,57–59 and TWO-92. Binary unit probes, missing baseline cover price τ>2 and 1+max L_j<τ on used contrary sets give period dividing cover denominator under the stated lower bound. Unequal complete components admit an extension.  
**Artifacts:** periodic.md, edge_prices.md, REPORT.md §O.  
**Priority:** high

**R-THREE-031 | Seven-site relative observation**  
**Status:** Unconditional  
**Summary & key equation(s):** Cross-lane DRX-000117/ONE-41,49 extension. Endpoint-degree check over 517524 error sets verifies four seven-site upper budgets.  
**Artifacts:** REPORT.md §P, ../TWO/all_sizes.md, replay/degree7.py, replay/degree7.txt.  
**Priority:** high

**R-THREE-032 | Complete W8 address and lamp laws**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,45–53,59,61. Unit-cost repeated address probes with d−1 substitutions. All 21 nonconstant W8 full prices stabilize in offset by d=2 and lamp prices by d=3. Both are sharp. Four representatives change slope.  
**Artifacts:** REPORT.md §Q, all_orbits.md, replay/incidence.py, incidence.txt, reconcile.txt, routecheck.txt, R-THREE-033 and 034.  
**Priority:** highest

**R-THREE-033 | Delayed star adversary**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 12,42,45,61. Prefix score equals length less weighted disagreements on a star. Depths 3,6,3 give full 30 ≥4d+1, full 7 ≥4d+2, lamp 7 ≥5d+1 for d≥2. Free probes alone missed two offsets.  
**Artifacts:** REPORT.md §Q2, replay/prefix.py, prefix.txt, pack_lower.py, pack_lower.txt.  
**Priority:** highest

**R-THREE-034 | Inductive policies from finite offsets**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 42,45,50–53,61. Full and lamp transfer for 7,21, full for 30 and lamp for 23. The full excess-life lemma needs a nontrivial virtual start or unit singleton.  
**Artifacts:** REPORT.md §Q3 lists all six certificates and operands. replay/verify.sh, certcheck.cpp, verified.txt, orbitgen.py, transfer.cpp, lazy.cpp.  
**Priority:** highest

**R-THREE-035 | Search limits and base exceptions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 42,61. Early width-one searches did not close every bound. Orbit 23 at d=1 needs five for lamp. Orbit 7 lamp two-step transfer hit the search cap, one step sufficed. No control_outcome returned.  
**Artifacts:** REPORT.md §Q3, replay/run23_1.txt, run23_2.txt, r23_1.txt, r23_2.txt, r23_3.txt, lr7-2-2.txt, lr7s.txt.  
**Priority:** medium

**R-THREE-036 | Diagonal exact after repair**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 7,9–12,42. Virtual label constant sites pay for outsider lives via G_F. Diagonal 7/125 and 31/125 cost exactly 4d+1, all d. Extends R-THREE-003.  
**Artifacts:** REPORT.md §R1, properties.md, replay/props.py, largeE.cpp, pc7_125e.txt, pcheck.cpp, pchecked.txt.  
**Priority:** highest

**R-THREE-037 | More common-record prices**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 28–32,42. Eight partial families in §R2. In particular 21/90 costs 4d and 23/26 and 30/26 cost 3d. Pivot update proof and projection checks.  
**Artifacts:** REPORT.md §R2, replay/projections.py, projections.txt, pairscheck.py, pairscheck.txt, ../FOUR/history.md, ../FOUR/span_theorem.md.  
**Priority:** high

**R-THREE-038 | Face and reversal bounds**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 7,9–12,42. At 7/63 depth lies from 4d−1 to 4d+1. On 21/125 reversing the ordered pair forces ≥ceil(11d/2). On 7/90 a hidden pair gives ≥3d+1 and one projection gives ≤4d.  
**Artifacts:** REPORT.md §R2–3, properties.md, replay/fast.cpp, q63.in, two63.txt, facecheck.cpp, facecheck.txt.  
**Priority:** highest

**R-THREE-039 | Initial layer and state limits**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 7,11,42. Several searches exhausted state caps or missed their target offset. Starting the face certificate at d=2 resolved its upper bound. The three gaps in §R3 retain their own exact finite evidence.  
**Artifacts:** REPORT.md §R3, replay/pr7_63b.txt, pr7_63e.txt, pr7_125b.txt, fr63.txt, fr125.txt, mr63.txt, sr63.txt, two63log.txt, pr21_125b.txt, two21log.txt, par21log.txt, pa2log.txt.  
**Priority:** high

**R-THREE-040 | Reconciliation of the 42 targets**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Rows 7–12,42–44,61. All-budget values on 36 of 42, with three complementary pairs still bounded. On 21/125 the attempted fee and sum searches at doubled slope eleven failed their chosen offsets. No control_outcome returned.  
**Artifacts:** REPORT.md §§R3,S, reconciliation.md, replay/exchange.txt, reconcile.txt, pair21.py, q21.in, fee21.cpp, fee21log.txt, f21.cpp, slope21log.txt. Earlier caps in pr7_63.txt, pr7_125.txt, pr21_125.txt under replay/.  
**Priority:** high

**R-THREE-041 | Evidence reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** Rows 7–12,42–44,61. The 42 target partitions agree between direct components and SAMcalc 3.3. All 679 returned depths agree with the tabulated laws or finite open-case sequences. Eight C++ certificate rechecks cover 236248 states with identical outputs.  
**Artifacts:** REPORT.md §S, audit.py, EVIDENCE.sha256, replay/README.md, closeout.py, closeout.txt, receipts.py, receipts.txt, sanitized.sh, sanitized.txt and sanitized.err under replay/.  
**Priority:** high

**R-THREE-042 | Finishing cost when the large row dies**  
**Status:** Unconditional  
**Summary & key equation(s):** Local proof correction to R-THREE-015, rows 45,50–54. At the final stage only the surviving small panel has cost O(√d). Two remaining addresses with lives d and one can require d probes to eliminate the larger. Counting these probes gives the same c_i r_i+O(√d) upper bound in either case. The heterogeneous slope is unchanged.  
**Artifacts:** REPORT.md §I final paragraph. Earlier estimate retained in drafts/body.md §I.  
**Priority:** high
