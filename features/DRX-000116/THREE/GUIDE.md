# Two quick experiments with uncertain comparators

Use Python 3.11 in this folder. No external library or live service is required. The following are **shell commands** for offline Python. No calculator extensions are installed.

    python3 -B tag.py
    python3 -B tag.py check
    python3 -B jitter.py

The first two require only samcalc_v3_1.py, jitter.py and tag.py. Expect 18, then 37152 test dialogues. Count zero means the guard and sharp answers were both no. The guard may have drifted seven places. The sharp test can spend the one allowed bit error. Seven further no answers then leave rank 18 alone. Compare THREE-175 in REPORT.md. Now explain why a total count of one alone is ambiguous but a weighted count distinguishes which test said yes. In the third command radius one applies to **all** three initial tests. Here the first count is three and seven yes answers also give 18. Ask for the difference between hidden threshold motion and a wrong bit.

    python3 -B tariff.py 3 2 0 0 1 0 0 1 0 1 0 0 0 1
    python3 -B assemble.py 0 1 2 5 8 9 9 12

Keep the input types separate. The first command gives **counts** at successive radii 0…13, returning 68 ranks. The second takes **individual radii**, returning 44 ranks and nine possible messages. Its first list contains nominal thresholds and their radii. Send the count i of yes answers in that list and the count of yes answers among just the guard indices in row i of the last list. Both start at zero. Check the formula for arbitrary inventories at THREE-177 and the universal message limit at THREE-181.

## A signed word without a candidate list

    python3 -B tiles7.py 3 2 23 0
    python3 -B minimum.py 12
    python3 -B instrument.py reports240.json

The first reads 23 with layout 2 and a flipped first bit. The second uses best.log and returns 501 physical tests with 1013 spare positions. Convert bins to comparisons by subtracting one per group. The third is a report-only replay of a 4337-trit word. The files have no target to consult. Inspect THREE-136 and THREE-137 for the rank conventions and compressed counts. The reproduction uses wave.py, tiles7.py, core.py, finite.py, batches.py, instrument.py and samcalc_v3_1.py in addition to the named files.

## Ordering and prices

    python3 -B orderfast.py 1000
    python3 -B squareorder.py trits 4096
    python3 -B priceop.py

Read the third field of each line of orderfast output as the size of a descending initial section. For sizes j+2, k=1000, it is 806. This is the leading comparison with very wide interleaved groups. For squared sizes j²+2 and k≥18 it is exactly floor √(4k+15)−2. Compare THREE-159 with the last command, where several **errors** give up to three switches of preference between two fixed endings. For a different result involving one error and repeated equal-width groups, read THREE-120 and run `python3 -B phase_cert.py` on the archived returns. Use the corrected log coefficient.

## Puck, paste one arithmetic expression at a time

    2*0+0
    244+250+7
    10*3+12

Expected scalar values are 0,501,42 respectively. These are arithmetic examples, not logged Puck sessions. Python performs the decoding and searches. A useful addition to Duck Essentials would be a small table showing the physical threshold, motion range, true answer, bit flip, reported bit and remaining allowance, with separate fields for total count and labeled report. The internal certificates use exact integers. Keep elapsed time and simulated transmission cost separate.

# From a backwards sensor to a reliable question

Run in this folder with Python 3.11 or later. The scripts use only the standard library and the supplied SAMcalc 3.1.0. Use a scratch copy to keep the original output files, since some examples regenerate them.

## First minute, offline Python

```sh
python3 -B polarity.py
python3 -B self_game.py 64 320 59 27 28 replay
python3 -B alarm_witness.py
python3 -B reader25.py
```

1. Ask what information the first question can provide even if it reveals nothing about the number. In the shared-reversal example a constant question reveals the sensor's orientation. A posterior median can repeat forever.
2. Read the arguments as trits, total reports, cutoff k, guarantee b and clipping threshold L. Expect exact recovery of 64 digits after 270 reports. The decoder reads self64_sample.json and checks the result against polarity64.json. Generate a new transcript by replacing replay with sample. Read THREE-91 and THREE-96 for why the worst-case guarantee and the mean error bound hold for the same procedure.
3. Open alarm_witness.json. Read each pair as a strict cut and a reported bit. The final cut is 12 and either 11 or 12 survives. Compare the suffix-zero and suffix-one cases.
4. For a single wrong answer, the example ends at [16]. The second part reuses 1184049 rows to check the limiting-cost bounds. For the proof of convergence see THREE-97–99 in REPORT.md.

For a larger sensor run `python3 -B decode.py`. It uses the archived reports without reading the hidden value during question choice. It is the hidden-state policy of THREE-78, with a different decision rule from self_game.py.

## Live service and proposed features

`python3 -B compare_post.py` compares the retained SLC returns offline. See THREE-68 for their inputs, precision and expected enclosures. Native submissions need an active binding and unused keys. No proposed API in UPDATE_INDEX.md is a command. Duck Essentials would benefit from one example separating absolute wrong reports from polarity changes, a printed strict/inclusive threshold convention and a report-only replay that withholds the hidden word until scoring.

## Earlier routes and scalar input

### Offline discovery
Use Python 3.11+ with the standard library and samcalc_v3_1.py. Run python3 -B example.py then python3 -B robust.py. Ask why a cut after index 0 balances mass better yet leaves more candidates. Compare the inclusive SAMcalc cut with the exclusive decision_tree boundary. Remove marked erasures before bounded_replies.

### Puck scalar check only
(4+6*3)/10

### Duck Essentials proposal
Show the objective and whether a threshold includes the cut in each result. The planner is Python only.

For the feedback example run python3 -B batches.py and locate 1 2 3 4 (2, 0, 2) 3. Explain why disagreement spends the lie. Run python3 -B volume.py for the larger construction. The printed last column counts terminal occurrences. The optional native entropy receipt ent.return.json can be read offline. Live resubmission needs a fresh key and run binding.
Run python3 -B periodic.py. For row 2 (3,3), convert graph length to first width by subtracting 5. Ask why a repeated vector certifies all larger widths.
Try python3 -B slopes.py in a scratch copy because it writes task templates. Read the two fractions as slopes for small-first and the cycle gain divided by period as small-last. Live tasks require new keys. Use readback.py for the archived enclosures.

Run python3 -B circle.py. For D=5 ask whether [42,42,42,40,42] has a nonnegative integer preimage. All entries are even and the total is 208=16·13. The output multiplicities show it does. The nearest neighbors in the inverse are two steps away.

For a huge example run python3 -B fast.py. The fourth field group gives the best tested lower bound and grouping width. Ask why swapping k and r saves memory. Do not request the enormous candidate list.
Compare gap.log with gap_initial.log and fast.log. The guarantee uses floor division only. A zero guarantee means the construction gave no bound. Run python3 -B gap.py offline.
Try python3 -B protect.py. Why is a singleton label insufficient? Other candidates can lie into it. The extra repeated comparisons make the designated transcript private.
Use python3 -B balance.py. Read history as maximum cumulative load deviation from integer floor targets. Convert ranks to inclusive cuts by subtracting one. A repeated cut is legal.
Use python3 -B core.py for capacities. Read the row starting 13 as 500,62,12 for one,two,three flips. Use python3 -B strategy.py for actual decision branches. Avoid binary.py as a full demo because its depth loop is expensive.
For the older depth-20 bounds use python3 -B bound20.py with merge.log and depth.log. Fields after height are C,E,lower limit bound, two scaled affine parameters, upper limit bound and two scaled parameters. See THREE-40 for why the limits coincide.
Run python3 -B weighted.py 22 using merge22.log, depth.log. The first two integers after each boolean are slope and intercept scaled by one million. Compare both resulting fractions with the depth-28 observed excess.
Start with python3 -B reader.py. This is the earlier depth-23 route. Expected final lines include [16], 318493 rows and 2.33510 < gamma < 2.34357. Use the earlier depth-22 example to compare intervals.
Shortest trit example: python3 -B tritgame.py. Expect [-37,23,-11,21], a lie at step 2 and one word at step 10. The asterisk marks the injected lie. Try python3 -B tritgame.py +00- 0.
Use python3 -B play8.py for all 6561 words without rerunning the search. True in pivot8_7_8.json means an ordered completion. The abstract layout search in perfect.py uses arbitrary label probes first.

Direct Python signed demo: python3 -B pocket.py +0-+0-0-+00-++ 16 uses only the address table path14.dat and Python modules. Expect 27 answers and peak 559 states. Try python3 -B arc_census.py then python3 -B far.py for exact 4096-trit selection. The latter includes slower independent checks and saves long words to far.jsonl. These are offline examples for 3.1.0.

## Direct addressing on large banks

    python3 -B instant.py bank8.json
    python3 -B instant.py bank4096.json
    python3 -B instantcheck.py compare 4096

Expect 40 replays at rank 175870, then 40 at the common 4099-trit word. The comparison times the earlier binary search and the direct inverse on identical simulations. The five-file replay uses samcalc_v3_1.py, field.py, instant.py, tariff.py and jitter.py plus the named JSON file. The timing harness additionally loads fieldcheck.py, assemble.py and hardware.py. Do not put the true rank into a receiver prompt. Ask how the i-th base count can pick two relevant guards from an implicit bank. The mechanism is in THREE-182 and THREE-183. For the tightest γ bounds use `python3 -B reader26.py` with the retained rows in THREE-176.

## First ask how many reports can matter

These are offline Python commands with local modules. For a decoder with an arbitrary continuation, begin with `python3 -B dominate.py`. The columns give errors, bank size, list bound and actual maximal profiles on nested examples. For three errors and twelve sensors expect 170 in both last columns. Ask why setting every upper endpoint beyond the last survivor to no cannot remove a survivor. Then read THREE-189.

For a particular continuation try `python3 -B change.py 2 0 0 0 0 7`. Expect 17 ranks and a successful check. Replace 7 by 8 to see 16. The first argument is the number of errors and the subsequent ones are individual radii. See THREE-188 and THREE-190. `python3 -B windows.py 7,1` writes windows_7_1.txt with nine minimal factors. Its interval coordinates are endpoints of possible threshold positions. A Duck Essentials addition could show a failing window, the bits, and the allowances together, with separate buttons for a fixed suffix and for pointwise replacement.
