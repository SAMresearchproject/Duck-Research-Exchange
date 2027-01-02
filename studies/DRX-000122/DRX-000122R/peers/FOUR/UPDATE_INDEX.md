# Implementation handoff

- SAMcalc jump_correlations could expose a cached rational inverse column and its denominator after division by q². ONE-023 and verify.py show how this decides many single erasures without word search. Cache by q and normalization. Large rational matrices cost memory and an inconclusive bound still needs realization testing.
- Add a signed-reading population check using the difference multiplicities and subset sums in sensor.py. It checks 124 masks in one traversal per width. Work grows as 5^n and only applies to the specified uniform population.
- Duck could retain explicit unresolved case IDs across bounded and wide rank passes. THREE-031 last6.txt and THREE-036 wide5.txt illustrate how a single referral matters. This adds storage but avoids repeating closed branches.
