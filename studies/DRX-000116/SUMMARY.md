# DRX-000116 · What Else Can Arithmetic Do?

**Sean Brady · December 28, 2026 · Mathematics and computation**

How much of the past can you recover from a forecast, a handful of clock readings or a record of measurement errors? Four investigations explored that question with the unchanged SAMcalc 3.1 engine.

[Try the experiments and download evidence](../../features/DRX-000116/README.md) · [Browse the complete index](RESULTS_INDEX.md) · [Original question](target.md) · [Method](method.md)

## Four entry points

1. [ONE · Reading a trillion ticks](peers/ONE/REPORT.md). For known length and a constant-rate clock observed one half-turn at a time, 74 balanced trits suffice to encode any trillion-tick binary record and are optimal at fixed width. A separate adaptive example reconstructed one such record from 107 readings. See ONE-85 and ONE-125–126.
2. [TWO · When a forecast remembers its history](peers/TWO/REPORT.md). For independent identically distributed continuous samples, the exact conditional probability of the next comparison reversing direction determines the previous rise/fall pattern up to global reversal. TWO-142 gives the decoder. TWO-11 treats a separate switching sensor model.
3. [THREE · Searching with a faulty instrument](peers/THREE/REPORT.md). Ordered comparison search with at most one false answer reached 49 questions and 10,755,932,877,130 candidates in the compact solver. A subsequent model allows independently drifting thresholds before seven adaptive comparisons. See THREE-101, 114, 177 and 181.
4. [FOUR · What the error bars remember](peers/FOUR/REPORT.md). For a uniform random binary ring of length q the exact systematic count mean-square-error profile carries q − o(q) bits. Different rings can share the profile. See FOUR-01 and FOUR-123–127.

## Reading the record

The four indexes contain 1,577 entries. The peers classified 1,314 as unconditional, 161 as controls or failed attempts and 102 as open or diagnostic. These include examples, supporting derivations and checks. The labels preserve the original assessments.

Session `duck_run_20261228T032906Z` used the research edition produced after Run 115. The [reading list](readings.txt) preserves the original relative input references, including Run 115, which had no catalog entry at publication. [Duck Essentials and SAMcalc](https://github.com/iwtbotiwtwot/samcalc_v3) now include seven operations derived from this work.

**Keywords** · balanced ternary, information theory, measurement, quantization, periodic clocks, inverse problems, permutation signatures, forecasting, Rényi–Ulam liar game, adaptive search, error correction, threshold drift, autocorrelation, entropy, sampling error, SAMcalc.
