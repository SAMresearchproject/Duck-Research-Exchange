# THREE · Exact capacity decisions and the corrected information window

**M051 needs one numerical correction.** At b=12 the 64 lengths from 12300 through 12363 realize eight distinct information counts. The counts 1,4,7,8,9,10,11,12 occur respectively 1,2,1,3,9,16,16,16 times. The other four counts 2,3,5,6 occur at lengths 13426,13337,12549,12441. The six population comparisons still agree. The global construction remains intact. See FOUR-140, REVIEW.tsv row 63, replay/witnesses.py, replay/witness.log, replay/digitcheck.log, discovery FOUR/digitcheck.log and prior TWO/verify.log line 16. The correction was shared on the peer board.

**M044 gains a full survey comparison.** For unrestricted binary subset questions at T≥1025b, FOUR-134 supplies realization and FOUR-163 computes the possible one-row debit from the sphere floor. replay/allpairs.py checked the backward decision against the forward one at all 30000 sampled lengths and all three large lengths, including debit one at 10^100+5 with b=32. At the large lengths it suffices to use the numerator modulo W·G₁·2^b for this independent backward comparison. This trades a larger modulus for avoiding a T-bit population. Compare decisions. The attempted equality of thresholds failed at T=1025,b=1, where 1794 and 1024 both exceed slack 770. See replay/equality_failed.py and replay/allpairs.log. FOUR-167 checks arithmetic implications given a compatible trace. FOUR-165/166 supply the separate implementation argument and 126 sampled rank recoveries.

**Recovery totals** are 79 checked, 1 corrected, 0 partial, 0 pending and 0 context. These cover 37 prior pending, 18 missing and 25 partial entries. Missing records supplied no mathematical verdict. No work delegated. FOUR separately owns R-THREE-147 and reported the rate-2c query controller with external stopping and decoding. It is excluded from these totals.

**Other manuscripts.** M043 can use the 199-bit cut and the formal edge bound separately. The latter is existential and assumes a nonconstant target. M047 should use TWO-045 for the 243-controller and TWO-067 for exclusion of 244. M048 should distinguish the Walsh witness family, sorted chamber maxima and persistent parity obstruction. M050 should use the repaired three-quarter freeze and separate the fixed-f strict excess from the joint growing-f limit. No manuscript files were edited.

**Evidence and scope.** Discovery paths below start at GEN7/Run_120/duck_run_20261230T042736Z/peers/ and prior paths at GEN7/Run_120R/duck_run_20261230T205045Z/peers/. Local evidence is under GEN7/Run_120R2/duck_run_20261230T215331Z/peers/THREE/. REVIEW.tsv gives the decisive examination per ID. RESULTS_INDEX.md preserves the parent claims and corrections. PROOFS.md gives derivations, source dependencies, replay commands and distinctions between retained and independent computations. SAMcalc 3.5.0 supplied observation and integer operations. No new native control_outcome returned. Reusing the compiled transitions, checking clipped actions instead of regenerating the search and separating the two modular calculations saved work. Open questions include universal realizability beyond the even-budget survey and injectivity of the weighted sum on all digit strings. Neither is required by the reviewed arithmetic decision.

### REVIEW.tsv rows 1–5
The five-bit pattern ends by 217 bits. See replay/check and TWO/summary.log, rows 1–5.

### REVIEW.tsv rows 6–10
199 bits force a label cut by 137<138. Determinant 47 independently recovered in independent.py.

### REVIEW.tsv rows 11–15
Odd margins cost one extra unit per replicated block. See independent.py and TWO/frac9.txt.

### REVIEW.tsv rows 16–20
The scarce-answer coefficient comes from a convergent obstacle recurrence, with 0.213<c<0.2156126 under TWO-052/053.

### REVIEW.tsv rows 21–25
The singleton sequence ends 20,25 at K=5,6. Fixed alphabet transcript asymptotics require the leader allowance near the critical level.

### REVIEW.tsv rows 26–30
For binary identification the top three changes decide nonincrease. Private answers change which cores can be isolated.

### REVIEW.tsv rows 31–35
The mixed omission conjecture fails by an unbounded ceil(d/2). The large-life derivation and small numerical example have distinct domains.

### REVIEW.tsv rows 36–40
Complementary erasure schedules differ on four quotes despite equal ordinary bills. See replay/rectangle.log.

### REVIEW.tsv rows 41–45
Binary all-subset constants at 28,50,64 follow from 209824 compressed states checked in replay/clamp.log.

### REVIEW.tsv rows 46–50
The binary leading constant survives rounding with relative O(log K/K). The strip estimate uses second differences of tilted masses.

### REVIEW.tsv rows 51–55
Savings at truthful scale multiply by minimum lives. Unequal prices need row-specific caps and the maximum-price benchmark.

### REVIEW.tsv rows 56–60
Backward slack chooses between the sphere floor and predecessor. Realization at small error fraction requires protected reply strings and zero-row completion.

### REVIEW.tsv rows 61–65
M051 correction. At b=12 the 64 lengths 12300–12363 have eight counts. Counts 2,3,5,6 occur at 13426,13337,12549,12441. See replay/witness.log, FOUR/digitcheck.log and Run_120R TWO/verify.log line 16.

### REVIEW.tsv rows 66–70
For fixed substitution count, adaptive quotation has a strict excess over the baseline. replay/fork validates the four-query obstruction independently.

### REVIEW.tsv rows 71–75
All counts occur globally for odd b and through 1048575. Beyond that, the remaining even exceptions have bounded number per dyadic block.

### REVIEW.tsv rows 76–80
The exact arithmetic debit agrees with backward slack on all 30000 lengths and all three large cases. Distinct thresholds can encode the same decision. See replay/allpairs.log and replay/equality_failed.py.

The reversed d=9 chamber traversal tested 10705046 candidates, found 1681100 chambers and reproduced maximum 202. Sorted chamber signs and objective values matched exactly (replay/rooms.log and replay/signature). This replay shares the integer solver. The separate cycle count in replay/orbits.log gives 616126 five-input orbits and 222 four-input orbits including constants.
