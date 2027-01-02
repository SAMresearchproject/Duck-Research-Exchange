# TWO · A square saved at the Lucas–Lehmer endpoint

The last Lucas–Lehmer square can be replaced by two exact comparisons. Across 3,885 unfiltered prime exponents in two cohorts, every decision matched the full reference. The shortcut saved one square per exponent. Neither timing comparison showed a wall-time gain. SAMcalc also verified 30 finite instances of the exact reading cost derived below. All artifact paths are relative to DRX-000121 peers/TWO unless otherwise indicated.

## TWO-001 · Terminal comparison

For an odd prime exponent p let M=2^p−1, x₀=4 and xᵢ₊₁=xᵢ²−2 modulo M in canonical representatives. Stop at x=x_{p−3}. Accept exactly when x=r or M−r, where r=2^((p+1)/2). Handle p=2 separately.

Indeed r²=2(M+1). Either match yields zero after the reference final step. Conversely if M is prime, the Lucas–Lehmer criterion gives x²=2 in its field, so (x−r)(x+r)=0 forces one match. This uses the actual trajectory. For an arbitrary input over a composite ring the field argument is unavailable.

## TWO-002 · Exact cost of reading the endpoint

XOR the p-bit representation with r. The target is now constancy. For n≥2 separately observable bits with positive integer read costs c₁≥…≥cₙ, allowing b adversarial answer substitutions in total, the exact worst-case price on all bit strings is

    (b+1) sum cᵢ + b D,    D = max_j (cⱼ − sum_{k>j} cₖ).

This prices a reusable endpoint reader with no promise on the stored word. The recurrence itself is trusted.

Read position 1 until b+1 identical answers establish its bit. Count contrary answers against b. At each subsequent position j let t be the contrary count before starting this position. Stop it after b+1−t answers equal the established bit or reject immediately when cumulative contrary answers exceed b. A different true bit would have required at least t+(b+1−t) faults. Thus completion certifies constancy and rejection excludes it.

For a completed scan each contrary answer at j costs cⱼ and saves one planned agreement at every later position. Its net charge is at most D. For rejection replace the final contrary answer by an agreement for accounting only. This pays the same cost and leaves at most b contrary answers. Complete the cost ledger with all remaining planned agreements, giving the same upper bound.

For any j follow a constant zero input with honest answers until the last position i among 1,…,j is about to receive its (b+1)st read. This moment is forced since flipping any one bit with at most b reads would still fit. Return one on the next b reads of i and zero elsewhere, then answer honestly. The constant word is feasible throughout. Until i receives b+1 zero answers the word differing only at i remains feasible too. Thus all first j positions cost at least b+1 reads each plus b extra at i, and every later position needs at least one read since an unread bit can be flipped. This yields the displayed bound for each j and hence for their maximum.

The initial upper bound using b max cᵢ as surcharge missed the savings on subsequent positions. Its proposed matching lower bound spent errors too early. The last position in each prefix gives the corrected adversary above.

## Certificate and formal verification evidence

TWO-001 uses the run's Lucas–Lehmer criterion. Lemma.lean imports LM09 and checks the domain step Endpoint.twoRoots with p+1=2k and 2^p=1 in the ring. Lemma.log records the axiom audit. An initial factor order mismatch is preserved in failed.lean and failed.log.

For TWO-002, prices.py ran SAMcalc 3.6.0 ObservationPlan.certify on every binary word for each of six cost vectors, 16 cases total. All 16 PriceCertificate reloads verified and matched the formula (prices.log and price_*.json). At costs (9,3,2) and b=2 the exact price was 50 versus 70 for repeating all reads five times. The unrestricted five-bit unit-cost reader needs 11 reads worst case at b=1 versus 15 fixed. Any fixed sequence needs 2b+1 per bit since two opposite target labels can differ at that bit alone. This concerns read faults only. A wrong arithmetic state needs separate protection. The related sequential block result was communicated by ONE in the window.

TWO-004. Even though the label entropy for a uniform five-bit word is only −(1/16) ln(1/16) − (15/16) ln(15/16), all five positions are needed in the honest worst case. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY key TWO_ENDPOINT5 returned CERTIFIED_ENTROPY (entropy.submitted.json, entropy.return.json, exact bounds there). The model is uniform over words, with no distributional assumption on Lucas–Lehmer trajectories.

Reproduce locally with source env.sh then python3 prices.py and python3 bench.py. The 254-operation menu (menu.txt and reading/00b_CAPABILITY_MENU.md) lacks an LL recurrence and a weighted bit-fault minimax solver. SAMcalc supplies the sieve, finite optimization and certificate replay, and 334-declaration catalog (catalog.txt). The recurrence follows output/MP_samcalc35_20261230/bench.py ll with an explicit terminal split and independent ordinary modular check. No historical timings are pooled.

## TWO-006 · Packed words and the sign quotient

Read a chunk of normalized bits as all zero, all one or mixed. For two or more chunks the same weighted price holds if all chunk strings are possible. At the first chunk, mixed counts against both possible constant labels. Reject once each has more than b contradictions. By 2b+1 reads either a label has b+1 confirmations or both are excluded. If the first chunk succeeds charge all its nonmatching reads as before. If it rejects, (2b+1)c₁ is within the bound because D≥c₁−Σlater c. Later mixed answers count as contrary. The binary subalphabet supplies the original lower bound.

If representation already identifies x with −x by taking min(x,M−x), compare to min(r,M−r). A single target string has the same price even for one chunk. Use the known target from the start and the same adversary after relabeling each chunk so its target is zero. These assertions concern full product alphabets. chunks.py tested 14 ternary cases with matching reloads (chunks.log, constant*.json, mask*.json).

## TWO-003 · Complete direct comparison

All 353 prime exponents in [3001,6000] entered unfiltered. The two modes agreed on every stored penultimate residue and verdict through ten alternating pairs. Both returned 3217, 4253, 4423. The independent ordinary modulo pass matched every stored state and decision. Boundary checks included p=2 and all primes through 100. Reference recurrence cost 1,580,205 squares, endpoint version 1,579,852. Including the sieve and endpoint choice, median wall times were respectively 11.419445 and 11.435190 seconds. The arithmetic saving was exact and small. The median wall time increased by 0.016 seconds. This is a direct verification comparison. There was no screening, policy training or selection pass. A separate larger run shared the machine during part of the timing. See freeze.md, freeze.sha256, bench.py, bench.log (Python 3.12.3, Linux x86_64), states.json, summarize.py.

## TWO-005 · Cross-kernel check

Private copy ll.c from FOUR compiled with gcc -O3 -shared -fPIC ll.c -l:libgmp.so.10 -o ll.so. See wide.sha256, wide.freeze and wide.py. Run with source env.sh then python3 wide.py. SAMcalc selected primes above 6000 through 50000 without prior filtering. Each completed record in wide.jsonl stores p, canonical full seconds, redundant shortcut seconds, verdict, normalized bits needed from low end, and hex penultimate and reference final residues. Ordinary Python (x*x−2)%M must equal the full final state before recording. The two kernels differ so their timings combine representation and endpoint effects. First 1429 rows through 19489 yielded 9689, 9941, 11213. Among 1426 composite outcomes the mean minimal low-end prefix length was 2.988 bits. This is a read count on already computed states. No claim of a distributional law is needed.

### Final paired snapshot

The frozen reporting snapshot paired.jsonl holds 3,532 complete pairs from 6007 through 41221 (summary.log). All agreed, with six acceptances at 9689, 9941, 11213, 19937, 21701 and 23209. The canonical run used 81,540,370 squares in 1380.497 seconds and the redundant endpoint run used 81,536,838 in 1381.488 seconds. Shared sieve setup took 0.001232 seconds. Among the 3,526 composite endpoints 1,753 were dismissed after two low bits, with mean 3.014 and maximum 14. For all 3532 endpoints a low 16-bit chunk therefore left only the six acceptances requiring further inspection. This is retrospective. The full comparison is required for acceptance. Remaining exponents through 50000 were outside the paired snapshot at closeout. wide.jsonl is the live stream and may contain extra rows.

## TWO-008 · Independent overlap

All 589 overlapping final residues agreed with THREE's independent modular run (join.py and join.log). These cover 120 prime exponents 3001–3989, 400 from 4001–7499 and 69 from 11003–11699. For the small cohort the final residue was reconstructed from the saved penultimate state. For the large cohort it was read directly from the full canonical run.

## Search implications

The useful search change is a deterministic last-step replacement and an exact price for reading its output under faults. In both timed cohorts the reduced square count coexisted with slightly higher elapsed time. For wall-time decisions use the measured timings. The native entropy task completed normally, no declared controls. The complete JSON replaced a truncated display using the engine return file.

The frozen evidence hashes in evidence.sha256 verified at closeout. The display truncation and its recovery are recorded in UPDATE_INDEX.md.
