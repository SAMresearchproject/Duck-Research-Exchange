# The Mathematics of Music
### Harmony, Rhythm, Resonance and the Information Hidden in Sound

**DRX-000114** · Sean Brady · December 27, 2026

[Read the six-page paper](../../features/DRX-000114/The_Mathematics_of_Music.pdf) · [Try the examples](../../features/DRX-000114/README.md) · [Download evidence](../../features/DRX-000114/Evidence.zip) · [Browse all findings](RESULTS_INDEX.md)

> What can mathematics discover about music, and what new mathematics can music lead us to?

Sing C major, A minor, D minor, G major and C major again. Keep the shared notes steady and every chord pure. A starting C of 324 Hz comes back at 320 Hz. The name returned. What happened to the pitch?

This investigation asks which information a musical measurement preserves. Start anywhere.

| Question | Finding | Read the argument |
|---|---|---|
| How many pitches does a keyboard need? | Twenty pitches per octave suffice for all 24 pure triads when versions can change between chords. Two fixed versions of every name still fail. | [Harmony · ONE-12](peers/ONE/REPORT.md) |
| Can two rhythms agree at every pairwise delay? | Yes. Two twelve-tick loops differ on a three-hole stencil. The universal thresholds for binary loops with all offsets available are four directed taps or eight with reversal-summed counts. | [Rhythm · TWO-51](peers/TWO/REPORT.md) |
| Can one tone reveal a whole string? | One exact signed displacement at a selected frequency recovers an unknown finite sequence of light and heavy beads in an ideal lossless model. Precision matters. | [Resonance · THREE-1](peers/THREE/REPORT.md) |
| Which speaker answered first? | Every static pan position can hide a reversal. Delay one channel by one sample and the example energies separate to 10 and 6. | [Stereo · FOUR-01](peers/FOUR/REPORT.md) |

## Continue this research

With Duck 0.3.0 and this catalog, run the following in a fresh folder.

```sh
duck continue DRX-000114
```

Read the prior study and edit the new target. For example, how many light and heavy beads can you distinguish if the meter displays just six decimals? Keep the original exact calculation as a control. The command prepares files only. A new study can cite DRX-000114 as its parent.

## How this was prompted

The [complete target](target.md), [four starting directions](briefing.md), [method](method.md) and [readings](readings.txt) accompany the record. The input included earlier Fourier sampling and string manuscripts from [Run 106](../DRX-000106/SUMMARY.md). These four reports distinguish starting results, discoveries and open questions.

Duck 7.5.3 · Run 20261227T205511Z · four gpt-6.3-astra peers at low effort · 4,000-second window · SAMcalc 3.0 and SLC-GEN5-R1. The 310 entries comprise 261 marked Unconditional, 43 Open / Diagnostic and six Control / Failed-as-declared. These are the original classifications and include checks and intermediate results. The accompanying independent example script exercises four cases. A full independent review of the general proofs remains open.

**Keywords** · mathematics of music, just intonation, syntonic comma, split keys, rhythm reconstruction, cyclic autocorrelation, stencil, spectral twins, vibrating strings, inverse vibration, Fourier phase, stereo localization, signal processing.

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Please cite the study ID and the relevant result.
