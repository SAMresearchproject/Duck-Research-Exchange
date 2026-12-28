# Ask what a switch conceals

Offline Python 3.11+ from this folder. Run python3 -B scan.py and compare 000 against 010. Read the third and fourth tuple fields as smallest and largest nonempty lists. Expect 3 and 3 versus 6 and 15. Ask why a symmetry fails to preserve the list size across a switch. Use python3 -B certify.py and REPORT.md TWO-3 for the all-width argument.

Puck arithmetic only, predicted total inputs at width three from the histogram

```text
54*6+27*15
```

Expect 729. Duck Essentials could display both digit orders and emitted pairs next to state indices. That interface is proposed. The calculation above uses Python for the sensor graph.

Follow with python3 -B typical.py. Divide the last two columns by 10^12 to read bits lost per pair. Compare row 1 and row 13. Giving the observer the starting carry narrows its uncertainty about the next reading, and the influence of this disclosure shrinks as intervening readings accumulate in this example.

For a phase experiment run python3 -B spectrum.py. Read the five final rows as xAf=f coordinate tests, one row per real part x of a ninth root at indices 0 to 4. The earlier D=9 line is the ascending list of recurrence weights. Keep these Python operations separate from Puck.

For the probability connection run python3 -B continuum.py. At row 12 divide column two and column five by 10^12. These bound the entropy per comparison between consecutive iid continuous uniform numbers. Add 1/3 to both to obtain the limiting extra information per alternating Gaussian block (TWO-23). This is a limit, so the nine-level record need not fall in that interval.

For feedback run python3 -B adaptive.py then python3 -B replay.py. The first False at six means feedback has a strict advantage. Script codes 0,1,2 stand for −1,0,+1. Replay uses actual signed digits. Compare python3 -B criteria.py for the different record-count and collision optima.

To compare arbitrarily long records run python3 -B gap.py and python3 -B lag5.py before python3 -B finitegap.py. The lower and upper rows give integer numerators followed by a common denominator. Read the first list in gap.json as actions, sorted state supports and proof potentials. Only the first two fields are needed to operate the policy.

Try python3 -B reader.py offline. For each lag, read the command list, output list and remaining count. The different counts for this single twelve-trit stream need not follow the ordering of optimal average information. The routine sees hidden digits only inside the simulated engine. Reader.choose uses previous observations and a queued plan.

For a small inverse experiment run python3 -B -c 'from program import run,F; print(run(F(7,5),8))'. Read the three lists as commands, required outputs and (state index,count) pairs. These commands make the requested branch possible. They do not force random readings.

Try python3 -B compare.py. The second word pair reaches 32/17 from ratio one at support 1. Divide the second probability by the first to get 8/3. Read the following outputs as codes 0,1,2 for −1,0,+1. The longer route wins on success probability.

For an entire record starting at zero use python3 -B full.py. Read the two lines under target 1 32/17 as time, success probability, command code and required output code. Each line represents one branch. Success probabilities are not combined across branches.

For reusable transformations run python3 -B checkpoints.py. M is printed row-major. Read each pair of code strings as commands and required readings. The checks certify the same update on every ratio. The separate single-target search can select different programs.

Use python3 -B short.py for a fast construction at large denominators. The two columns after decimal-power index j are the word lengths for 2+1/q and 3−1/q with q=10^j+7. Use python3 -B prune.py for the separate minimality search at fixed map powers.

TWO-56–57 use the additional GNU C++17 search in REPORT.md. Inspect fast.txt for the saved result. The sixth row required nearly fifteen billion calls. The four-power Python example demonstrates the same pruning principle on smaller inputs.

### Ask for thirteen efficient stopping times

Python offline, TWO-58–65. Run these in the peer folder.

    python3 -B limitdepth.py
    python3 -B compact.py

The first prints seven rows ending with a maximum A count of 59 at h=12. The second replays all thirteen branches through the Gaussian carry graph. The row 0 7454 120 gives the first choice and 12 7490 180 the last. Each five added binary scale bits cost three readings. Read the two fields on any line of compact_codes.txt as commands and responses, digit by digit, with 0,1,2 meaning −1,0,+1. These are data for the supplied graph, not Puck commands. To construct targets beyond sixty stages use linearspace.py and the recurrence in REPORT.md TWO-62.

### Query the limiting law exactly

Python offline after placing the unmodified calculator next to distribution.py.

    from distribution import F, cdf, show
    show(cdf(2))
    show(cdf(F(7,3))-cdf(F(3,2)))

Read the first two fields as a+b√11. The next fields bound the value. The second line of results starts 24352/84035 120948/924385 (cdfexample.txt). These are probabilities after conditioning on a long run of nonreset readings under fresh uniform commands, not the probability that the run occurs. Use python3 -B renew.py to study the latter. For a retained live check use python3 -B pivotcheck.py with pivot.full.json, or ./native show TWO_PIVOT where live. No Puck input is implied.

### See rational phase locking

Run python3 -B tangent.py then python3 -B phasecheck.py. The first bounds an oscillation by evaluating exact rational cuts and bounding omitted terms. The second compares three half-integer ratios at the same zoom. Watch their vertically adjusted masses approach 0.328556405… at different speeds. REPORT.md TWO-78–83 gives the limiting law, exact phase and distinction between width in z and width in r. These are Python compositions.

### Try a cutoff that never becomes rational

Run python3 -B irrational.py and python3 -B exponent.py. At x=(√33−1)/2 the exact CDF starts 0.759846842173662. Adjacent masses scale with exponent 1.43326670624218… . REPORT.md TWO-84 shows why this finite recursion is exceptional. Use the exact return matrices in irrational.py. Passing a rounded x to cdf would ask about a rational instead.

### Bound the dimension

Use python3 -B dimension.py offline. The first line is a floating check. Take the lower end of the last dimension lower row and the upper end of the last dimension upper row. The two rows bound different conditional entropies. The interval between them is wider than either display enclosure. See REPORT.md TWO-91–92.

### Compare the extreme exponents

Run python3 -B lowerbound.py then python3 -B trap.py for the sparse end of the mass estimates. The first must print a final minimum numerator larger than 205891132094649. The second explains the importance of retaining a branch with fourteen subtractions for tighter bounds. At the crowded end run python3 -B sparseaddress.py for irrational points with the rational exponent and a different amplitude. See REPORT.md TWO-94–100.

### Make a sample instead of waiting for survival

Offline Python, exact sampler with a deterministic example stream.

    from guarded import collect
    from samplelaw import source
    print(collect(10,source(116)))

Expect ('+000-++-++', 13, 18). The signs encode z−1/2 as a balanced base-three fraction, most significant first. For the probability law use independent uniform balanced trits in place of source(116). See REPORT.md TWO-102–107 and streamdemo.txt. Python integer streaming is an additional instrument.

## Read binary history from a forecast

Offline Python in this folder, tested in readregister.py and readregister.txt.

    from popword import decode,Fraction
    print(decode(9,True,[Fraction(5662,8181)],5))
    print(decode(9,False,[Fraction(39979,67131),Fraction(78377,201393)],4))

Expect ABBAB then ABBA. True chooses the odd register. False chooses the even register. The final argument bounds the word length. Keep this bound for unknown inputs, since membership of arbitrary rational forecasts at D=9 is open. To replay the underlying paired-trit carry construction use python3 -B oddregister.py and python3 -B wideregister.py. These are Python compositions of SAMcalc operations.

For a geometry exercise, run python3 -B arcslopes.py. Compare the first numbers in the two lists at step 10000. They approach 2.7 and 1.35 at the same forecast. See TWO-128 for why the two sides differ. For a termination exercise at D=7 run python3 -B rowwalk.py and then the extended command in TWO-133. The last test needs 3734 letters. A practical Duck Essentials addition would be a bounded decoder that returns the current forecast interval when a length budget runs out.

## Recover an unknown comparison history

Offline Python, from the tests in turnread.py and cuts.py. In the permutation experiment the input is the exact probability of changing direction given all previous comparisons of iid continuous samples. Either initial direction is possible.

    from cuts import decode, encode
    from fractions import Fraction
    print(decode(None,Fraction(35,54),10))
    print(encode(9,'ABBAB'))

Expect BAA and 5662/8181. Starting with up, BAA means continue, turn, turn, hence up up down up. None selects permutation counts. An odd integer selects the register width. Keep a length cap for arbitrary inputs. For sparse comparisons use sparsecuts.py, whose functions also return summand counts. For the grouping rule run python3 -B crosswidth.py. Row 4 has minimizing odd width 223, and the last column means the best nearby power is 3^(4+1). These are additional Python readers, with SAMcalc matrix comparisons in cuts.txt and crosswidth.txt.

## From a forecast to its precision cost

Offline Python 3. Leave assertions enabled. These are shell commands to run from the peer directory. Puck has no direct register-spacing command.

    python3 -B chainbound.py
    python3 -B slimverify.py 59 slim59.txt
    python3 -B cycleverify.py 60 9 cyc60.edges

The first compares a chosen repeated pattern with base three. At m=59 the short list of tests cannot separate the pattern from three. At m=60 the k=9 comparison passes. The next two commands replay the full finite certificates on opposite sides of the transition. Expect 169985 states and depth 215, then 33691 states and depth 175. Width in levels is 2m+1. The retained graphs suffice for replay. Optional C++ generation and all widths are in TWO-179–180 and TWO-187–188.

For a short route to the shape law, run

    python3 -B arch.py

Row z=0 gives t about 3.897777 and cost about 1.948889. Compare the row z=1/2 with 88 terms. Duration rises and maximum height falls. The parameter z indexes solutions, and the third printed field θ measures the history length relative to the available ranks. The return is a set of intervals for an asymptotic problem. To see an integer example, run python3 -B taper.py in a scratch copy with samcalc_v3_1.py. This writes taper.json and prints lists and log bounds. At 4096 letters expect 31 chains with peak length 256. The live formal-log replay requires a fresh key in a new task copy, using ./native submit followed by ./native returns and ./native show with that key. The original is TWO_TAPER4096. Keep console logs separate from the runner's .submitted.json file.

Duck Essentials could expose a precision planner with three explicit result types. Return a finite bound for a given pair, a certified exponential rate at a specified width, or a joint asymptotic estimate. Include the width convention, word-length convention and log base with each result.

For the inverse route run python3 -B landen.py. The first six rows report overlap with arch.py. Read the n,m row 4096,29524 for a ten-trit profile. The chain count about 34 and peak about 217 are estimates from the limiting shape. The half-width input is (3^10−1)/2.

For actual gaps run python3 -B archdesign.py. Compare the two rows at m=3280. Log excess falls from 340.581 to 259.553. The two lengths are 4095 and 4096 letters in either design. Run python3 -B strictorder.py for a case where the bound favors the wrong order. The first finite case uses m=2.

For a closer asymptotic estimate run python3 -B refinement.py and python3 -B action.py. In action.txt find the first two mass intervals around 4096, then the first min interval around 117.054008. Compare the measured continuous pair 118.987498 from archdesign.txt. Each min interval encloses a scalar model value. For bounded θ_n it estimates log(4^n δ_n) to O(1) by TWO-237. A useful Duck Essentials return would label these two uncertainties separately.

## Choose rank width by what needs preserving

Use python3 -B fourchains.py. At n=4095 and d=16 the two widths give measured log ratios about 0.2485 and 0.9938. These lists probe the threshold for preserving every gap. Use python3 -B enddesign.py for the much closer pairs whose height profile is set by the scalar action. Compare 116.893606 and 116.911595 at 4096 continuous letters. These are constructed upper estimates for the minimum. See TWO-260 and TWO-262 to choose the scale for preserving the minimum or the whole set of gaps respectively. These are offline Python compositions.

## Recover a large-width coefficient offline

Run python3 -B runparity.py and locate the row beginning "large 5 5". The final two numbers should be 7733 and 127142736975, the bit length and last twelve decimal digits of the fifth elementary symmetric function of the squared singular values at 100 trits. The interpolation variable is (m+5/2)². Keep the recurrence-order test in the script when changing inputs. A short scalar recurrence can omit modes.

To see how changing the number of ranks affects a repeated run, run python3 -B mode2.py and inspect the final interval on rows 2 and 3. It changes sign. Run python3 -B modemid.py for lengths 13 to 63 and python3 -B modeuniform.py 64 9 for all longer runs. Expect a final lower bound above 5.82 in the last command, in units of 24/k² times the coefficient. These are Python examples. A Duck Essentials wrapper could show the variable of interpolation and the rank covered by each certificate.

## Find a forbidden length and the remaining phase

All of the following are offline Python. Run python3 -B lossprice.py to see the geometric limiting design in TWO-306. Run python3 -B lossorbitfine.py for the point exclusion. Find row 30 and the ratio over 1 after 104 updates. Run python3 -B lossderiv2.py then python3 -B lossfixed.py. Only the rows beginning 187/100, 19/10 and 193/100 survive with label unique. Read TWO-322 for why the three consecutive intervals together admit one optimizer. Run python3 -B losslope.py and python3 -B lossanchor.py. Read the fourth interval after the two residual rows as the phase near 1.01125773. The neighboring coefficient near 0.02677 multiplies squared distance divided by S. A Duck Essentials display should distinguish rounded candidate values from the residual-paid precision in TWO-323.

## From five exact comparisons of methods to the uniform law

Use python3 -B lossrows.py. The row beginning 3 256 ends with bounds (0.210307612, 0.210307613). This is a finite comparison of three versus four runs after subtracting the leading log term and multiplying by width. The per-run limit at ratio three is 0.21. Run python3 -B lossshift.py for the sign switch between shifts one and two. The second coefficient can be checked independently with python3 -B losssecond2.py and python3 -B losstau.py. The mathematical link between finite lists and spectral rates through second order is TWO-338.

Use python3 -B losspeak.py to see rounded predictions from 5 to 100 trits. The quantity being maximized is loss **per scaled unit**, distinct from the largest loss per run. TWO-341 and TWO-343 give the large-width regime with a sufficiently large minimum run. TWO-344 gives the fixed-width limit along length classes. The numerical cutoff K₀ and minimum certified rank width remain unknown. A useful Duck Essentials display would give an explicit bracket for each coefficient and a separate field for the unknown onset of an asymptotic statement.

## Reproduce the unrestricted five-level law offline

Use Python in this folder. Start with `python3 -B nines.py`. Read the two forecast pairs labeled example. One nine-run gives ratio 7/16 and two have positive log ratio. The rows labeled all are complete searches through 13. Then run `python3 -B lossfive.py` to see that nine wins among single repeated lengths. The reason the same rate wins under arbitrary switching is in REPORT.md TWO-351–356.

For the full interval evidence run these independently except that the last check needs both gate files. Keep the original files in place by using a separate copy of the peer folder for regeneration.

    python3 -B fivewide.py
    python3 -B fivecert.py
    python3 -B fivetail.py
    python3 -B fivegate.py > fivegate.txt
    python3 -B fivegate2.py > fivegate2.txt
    python3 -B fivesand3.py
    python3 -B ninemodes.py

Expect 5739, 6295, 686 and worst bound below 0.999298 in the penultimate check. The last shows why fixing the parity of a long stretch can improve a pattern with two long stretches (TWO-359–360). This is a mathematical extension to five levels. For grouped balanced trits use `python3 -B losswinner.py` for the 100-trit decision in TWO-348. TWO-349 certifies mixed periods there with all runs ≥10⁸. Duck Essentials could display the length unit, ratio direction and allowed pattern class beside each optimum. No new Puck syntax is implied.

To follow the additional structure in TWO-364–367, keep the long run length fixed at nine and vary how many separated stretches grow. Reopen the output of ninemodes.py. The first two ratios in its last row govern the two possible favorable-parity arguments. Use REPORT.md TWO-360 first, then TWO-366. The translation law is proved symbolically. There is no calculator command yet for its maximizing intervening list.
