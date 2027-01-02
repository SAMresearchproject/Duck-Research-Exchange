**TWO-001 | Complementary terminal roots**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 LL criterion, odd prime exponent. Accept x at p−3 iff x=±2^((p+1)/2) mod M. One square saved.  
**Artifacts:** REPORT.md opening, Lemma.lean, Lemma.log.  
**Priority:** highest

**TWO-002 | Weighted endpoint reading**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-001, all bit strings n≥2, descending costs, b substitutions. Price (b+1)Σc+b max_j(c_j−Σlater c), prefix adversary and suffix savings. Fixed price (2b+1)Σc. 16 certificates verified.  
**Artifacts:** REPORT.md TWO-002, prices.py, prices.log, price_*.json, catalog.txt.  
**Priority:** highest

**TWO-003 | Full LL comparison**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-001, 353 unfiltered exponents, 353 fewer squares, median 11.435190 vs 11.419445 seconds, identical decisions.  
**Artifacts:** freeze.md, freeze.sha256, bench.py, bench.log, states.json.  
**Priority:** high

**TWO-004 | Uniform entropy**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-002 uniform five-bit label mass 1/16, five reads worst case.  
**Artifacts:** entropy.json, entropy.submitted.json, entropy.truncated.txt (display cut), entropy.return.json (complete) TWO_ENDPOINT5 CERTIFIED_ENTROPY.  
**Priority:** low

**TWO-005 | Cross-kernel verification**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000121 FOUR ll.c + TWO-001. 3532 paired checks agree, 3.014 bits mean composite prefix. Remaining range to 50000 outside snapshot.  
**Artifacts:** wide.freeze, wide.sha256, wide.py, wide.log, wide.jsonl, paired.jsonl, summary.log, ll.c, summarize.py.  
**Priority:** high

**TWO-006 | Chunk and single-mask price**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-002 extends to mixed symbols and a single target even n=1 for the latter. 14 verified cases.  
**Artifacts:** chunks.py, chunks.log, constant*.json, mask*.json.  
**Priority:** high

**TWO-007 | Corrections**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** DRX-000121 factor order rewrite failed, repaired in TWO-001. Early adversary failed to force max surcharge, superseded by TWO-002. End-to-end wall improvement remains open.  
**Artifacts:** failed.lean, failed.log, REPORT.md TWO-002 and TWO-003.  
**Priority:** medium

**TWO-008 | Independent overlap**  
**Status:** Unconditional  
**Summary & key equation(s):** DRX-000121 TWO-003 and TWO-005 matched 589 shared final residues with THREE.  
**Artifacts:** join.py, join.log, ../THREE/residues{2501,4001,11001}.jsonl.  
**Priority:** high
