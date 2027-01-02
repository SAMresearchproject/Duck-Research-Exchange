# THREE · Implementation proposals

Each entry is a proposal keyed to the corresponding examination in REVIEW.tsv. No engine changes made.

### REVIEW.tsv rows 1–5
SAMcalc should retain action sets by layer key to expose the 16 collisions in replay/check, at extra memory cost.

### REVIEW.tsv rows 6–10
Store Walsh triangular factors to avoid dense incidence at 2048. Tradeoff is reliance on the character identity.

### REVIEW.tsv rows 11–15
Attach exact dual signs to SAMcalc solves. Cost is rational verification after enclosure failures in TWO-030.

### REVIEW.tsv rows 16–20
Add directed integer obstacle updates to SAMcalc. TWO/heat.cpp shows a large time cost but linear working storage.

### REVIEW.tsv rows 21–25
Duck should distinguish restricted query optimality from unrestricted sphere flags, retaining both at added solver cost per cap.

### REVIEW.tsv rows 26–30
Expose retry witnesses in ObservationPlan. replay/retry.log checks cost, a path trace would expose the discarded answer at added storage cost.

### REVIEW.tsv rows 31–35
Index grouped tests by label multiplicity to separate ONE-101 and 103. Extra metadata is small relative to policy traces.

### REVIEW.tsv rows 36–40
Add minimum-distance evidence to erasure verification. rectangle.py currently uses quadratic pair checks but bit masks are reusable.

### REVIEW.tsv rows 41–45
Retain one action per clipped state and test monotonicity separately. replay/clamp.log avoids enumerating all actions, with a larger radius needed at 50.

### REVIEW.tsv rows 46–50
Store both real and integer child capacities in DI. Extra arrays would distinguish heat errors from floor losses in FOUR-122.

### REVIEW.tsv rows 51–55
Add row gaps to SAMcalc residual output. Extra pair scan versus fewer states at threshold. replay/cap.log tests unit caps.

### REVIEW.tsv rows 56–60
Cache binomial diagonals for SAMcalc prefix slack. replay/residues.log shows repeated horizon changes, with O(b) storage for running gcds.

### REVIEW.tsv rows 61–65
Duck should assert histogram support separately from agreement. FOUR-140 passed all six comparisons while the narrative overstated support. Cost is one set comparison.

### REVIEW.tsv rows 66–70
Add descendant consistency checks to Duck game certificates, storing only reachable states. fork22.json uses 2627 of 3006 nodes.

### REVIEW.tsv rows 71–75
Expose the residue tree as a finite certificate. replay/atlas.log compresses 2^69 periodic positions for b64 but polynomial coefficient storage grows.

### REVIEW.tsv rows 76–80
Add forward/backward decision comparison to SAMcalc, keeping both thresholds. Extra modular work using G₁ avoids huge populations, as in replay/allpairs.py.
