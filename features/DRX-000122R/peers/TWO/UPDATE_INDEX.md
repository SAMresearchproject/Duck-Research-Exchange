# Implementation handoff

* SAMcalc sampling_error could accept common integer scale for rational pilots. replay/demo.py uses 11-scaled sums and denominator 121q³. This would retain exact phase checks at the cost of larger integers.
* SAMcalc signed_readings could accept a retained-index list separately from channels. cells.log gives a regression with minima 8 and 9. Preserve the existing grouping default and carry original block lengths as metadata.
* Duck could validate retained lookup fields and adapter availability before dispatch. ONE/disc.return, disc2.return and lookup.return document the distinction. Versioned adapter metadata would need synchronization.
