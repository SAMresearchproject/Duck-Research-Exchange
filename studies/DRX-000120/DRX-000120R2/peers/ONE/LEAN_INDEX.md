# ONE · LEAN_INDEX

## Family 1 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Formalize binary bordered determinant as det(T+J)+det(T) by multilinearity, then apply homogeneous selection. Keep 021 enumeration separate.

## Family 2 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
Start with prefix mismatches ≥ distance and attainable allocations up to s_i−1 and s_j−1. Then prove interval clipping by reverse induction.

## Family 3 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
First formalize truncated life sums and the shift M(Q,j)=M(Q,0)−Qj before the first minimum, using ONE-059–062.

## Family 4 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
Formalize integer division with binary prefix recursion, then ternary subadditivity on odd sums by induction in steps of two.

## Family 5 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
Show slack <B/2 implies a tight consecutive pair by summing deficits of disjoint pairs. Then cyclic inequalities imply constancy.

## Family 6 · proposed under parent IDs in TWO/LEAN_INDEX.md where indexed
Formalize min slack in an arithmetic progression and convex exchange z→z±1 under fixed sum, then lift child capacity using old pair safety.

## Family 7 · proposed under parent IDs in TWO/LEAN_INDEX.md where indexed
Formalize total child match counts equal to parent population, then 244>3×81. The finite family upper bound remains a computational input.

## Family 8 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
Prove max shift difference subadditive by telescoping at u+v for v even, then odd-word contraction from 055.

## Family 9 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Formalize detection at a chosen root mod p. A norm-one unit maps to a unit so no normalization merges the two choices.

## Family 10 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Start with distinct coprime quotients in [1,q] and the disjoint deletion supports. Then derive adaptive lower bound by switching transcripts.

## Family 11 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Formalize floor identity (d−h²) div (h−1)=(d−1) div (h−1)−h−1 and quotient recovery of x_h.

## Family 12 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Start with mB−tA=1 implying Ak≡1 mod m since k=m−t. Then prove the residue defect identity at the constructed b.

## Family 13 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
THREE-108 uses SwitchMenu.singleCollision in THREE/Lemma.lean, no axioms per Lemma.log. Proposed 115 lemma sums binary block determinants over reserved variables to recover the complementary minor.

## Family 14 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Use finiteness of units mod g for 124. For 132 formalize determinant AB(A+B) in characteristic two. Keep replay scope separate.

## Family 15 · proposed under parent IDs in THREE/LEAN_INDEX.md where indexed
Formalize integer maximum descent given strict decrease on all maximizers and weak decrease elsewhere. Use only live rows.

## Family 16 · proposed under parent IDs in FOUR/LEAN_INDEX.md where indexed
For 163 first formalize divmod of a residue modulo 2^bW. For 159 use a coupling with shared low digits and independent high extensions.

## 120R supplement

Sources relative to Run_120R/duck_run_20261230T205045Z/peers/ONE — REVIEW.tsv lines 1–150, RESULTS_INDEX.md keyed by its R-ONE IDs, REPORT.md, runs.py, runs.log, verify.py and verify.log. Retained findings below are historical handoffs. No old verdict was rewritten. Missing handoff documents left a record gap. The old ledger contains 38 checked, 17 context and 95 reassigned examinations. ownership.py ran review.py find for each gap. The one-line groups below map them to the current owner and preserve the retained inventory.
- FOUR 10 — THREE-071, THREE-074, THREE-075, THREE-076, THREE-077, THREE-078, THREE-079, THREE-080, THREE-122, THREE-123
- ONE 22 — TWO-059, TWO-060, TWO-061, TWO-062, TWO-063, TWO-064, TWO-065, TWO-067, TWO-068, TWO-070, THREE-092, THREE-093, THREE-094, THREE-095, THREE-096, THREE-097, THREE-098, THREE-099, THREE-100, THREE-124, THREE-126, THREE-130
- THREE 42 — TWO-004, TWO-005, TWO-009, TWO-010, TWO-011, TWO-015, TWO-018, TWO-019, TWO-026, TWO-027, TWO-029, TWO-030, TWO-042, TWO-044, TWO-045, TWO-048, TWO-050, TWO-051, TWO-052, TWO-053, TWO-054, TWO-055, TWO-056, TWO-057, TWO-058, FOUR-111, FOUR-112, FOUR-113, FOUR-115, FOUR-117, FOUR-118, FOUR-119, FOUR-120, FOUR-121, FOUR-122, FOUR-128, FOUR-129, FOUR-130, FOUR-141, FOUR-142, FOUR-149, FOUR-150
- TWO 21 — THREE-091, FOUR-081, FOUR-082, FOUR-083, FOUR-084, FOUR-085, FOUR-086, FOUR-087, FOUR-088, FOUR-089, FOUR-090, FOUR-123, FOUR-124, FOUR-125, FOUR-126, FOUR-127, FOUR-143, FOUR-145, FOUR-146, FOUR-147, FOUR-148
- retained checked 38 — TWO-001, TWO-002, TWO-003, TWO-007, TWO-008, TWO-012, TWO-013, TWO-014, TWO-016, TWO-017, TWO-020, TWO-021, TWO-022, TWO-023, TWO-024, TWO-025, TWO-028, TWO-041, TWO-043, TWO-046, TWO-047, THREE-001, THREE-002, THREE-003, THREE-004, THREE-006, THREE-008, THREE-009, THREE-010, THREE-032, THREE-033, THREE-034, THREE-035, THREE-036, THREE-037, THREE-038, THREE-039, THREE-040
- retained context 17 — TWO-006, TWO-049, TWO-066, TWO-069, THREE-005, THREE-007, THREE-031, THREE-072, THREE-073, THREE-121, THREE-125, THREE-127, THREE-128, THREE-129, FOUR-114, FOUR-116, FOUR-144


The retained THREE-004 difference criterion suggests first proving monotonicity of run count on deleting positions, then extending over zeros. For THREE-006 a clique witness gives a lower bound by pairwise forbidden differences, with maximality requiring a separate search certificate. For TWO-046 use the minimum opposing sum of lost lives to shorten the worst path by that many unit steps. For THREE-035 prove the imitation lower bound by removing the final required cover copy and switching to a surviving rival. The old scripts record executable checks only. No additional Lean execution is attributed to 120R ONE.


## Declaration scope and crosswalk

For each R2-ONE serial the parent ID is at the same line number in REVIEW.tsv. Family 1 corresponds to THREE/LEAN_INDEX.md lines 10,18 and 41. Families 2–5 and 8 use FOUR/LEAN_INDEX.md lines 30–48 and 58–59. Families 6 and 7 use TWO/LEAN_INDEX.md lines 34–44. Families 9–15 use THREE/LEAN_INDEX.md lines 31–59. Family 16 uses FOUR/LEAN_INDEX.md lines 81–end. FOUR-159–162 require a new coupling statement beyond the listed carry lemmas.

Parent executions below are retained, no new Lean runs. A means propext, B means Classical.choice, C means Quot.sound.

- THREE/Lemma.lean and Lemma.log, THREE-021 and 108. SwitchMenu.singleCollision uses no axioms. pairForced, countObstruction and noHomogeneous use ABC. These check finite templates and the homogeneous contradiction. The reference fiber construction and Ramsey selection remain proposed.
- THREE/Repair.lean and Repair2.log, THREE-109 via 120. SwitchRepair.prefixCheck AB, cost, endpoint and rescue ABC. Finite prefix and conditional tail rescue. THREE/Runs.lean and Runs3.log via 122–123 cover cheap exits in the stated automaton, not optimal puncturing in 126. RunBound.start uses none, check0..3 and updateAdd AB, pushAdd A. See Runs3.log for cert, invariant, noExit and fromFirst.
- THREE/Conic.lean and Conic.log via 074–079. MajorityPrice.forward and backward for the real coordinate equivalence, normMul and generator for norm identities, classUnit for integral quotient of equal nonzero norms, all ABC. The height estimates in 082–085 remain separate.
- FOUR/Lemma.lean and Lemma.log via 167. DRX120Four.weight A, cost_reduce, floor_decision, greedy, round_test, trace_test and reduced_trace ABC. Modular cost reduction, trace arithmetic and rounding require the stated divisibilities and trace identity. The coding theorem and bit complexity in 163 require separate lemmas.

- R2-ONE-001 through 005 → THREE-021, THREE-022, THREE-023, THREE-024, THREE-025 (family 1).
- R2-ONE-006 through 010 → FOUR-031, FOUR-032, FOUR-033, FOUR-034, FOUR-035 (family 2).
- R2-ONE-011 through 015 → FOUR-036, FOUR-037, FOUR-038, FOUR-039, FOUR-040 (family 3).
- R2-ONE-016 through 020 → FOUR-051, FOUR-052, FOUR-053, FOUR-054, FOUR-055 (family 4).
- R2-ONE-021 through 025 → FOUR-056, FOUR-057, FOUR-058, FOUR-059, FOUR-060 (family 5).
- R2-ONE-026 through 030 → TWO-059, TWO-060, TWO-061, TWO-062, TWO-063 (family 6).
- R2-ONE-031 through 035 → TWO-064, TWO-065, TWO-067, TWO-068, TWO-070 (family 7).
- R2-ONE-036 through 040 → FOUR-091, FOUR-092, FOUR-093, FOUR-094, FOUR-095 (family 8).
- R2-ONE-041 through 045 → THREE-082, THREE-083, THREE-084, THREE-085, THREE-086 (family 9).
- R2-ONE-046 through 050 → THREE-092, THREE-093, THREE-094, THREE-095, THREE-096 (family 10).
- R2-ONE-051 through 055 → THREE-097, THREE-098, THREE-099, THREE-100, THREE-101 (family 11).
- R2-ONE-056 through 060 → THREE-102, THREE-103, THREE-104, THREE-105, THREE-106 (family 12).
- R2-ONE-061 through 065 → THREE-107, THREE-108, THREE-109, THREE-110, THREE-115 (family 13).
- R2-ONE-066 through 070 → THREE-124, THREE-126, THREE-130, THREE-131, THREE-132 (family 14).
- R2-ONE-071 through 072 → THREE-133, THREE-134 (family 15).
- R2-ONE-073 through 077 → FOUR-159, FOUR-160, FOUR-161, FOUR-162, FOUR-163 (family 16).

## Smaller terminal lemma

R2-ONE-035 → TWO-070. Given three natural pairs (Aᵢ,Bᵢ) of cumulative capacities at four and six with 244 through eight, there are matching allocations for x rows of score five and 244−x rows of score seven, 0≤x≤244, iff ΣAᵢ≥x, every Bᵢ≥x and ΣBᵢ≥244+2x. First prove that nonnegative slots summing to at least k admit a distribution of k by truncating each slot successively. Apply twice. The computational dependency is the complete s=16 family, not just a count of profiles. See certificate.md and last.log. No Lean execution of this lemma.

