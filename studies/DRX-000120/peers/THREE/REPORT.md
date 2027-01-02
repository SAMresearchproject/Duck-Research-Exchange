# THREE · When the observer can choose the reconstruction strategy

**The first expensive change moves from the fourth to the eighth.** Take a record of n two-bit symbols. At each position the observer sees the first bit, the second bit, or their XOR. The observation rule can change along the record. Knowing the rule leaves exactly n bits to recover.

| What the observer can tell the sender | Last budget with bounded overhead | First budget with growing overhead |
|---|---|---|
| Nothing. One public message serves every allowed rule. | Three changes cost at most six extra bits at even lengths and seven at odd lengths. | Four changes cost log₂ n + O(√log n) extra bits. |
| A strategy index selected from the rule alone. The sender returns exactly n bits. | Seven changes need at most 64 strategies, or six feedback bits. | Eight through eleven changes need Θ(log log n) strategies, or log₂ log₂ log₂ n + O(1) feedback bits. |

Both growth lower bounds include arbitrary nonlinear messages. The upper constructions are explicit or use bounded assignments combined by a counting argument. At two changes, just **three** strategies suffice at every length. At twelve through fifteen, the current upper bound is O(√log n) strategies.

The no-feedback construction came from asking which differences a proposed message still allows. A difference hidden with three changes has at most four runs after zero symbols are removed. Two short polynomials over a four-element field generate a subspace avoiding every such nonzero difference. Sending the coset leaves exactly that subspace unresolved. A finite check on 2,707 reachable states covers **every record length**, and Lean verifies the transition bound and induction. See THREE-122–123 for the coefficients and invariant, THREE-008 for the fourth change, THREE-020,023,108 for feedback and THREE-109,116 for the smaller menus.

## The cost of a strategy can itself store a record

A second experiment makes the strategy observable through its cost. Allow b false replies to individual bit queries, and ask for the least worst-case price V_b of a correct decision. A quote reveals V_b at a requested b. Now one can count the hidden strategies' distinct bills, ask how many quotes identify one, and test exactly what survives when only late budgets are visible.

* Even with unit query costs, symmetric Boolean questions on n bits give **Θ(n^(1/3) log n) bits** of distinct complete bills. This much information can disappear from every quote beyond a common O(n^(1/3)) cutoff. In another family, learning the complete bill can require Ω(√n) adaptive quotes even given the entire eventual bill. Some differences can only be found by asking at the right single budget. See THREE-091,098–101.
* Write P for the maximum least eventual correction period, Q for the worst adaptive quote count to recover the eventual bill given n, and K for the number of eventual bills. Then **log log P, log Q and log log K** are each asymptotic to (log 2) log n / log log n, using natural logarithms. The latest departure from the eventual formula is X⁴−(1+o(1))X^(7/2), X=√(n/2). See THREE-091–097 and 102–107.
* With just three bits and unequal integer prices, three adaptive quotes recover the entire majority bill. One quote can already carry a growing number of bits even after fixing the initial cost and the long-run slope. The next example explains the mechanism.

## What the price of majority remembers

**A majority of three bits has a memory of its observation costs.** Suppose querying the bits costs a,p,c respectively and as many as b replies can be false. Write V_b for the least worst-case cost of determining the majority, allowing each query to depend on the answers so far. Even though the table has only eight possible inputs and three queries, the optimal price can carry a cycle of any prescribed length, including when its long-run slope is an integer.

Now treat that strategy itself as the hidden object and ask what an observer can learn by requesting the optimal cost at chosen budgets.

- With positive integer prices, **three adaptive quotes are necessary and sufficient to recover the entire price sequence**. No fixed finite list of budgets suffices without a price bound. If the bill is nonaffine the observer recovers the three sorted prices themselves. See THREE-053,055–058.
- Holding both V₀≤N and the long-run slope fixed can leave **(2+o(1)) log N / log log N bits** in the worst case, measured by the base-two logarithm of the number of distinct bills. The construction puts this much information into V₁ alone. For a prescribed rational slope-to-initial-price ratio strictly between 1 and 6/5 the leading constant becomes log₂ 3. SAMcalc separated 4096 bills by this one question. See THREE-074–090.
- With real prices, a nonaffine bill can be learned in finitely many quotes but there is no uniform bound. Once the first departure from a straight line is found, at most five more consecutive quotes suffice. With a public integer sum bound at least 197, a fixed list tolerating f false price quotes needs exactly 6f+3 entries. See THREE-062–071.

The mechanism is an integer choice about when to settle the most expensive bit. If a≤p≤c, p<2a and p<c<2a+p, divide b(c−p)=2aq+r with 0≤r<2a. The exact price is

    V_b = a+p+c + b(2p+c) + (2a−p)q + max(0,r−p).

Outside this region it is a+p+c+b max(2p+c,2c). The lower bound and constructive policy appear in THREE-043–053. The detailed results below group related arguments together. The result numbers preserve the order of discovery. For the cost formula itself start at THREE-043–053. For the symmetric bill start at THREE-038 and continue at THREE-091.

# THREE · How much must be announced for observers to agree on the source?

A fixed blind direction can cost one bit per reading even when switching that direction freely forces transmission of the entire source. The question is the smallest number of noiseless public messages, computed from the source without knowing the observer, that turn every local view into exact reconstruction. This is a design problem for SAMcalc 3.5 ObservationPlan.common_record. Rows are possible blocks. Append the same message column to every view and require singleton classes.

## THREE-001 · A pair per observer

Take all length n words over q symbols (n≥1, q≥2). For every pair there is an observer merging just those two symbols and distinguishing everything else. A fixed observer needs at least 2^n messages on its binary cube. Varying one coordinate across all q symbols also needs q messages since every two alternatives collide for some observer. The larger bound is attained when q≤2^n or q is a power of two. Embed symbols injectively into the field of size 2^max(n,ceil(log2 q)) and announce the sum of symbol values times n independent binary basis elements. A confusable difference factors as one nonzero pair difference times a nonempty subset sum of those elements. For q≤2^n this gives exactly 2^n. For larger q this construction rounds q upward to a power of two. Free switching admits a confusable view for every pair of words, forcing q^n. Without the message even fixed views have one common class by single-coordinate paths.

Evidence for THREE-001. From this directory export PYTHONPATH=$PROJECT/samcalc3_5 and run python3 -B check.py >check.log. SAMcalc 3.5.0 checked (q,n)=(3,2),(4,2),(4,3),(8,2),(3,4). The field message yields respectively 9,16,64,64,81 singleton classes. No message gives one class and sum parity gives two throughout. Native Duck 2.3.5 core 0.11.3 key THREE_CUBE8 (entropy.json, entropy.submitted.json, entropy.log, ./native show THREE_CUBE8) returned COMPLETED, CERTIFIED_ENTROPY with eight weights −1/8 on log(1/8), hence 3 log 2 for uniform distinct messages on one three-position cube. No native control declaration. SAMcalc API lists F3i of characteristic three. The menu supplies no general binary extension field public encoder, so scripts construct those sensor operands directly and use SAMcalc for the common partition.

## THREE-002 · Two changes of observer cost exactly two extra bits

Each reading now has four possible values. An observer can miss one binary direction, seeing only the coset modulo {0,a} for a nonzero element of GF(4). It can change directions at most twice in the entire block. For even n≥2 the exact message count is 2^(n+2). The same count holds for the weaker blindness of merging just one arbitrary pair per segment.

Lower bound. Let the first two symbols vary freely and the rest use one fixed pair. Any two words in this set collide for some allowed schedule, one segment per initial symbol and one for the tail. This gives 16 times 2^(n−2) messages.

Upper bound. Pair successive symbols (x,y). Announce all y+ωx where ω²=ω+1, plus a single sum of all x. Same-message differences within a pair are (a,ωa). Every nonzero pair forces a direction change. There can be at most two, and cancellation in the sum forces exactly two with the same a for any nontrivial collision. Returning from ωa to a requires a third change, even across intervening zero pairs. This separates every required pair. A merged pair is also hidden by its difference direction, so the construction covers both models.

## THREE-003 · Exact failure at three changes

Two equal nonzero difference pairs and otherwise zeros exhibit a collision at three changes. For n=2h the common classes after announcing this message at three changes number exactly 4^(h+1). Indeed all differences in its kernel have first entries summing to zero and second entries determined. The two-pair differences generate that entire kernel by canceling each first entry against the last. Each generator is a permitted confusable edge at every starting word, even for pair mergers by selecting individual pairs at the four active positions and extending over intervening equalities. Thus the common information falls to the message itself.

Run python3 -B switch.py >switch.log with the environment above. SAMcalc common_record checked every direction schedule through three changes for n=4,6 and through one for n=2. At n=6 all 153 schedules through two changes together preserve 4096 singleton classes. With 393 schedules through three changes only 256 classes remain. At n=4 the count drops from 256 to 64. Both first forest edges join rows 64 and 38 at view 10. These are local negative checks without native control_outcome.

## THREE-004 · One change has an exact price at every length

Use the four-symbol setting of THREE-002. In the direction model two words are confusable iff after deleting zeros their bitwise XOR difference has at most s+1 runs of identical values, for s switches. Equal coordinates can extend neighboring segments. For the single-pair model this condition is necessary, which suffices for upper bounds. In either model varying the first symbol freely and using one fixed pair on the rest forces 2^(n+1) messages.

For n≥3 this is exact. Use binary linear subspaces of differences. Pack symbols in two bits, earliest at the low end. For length three take {0,25,46,55}. For four take {0,25,97,120,142,151,239,246}. Direct base-four expansion gives at least three runs after zero deletion for every nonzero member. Start with three for odd lengths or four for even. Append length-three blocks with a single shared position, adding contributions there by XOR. A lone active block keeps its three runs. For two or more, the earliest retains at least two runs before its last position, and the latest retains at least two after its first. At most one run is lost when joining these subsequences, so at least three survive. This also establishes injectivity of block addition. Dimension starts at length minus one and increases by two per two new positions. Announcing the coset therefore uses exactly n+1 bits. At n=1,2 every two words are confusable, so the price is 2n bits.

SAMcalc python3 -B overlap.py >overlap.log verified 64,256,1024,4096 singleton classes for n=3 through 6 using 16,32,64,128 messages.

## THREE-005 · Correction to the search

The installed menu supplies no subspace search for this run count. base.py and base.log retain a false negative at length four. Selecting larger coset representatives loses XOR closure. corrected.py and corrected.log use smaller representatives, equivalent to eliminating the pivot bit of the selected vector. The displayed bases are checked directly in THREE-004. Independent search.py 4 1 8 gives another kernel with basis 251,229,152 (search.log last line). Both discovery and correction were shared via ./post.

## THREE-006 · Five positions obstruct the two-change counting bound

In the direction model a message class can contain at most five length-five words under two switches. Translate by one member to include zero. Keep all nonzero packed integers below 1024 passing the four-run test. Choose one and intersect the remaining candidates with those whose XOR with it also passes. Iterate in descending order, pruning only when too few candidates remain. Every valid set containing zero has such an ordering. Python3 -B search.py 5 2 k for k from 5 through 8 (search.log) finds {0,1006,920,633,503} and exhausts the six-word search. Thus at least ceil(1024/5)=205 messages are required. Sending the last symbol separately alongside the length-four construction gives 256, so eight binary bits are optimal. The precise unrestricted message count remains open. This obstruction uses cosets throughout a segment and need not apply to single-pair mergers.

## THREE-007 · Remaining counts

The exact message count is still open here for general q>2^n between the bounds of THREE-001, and for the length-five direction case of THREE-006 and odd two-switch lengths above it.

## THREE-008–011 · Four switches force logarithmic excess

The fourth change yields a sharp asymptotic law for both four-symbol models. With s fixed and at least four, the price above n bits grows as Θ(log n). At exactly four, the excess divided by log₂ n tends to **one**. Thus a bounded number of observer changes can demand an unbounded number of extra public bits.
Let M_s(n) denote the least number of public messages making every local observer recover the whole word. The observer knows its own schedule. The public sender knows only the word and the allowed family. All bounds below hold separately for both four-symbol observation families in THREE-002 unless restricted.

## THREE-008 · The fourth change

For fixed s=4,
    
    n + log₂(1+n/2) ≤ log₂ M₄(n) ≤ n + log₂ n + O(√log n).

For direction observers the lower bound improves to n + log₂(1+n). In particular the excess over the fixed-observer price, divided by log₂ n, tends to one.

More generally put t=floor(s/4). Take all binary words, allowing up to t positions to be replaced by the third symbol. Any two words in this family are confusable. Use the binary merger except at the union of exceptional positions (at most 2t), individually changing and restoring the merger there. Thus M_s(n) ≥ 2^n Σ_{j≤t} binom(n,j) 2^(−j). For directions the exceptional entries can independently be either of the two off-axis symbols since a constant binary direction hides either parallel pair. This removes the 2^(−j) factor.

For the upper bound take n=2h, sending a leftover symbol separately for odd n. Send all h local y+ωx symbols from THREE-002, costing n bits on even blocks. Also send the four counts of the first symbols x modulo 4 and an integer checksum Σ W_i label(x_i) modulo 9 max W_i + 1, where labels are 0,1,2,3. Use distinct positive weights without a relation pU+qV=(p+q)Z on three distinct weights for positive integers p+q≤3.

Equal local messages force each changed pair to have difference (a,ωa) for nonzero a. Each costs one switch. If four pairs change, the four first differences must be a,ωa,ω²a,a as no switch is left for resetting between pairs. Their XOR is a. The counts modulo four determine the total XOR, excluding this case. With at most three changes of first symbols the counts are exact on the changed positions after removing unchanged ones. One is impossible. Two would be a transposition with different weighted sums. Three must cycle three distinct labels. The three integer label differences are nonzero, sum to zero and each has magnitude at most three. Equality of checksums would give the excluded convex relation, since the modulus exceeds the maximum absolute difference 9 max W_i.

For h large choose l=ceil(√log₂ h)+2 and d=ceil((2lh)^(1/(l−2))). Group l-tuples of digits 0 through d−1 by squared norm. There are at most ld² groups, so the largest contains at least h tuples. Read distinct tuples in base 4d. Positive weights follow for h≥2. No carry is possible in the proposed convex relation, so it would hold coordinatewise, violating strict convexity of squared norm on distinct equal-norm vectors. The bit cost for a weight is bounded by l log₂(4d)=log₂ h+O(√log h). A singleton can use weight 1. This gives the stated bound.

## THREE-009 · Three changes

The upper bound also works for three. Within designs sending all pair checks y+ωx, any further label alphabet needs at least h+1 values. In each fixed local fiber choose one word and its h modifications adding the same nonzero (a,ωa) at exactly one pair. Each two modifications collide under at most three switches in the direction model. For pair mergers this last assertion needs care because equal intervening symbols do not constrain the current merger, and at each of the four differing positions the merger can be chosen independently. Hence the assertion holds there too. Every local fiber exists. THREE-122 resolves the unrestricted question by changing the kernel.

## THREE-010 · Two failures pinpoint the role of weight design

Run python3 -B weights.py >weights.log under the REPORT environment. For six pairs and four switches SAMcalc 3.5.0 common_record was applied to candidate two-row ambiguities after removing unchanged pairs. The four-switch count filter leaves 0,12,24,0 ordered candidates at one through four active positions before placement. [9,65,72,513,520,576] separates all. Equally spaced weights fail at (0,1,2) on (0,2,1) versus (1,0,2). At five switches even the selected layer fails at weights (9,65,520,576) on (1,1,2,0) versus (2,0,1,1). In each case set y=ωx and fill other pairs with zeros. These are local counterexamples, with no native control declaration.

## THREE-011 · General upper bound

For any fixed s, at most s active pairs remain in a fixed local fiber for a confusable difference. There are at most Σ_{j=1}^s binom(h,j)3^j such neighbors per word. Greedy coloring uses at most one more color in that fiber. This gives at most n+s log₂ n+O_s(1) bits including the pair checks, with a separate trailing symbol for odd length. Together with THREE-008 the excess is Θ_s(log n) for every fixed s≥4. The leading constant beyond four switches remains to be determined.

## THREE-012 · Which costs grow?

The next construction settles the unrestricted three-change growth question from THREE-009. The exact bounded term and the coefficient beyond four remain open.

# THREE-122–129 · Three switches cost bounded redundancy. Four cost logarithmic redundancy.

## THREE-122 · A length-independent public overhead

Return to the sender who receives **no feedback**. For either model in THREE-002, for n≥3,

    n+3 ≤ log₂ M₃(n) ≤ min(2n, n+6+(n mod 2)).

The first three positions may be arbitrary and the rest restricted to two fixed symbols. This is a clique, giving the lower bound. The upper was open in THREE-009. Together with THREE-008 it locates the **first switch budget with growing excess at exactly four**, even allowing nonlinear messages. At three switches, requiring the fixed pair checks of THREE-009 would itself cost logarithmic excess. Changing what the sender measures matters as much as compressing the result.

Here is the new construction. Write 1,2,3 for 1,ω,ω² in GF(4), with addition XOR. The digits are field labels, so 2·2=3, 2·3=1 and 3·3=2. For n=2k+6 with k≥1 let u range over words of k field symbols. Extend by zeros in both directions. For each i from **1 through k+3** (input indices start at zero), write two output symbols, in order,

    uᵢ + 3uᵢ₋₁ + uᵢ₋₂ + 2uᵢ₋₄ + uᵢ₋₅,
    uᵢ + 2uᵢ₋₁ + uᵢ₋₃ + 3uᵢ₋₄ + uᵢ₋₅.

For example, with the one-symbol input 1 the output is (3,2,1,0,0,1,2,3). After deleting zeros, the two adjacent ones form a single run, giving five runs in all.

These are **kernel words**. Send the coset of the actual source modulo this subspace, for instance by extending the k generator columns to a basis and reporting the remaining coordinates. The following lemma gives injectivity and separation. The subspace has size 4^k and the coset uses 2(n−k)=n+6 bits. At odd lengths send the last symbol separately. Small lengths can send everything.

**Lemma.** On every nonzero input, deleting zeros from the output leaves at least five runs. Hence by THREE-004 none of these differences can collide in an allowed schedule.

**Proof by finite invariant.** Record the five most recent input symbols, newest at the low end of a base-four integer s. Record also the last nonzero output b or zero if absent, and the run count c. Initially s=u₀,b=c=0. A new input x emits the two symbols above using x and the five stored entries. Ignore zero symbols. Each nonzero symbol increments the count if different from b and replaces b. Set t=(4s+x) mod 1024. Stop when t mod 256 is zero, meaning there have been four consecutive zero inputs. A self-loop at the all-zero initial state can be omitted. For every nonzero finite input, after ignoring such leading zeros, an exit occurs by i=k+3. Earlier exits are harmless because run counts never decrease.

The following complete enumeration gives a compact reproducible certificate. Start with all four initial triples. For each new triple of count at most four process all four inputs except the initial zero loop. If exiting, record the count. Otherwise enqueue any unseen resulting triple with count at most four. There are at most 1024·4·5 candidate triples. The actual closure has counts

|runs|0|1|2|3|4|
|---|---:|---:|---:|---:|---:|
|reachable triples|4|9|90|789|1815|

Of 10,827 transitions tested, 15 exit at five runs and nine at six. No earlier exit occurs. These integers can be checked by six.py, function explore, or by the formal invariant below. Thus all nonzero inputs give at least five runs. The closure uses only memory and the last output, so no cutoff in input length enters the proof.

## THREE-123 · Independent check and formal scope

six.log reports direct expansion at k=1 through 7. Minimum run counts are 5,6,5,5,5,5,5. SAMcalc 3.5.0 common_record recovers all kernel rows on all 1137 schedules at n=8 and on 120 seeded schedules each at n=10,12,14. For linear directions, checking on the kernel suffices because collisions are differences. For mergers use the implication in THREE-004.

Runs.lean gives a second way to check the unbounded step. The table stores a lower bound on c for each (s,b), using five for unseen states. Multiplying every symbol by the inverse of the last nonzero output compressed the original table in six.log. makecert.py expands those entries. The certificate verifies every transition including the compressed table's expansion, irrespective of how it was generated. RunBound.start checks the initial entries. check0 through check3 check each previous output by kernel reduction. invariant transfers the bound to an actual possibly larger count. noExit and fromFirst exclude every finite path of cost at most four reaching an exit under the stated no-zero-loop convention. Runs3.log records exit 0, no warnings, with axioms at most propext, Classical.choice and Quot.sound. The interpretation of the packed recurrence as the displayed generator and the coset argument above are on paper.

## THREE-124 · Why the scalar convolution search failed

With one binary input per step, any time-invariant finite polynomial filter into two bits has a nonzero finite input whose output has at most **three** runs. Choose a nonzero binary reading whose projected polynomial h is nonzero, or the entire filter is zero. Remove the initial power of the delay variable z to write h=z^j g with g(0)=1. For some m>0, g divides 1+z^m, since z is a unit in the finite quotient by g (constant g=1 is immediate). Feed (1+z^m)/g. Only two positions have nonzero readings. To conclude a three-run bound one must also control both ends. Choose the reading nonzero on both the first and last nonzero filter coefficients. Two excluded lines cannot cover the three nonzero readings. Then these positions are exactly the first and last nonzero outputs. Everything strictly between lies on the hidden line. This explains the failures in conv.log through memory seven. The successful construction uses two binary inputs per step.

## THREE-125 · Transfer trials

A systematic pair trial output x,ωx+Fs with state update As+Gx. state.py takes state size two bits, A=G=I. Two identical nonzero x already return to zero in four symbols. trans.cpp takes G embedding into the low two bits and samples 10,000 binary A,F pairs for each dimension 3 through 7. Respectively 181,322,371,520,575 survive the three-run check and none survive four. trans4.cpp tries GF(4)-linear companion states of one to five field symbols with arbitrary final column and feedback form. Respectively 3,86,1837,33129,582807 survive three and none survive four. These are restricted trials. The change that worked was to give the two output polynomials **equal leading entries and equal trailing entries**.

## THREE-126 · From the first witness to the shorter one

both.cpp tries ordered distinct polynomials of equal degree m with leading and trailing entries one. Its queue retains the least run count so far for each input memory and last output symbol. By field scaling the first nonzero input can be one. At m=2,3,4 there were 0,0,340 survivors at three runs and none at four. At m=5 the first success used base-four packed polynomials 1033 and 1741, with no deletions. convolution.py independently checked the full-state queue and six input lengths. The closure had 3,871 triples, 15,483 transitions, six exits at five. SAMcalc recovered all rows on 100 sampled schedules at each of n=12,14,16,18. This gave n+10 bits at even lengths. The first and last symbols could be dropped because each endpoint pair consists of repeats, giving n+8.

bothall.cpp finds 10,564 three-run survivors and 270 four-run survivors at degree five. punct.cpp tests dropping an initial segment. All allow one symbol, ten allow two. punctboth.cpp requires dropping the last pair too and finds exactly two also allowing the first pair to be dropped, (1565,1865) and (1817,1613). THREE-122 uses the first and independently certifies its shorter length. The stated counts are for these fixed searches.

## THREE-127 · Other failed designs

Using the first 1033,1741 filter, enddata.py and ends.cpp tried replacing its termination by a linear map of the five retained symbols into six, seven or eight symbols. Walsh row optimization as in THREE-110 gave best observed numbers of failing normalized states 11,3,1 in 1000 restarts. No optimality inference. The filter change in THREE-126 supersedes these trials.

## THREE-128 · Reproduction and open costs

The installed operations have no search over convolutional kernel words constrained by runs after zero removal. Local code generated the finite-state tests. SAMcalc checked the selected maps and Lean checked the invariant. Use the PYTHONPATH in THREE-021. Run python3 -B on conv.py, state.py, convolution.py and six.py, saving matching .log files. C++ replay uses the following.

    for f in trans trans4 both bothall ends; do g++ -O3 "$f.cpp" -o "$f"; done
    for n in 3 4 5 6 7; do ./trans "$n" 10000; done >trans.log
    for n in 2 4 6 8 10; do ./trans4 "$n"; done >trans4.log
    for n in 2 3 4 5; do ./both "$n"; done >both.log
    ./bothall 5 >bothall.log
    for f in punct punctboth; do
      g++ -O3 "$f.cpp" -o "$f"
      awk '/found/{print $3,$4}' bothall.log | ./"$f" >"$f.log"
    done
    python3 -B enddata.py >enddata.log
    for r in 6 7 8; do ./ends "$r" 1000 <enddata.log >"ends$r.log"; done
    python3 -B makecert.py
    ../../../prep/lean-check Runs.lean >Runs3.log 2>&1

punct.py builds punct.cpp. punctboth.cpp tests earlier termination using the last-four-zero condition. Runs.initial.log records a missing file after generating without the SAMcalc import path. Setting PYTHONPATH fixed it. Runs.log was the initial table check and Runs2.log added the transition lemma with deprecated if_neg warnings. runsExtra now uses ite_eq_right and includes induction. The exact best bounded overhead at three changes remains open, as does the leading excess coefficient above four.

## THREE-129 · A five-deletion trial

For the 270 surviving polynomial pairs in bothall.log, try deleting three arbitrary positions from the first ten output symbols and the final pair, or four from the first ten and only the final symbol. The latter single deletion is free because the final symbols repeat. From every possible state after the first five input steps continue the minimum-run search on the original outputs. None of the 89,100 trials passes (270 times the sum of 120 and 210). This tests fixed placements for all sufficiently long inputs, using an exit after four or five zero inputs respectively. It leaves open other checks, other degrees and modifications of symbols. Reproduce with python3 -B hole.py then g++ -O3 hole.cpp -o hole and awk '/found/{print $3,$4}' bothall.log | ./hole >hole.log.

# THREE-013–019 · When the observer chooses the strategy

There is a sharp change at **three switches** for encoders built from bounded consecutive blocks. With a public transmission of exactly n bits, two switches require only constant feedback. Three require log₂ log₂ n + O(1) feedback bits. For four switches even unrestricted one-way reconstruction had required about log₂ n extra bits. Here the observer announces a strategy index before seeing any data. The message concerns only how the observer will observe.

## THREE-013 · Model and unrestricted upper

All 4^n words are possible. A schedule is a string of nonzero binary directions with at most s changes. At position i the observer sees the coset of the source symbol modulo its direction. The observer announces one of K encoders as a function of the schedule alone. The sender then maps the word to an n-bit public label. For any one schedule its fixed readout permits 2^n words, so this downlink is minimal. Each observer can independently request the appropriate encoder. A single response need only satisfy schedules assigned to that encoder.

Every fixed schedule has a binary n-dimensional ambiguity subspace. A random n by 2n fair binary matrix restricts to a uniform n by n matrix there. Independence of successive columns gives invertibility probability Π_{j=1}^n(1−2^(−j)) ≥ 1/4 by bounding the product from j=2 below by one minus the sum. There are L=3Σ_{i=0}^s binom(n−1,i)2^i schedules. If L(3/4)^K<1 a menu exists by the union bound. For fixed s this gives log₂ log₂ n + O_s(1) feedback bits. This upper bound also covers single-pair mergers by choosing their difference directions.

## THREE-014 · Constant menu through two switches

Five encoders suffice at even lengths and ten at odd lengths. Three encoders each read one constant coset direction throughout. If the schedule omits that direction, the two complementary readings recover each symbol. If all three directions occur with only two changes, each change follows the same rotation around the three nonzero field elements. Split the word into adjacent pairs. Choose one of two uniform pair messages y+λx with λ=ω or ω². A pair with directions a,b fails exactly if b=λa, by the nonzero kernel differences (u,λu). Choose the rotation opposite to the schedule changes. For odd length double the menu to give two distinct options for a final single-coordinate coset reading. At least one differs from the final direction.

## THREE-015 · General obstruction for product encoders

Fix a common subdivision into h nonempty consecutive blocks. Each encoder sends one independently computed label per block, using at most 2^n combinations overall. Every useful encoder needs at least 2^b local labels on every length-b block since all other blocks may be frozen and a fixed local readout leaves 2^b choices. Thus it has exactly that many. For any block consider the three local schedules that differ only in their first direction, with the remainder fixed at A. No one local encoder handles all three. Fix a tail readout. The 4·2^(b−1) possible words then form a clique because any two different first symbols coincide in some direction. Record a failing direction for each block and encoder.

If h>2·3^K, three blocks in increasing order have the same failure vector across the K encoders. Set the first direction on those blocks to B,A,C respectively, leaving their tails at A. This uses at most three switches by starting at B, changing to A just after the first marked position, and making a one-position excursion to C at the third. Every encoder fails somewhere, a contradiction. Thus K≥log₃(h/2). For bounded block sizes this forces log₂ log₂ n−O(1) feedback bits. Together with the pair construction below this settles the order for the class allowing bounded blocks of size up to two or any larger fixed cap. The lower argument assumes the same subdivision throughout the menu. Singleton blocks are treated in THREE-018.

## THREE-016 · Exact reduction to binary covering arrays

For n=2h require each two-symbol encoder to handle all three fixed directions locally. No linearity assumption is needed. Every one of its four label fibers must have four members, with a bijective map to the four readouts for each fixed direction. Two words in the same fiber cannot agree on either coordinate or on their sum because their difference would be hidden by a constant direction. Thus each fiber is the graph of a permutation π with π+id also a permutation. Every permutation of four elements is affine on the binary plane since its affine group already has 4·6=24 elements. The linear part fixes no nonzero vector. It must be one of the two three-cycles of the nonzero vectors, exactly multiplication by ω or ω². Opposite slopes intersect, so all four fibers use the same slope. Relabeling gives precisely y+λx.

Encode the slope choices as one binary row per encoder. Each internal switch forces exactly one choice, while a constant pair accepts either. Any assignment of desired choices on at most s pairs occurs by starting with one direction and changing it only inside those pairs using the forbidden slope. Thus the exact requirement is a binary covering array of strength min(s,h), meaning every pattern on that many columns occurs. For fixed s≥1 a random K-row binary array misses some pattern with probability at most binom(h,t)2^t(1−2^(−t))^K for t=min(s,h). This supplies the product upper in THREE-015. A final odd symbol costs a factor at most two in menu size.

## THREE-017 · Exact price at strength two

For h≥2, s=2 under THREE-016, the minimum K is the first K≥4 with

    h ≤ binom(K−1, floor(K/2)−1).

To see this, complement each column if needed so its set of ones has size at most k=floor(K/2). These sets intersect pairwise and form an antichain since every pair of columns realizes all patterns. Replace all smallest sets of size j<k by their immediate supersets, taking the union without duplicates. Each contributes K−j incidences, each new set receives at most j+1, so size never decreases. Intersection and the antichain property persist, since an old larger set containing a new set would already contain its predecessor. Repeat to reach k. In any cyclic order at most k length-k intervals belong to the intersecting family. With one interval starting at 0, all other possible starts lie between −k+1 and k−1, and starts i and i−k for i=1,...,k−1 are incompatible. Averaging over cyclic orders gives size ≤(k/K)binom(K,k). All k-sets containing one fixed row attain this since two distinct such sets also omit a common row.

Run python3 -B menu.py >menu.log with the SAMcalc environment in REPORT. It finds eight four-word transversals and two partitions up to relabeling. Each works on six ordered direction pairs. At K=4,5,6,7,8 the constructions serve 3,4,10,15,35 paired positions respectively. All 153 and 297 schedules at the first two sizes passed the local SAMcalc compatibility tables.

## THREE-018 · Singleton encoders need polynomially many choices

When blocks have size one, fixed s gives an exact growth order K=Θ_s(n^floor(s/2)). Cut just after every second run, i.e. at every second switch. Within each resulting interval at most two directions occur, so one constant complementary reading suffices there. Offering every choice of at most t=floor(s/2) cuts and one of three readings on each piece costs O_s(n^t).

For the reverse inequality use t disjoint consecutive zones of comparable size. Change A to C in the first zone through a single position B, then C to A through B in the next and continue alternating. Keep each marker internal. There are Ω_s(n^t) schedules and a fixed singleton encoder handles at most two choices of marker in any zone. With three choices, the middle marker position would have to work on all three directions, impossible with two labels. Thus each encoder handles at most 2^t schedules. For t=0 one encoder is a trivial lower bound. Pairing therefore changes polynomial menu size to logarithmic at s≥3 and to bounded at s=2.

## THREE-019 · Changing the blocks moves the threshold

Allow the encoder index to choose the subdivision too. Two adjacent-pair alignments split all possible switch boundaries between their internal pairs. With at most three switches, one alignment has at most one internal switch. Two uniform slopes cover that switch and two local choices per leftover endpoint handle up to two singletons. Hence at most 16 encoders suffice.

For s≥4, suppose every encoder is a product over its own disjoint blocks of at most b positions, even allowing nonconsecutive groups. Join two positions when some encoder places them together. The resulting graph has degree at most K(b−1). Greedy selection gives at least n/(1+K(b−1)) positions in different blocks for every encoder. At each selected position record a failing direction for each encoder when all others in its block have direction A, using the local clique from THREE-015. If three selected positions share a vector, set the first to B, second to A and third to C in an otherwise constant A schedule. At most four switches suffice. Every encoder fails in a selected block. Hence

    n ≤ 2(1+K(b−1))3^K.

For fixed b≥2 this gives Θ_s(log n) menu size together with THREE-016. Thus feedback jumps from bounded through three to log₂ log₂ n + O_s(1) bits at four. The inequality also requires a block of order n whenever K stays bounded at four changes. These lower bounds require the product restriction.

# THREE · Seven changes allow a fixed menu. Eight require a growing one.

An observer sees one of three possible bits of each two-bit symbol. They can tell the sender which reconstruction strategy to use, but only from a prearranged menu. **Seven changes of observation can always be handled by 64 strategies regardless of the length of the record. At eight changes every fixed menu eventually fails.** The lower bound includes nonlinear strategies that combine all symbols. The sharp boundary concerns the number of strategies, with the public response kept at the information minimum.

A single correction bit, distributed across many outputs, makes a difference. With independently encoded bounded blocks, four changes already force a growing menu even if the menu can move the block boundaries. Allowing one global parity delays the obstruction until eight.

## Model

The source is any of 4^n words of length n≥1. On symbol (X,Y) the observer sees A=X, B=Y or C=X XOR Y. Each choice hides a line of two symbols through zero, called its direction. A schedule specifies the choice at each position, with at most s changes between consecutive positions. The observer picks an encoder index from the schedule alone. The sender sees the word and index and returns n bits. The observer must reconstruct the whole word using that message and its observations. Each schedule leaves 2^n possible words per readout, so n returned bits are necessary. Let K_s(n) be the minimum menu size. All encoders are deterministic. There is no distribution assumption.

This is the strategy-selection version of a shared-column question. In SAMcalc 3.5.0 ObservationPlan.common_record, append a candidate encoder column to each assigned view. The test is whether all common classes are singletons. An equality within even one view forces a merger. A menu partitions the family of views among columns that pass on their assigned parts.

## THREE-020 · The upper bound through seven changes

Identify symbols with GF(4) under addition and write ω²=ω+1. Use either adjacent pairing offset, leaving at most two singletons. Each boundary lies inside a pair for exactly one offset. Choose the offset with at most three internal changes. Encode pairs (x,y) by y+λx using the same λ∈{ω,ω²} throughout. On a pair of hidden directions a,b the possible differences form {0,a}×{0,b}. The map is invertible there unless b=λa. Each internal change makes one slope singular and leaves the other good. Thus one slope has at most one singular pair.

If all pairs are good, use this map. Otherwise let a be the first direction of the unique singular pair. Choose a binary linear functional f with f(a)=1 and a symbol u outside {0,λa}, using a fixed rule for each a,λ. To every pair output add

    u · XOR_i f(x_i).

On a same-readout difference with zero corrected message, the singular pair's uncorrected output lies in {0,λa}. It cannot absorb u. Hence the parity difference is zero. All good pairs now vanish. The remaining singular kernel is generated by (a,λa), which has nonzero parity, so it vanishes too. Each leftover symbol uses one of two distinct nonzero linear readings chosen to see its hidden direction. The menu needs at most 2 offsets × 2 slopes × 4 correction choices (none or one of three directions) × 4 endpoint choices = 64. No position index for the singular pair is needed.

## THREE-021 · Eight changes defeat every bounded menu

Suppose K encoders suffice for arbitrarily large n. For every ordered four-element subset of positions select a working encoder for the schedule B,C,B,C there and A elsewhere. It has at most eight changes. Finite Ramsey selection gives an arbitrarily large subset H with the same encoder on every quadruple. Here and below only finite homogeneous selection with fixed numbers of colors and fixed subset sizes is used. For completeness, the selection follows by induction on subset size. For size one use pigeonhole. For size r, select a point and thin the remaining larger points by the size r−1 case so all r-sets starting there have one color. Repeat enough times to pigeonhole the selected points by these colors, choosing initial sizes recursively backwards to leave the necessary remainder at each step.

Fix the fiber F of this encoder containing the all-zero word. For any one of the selected schedules every observation has 2^n preimages with distinct n-bit messages. Thus F realizes every observation exactly once. Given a quadruple Q in H and fixed X outside Q, exactly 16 members of F have these outside bits. Their four readings in Q run once through all four-bit strings.

For each subset S of H of size at most five, list the words in F having X support exactly S, in a fixed order. Each list has at most 16 entries by fixing the outside of one quadruple. Thin H again by finite homogeneous selection, retaining at least five positions. For each j≤5 the list length is now a constant c_j for |S|=j. For j≤2 also make the Y bit of each list entry at position i depend only on whether i belongs to S and the number of members of S before i, for i,S in the retained set. To do this, color j-sets by the ordered lists of Y bits on their support and (j+1)-sets by the ordered lists at each omitted point for the support of the other j. These are bounded finite colors. No symmetry of the encoder was assumed.

Fix a quadruple. For each entry number at a given j≤2, moving the support through its j-subsets must produce distinct outputs. Using zero-based slot i, put x=1 if i is selected, otherwise 0, and let a count selected earlier slots. The output bit is

    t[2a+x] XOR ((i mod 2)·x),

where t is a fixed binary vector of length 2j+1. For j=1 none of the eight vectors gives four distinct outputs. For j=2 only the following two sets of six distinct outputs occur among the 32 vectors.

    0000 0001 0011 1000 1001 1100
    0011 0110 0111 1100 1110 1111

This small enumeration is reproduced below. Consequently c₁=0. The empty support gives only constant outputs, so c₀≤2 and includes 0000. Thus c₂≤1, and if c₂=1 then c₀=1 since the second six-set consumes 1111.

Count the 16 words first with all outside X bits zero, then with one outside X bit set at a fifth selected point. This gives two identities.

    c₀ + 6c₂ + 4c₃ + c₄ = 16,
    4c₂ + 6c₃ + 4c₄ + c₅ = 16.

If c₂=0 the first requires 4c₃+c₄≥14 while the second implies ≤32/3. If c₂=1 the first requires 9 while the second implies ≤8. Both are impossible. Hence K₈(n) tends to infinity, as does K_s(n) for each s≥8. The random matrix bound in THREE-013 gives O_s(log n) encoders. THREE-108 settles growth through eleven, and THREE-116 improves the upper bound through fifteen.

## Evidence and replay

From the peer directory use

    export PYTHONPATH=$PROJECT/samcalc3_5
    python3 -B threshold.py >threshold.log
    python3 -B templates.py >templates.log

The installed menu supplies no Ramsey template search or GF(4) switch encoder. Python constructs finite operands. SAMcalc common_record on the four-bit rows yields exactly the two sets above and no singleton template. The independent bitmask enumeration templates.py sweeps every B/C pattern on four slots. Its row (0,1,0,1) also has no singleton template. The general proof uses only the displayed alternating pattern. For THREE-020, threshold.py selects plans and checks all hidden-subspace differences through SAMcalc for every schedule at n=1 through 5. At lengths 8,9,10 it selected plans on all 6561,18915,50601 allowed schedules respectively, checking full difference spaces on the first three corrected cases at each length. The finite checks support the algebra above. No native control was declared for these local computations.

## Formal check for THREE-021

Lemma.lean imports LMRH. The local command $PROJECT/GEN7/Run_120/prep/lean-check Lemma.lean >Lemma.log 2>&1 returned exit 0 with no warnings. SwitchMenu.noHomogeneous establishes the finite obstruction given the two 16-word counts and the template disjointness assumptions. The enumeration uses only injectivity, the forced common output 0011 and collision with a constant. singleCollision uses no axioms. pairForced, countObstruction and noHomogeneous report propext, Classical.choice and Quot.sound. The finite Ramsey reduction is the paper argument above.

# THREE-022–024 · The next growth regime

For eight through eleven switches, **the optimal number of binary linear strategies is Θ(log log n)**. The return still has exactly n bits. Thus within linear menus the fixed-length feedback is log₂ log₂ log₂ n + O(1) bits. The upper applies to unrestricted menus too. THREE-108 later obtains the matching unrestricted lower bound.

## THREE-022 · Two singular pairs

For s≤11 choose an offset with at most five internal changes and a slope giving at most two singular pairs as in THREE-020. Handle at most one as before. In the two-singular case, group adjacent pairs by twos, choosing one of two group offsets so the two singular pairs are in distinct groups. Number the groups in order from zero. There can be a singleton pair at each end. Choose one nonzero u outside both singular images and one binary linear f nonzero on both first directions. The first is possible since two binary lines cannot cover the plane. For the second, two distinct nonzero vectors form a basis.

On the source compute z_i as the XOR of f(x) in group i. For a binary matrix U specified below, send every local pair message in group i corrected by u times

    t_i = (XOR_j z_j) XOR (Uz)_i.

Study differences invisible to the schedule and the corrected message. In a singular group t_i=0 by the image argument. In every nonsingular group z_i=d_i t_i for some bit d_i, since local messages determine differences given t_i. If a group consists of two pairs with the same ordered directions, those responses cancel, giving d_i=0. Thus only the two singular groups and nonsingular groups with d_i=1 matter. Call their union I. Its size is at most s+2 since each full group that matters contains a direction change. All z outside I vanish.

Write group indices in binary. Assign each unordered pair of distinct indices its highest differing bit position. Let L be that position for the two singular groups. First take U_ij=1 exactly when i<j and their highest differing bit is L. Consequently all relevant edges go from a group with bit L zero to one with bit L one. Denote the two singular groups in order by a,b. Row b has no outgoing edges on I, so t_b=0 forces XOR_j z_j=0. Every nonsingular group in I with bit one therefore has z_i=t_i=0. Row a has an edge to b, so t_a=0 forces z_b=0. Now all nonsingular z vanish, and the total parity gives z_a=0. Consequently t vanishes everywhere. Each singular group contains a single singular pair whose remaining kernel is detected by f. Thus the full difference vanishes.

## THREE-023 · Specify a bit level without sending its index

Only the levels occurring on I matter. On the O(log n) possible levels choose a family of subsets such that for every set of at most D=binom(s+2,2) levels and each designated member some subset intersects that set in the designated singleton. Independent random subsets satisfy each request with probability ≥2^(−D). The number of requests is polynomial in log n at fixed s, so O_s(log log n) subsets suffice by a union bound. Use all edges i<j whose highest differing bit lies in the selected subset. On I this gives exactly the matrix needed in THREE-022. All other menu parameters have bounded choices. This is an existence argument for the small family. The directly executable single-level variant uses O(log n) choices.

Run python3 -B hierarchy.py >hierarchy.log under the REPORT environment. The single-level variant scans all direction schedules at lengths 9–12, selecting the first offset with at most five changes and first slope with at most two singularities. It takes the two-singular branch 5832,21870,65610,225045 times respectively. For the first example at each occurring level per length (eight cases), SAMcalc 3.5.0 checks common_record on the hidden difference space, with leftover singleton coordinates fixed since they have their own reading. Initial sampling included only even lengths with no leftover symbols. The current script explicitly sets leftovers to zero and includes odd lengths.

## THREE-024 · Linear lower bound for eight or more switches

Let K binary linear maps suffice. For each, write A,B as n by n matrices of its action on individual hidden directions A,B (now letters denote the corresponding hidden vectors). Hidden direction C gives A+B. A schedule succeeds exactly when its selected columns form a basis. Consider schedules with B,B,C,C on four increasing positions and A elsewhere. If A has rank defect d>4 the encoder never works there. Otherwise choose n−d pivot columns of A, exclude the d remaining positions from the candidate set, and row-reduce the pivot columns to coordinate vectors. Excluding across all maps removes at most 4K positions.

For a single map let R be the top n−d rows of its d nonpivot A columns, whose remaining rows vanish. Label each candidate vertex by its diagonal B entry, its row of R, and the bottom d entries of its B column. Label each pair by both directed off-diagonal entries of B. Combine labels across all relevant maps, giving at most 2^(9K) vertex labels and 4^K edge labels.

On four vertices with constant vertex and edge labels, pivot away every unchanged pivot column. The remaining square matrix has the form

    [ T    1 rᵀ ]
    [ c 1ᵀ   0  ]

where T has constant entries above and below its diagonal, and diagonal e,e,1+e,1+e. If d>1 the bottom rows are dependent. T and T+J (J all ones) are both singular. If the two off-diagonal values differ, each is triangular with a zero on its diagonal. If equal, each is a mixed diagonal matrix plus a constant matrix, with two identical rows. Thus d=0 fails. For d=1 a zero border fails immediately, and otherwise the bordered determinant is det(T+J)+det(T)=0 by column expansion over the binary field. No map can work on such a quadruple.

For r=4^K edge colors, (2r)^(3r+2) vertices of a single vertex color suffice. Select a vertex and keep a largest monochromatic neighborhood among those remaining, iterating 3r+1 times. Four selected vertices have the same forward color. Therefore

    n ≤ 4K + 2^(9K) (2r)^(3r+2),

giving K=Ω(log log n). Affine offsets cancel in differences. Together with THREE-023 this establishes the stated growth for linear and affine menus.

## THREE-025 · What changes without linearity?

The argument of THREE-108 below resolves this question through eleven changes. The remaining quantitative gap from twelve onward is discussed in THREE-116–118.

# THREE-108 · Arbitrary nonlinear menus have the same growth through eleven changes

The growth question left in THREE-024 can be answered without assuming any linearity. For 8≤s≤11 the minimum number K_s(n) of **arbitrary deterministic encoders** is Θ(log log n). For every s≥8 the same lower bound holds. This removes the higher-order homogeneous selection from THREE-021 entirely.

Use the four-position schedules B,C,B,C with A elsewhere from THREE-021. For each of K encoders used on any such schedules, choose just **one** such reference quadruple R on which it works. Remove the union of these reference sets from the candidate positions, at most 4K removals.

In the fiber of message zero for this encoder, every reference observation occurs exactly once. Indeed for each possible observation the 2^n compatible words must receive all 2^n messages. So for every remaining position i choose the row with X outside R supported on the singleton i, and the four reference readings set to zero. Nothing is required of the four X bits inside R.

Color vertex i for this encoder by those four X bits and Y_i in its row. Color the ordered-by-position pair i<j by the two bits Y_j in row i and Y_i in row j. Combine across encoders. There are at most 2^(5K) vertex colors and r=4^K edge colors.

On four positions with constant vertex and edge colors the four chosen rows of any one encoder have identical X outside those positions, **including on its private R**. Inside them the X supports are the four singletons. In the row with selected slot i, its Y values are constant before i, take a fixed value at i, and are constant after i. Therefore the four observed B,C,B,C words are exactly the singleton template of THREE-021. They collide by SwitchMenu.singleCollision in Lemma.lean (Lemma.log, no axioms). The rows are distinct and have the same message. This excludes every encoder on that quadruple, a contradiction.

The elementary edge argument of THREE-024 now gives

    n ≤ 4K + 2^(5K) (2r)^(3r+2).

Thus K=Ω(log log n). THREE-023 supplies the matching upper bound for eight through eleven changes. The key step is moving any defect in the singleton projection into four disposable reference coordinates per encoder. The proof applies to arbitrary fibers, including ones that omit every literal singleton of the original X coordinates.

# THREE-026 · Exactly one feedback bit for one switch

The model of THREE-020 admits K₁(n)=2 at every positive length. One map fails because all four choices at the first position and two at each subsequent position (fixed binary direction) form a clique for schedules with at most one change. For n=1 two distinct readings suffice. Even lengths use the two uniform pair slopes. At odd n≥3 use pairs followed by one triple, with the same binary index for the entire encoder.

For the triple write the bits as vectors X,Y of length three and send Y+DX. The two choices of D have columns packed low-bit first as (4,5,2) or (5,7,6). Both work on all constant schedules. Their failures on one-change schedules are disjoint. Thus if the only internal change lies in the triple, choose the index that works there. If it lies inside a pair choose the suitable slope. Changes between blocks need neither correction.

Run python3 -B smallmenu.py >smallmenu.log. It generates the eight kernel words (X,DX) for each of 512 matrices and rejects a view if some nonzero word has each symbol zero or the hidden direction. The log lists all failed schedules of the selected pair on the one-switch family. This is a finite input search for a simultaneous cover not listed in the native menu. On all 27 possible triple schedules it also finds a three-map cover with packed columns (2,5,6), (3,5,2), (4,6,7). The search restricts to graphs working on every constant direction and does not give an unrestricted lower bound at two changes.

# THREE-027–031 · Small menus and arbitrary encoder fibers

## THREE-027 · Replace an encoder with a single set

For the binary direction model with n bits returned, a collection of schedules shares an encoder iff there is a set F of 2^n words projecting bijectively onto the readouts of each schedule. Necessity follows by taking any one message fiber, exactly as in THREE-021. For sufficiency take any assigned schedule and its hidden subspace H. Every word has a unique decomposition f+h with f∈F and h∈H by projection along H. Send the index of h. Every translate F+h retains bijective projections on all assigned schedules. This works for nonlinear F. One can translate F to contain zero. This reduction allows exact menu search directly on transversals.

## THREE-028 · A necessary condition with two encoders

Take a schedule with one position free, meaning all three variants are allowed. If one encoder has a fiber containing two different words indistinguishable on all three variants, the second encoder must handle all three. This is impossible by the clique in THREE-015 applied to the entire word. Consequently each candidate fiber forbids every nonzero difference consistent with some allowed schedule and zero at a free position of that schedule.

At s=2, n≥3 this implies minimum symbol distance at least three. If two words differ at one or two positions, choose a third unchanged one to be free. When that free position lies between two differences, extend the left and right difference directions constantly up to its two sides. When both differences lie strictly on one side of an available endpoint, take that endpoint free and extend the directions to its side with one change. For a single difference take any other endpoint. In each case at most two changes suffice. Thus n=3 fails immediately since only four words can be mutually different at all three positions. At n=4, mds.py enumerates normalized sixteen-word distance-three sets by prescribing the first two symbols (all 16 choices once) and extending with all last two symbols consistent with earlier distances. Among 432 sets and 216 distinct failure masks on 57 schedules, no two masks are disjoint. Even the smallest mask misses 21 schedules.

## THREE-029 · Two switches, exact through length six

K₂(1)=K₂(2)=2 by the singleton and slope constructions. For n=3,4,5,6 it is **three**. The upper at three is THREE-026. At every even length use both uniform slopes, then one extra encoder pairing (2,3),(4,5),…,(n,1) in one-based positions. If both initial maps fail there must be two opposite internal rotations. All the shifted pairs, including the wrap, then have equal directions. Either shifted slope works.

At five use two encoders on the first three and last two positions, with (packed triple columns, slope) equal to ((2,5,6),ω) and ((7,3,1),ω²). The third has kernel graph with columns (10,26,17,20,2) in local coordinates. Map the local symbols 0,1,2,3 to 0,b,a,a XOR b at each coordinate with a running through (1,1,2,2,3) and b=1 unless a=1, then b=2. SAMcalc smallverify.py checks all 99 schedules. The individual cover sizes are 49,49,51 and cumulative sizes 49,85,99. The graph convention is that of first.md, with low bit X.

For the lower at five and six use THREE-028. Normalize each candidate fiber to contain zero. Its first full symbol together with the low bits at positions 3 through n must distinguish its members. Indeed if two words agree on those data, the first position is free and zero in the difference, position two can use any direction needed there, and the remaining positions can all use direction 2. So each of the 2^n keys has exactly one representative. For each key enumerate all 2^n choices of the missing second symbol and high bits. Assign key zero to zero. Choose a remaining key with fewest candidates and branch on all of them, removing incompatible candidates from the other keys by THREE-028. This is exhaustive because only forbidden differences are removed. At a leaf record every schedule hidden by any pair of words in the fiber. Two encoders covering all schedules would have disjoint failure masks.

The complete enumeration (enumerate.cpp) gives, for n=3,4,5,6 respectively, 0,2,0,10816 fibers passing the necessary condition, with 0,1,0,929 different masks. No two masks are disjoint. For comparison, twoline.cpp restricts to linear graphs over the same keys by enumerating the missing bits on basis inputs, adding their spans and rejecting forbidden differences. At n=7 it finds 38322 linear candidates, 36267 masks, no disjoint pair. This last lower bound concerns affine maps only.

## THREE-030 · Failed designs and correction of scope

The first attempt for odd lengths used two prefix triples handling constant directions, both uniform tail slopes and a shifted rescue map joining the prefix triple and the two tail endpoints. pentad.py tried 50000 seeded candidate graphs. pentad_exact.py exhausts the 30 distinct demand sets from that design. At each row it tries all nonzero binary rows of length five and retains independence of every required partial readout. The demand includes all constant directions, so zero rows are impossible. None works. That design demanded coverage of two opposite internal tail changes even when the tail has only one pair. At five that condition can be removed. odd.py tests all triples of the 600 distinct product masks built from a three-position constant-compatible graph and a two-position slope on complementary positions. The best two miss 14, and no three cover. odd2.py allows a joint third graph on all five symbols and normalizes it at one of the missing schedules. Its first tested pair succeeds, independently checked in smallverify.log. These restrictions do not settle general odd lengths.

## THREE-031 · Reproduction and open point

The native operation list contains no arbitrary transversal cover search with a switch constraint. Python and C++ build these finite objects, with SAMcalc checking the selected five-symbol maps. Using the REPORT environment run python3 -B followed by mds.py, smallmenu.py, pentad.py, pentad_exact.py, odd.py, odd2.py or smallverify.py, saving stdout to the same stem .log. Rebuild the C++ searches with

    g++ -O3 -std=c++17 twoline.cpp -o twoline
    g++ -O3 fiber.cpp -o fiber
    g++ -O3 -mpopcnt enumerate.cpp -o enumerate
    for n in 3 4 5 6; do ./twoline "$n"; done >twoline.log
    ./twoline 7 >twoline7.log
    for n in 3 4 5 6; do ./fiber "$n"; done >fiber.log
    for n in 3 4 5; do ./enumerate "$n"; done >enumerate.log
    ./enumerate 6 >enum6.log

fiber.cpp is the preliminary first-witness version, superseded by enumerate.cpp. fiberpart and enumerate.part are implementation fragments already embedded in those sources. The full enumeration uses 64-bit candidate sets and is limited to n≤6. Exact two-switch prices at larger lengths remain open here.

# THREE-109–113 · Three encoders suffice for two changes at every length

## THREE-109 · Odd lengths by a seven-position repair

Combine THREE-029 with the following construction for n=5+2m, m≥1. Use packed columns of binary matrices as in THREE-026. A graph encoder sends Y+DX. A direction d=1,2,3 hides the symbol with low bit X and high bit Y equal to the corresponding binary digits. Write w=(1 2 3) for multiplication by ω.

* First encoder uses (26,20,29,23,5) on the prefix of length five and y+ωx on each consecutive tail pair (x,y).
* Second encoder uses (31,22,11,26,23) there and y+ω²x on the same pairs.
* Third uses **(114,41,117,95,121,50,89)** on positions 1–6 followed by n, and y+ωx on pairs (7,8),(9,10),…,(n−2,n−1) when present.

The first two prefix graphs work on all constant schedules and jointly on all one-change prefixes. For any prefix v let d be its last direction. Define the following list of demands on the third graph.

1. The three constants of length seven.
2. Each one-change v missed by the first graph extended by d,w²d. Each one missed by the second extended by d,wd.
3. Each two-change v missed by both extended by d,d.

These are exactly 3+16+10=29 tests. The first two graphs each work on 55 of 99 prefixes. The third passes all 29 tests. To reproduce the finite calculation without a planner, enumerate X from 1 to 2^k−1 at graph length k. XOR the columns selected by X to obtain Y, then check that some position has nonzero symbol unequal to its specified direction. Repeat for each test. SAMcalc common_record on the 2^k kernel words checks bijective projection independently in repaircheck.py.

Why sufficient? If both encoders fail with a constant prefix there are two distinct changes inside tail pairs, one multiplying by ω and one by ω². Their product is one. If there is one prefix change at least one encoder works on that prefix and requires an internal tail change to fail. This uses the entire budget and the other encoder must have failed on the prefix. With two prefix changes the tail continues constantly. Thus in every case the seven positions have a listed demand and each shifted pair has equal directions. This gives K₂(n)≤3 for **every** n. The lower bound three at n=3 through 6 shows the uniform cap is optimal.

## THREE-110 · How to find the maps

The native menu lacks joint menu optimization under switch restrictions and binary matrix search by readout masks. The prefix search enumerated all 2^25 graphs. Exactly 2,887,680 pass on constants. The minimum number of missed one-change views is eight, attained by 9,504 graphs in 984 masks. Keeping up to 13 misses left 121,022 masks and the pair search exceeded the 20-second trial. Keeping only minima left 5,436 disjoint mask pairs and 646,494 graph pairs with one ordering per mask pair. Rank them by number of joint two-change failures plus 16. The best score was 26. The first pair tried from the end of the saved ranking sufficed.

For the last graph optimize an entire row in one step. Under direction 1,2,3 the corresponding observed linear form on X is respectively Dᵢ,eᵢ,Dᵢ+eᵢ. Fix all but row j. If the other rows span fewer than six dimensions the demand fails independently of row j. Otherwise let h be their unique nonzero normal. Independence requires dot product one with h. Each failure indicator is constant or (1±(−1)^(h·Dⱼ))/2. Sum by h and use the binary Walsh transform to evaluate all 128 settings simultaneously. Random near-minimizers allow movement between local optima. The output is a witness, independent of search optimality. repair.log records two and one missed views before zero. repaircheck.log also enumerates all schedules at lengths 7,9,11,13,35,101 with respectively 26,48,76,110,880,7546 needing the third map.

    g++ -O3 -mpopcnt fivepair.cpp -o fivepair
    timeout 20 ./fivepair >fivepair.log
    g++ -O3 -mpopcnt five8.cpp -o five8
    ./five8 >five8.log
    python3 -B seven.py >seven.log
    g++ -std=c++17 -march=native -O3 repair.cpp -o repair
    ./repair 500 <seven.log >repair.log
    python3 -B repaircheck.py >repaircheck.log

Use the environment of THREE-021. seven.py and repaircheck.py use pentadstub.py. The latter check of the displayed witnesses can run directly without the searches. Ties in the prefix ranking may depend on library iteration order.

## THREE-111 · An earlier attempt to keep the prefix short

With prefix length three the static five-position repair failed in THREE-030. I tried to propagate information along the intervening shifted pairs. For a same-direction pair d, adding u times a bit to y+ωx makes the first symbol of a hidden difference equal to d times that bit if u is nonzero and distinct from d, and zero if u=d. By killing the remaining unwanted direction with a linear functional, one bit can pass exactly when d has one chosen value i. Cascading tests for i would thus implement a rank-one correction only on a constant sequence i of shifted directions.

cascade.py records base demands g consisting of cases 1 and 2 of THREE-109 at prefix length three. For a nonempty pure sequence i take h[i] consisting of constants other than i, case 2 with i among the two endpoint directions, and case 3 ending in i. Under case 1 the middle changed segment contains a shifted pair. This explains exclusion of the constant i. Among 30 base profiles the 360 qualifying base matrices failed on one, two, three pure profiles in 72,216,72 instances. No single rank-one update on X repaired the singly failed cases. Allowing a form on X,Y also failed on the first such case tried.

cycle.py tested a further algebraic variant with a two-bit state. Label the three lines by vectors gᵢ in cyclic order and use Tᵢ=gᵢLᵢ where Lᵢ kills gᵢ₊₁. For pure runs test Tᵢ on h[i]. For a transition i→i+1 test gᵢ₊₁Lᵢ on base demands whose endpoint directions lie among these two. Reverse products vanish, as do products after a return transition. Use output correction U T V with U injective into five bits and V linear on all ten bits. For a fixed U each required determinant is affine in V by single-column expansion of a rank-one update, even if the unmodified map is singular. Elimination found no simultaneous assignment for those tests in either orientation. These were design trials, superseded by THREE-109. Reproduce with python3 -B on cascade.py, casc1.py, casc2.py, casc3.py and cycle.py and matching logs. casc2.py contributes only the profile count and helper routines.

## THREE-112 · A necessary coloring for two encoders

Take normalized fibers from THREE-027. Color each schedule by the two parities of the numbers of fiber words mapping to the all-zero reading. At least one coordinate is one. On a free line of THREE-028 each encoder works on some variant, so the all-zero reading outside the free position has exactly two preimages in its fiber. Each preimage contributes to one or three variants. Therefore the three nonzero two-bit colors XOR to zero and must all differ. This necessary condition alone is satisfiable by summing direction labels modulo three and assigning distinct nonzero colors to the residues. line.py and line.log give line incidence counts through eight positions.

## THREE-113 · Local test

Fix direction 2 in the middle and retain the first two and last two positions. Restrict to at most two changes including the fixed middle. On this four-symbol problem the normalized search of THREE-029 finds 168,192 sets in 651,802 calls with 1,876 masks, including disjoint masks. Therefore this restriction alone fails to supply the desired obstruction. See local.cpp and local.log, compiled as enumerate.cpp and run as ./local 4. Whether two encoders suffice at any length above six remains open here, subject to the affine exclusion at seven.

## THREE-120 · A formal check at every tail length

Repair.lean imports LMRH. In namespace SwitchRepair, prefixCheck by kernel reduction checks all ternary length-five words. In good, mask 1 selects the positions requiring X and mask 2 those requiring Y. A nonzero kernel word passes detection if these two masked integers differ. applyD generates the high bits from the packed columns. The clause for two changes permits either prefix graph or the seven-position repair.

cost decomposes tail changes, including the join, into shifted boundaries and counts of the two internal rotations. endpoint sums those rotations modulo three when shifted boundaries are constant. rescue states that for a listed prefix with valid last direction, a tail list of valid pairs and total at most two changes, if each successful prefix graph has its corresponding internal rotation in the tail, then all shifted boundaries match and the seven-coordinate check succeeds on the actual endpoints. This includes every positive number of pairs. Translating from masked bits to message injectivity and joining the disjoint blocks use the paper argument of THREE-109. The lemma concerns the rescue condition, with no cardinality assumptions on all possible other encoders.

    ../../../prep/lean-check Repair.lean > Repair2.log 2>&1

Exit 0 without warnings. prefixCheck uses propext and Classical.choice. The three other theorems also use Quot.sound. Repair.log is the first successful prefix-only check.

## THREE-121 · What the restricted two-encoder search retains

In the local four-variable problem of THREE-113 the 33 schedules include three full 3×3 grids, varying positions (1,2), (1,4) or (3,4) while retaining 2 elsewhere. There are 456 ordered disjoint mask pairs using 228 distinct masks. Each mask misses exactly three entries on every grid. Each row and column has to miss at least one by the free-position argument, so these are permutations. The constant schedule succeeds on both masks in 240 ordered pairs. For each grid, fixing the second mask leaves just one possible first permutation in 208 cases, two possibilities in 20. The normalized realizing sets include nonlinear ones. Of the 228 masks, 8 have four realizations and none linear, 8 have sixteen and none linear, and 4 have twenty and none linear. Two have fourteen with six linear. The remainder admit only linear sets.

A three-second attempt on five variables with ./local 5 did not finish. A linear search with three variables before and two after the fixed middle does find a disjoint pair (locallin.log). extendviews.py lists the 18 additional schedules when allowing the third variable to vary in that latter configuration. There is no implication here that the restricted choices extend simultaneously as the fixed direction varies.

Replay makegrid.py and makegrid2.py with python3 -B to produce grid.cpp and gridslice.cpp from local.cpp. Compile these and locallin.cpp with g++ -O3 and -o followed by the stem. Run ./grid 4, ./gridslice 4, ./locallin 5 then python3 -B on gridtest.py, slicetest.py and extendviews.py, saving output to the same stem .log. The 11 MiB gridslice.log contains all realizing sets before filtering. Only the main solve search of local.cpp is used for four variables. locallin.cpp uses walk to find a linear example and gives no unrestricted count.

# THREE-115 · A reduction for any fixed number of switches

Call a coloring of the unordered pairs of n vertices isolating through D if every subset of size 2 through D contains an edge whose color occurs exactly once inside it. For s fixed, put h=1+binom(s,2), D=(2s+2)h. If C colors suffice then

    K_s(n) ≤ O_s(log(C+1))

with linear encoders. The reduction turns a global observation problem into one about bounded sets of edges. In particular, any polylogarithmic palette would give the matching order of THREE-108 at that s.

**Groups.** Use adjacent pairs and the fixed slope ω, with a separately selected linear bit for a leftover symbol as in THREE-020. At most s pairs are singular. Choose d from 1 through h avoiding every positive distance between singular pairs in the ordered list of pairs. In successive blocks of 2d pairs, group pair j with pair j+d for j in the first half, leaving unmatched pairs in a short final block as singleton groups. No group contains two singular pairs. At most D groups belong to a block containing a switch or to the short block.

**Local linear relations.** In group i use the sum zᵢ of first symbols x, and add a two-bit correction tᵢ to each y+ωx. Set tᵢ=Σⱼ Mᵢⱼ zⱼ using binary 2×2 matrices. On hidden differences with corrected outputs zero, a nonsingular pair is determined given tᵢ. A singular one requires tᵢ on its image line, then allows a one-bit kernel detected by its x. Thus the attainable (zᵢ,tᵢ) form a plane of dimension two, uniquely specifying the group differences. In a full constant block every zᵢ is zero by cancellation.

Let rᵢ be the dimension of the projection onto zᵢ. Write zᵢ=Pᵢvᵢ with Pᵢ injective from rᵢ bits. The relation is Qᵢtᵢ=Bᵢvᵢ for a surjection Qᵢ onto rᵢ bits whose kernel consists of the tᵢ allowed at zero zᵢ. This follows by taking the quotient by the vertical subspace of dimension 2−rᵢ. Remove groups of rank zero. The resulting square system on at most D groups has blocks

    Qᵢ Mᵢⱼ Pⱼ + [i=j] Bᵢ.

**Invertibility.** Take one common diagonal matrix. For other blocks use one matrix for each edge color and orientation in index order. Every such system admits a binary table with determinant one. Induct on total rank. For a single nonempty group, the diagonal matrix allows an arbitrary projected map by injectivity and surjectivity. Otherwise choose a unique-color edge i,j and put k=min(rᵢ,rⱼ). Its two directed blocks can be set independently to any rectangular matrices, with no effect elsewhere. Reserve the first k rows and columns at both endpoints and use the two blocks only for 2k independent variables on the matched cross entries. In the determinant the coefficient of the product of those variables is the determinant with all reserved rows and columns removed. At least one endpoint disappears. Surjectivity and injectivity persist on the remaining rows and columns. The induction hypothesis gives coefficient one. A multilinear polynomial over the binary field with this coefficient is nonzero at some binary input, for instance by summing over the cube. This completes the induction. Thus z and t vanish and all differences vanish.

**Menu.** Each request fixes at most 1+2 binom(D,2) matrices including the diagonal. Random independent tables realize any requested values with probability bounded below in terms of s alone. The possible requests number at most a polynomial in C+1 at fixed s. A union bound gives the stated menu, including all d and leftover choices. The first differing bit alone fails the palette hypothesis already on 00,01,10,11 with edge multiplicities four and two. Failure of this sufficient condition leaves the associated encoder question open.

# THREE-116–118 · A smaller menu for twelve through fifteen changes

**THREE-116.** For 12≤s≤15 the unrestricted and binary linear minima lie between Ω(log log n) and **O(√log n)**. This improves the random matrix upper bound of THREE-013. A short additional tag on pairs of positions resolves a specific obstruction that remained in the two-level construction.

Choose the offset and slope of THREE-020. There are at most seven internal switches and at most three singular pairs. Up to two use THREE-022–023. For three group as in THREE-115, using distance d≤4. Only boundedly many groups have a singular pair or a nonzero response, including the short block. Call these active, and the three singular groups marked. For a nonmarked group, zᵢ=Eᵢ tᵢ for a binary 2×2 matrix. For a marked group, pᵢ tᵢ=0 with pᵢ a nonzero linear form killing the singular image. When tᵢ=0 we have zᵢ=kᵢ αᵢ with kᵢ the first singular direction and αᵢ a bit. The location of the singular pair inside its group need never be signaled.

Write the ordered group indices in b digits of b bits each with b=ceil(√log₂(n+1)). Color each ordered distinct pair of group indices by its first differing digit position, both ordered values there, and the b-bit mask saying at which positions their digits are equal. This takes 3b+O(log b) bits. Select directed edges by color as follows.

* If all three marks first separate at one digit H with three distinct values, order them A,B,C. Use all edges first differing at H with values A→B or B→C there.
* Otherwise two marks share a digit at H and the third C differs. The two first separate later at L. Order them A,B so C's digit at L is different from A's. Use all edges first differing at L with digits A→B there. Also use edges first differing at H from the shared digit to C's digit there, **only if equality at L has the same truth value as for B,C**.

For both designs the directed graph has no cycles. In the second case an H edge cannot be followed later by another H edge, and consecutive L edges are impossible. C has no outgoing edge. There is exactly one directed path from A to B and exactly one from B to C, the respective direct edges. Indeed A→B cannot use H, while B cannot start with L. An extra L step after an H step from B to reach C would require C to have B's digit at L and the intermediate group to have A's digit. But the H edge would then require equality at L. This is the purpose of the extra bit test.

Use corrections

    tᵢ = u h + Σ Mᵢⱼ zⱼ,      h = Σ f(zⱼ)

where the first sum runs over selected outgoing edges. Choose p_C u=1 and f(k_A)=1. On A→B choose p_A M_AB k_B=1 and on B→C choose p_B M_BC k_C=1. These are different edge colors. Set unused blocks to zero.

Now p_C t_C=0 forces h=0. In reverse directed order eliminate unmarked groups by their linear responses. Only paths to another mark can contribute, stopping at the first mark along each path. Thus t_B=M_BC z_C forces α_C=0, and then t_B=0. Likewise t_A=M_AB z_B forces α_B=0 and t_A=0. No unmarked group can feed A back into itself. To infer α_A=0 from the broadcast, one must also check whether A feeds any unmarked predecessor. **A has no incoming edge** in either construction, since in the second it has the source digit at both levels. So h=f(k_A)α_A, giving zero. This yields recovery.

Only a bounded number of pair colors on active groups matter because all inactive z vanish. As in THREE-115 a family of O_s(b) tables realizes every required assignment of matrices on those colors, with the other parameters costing bounded factors. Edges involving inactive groups in the actual table can be arbitrary, since after solving the active system their inputs vanish. THREE-108 supplies the lower bound.

## THREE-117 · When the extra bit test is unnecessary

For triples whose kᵢ are not all equal, use ordinary highest differing binary levels only. This gives O_s(log log n) choices for this subfamily. At level H split A,B from C. At L splitting A and B, C shares one of their bits. Direct edges A→B at L with common matrix U and AB→C at H with common matrix W. Let E be the sum of responses in C's L sibling, namely groups first differing from C at L. All are unmarked.

If C matches A at L, it can receive the broadcast through that sibling. The constraint at C has coefficient p_C(I+UE)u on h. Require this to be one. If C matches B, C is a sink but B→C may go through the sibling. Its effective coefficient is p_B W(I+EU)k_C. Require this to be one. The other of the two coefficients has its ordinary direct form. Always require p_A U k_B=1. In these statements coefficient means the value before solving for the corresponding marked bit, with h already zero in the second calculation. As above A has no incoming edge.

When C matches A, the condition p_C(I+UE)=0 would have to hold for **every** U with p_A U k_B=1 to obstruct the construction. If p_C differs from p_A, set p_C U=0. If they coincide the two possible rows r=p_C U with r k_B=1 must both give rE=p_C, equivalent to E=k_B p_C. With L reversed, C now matches the new B. A parallel column calculation shows obstruction requires k_C equal to the old k_A and E=k_C p_B using the old labels. For both obstructions we therefore need k_A=k_C and k_B p_C=k_C p_B, hence all three k equal and E=k_C p_C. Conversely these data defeat both of these triangular tests. The equality mask in THREE-116 bypasses them.

## THREE-118 · Open direction

The small table argument uses no knowledge of inactive edges by the decoder beyond its schedule. Extending to four or more marks needs a way to avoid interference between more than two selected split levels. In particular, two disjoint branches can call for the same level and digit values. A sufficient condition for the three-mark reasoning is an acyclic selection by edge color with marks ordered along a chain, first mark a source and last a sink, a unique direct path between consecutive marks, and simultaneously satisfiable projected matrix constraints on those links. Then the same reverse elimination works for the entire chain. The optimal general palette size and the growth beyond eleven remain open.

## THREE-119 · Three-mark verification

trio.py uses the environment of THREE-021. With 16 groups in two base-four digits and 25 in three base-eight digits it tests all 560 and 2300 choices of marks. Each directed graph is acyclic with the asserted endpoint and path properties. The counts by three-way split, inequality test, equality test are (272,144,144) and (872,1071,357). On each graph assign one pair per group with the prescribed singular positions, seed 120, and check binary rank by elimination. The first case of each type at each size also restricts to the marks and three other groups and checks all 4096 hidden differences by SAMcalc common_record. See trio.log for exact inputs of the six SAMcalc cases. The check concerns the correction after grouping. The menu existence argument in THREE-116 uses the bounded active count separately.

# THREE-130 · A sharp five-vertex limit for one small palette

For the question of THREE-115, label vertices by distinct equal-length digit strings. Color an unordered edge by reading its endpoints in lexicographic order and recording the first differing digit position, both values there and **all coordinate comparison signs** (<,=,>). Every set of two through five vertices has a color appearing exactly once. Six can fail. Thus on inputs to THREE-115 where the number of positive-rank groups can be kept at five or less, this gives O(√log n) choices with the digit sizes of THREE-116. It does not assert that all switch schedules have this property.

Suppose a smallest failing set of at most five vertices exists. Group it by the first nonconstant digit. Two singleton groups supply a unique edge between them. If only one group has size at least two, it has a unique internal edge color by minimality and that color cannot occur between groups. So there are two nonsingleton groups. If both have size two, their internal edges must have the same color. At their shared splitting digit the two pairs have the same values a<b. On cross edges between these groups the signs at that digit include one < and one >, each unique. Extra singleton groups do not affect those cross colors since both group labels were recorded.

The remaining sizes are two and three. The triple has a unique color which must match the internal edge of the pair, and the other two triangle edges must have a repeated color. Indeed three identical colors on a triangle are impossible by the first differing values. Thus at its first split the triple consists of a singleton and a pair, with the singleton's two incident colors identical. The internal pair shares a later split a<b with the other group's pair. At that later digit the singleton must compare the same way with a and b. Hence its digit is strictly below both or above both. It duplicates at most one of the two strict signs among the four cross edges joining the two pairs. The other sign remains unique, a contradiction.

At six use the full 2×3 rectangle of two-digit strings. The three cross colors have multiplicity three each and the three internal colors multiplicity two each. The additional sign detail in this attempted generalization therefore stops at five. Run python3 -B signed.py >signed.log to test every subset of sizes two through five in the ternary cube and the four-by-four square and print the rectangle counts.

# THREE-032–034 · How much does a false report cost with arbitrary answer alphabets?

A separate connection concerns repeated use of an observation strategy when individual replies can be wrong. The limiting price for any fixed separating table with unit query costs and arbitrary finite answer alphabets is the maximum of finitely many linear functions of the remaining fault budgets. A quadratic correction converts the same optimization into an adaptive choice of a query. This extends the binary residual law of 120/FOUR-023 and uses the downward simulation of 120/FOUR-024 (../FOUR/REPORT.md, Transfer downward).

## THREE-032 · The price formula

Take a fixed nonempty finite set of sources with repeatable deterministic queries 1,…,m that separate all distinct sources. Each query costs one. Full source identity is required. A source i with positive integer lives r_i remains possible until its r_i-th disagreement. Remove zero entries and assume at least two sources remain. Let C(r) be the optimal worst remaining cost. For query j and answer a write D(j,a) for the sources disagreeing with a. Put

    F = {x∈[0,1]^n : for each j some a has Σ_{i∈D(j,a)} x_i ≤ 1},
    H(r) = max_{x∈F} x·r.

Then **H(r)−1 ≤ C(r) ≤ H(r)+m** uniformly in the positive lives. In particular uniform b substitutions have price (b+1)H(1)+O(1), even when H(1)=2. The finite union of rational polytopes defining F is obtained by choosing one answer per query. Restriction to surviving identities is equivalent in H to setting eliminated lives to zero, by extending weights by zero.

Lower bound. Fix maximizing weights. Reply to spend weight at most one while leaving at least two possibilities. Just before the chosen reply would leave at most one, all sources that would disappear have one life and together weigh at most one. Thus the remaining weighted lives are at most R+1 for maximum current life R. At least R questions are still necessary by mimicking a second survivor for R−1 steps. This gives the stated lower bound, as in FOUR-019.

## THREE-033 · A single-query rule from quadratic regularization

For starting lives tr and fixed η=√t, on each stage with positive remaining vector u use

    P(u) = max_{x∈conv F} [x·(u+3η1) − η||x||²].

The maximizer x is unique. Some query charges at least one unit of x for *every* answer. Indeed otherwise x itself is in F with all chosen inequalities strict. If it has any coordinate below one, increase that coordinate slightly. Feasibility persists and the objective increases since u_i+3η−2ηx_i>0. If x is all ones, any nonconstant query charges at least one. This argument is why taking a convex hull is safe even though F need not be convex.

Ask such a query. For any disagreement indicator d, the first-order maximum condition bounds the old objective at y by P(u)−η||y−x||². Subtract d·y and complete the square to obtain

    P(u−d) ≤ P(u)−d·x+||d||²/(4η) ≤ P(u)−1+n/(4η).

Also H(u)≤P(u)≤H(u)+3nη. Use the same stage until some source disappears. Restart on the survivors. The H terms telescope and there are at most n stages, so for t large

    (1−n/(4√t)) C(tr) ≤ tH(r)+3n²√t.

Finally simulate this fine-scale strategy from r lives by storing t copies of each actual reply when the requested sensor's buffer is empty. Each source incurs at most t(r_i−1) virtual disagreements if compatible at scale r. At termination fewer than t copies remain per query, so tC(r)≤C(tr)+m(t−1). Sending t to infinity yields THREE-032. The quadratic argument supersedes the earlier pair-potential idea in outbox.jsonl. It handles the residual budgets directly through the changing linear term u.

## THREE-034 · Exact price for a class of tables with H(1)=2

Suppose no one query is injective. Suppose one query partitions the sources into groups such that for each group G some available query isolates every member of G globally (each member's answer is unique among all sources). For uniform R=b+1 lives the price is exactly 2R. A first reply can preserve a pair with R lives each, requiring 2R−1 further questions by spending at most one life per reply on that pair.

For the upper bound ask the partition query. On reply G its members have R lives and outsiders R−1. Repeat the isolating query, counting m' replies naming members of G and k other replies. When k=m'+1, all lives are at most R−1−m'. Exactly 2(R−1−m') questions remain of the budget, so restart by induction, inflating any smaller lives to this common bound. If that crossing never occurs by 2R−1 isolating replies then m'≥R, eliminating all outsiders. Two distinct members cannot both survive since each isolating reply costs at least one of the two a life. A path with no survivor is infeasible.

Running python3 -B critical.py >critical.log under the REPORT environment stores all 27 SAMcalc 3.5.0 ObservationPlan.adaptive plans and verify returns in critical.pkl.gz. Costs for b=0,…,8 are 2,4,…,18 for each table. The five-source table has queries 125|3|4, 345|1|2 and 12|34|5, using the last as partition. The four-source cases use all pair mergers and just two complementary pair mergers. They were tested because a tie between equally large observation groups obstructs a strict-margin argument at H(1)=2. The initial possibility of growing excess is resolved by THREE-032–034.

# THREE-035–037 · Certificates as observation strategies

## THREE-035 · One exceptional identity

With unit query costs, arbitrary answer alphabets and a property distinguishing one exceptional source s from all others, let τ be the least number of queries in a multiset such that each other live source i disagrees with s on at least r_i entries. Assume both outputs possible. The exact adaptive price is

    τ + r_s − 1.

Imitate s for τ−1 questions, when some alternative must still be possible. Imitate that surviving alternative for another r_s−1 questions. Both remain. Conversely repeat each multiset entry until the reply matches s. Stop for the other property on r_s mismatches, or for s on finishing the multiset. In either case at most τ+r_s−1 queries are used.

## THREE-036 · Verification by smallest margin

Consider any finite table with positive query prices c_j, a target per row, and b substitutions. For every possible complete reply word z (including off-table words) choose a subset S of its entries determining at most one target on compatible rows. Empty compatibility is allowed. Assume a nonconstant target. Define

    P = max_z (Σ_{j∈S} c_j + max_{j∈S} c_j).

Then the adaptive price is at most **Σ_j c_j + bP**. For unit-cost full products with largest minimum certificate size C this is n+b(C+1) for n coordinates.

Read all queries once. For the chosen certificate keep each initial symbol as leader. Its margin is its count minus the total count of all other replies at that coordinate. Starting at margin one, query a smallest margin until a tie at zero or every margin exceeds b−d, where d is the number of dissenting replies in this phase. At each coordinate match every dissent with a distinct leader reply. Each such pair spends at least one fault irrespective of the true row. Unpaired leaders number exactly the margin. Thus success forces all certificate entries, and d≤b.

At a tie, the tied coordinate j used at least one dissent. Other margins are at most d+1. Indeed every increment was made at a current minimum, and that minimum can have exceeded one only by an amount that the subsequently tied coordinate had to pay back in dissents. Formally if the chosen minimum was g, the eventual tie coordinate then had margin ≥g and needed at least g subsequent dissents. Thus every increment before the tie ended at ≤d+1. Buy one fresh reply for the tied coordinate and restart with one unpaired leader at every other coordinate. This retains a full word outside all d paid pairs. The cost beyond the initial reads including the fresh reply is

    Σ_{i∈S} c_i (margin_i−1) + 2Σ_{i∈S} c_i d_i + c_j
    ≤ d Σ_{i≠j, i∈S} c_i + 2Σ_i c_i d_i.

For weighted costs this last expression requires care about which coordinate dissented. The sharper bound for each other margin is d_j+1 by the same minimum argument, with d_j counting only dissents at the tied coordinate. Hence the cost is at most d_j(Σ_S c_i+c_j)+2Σ_{i≠j} c_i d_i ≤ dP. Restart with b−d.

At success, each increment was made while the selected margin was ≤b−d_so_far. Hence all final margins are ≤b+1. To sharpen the count for weighted costs, at each coordinate having received d_i dissents its final margin is ≤b+1−d_i. This follows inductively because a dissent lowers both sides by one and an agreement begins at a margin ≤b−d_so_far. Thus the extra cost is ≤bΣ_S c_i + Σ_S c_i d_i ≤ bP. These inequalities also justify repeated restarts.

## THREE-037 · Exact threshold price

For all binary words of length n with property weight at least k, 1≤k≤n, unit prices and b substitutions, the price is

    n + b (1 + max(k,n−k+1)).

A certificate consists of k ones or n−k+1 zeros. For k≤(n+1)/2, answer the first k−1 distinct coordinates with ones and all remaining coordinates with zeros, consistently. All coordinates must be visited, since an unvisited bit can change the outcome. Every zero is pivotal and must be read at least b+1 times. At the last zero about to receive its (b+1)-st read, change that and subsequent replies on it to one. Until b such ones have been reported both possibilities survive, one with b previous zeros as faults and one with the new ones as faults. Thus the required cost is at least (k−1)+(n−k+1)(b+1)+b. Complement the bits and output for the other range of k. For b=0 use just the truthful path.

Run python3 -B threshprice.py >threshprice.log with the REPORT environment. SAMcalc 3.5.0 adaptive and verify match all 33 cases n=2,…,6, k=1,…,floor((n+1)/2), b=0,1,2. Full plans in threshprice.pkl.gz. Largest search 66560 states.

# THREE-038–042 · Exact observation price for every function of Hamming weight

Knowing only **where the answer changes** determines the full optimal worst-case price for every corruption budget. The target may have any number of labels, including a label that disappears and returns. Read one binary coordinate per unit cost, with repetitions and feedback. All n-bit words are possible. At most b replies may be substituted. Compute the prescribed function of the number of ones.

## THREE-038 · Price

Put R=b+1. For each maximal consecutive band [l,u] of equal target value with l>0 set h=u−l+1. Include the price

    b + lR + Q,    Q = n−l                                      if u=n,
                      = max(n−l, R+(n−u−1) ceil(R/h))           if u<n.

Do this also after reversing the weight axis w↦n−w. **The maximum is the exact minimax cost**, with empty maximum zero. At n=9 for the indicator of weights 4 and 5 with four substitutions the price is 38. At a single boundary this recovers THREE-037. A band width h enters by integer rounding, so the exact price need not be affine in the number of faults.

Lower bound. Answer first visits to n−l distinct coordinates by zero and to the rest by one. Repeat consistently. All coordinates must be visited because until then completions of weights l−1 and l are possible. Every one must have R votes to exclude flipping it. If u<n, every h-subset of zeros needs at least R votes collectively, or flipping those positions crosses the next boundary. Sort the zero counts. The h smallest sum to at least R so each later count is at least ceil(R/h). This gives Q including the first visits. Just before the first point of determination on that truthful path, some other target is possible. Imitate such a word for b replies. The truthful word stays possible as well. Thus the price is at least the truthful length plus b. Reversing bits gives the other bounds.

## THREE-039 · Strategy and sufficient statistic

Read every coordinate once. Keep its leading bit and its margin, the absolute difference between the two vote counts. Let d be the sum of minority counts, r=b−d. With ties assigned either way a word differs from the leading word at exactly some coordinates, and its discrepancy count is d plus their margins. Thus reachable weights fill an interval. To go down by j flip the j cheapest leading ones. To go up do the same with zeros. Opposite flips in a proposed change can be removed in pairs without increasing cost.

Stop if the target is determined. Resolve a tied coordinate immediately with one query. Otherwise call a side active if flipping its leading bits can reach the next different target in that direction. Query a smallest margin among all coordinates on active sides. Ties in this choice are arbitrary. Every dissent reduces r by one. On an unbroken sequence of agreements the leading word stays fixed and each queried margin is at most b before the increment, so the strategy terminates.

For a constant target stop before any query. For a boundary at weight 1 or n or two consecutive boundaries the formula already equals n+(n+1)b, attained by THREE-036 using all coordinates. The following sharper argument concerns all remaining cases. Thus any two successive boundaries are at least two apart.

## THREE-040 · Accounting for two peaks

Let G,H be the greatest margins ever reached by leading ones and leading zeros, respectively, taking a missing maximum as one. Consider first G+H≤b+2. If the strategy finishes in the first pass the bound holds. Otherwise the last reply must increment a margin or resolve a tie. A dissent leaving a positive margin or a tie cannot settle the target because a cheapest opposite-target witness can be chosen flipping the queried bit and the original leader remains possible. At a final tie resolution regard the incoming bit as already leading with margin zero. Reverse the axis if necessary so the finishing bit is one.

At the finish let w be the leading weight, [l,u] its band. Before that last increment some lower target had to be possible. Indeed, if an upper crossing were possible using the leading zeros it would survive the last reply. The w−l+1 cheapest one margins therefore sum to at most b−d+1 after the increment. As the length equals twice d plus the sum of margins, it is at most

    b+R+(l−1)G+(n−l)H
    ≤ n+b(1+max(l,n−l+1)).

The formula covers this sensitivity bound by taking the boundary l from either direction.

Now suppose G+H>b+2. Both exceed one. By reversal let H be reached first, then G, taking the first attainment of each. Write v=H−1, g=G−1, so v+g>b. Just before the earlier peak every leading zero has margin at least v. Just before the later peak a queried one has margin g and is active, so at most b−g<v dissents have occurred. No earlier zero could have tied between these times. Consequently the earlier weight is at least the later one. The later accessible lower boundary was accessible already from the earlier word because the feasible interval only shrinks, and the earlier weight was at least as high. Thus the ones were active at the earlier peak too. Every margin was then at least v by the selection rule. No coordinate could tie between the two peaks. The leading word is unchanged.

Write p for that word's weight and [l,u] for its band. Both directions existed at the earlier peak. Necessarily

    (u+1−p)v ≤ b,      (p−l+1)g ≤ b.

If both multipliers were at least two their sum bound would contradict v+g>b. Also the earlier minimum v applies to both sides. At least one multiplier is at least two, so v≤b/2 and g>b/2. Hence p=l. We have H≤ceil(R/h). The upper direction cannot still be active just before the later peak. Otherwise all zero margins would be at least g, making an h-bit upward crossing impossible.

## THREE-041 · Finishing the high-peak case

Just before the later peak all p ones have margin exactly g, by first attainment and minimum choice. If d dissents have occurred, every zero has margin at least v−d. No possible word can flip both a one and a zero since g+v−d>b−d. Nor can it flip two ones. Thus the only different target words are the p single downward flips. Other compatible words may vary on zeros, but all of them read identically on the p ones and have the leading target.

Only these p positions are needed subsequently. The stated rule indeed queries them. While the leader is the original word, the only active side is down. If a downward flip becomes the leader, a different target can only be reached by undoing it. A cheapest upward one-bit change must then undo that very flip since mixed flips were excluded. Ties are resolved at their originating position. All subsequent reads thus distinguish a satellite from the group with intact ones. At this stage the effective lives are R−d for the intact group and R−d−g for each satellite. Every informative reply removes at least one life, so at most R−d−1+p(R−d−g) further reads suffice.

Let N be the sum of zero margins just before the later peak. At the last zero increment between and including the earlier peak and before the later one, the h smallest zero margins sum to at most R after that increment, by activity. They cannot increase afterward. The other n−u−1 are at most H. Therefore N≤R+(n−u−1)ceil(R/h). Adding the already spent 2d+pg+N reads to the remaining bound gives

    N + pR + b − (p−1)d ≤ Q + lR + b.

This completes the upper bound without assuming that individual coordinates keep their first reported bit.

## THREE-042 · Independent finite checks and failed policies

Use python3 -B with the REPORT environment on the scripts below, writing stdout to matching .log files. The native interface has finite row search but no orbit quotient by permutations of all bit positions. symmetric.py sorts signed margins and caps their magnitude at r+1, then takes the optimal decision recurrence on this smaller state space. It agrees with all 33 previously stored SAMcalc plans in threshprice.pkl.gz. The script also checks a central band for n=3 through 10 and b=1 through 4. census.py checks nontrivial boundary sets through eight coordinates after skipping cases already attaining the full identity bound. wider.py ran under a 300-second ceiling. Its 78 completed lines are retained in wider.log and the interruption is computational. No inference uses the unfinished tail.

greedy.py evaluates the actual worst path for twenty ordering rules on selected bands. Prioritizing the smaller number of flips to a boundary can lose a query at n=7, b=3, band [3,4], cost 26 versus 25. The first failure trace is retained in greedy.log. trial.py gives 300 seeded tests for each of three ordering variants including rule zero. formula.py compares the displayed expression, the auxiliary per-weight integer cover expression tau in symmetric.py and the worst-path cost of the minimum-margin rule on all nonempty boundary sets up to reversal for n=1 through 10 and b=0 through 4. All 5375 comparisons agree. The proof above uses endpoint bands directly. No native control declarations apply to these local diagnostics.

# THREE-043–047 · A fractional adaptive price on three independent bits

Three binary readings cost 1,1,2. For their majority, with R=b+1 lives, the exact worst price is

    4R + floor((R−1)/2).

Thus the limiting cost per additional fault is 9/2 even with independent binary inputs and integral prices. The price exceeds what is forced by the sensitive positions of any one input. The extra term arises from deciding when to commit to the expensive reading.

## THREE-043 · Weighted threshold baseline and one fault

For a threshold at weight 2≤k≤n−1 on n independent bits, sort prices c₁≤…≤cₙ. Write S for their sum, m=max(k,n−k+1). A lower bound is

    S + b max_{i≥n−m+1}(c_i + Σ_{j≥i} c_j).

Reverse bits and label if necessary to have m=n−k+1. Fix a suffix i,…,n of size ≤m. Answer all suffix queries zero and assign ones to the **last** k−1 distinct coordinates first visited outside the suffix, assigning zero to the rest. Before all suffix bits receive R votes there is always a consistent completion with k−1 ones and a different target with one poorly tested suffix bit flipped. Immediately before the last suffix bit reaches R votes, switch that bit to one forever. Two words remain possible through b further votes on it, so it needs another vote. On the switched path every outside coordinate must eventually be seen. Otherwise one unseen coordinate can be assigned one and remains pivotal. Thus every sensor costs at least one reading, the suffix costs an extra b votes each, and the last bit another b votes at price at least c_i. This corrects an earlier informal fixed-location choice of ones, which would not force all nonsuffix zeros. For OR or AND use 120/ONE-001 instead.

For b=1 equality holds. Read all coordinates, select a certificate of at most m leaders, verify them in descending price order and at first dissent ask that bit once more. The fault is exhausted and the word is then known. For any prefix of j certificate queries, the sum of their prices plus the last is at most the sum of the j largest prices plus the j-th largest. This is the asserted upper. For b≥2 the baseline can be strict.

## THREE-044 · A stronger lower bound for majority

Let prices be a≤p≤c for x,y,z. Set S₀=2a+p and write B for the bound of THREE-043 at k=2,n=3. Then price is at least

    max(B, min_{0≤t≤R} max( c(2R−1)+a+pt,
                                 cR+S₀R−a−(2a−p)t )),

where t is integral. Follow x=0,y=1,z=1 until just before z's R-th reading. This reading is forced because x and y differ. Suppose x has been asked s times and y t times.

If we switch to z=0 at this point then z needs 2R−1 total votes and x must be seen on the switched path, giving the first term. An early sketch missed the a term. If t≥R the first term at t=R already suffices whenever p<2a and c≥p since the second at t=R is cR+2pR−a. When p≥2a, B dominates the minimum by taking t=0. For t<R continue with z=1, fixing z and leaving OR(x,y). The all-zero row has R−t lives. Its two one-bit neighbors have (R−s−t) positive part and R lives respectively. Follow zero replies until both neighbors are eliminated except for one final vote, then mimic a surviving alternative for R−t−1 more replies. The remaining price is at least

    a max(0,R−s−t) + pR + a(R−t−1).

Adding cR+as+pt gives the second term. In particular for prices 1,1,2 balance 4R−1+t against 5R−1−t to get 4R+floor((R−1)/2).

## THREE-045 · Matching strategy for prices 1,1,2

Let h=floor((R−1)/2). Pair opposite votes at a coordinate, each pair spending one fault. The current lives are the initial R less the number of pairs. Query z until its margin g equals current lives r₀ minus (h+1). This starts at zero when R=1. An agreement decreases the distance to this stopping condition by one and a dissent leaves it unchanged. At exit g=r₀−h−1≥0. The remaining budget is 4r₀+h−2g because each canceled z pair cost four. Orient the leader to one, arbitrarily if tied.

Keep signed cheap margins toward one. Let d count cheap cancellations and r=r₀−d. While z is still uncertain, query the larger signed cheap margin (the less negative if both are negative). Stop this phase at the first of the following events.

- both bits are certainly zero, finishing immediately,
- r=g, fixing z to one, or
- the larger signed margin m is nonnegative and m≥r−h−1−2d. In this case proceed to settle z.

At most one cheap margin is positive. Every positive increment is made at m<r−h−1−2d≤g, giving m≤g≤h+1. If both margins are nonpositive, the one farther from zero has magnitude at most one plus the total number of past cancellations whenever the other returns to zero. Indeed the last increment making that farther magnitude e needed the other at magnitude ≥e−1, and its return to zero used at least e−1 cancellations. Hence on the third exit the other margin −e satisfies e≤d+1. This also holds if the other was zero initially.

For the first two exits, if the phase ends with both margins nonpositive of magnitudes u,v, each is at most r₀ minus the cancellations on its own bit. Every new increment in magnitude starts at magnitude below r since the policy either selects the closer-to-zero negative or a positive below threshold. Thus the total cheap price incurred is ≤2r₀+d. This fits 4r₀+h−2g since d≤r₀−1 and 2g≤r₀. If z has become fixed, d=r₀−g=h+1. For two nonpositive margins solve the residual OR by THREE-035 for at most (g−u)_++(g−v)_++g−1 more queries, where positive part is denoted by a subscript +. Including 2d+u+v already used gives at most

    2d + 3g − 1 + (u−g)_+ + (v−g)_+.

At this first fixing step at least one magnitude is ≤g, since the dissent that reduced r to g decreased the smaller magnitude from at most g. The excess is at most r₀−g=d. Hence this total fits 4r₀+h−2g, using g≤h+1 and d=h+1. If the step ended with a positive margin use the mixed case below, which allows g=r. At the initial R=1 case no fixing occurs before the mixed case.

For the mixed case the margins are m,−e with 0≤m≤g, e≤d+1. The remaining budget is

    4r+h+2d−2g−m−e.

Read z to certainty, using its existing margin. If it resolves to one after r−g+t additional votes, t of them opposite, then u=r−t lives remain. OR has exceptional all-zero lives u−m and the other single-flip rows have u and u−m−e lives. If u≤m no further step is needed. Otherwise THREE-035 costs 2u−m−1+(u−m−e)_+. Including the z votes gives at most 4r−2g−m−1+(r−m−e)_+, fitting by e≤h+2d+1 and m≥r−h−1−2d. For z resolving to zero it takes r+t votes with t additional ones and u=r−g−t lives left. The AND continuation interchanges m and e, giving a combined bound 4r−2g−e−1+(r−g−e−m)_+ when u>e. This fits because m≤h+1 and r−g≤h+1. In either already-decided branch the z votes alone cost at most 4r−2g−2, which fits since m+e≤h+d+2. This establishes the price for all R.

## THREE-046 · Evidence and general price candidate

Use python3 -B weightcheck.py >weightcheck.log under the REPORT environment. SAMcalc 3.5.0 adaptive and verify produced 366 plans in weightcheck.pkl.gz over prices 1–4, lengths 3–6 and b=1,2. Every one-fault case met THREE-043. At b=2, 21 were strictly higher, including 13 versus 12 for (1,1,2).

For larger b the installed API has no quotient by coordinate vote margins and global complement. The independent exact recurrence maj.cpp uses the fact that target one is possible iff some two coordinates can both be one within the remaining budget, and likewise for zero. It caps signed margins at r lives. Compile g++ -O3 maj.cpp -o maj and run ./maj 25 <maj.in >maj.log. Entries are excess over B for ten example price triples. pricegrid.cpp and majority_actions.cpp compile the same way and take no inputs. Their pricegrid.log and majority_actions.log give residual costs and optimal actions (. terminal, x,y,z individual, B both cheap, P xz, R yz, * all). The early action-grid source and log shared the name grid with the later search in THREE-121 and were overwritten. The replacement uses the identical retained recurrence from maj.cpp and pricegrid.cpp with the latter file’s states. Generate it with python3 -B rebuild_actions.py. See THREE-131.

Run python3 -B comparemaj.py >comparemaj.log and python3 -B comparemaj2.py >comparemaj2.log. The initial formula lacking a in the switched branch failed 633 of 4004 comparisons. The corrected bound THREE-044 matches all 4004 cases for sorted prices from 1 to 12 and b from 0 to 10. These are arithmetic checks of the recurrence. No native control was declared.

## THREE-047 · Extension resolved by THREE-048–053

The candidate was equality in THREE-044 for every sorted price triple. The next section gives the general solution. For p≥2a or c≥2a+p the full reconstruction bound of 120/ONE-001 equals B, giving equality immediately. The remaining design question is how much preliminary work on z is affordable when the two cheap bits agree against it.

# THREE-048–052 · Exact weighted majority for three bits

The candidate left open in THREE-047 is attained for every price triple. The price balances two costs. Committing too early to the most expensive symbol leaves a difficult two-bit problem. Committing too late means earlier cheap votes can be wasted if the expensive answer changes. The integer balance gives a genuine fractional rate and a periodic correction.

## THREE-048 · Statement

For independent binary bits x,y,z, positive prices a≤p≤c, majority target and R=b+1 lives put

    B = a+p+c+(R−1)max(2p+c,2c),
    S = 2a+p,   J = 2a−p,   A = S−c,   β = a+2p−c.

The exact optimal price is

    P = max(B, min_{t=0,...,R} max(c(2R−1)+a+pt, (c+S)R−a−Jt)).

THREE-043–044 supply the lower bound. For p≥2a or c≥S the full identity strategy of 120/ONE-001 attains B. Here is the remaining construction, for J,A>0. The minimization needs only the adjacent integers to the intersection clipped to the interval. All inequalities below apply also to real positive prices.

## THREE-049 · Resources and terminal test

Discard opposite votes in pairs. At any point r=M+1 lives remain. U equals P minus twice the prices of the discarded pairs, i.e. a cancellation on a price-q bit deducts 2q from U. Unpaired margins still have to be charged against U. Define

    F=U−c(2r−1)−a−p,   K=AM−F,   γ_i=max(0,2i−c),
    k_i=S−2i  (i=a or p).

Always F≥max(0,(2p−c)M) and K≤J(1+floor(F/p)). Initially these are exactly the baseline and a consequence of the two terms at a minimizing t. In fact F≥p(t−1) and K≤Jt. At every cancellation M drops by one, F increases by twice the difference between c and the queried price, and K decreases. A cancellation is never possible at r=1 on a legal history.

Orient the leading vote of z as one. Write its margin as g. Suppose one cheap bit of price q has margin m toward one, and the other of price v has margin e toward zero, allowing zeros. Here {q,v} lists a,p with multiplicity. Write h=M−g. For g<r maintain

    ve ≤ v+F−γ_q M,                                      (1)
    qm ≤ q+F−γ_v h,                                      (2)
    ve + q max(m,ceil(K/k_q)) ≤ a+p+c+F.                 (3)

We can finish by settling z if

    D = K−k_q m ≤ 0,     E = Ah−F−k_v e ≤ 0.             (4)

Indeed, once z is fixed to one with u lives remaining, solve OR on the other bits. If u≤m the target is known. Otherwise the exceptional zero row has u−m lives. The single-flip neighbors have lives u and (u−m−e)_+ on the q and v coordinates respectively. The double flip is covered by the single-flip demands. For demands X,Y at prices a,p, and exceptional life s, first collect Y zeros on the higher price and then the remaining zeros needed on the cheaper one, stopping on s total ones. Each high-price one also consumes a cheap-only life. This costs at most

    aX+pY+max(a(s−1),p(s−1)−a min(X,s−1)).

This follows by maximizing over 0 through s−1 high-price ones, a convex piecewise linear expression. It also covers early termination on the s-th one, since the last necessary zero is then absent. The calculation is the exceptional-target version of 120/ONE-049.

Substitution shows that including already paid cheap margins, if u>m, the cheap continuation costs at most

    max(Su−a−k_q m, 2qu−q+ve).

For a final z of zero interchange (q,m) with (v,e). If z ends one, collecting the needed votes costs c(2r−u) including g. For the first bound maximize at u=r, using D≤0. For the second maximize at u=r or u=1 according to the sign of 2q−c, using (1). If z ends zero the cost including g is again c(2r−u), but u≤r−g. The same endpoint calculations now use E≤0 and (2). In either already-decided case (3) pays for all unpaired cheap votes as z uses at most 2r−1 votes. When z is already fixed to one, only (1) and D≤0 are required.

## THREE-050 · Preparing the expensive observation

While the cheap margins are zero, read z until either it is fixed or

    W = U−(a+2p)r+p−cg = F−βM+c(h+1) < c.

W begins nonnegative by B. It falls by c on agreement and increases by β on cancellation. Thus W≥0 throughout. If z is fixed, the remaining budget covers the two-bit problem of price at most Sr−a. Otherwise h≥0 and g≥1. At this first entry to the mixed state, m=e=0 and (1)–(3) hold. In particular ceil(K/k_q)≤1+floor(F/p). Later changes of the z leader use the following auxiliary bound.

    (iA−k_i γ_i) h ≤ iF+c k_i     for i=a,p.            (5)

It suffices to check at entry since h never increases and F never decreases (a change at g=0 reduces h by one). Put T=max(0,ceil(K/J)), so F≥p(T−1), AM≤F+JT. If T≤1 and c≤2p then h≤M−1 gives Ah≤F since A≥J. If T≤1 and c>2p, use ch<βM−F to get Ac h<(p−a)F+βJ≤cF+c²J/p. Here β≤a and c>2p. These imply (5).

For T≥2 set L=iA−k_i γ_i. Ignore L≤0. Only this step needs the next two polynomial inequalities.

    Z=A c p i−L(2aβ−pA) ≥0,
    Z+A c² k_i−LβJ ≥0.

For a direct coefficient check put a=j+d, p=j+2d, j,d≥0. In each of the three intervals [p,2a],[2a,2p],[2p,S] for c, replace c by the left endpoint times x plus the right endpoint times y and multiply both a,p by x+y in the other expressions. Expanding with nonnegative x,y gives only nonnegative coefficients in both polynomials. The twelve expansions are checked by exact integer convolutions in poly.py and poly.log. Taking x+y=1 covers the original prices. Now

    A c h < (p−a)F+βJT ≤ (2aβ−pA)F/p+βJ.

Multiplying by L and using F≥p and the two polynomial inequalities yields (5).

## THREE-051 · Motion with opposite cheap leaders

Use the mixed state of THREE-049. If z is fixed or (4) holds, finish. In the remaining cases use these rules.

- At g=0 query z and orient its answer as one, swapping the cheap roles if necessary.
- At g>0 query z if D≤0 or qm>F−γ_v h.
- In all other cases query the cheap bit of price q toward the z leader.

While D>0 maintain two additional invariants.

    D≤c(h+1),     and if m≤h then W+(β+c−2q)m≥0.        (6)

They hold initially since W≥0 and β≥A. First check (1)–(3). A cheap agreement is admitted exactly with room in (2). It does not increase the maximum in (3) because m<ceil(K/k_q). A cancellation reducing m and r preserves all three bounds. A z query without reorientation decreases h or leaves it unchanged and cannot raise K. For a reorientation, immediately before the new z reply g=0 and h=M. The old (1),(2) then exchange roles, with room to spare in the new (2). Bound (5) gives

    v ceil(K/k_v) ≤ v+c+γ_v M.

Together with the old (2) this pays for (3) after the exchange. At a fresh g=1 the two parts of (6) follow from D≤JM≤cM and W=F−(a+2p−2c)M≥0.

A cheap cancellation reduces D by c, h by one, and increases W by β+c−2q. A cheap agreement increases m. These preserve (6). A z cancellation decreases D, increases W and leaves h unchanged. If D≤0 it stays so throughout a run of z queries without reorientation. The delicate step is a z agreement forced by

    D>0,    qm>F−γ_v h.

Here F≥pm by D>0 and the bound on K. Thus γ_v>0, h≥1. Moreover F<q m+γ_v h≤p(m+h), giving K≤J(m+h), hence D≤Jh. This pays for the first part of (6) after the agreement. For the second it suffices when m≤h to have

    (p−a)(M−m) ≤ (c−J)h.

Indeed W−c+(β+c−2q)m=ch−D−(p−a)(M−m). To verify the displayed condition, use

    A M = K+F < (J+q)m+(J+γ_v)h.

When q=a, v=p, write δ=2p−c. This gives A(M−m)<(a−δ)m+Ah. Also (p−a)m<δh by F≥pm, so am=Jm+(p−a)m≤Ah. Hence M−m≤2h. When q=p, v=a, we obtain A(M−m)<cm+(A−2(p−a))h. For c≤3p/2 this is at most 2Ah. Otherwise it is at most 3Ah since c<2a and A≥p. In the first two cases c−J≥2(p−a), and in the last c−J≥3(p−a). This establishes (6). In particular a cheap cancellation that fixes z gives D≤0.

## THREE-052 · Both cheap votes oppose z

The remaining transition occurs on querying q at m=0 and receiving a zero. At entry use r₀ for r, e₀ for e and U₀ for U just before this vote. By (6), W≥0 there. The two negative cheap margins now start at 1 and e₀. Keep querying the smaller until one reaches zero, both are at least the current lives r (majority zero), or z is fixed by cancellations. On returning to zero, take that coordinate as the aligned one with margin zero.

To check (1)–(3) on return, let the returning coordinate have price i, the other price j. If the opposing magnitude has merely retained or reduced its inherited value with the original ordering, the old inequalities suffice by monotonicity. Otherwise that magnitude is at most 1+d_i, where d_i counts cancellations on the returning coordinate during this excursion. Its last increase beyond an inherited value required the returning magnitude then to be at least one less. This also covers the new first unit. The right side of (1) grows by at least c per such cancellation. For (3), each such cancellation increases F by 2(c−i) and reduces K by c+k_i. While the final required ceiling is positive, the extra term i ceil(K/k_i) therefore saves at least i per cancellation, sufficient since 2c−i≥j. Initially for either role, i ceil(K/k_i)≤i+F. If the final ceiling is nonpositive, (1) suffices. W only increases and W≥0 implies K≤c(h+1) so (6) holds on return. If z is already fixed this implies D≤0.

For clarity, the following cost check includes the outstanding cheap and z margins at entry. If e₀>r₀, that opposing bit is already fixed. Before a return, the other bit costs at most i(2r₀−1), here i=q, including a possible finish after z becomes fixed. This follows because a single undecided bit with r lives and margin m requires at most 2r−1−m additional votes. At entry (1) gives ve₀≤v+F−γ_q(r₀−1), hence

    cg+ve₀+q(2r₀−1) ≤ U₀.

Otherwise each negative margin stays at most r₀ minus its own number of cancellations, since an increment starts below current r. If both bits become fixed negative, total cheap cost is at most (a+p)r₀+p(r₀−1), covered by W≥0. If instead z becomes fixed, let cheap cancellations be d_x,d_y and magnitudes u,v' in price order. Then g=r₀−d_x−d_y and at least one magnitude is ≤g because the last cancellation decreased the smaller. The OR finish from THREE-049, including prior cheap votes, costs at most

    2a d_x + 2p d_y + max(
       a max(g,u)+p max(g,v')+a(g−1),
       a u+p max(g,v')+p(g−1)).

Both entries including cancellations are ≤(a+2p)r₀−p by substituting u≤r₀−d_x and v'≤r₀−d_y, using u≤g or v'≤g separately. Thus W≥0 covered this case as well. The procedure terminates because each cancellation spends one life, and between cancellations the bounded margins increase to a stopping or commitment condition. This completes the upper bound.

## Checks and correction trail

Run python3 -B invariant.py >invariant.log. This independently traverses the strategy above for 211 sorted triples per R=1,…,13 under J,A>0 and prices ≤13. It checks (1)–(6), both choices on equal negative margins, both replies and all terminal z counts. It passed all 2743 cases. Run python3 -B poly.py >poly.log for the auxiliary polynomial inequalities. No general symbolic constraint search or paired-margin game is listed in the native contracts. These are independent checks of the displayed algebra and transitions. Earlier SAMcalc evidence is in THREE-046.

### Search history

The preliminary policy scripts react.py through react8.py (numbering starts without a suffix, then 2–8) and matching .log files use the same cost convention. Each can be run with python3 -B. The first two alternate by leading margins or visit z earlier. The third and fourth replace the z threshold using the remaining deficit. The first version of the third script tried to keep buying an already fixed coordinate and reached Python recursion depth. The saved version records such branches as failed. The fifth and sixth test an affordability inequality. The seventh also starts z up to its safe allowance. Failure counts in successive mode sweeps were (479,3262), (158,119), (2388,2409), (1018,843), (511), (315,98), (2051). These counts diagnose a limitation of the common evaluator. It allowed additional z votes even after z was fixed. The eighth corrects this and has zero flagged paths. randommaj.py with seed 120 also passed 3000 cases (randommaj.log). The proof uses the explicit rule reimplemented in invariant.py, independent of these searches. algebra.py, algb.py and algh.py were small exploratory arithmetic sweeps used to find (5) and (6), superseded by the derivations and poly.py.

# THREE-053 · An arbitrary period in three bits

For the majority of three independently variable bits priced a≤p≤c, with b false replies allowed, suppose p<2a and c<2a+p. Divide

    b(c−p) = 2a q + r,     0≤r<2a,     q an integer.

Then the exact price is

    a+p+c + b(2p+c) + (2a−p)q + max(0,r−p).

Indeed, take t=b−q in THREE-048. The decreasing term there is exactly the first three terms of this price. The increasing term exceeds it by r−p. Moving t down one loses at least 2a−p on the decreasing side and moving up one loses p on the increasing side, so this integer is optimal. The separate baseline is covered as well. For b≥1, b−q≥1 and b(c−2p)=(2a−p)q+r−p(b−q). In the other price regimes the baseline alone is exact.

For integer prices the slope is 2p+c+(2a−p)(c−p)/(2a). Relative to the line through the initial price with that slope, the downward correction is

    min((2a−p)r,p(2a−r))/(2a).

It returns to zero exactly at multiples of d=2a/gcd(2a,c−p), giving least period d. Price increments have the same least period since a periodic increment sequence has a periodic residual after subtracting its mean. For **any** integer d≥2 choose (d,d,d+2). Then the slope is the integer 3d+3 while the exact price retains period d in its correction. Thus unbounded periods need neither additional input bits nor an increasing number of available tests. The prices themselves vary with d. For d=5 successive increments repeat 17,17,18,19,19.

Run python3 -B closed.py >closed.log after compiling maj.cpp as in THREE-046. The quotient formula matches 5915 recurrence checks and all 40 retained SAMcalc three-bit plans. The first implementation closed0.py incorrectly added the correction to the maximum baseline instead of the 2p+c branch. closed0.log records the first discrepancy at (2,2,5), b=1, where the correct answer is 19.

## THREE-054 · Formal checks for the weighted price

Quotient.lean, MajorityPrice.minimizer, verifies the exact integer minimization for the stated sorted prices and quotient relation in THREE-053. Poly.lean verifies all twelve nonnegative polynomial inequalities in the homogeneous interval parametrization of THREE-050. Both compilations exited 0 without warnings. Quotient.log and Poly.log report propext, Classical.choice and Quot.sound. These checks cover the minimization and the auxiliary algebra. The adaptive recurrence and its invariants are derived in THREE-049–052. Replay instructions and the intermediate failed integer strictness step are in LEAN_INDEX.md.

# THREE-055–058 · Three observations of the cost of observation

Suppose we can ask how expensive it is to learn a majority. The answer is the optimal worst bill V_b from THREE-053 for whichever false-reply allowance b≥0 we name. The three positive integer prices a≤p≤c are hidden. Each quote is exact. The observer may use any deterministic computation and pays one unit per quote irrespective of b.

**Three adaptive quotes are necessary and sufficient to learn the entire infinite price sequence. No finite fixed list works. Both conclusions still hold on the nonaffine sequences alone, where learning the bill is equivalent to learning all three prices.** In the affine region, all ambiguity has a two-number description.

### THREE-055 · Inversion

Put S=V₀=a+p+c, s=V₁−2S=max(p−a,c−a−p) and λ=lim V_b/b. The affine cases p≥2a or c≥2a+p or c=p have λ=S+s and agree exactly when (S,s) agree. In the remaining cases, take L a positive multiple of 2a. By the quotient formula the final increment in a period, less S, is

    t = V_L−V_(L−1)−S = p−a+min(c−p,2a−p) = min(c−a,a).

Put D=t−s, E=S−4t−s and δ=λ−S−s. Here D>0 since p<2a, p<c and c<2a+p. The three lines below follow by substituting the active choices of s and t. In all rows E≥0.

| range | (a,p,c) | 2δ/D |
|---|---|---|
| I · c≤2a | (t+E/3,a+s,a+t) | 1−s/a |
| II · 2a≤c≤2p | (t,t+s,2t+E) | (t−s+E)/t |
| III · 2p≤c | (t,t+E/2,2t+s+E/2) | (t+E/2)/t |

In particular δ>0. The second value in the final column minus the first is E(1−s/(3t+E))/t, positive unless E=0, when the triples coincide. The third minus the second is (s−E/2)/t. Both II and III require E≤2s, and equality gives the same triple. These comparisons apply over the reals before discarding noninteger rows. Hence S,s,t,λ determine the triple.

The distinction matters. At prices ≤60 the first three statistics S,s,λ alone give 59 ambiguous nonaffine groups, including (15,25,52), (16,28,48), (17,29,46). Adding t leaves no collisions (inverse.py and inverse.log). At S=92, even the slope plus one common extra budget cannot always resolve all triples. In disjoint.log the three equal-slope pairs require respectively b mod 10 in {1,6}, {2,3,4,6,7,8,9}, {1,2,4,5,7,8,9}. The intersection is empty. This diagnostic concerns a budget fixed given S, before seeing λ. The search in decoder.py restricted intermediate periods to 30000. The three-pair reduction disjoint.py verifies the obstruction independently of that search cap.

### THREE-056 · Three quotes suffice

Ask for S at zero. Choose L divisible by 1 through 2S and larger than 16S³. A four-quote method would use 0,1,L−1,L. Instead ask just L+1 and L−1 after zero. Periodicity gives

    V_(L+1) = Lλ + V₁,       V_(L−1) = Lλ − t

where t=s on affine sequences. By THREE-053, λ has denominator at most 2S, so distinct possibilities differ by at least 1/(4S²). Since 0<V₁≤3S, the first displayed quote uniquely specifies λ by rational enumeration and then V₁ by subtraction. The last quote gives t. Apply THREE-055. This bound counts questions. The named budgets can be very large.

### THREE-057 · No fixed finite list

Given a largest named budget B take a≥6B+10. The triples (a,a,a+3) and (a−1,a−1,a+5) are nonaffine and have identical bills (3a+3)(b+1) throughout 0≤b≤B, since b(c−p)≤p in both. Even the affine triple (a+1,a+1,a+1) agrees there. The nonaffine sequences are distinct by THREE-055.

### THREE-058 · Two adaptive quotes fail

Here is a finite certificate that covers arbitrary integer budgets. Each row gives two different nonaffine triples, their common λ and a mask with a 1 at exactly those residues 0 through 11 where their bills agree. Subtracting λb from either bill leaves a function of b mod 12 by THREE-053.

~~~
(3, 4, 8) (3, 5, 7) 52/3 101101101101
(4, 5, 9) (4, 6, 8) 41/2 100110011001
(6, 10, 20) (6, 11, 19) 125/3 100011100011
(7, 13, 20) (8, 14, 18) 93/2 110011001100
(10, 10, 25) (10, 13, 23) 105/2 010101010101
(6, 8, 19) (9, 10, 16) 116/3 011000001010
(10, 19, 29) (12, 21, 25) 135/2 110000110000
(12, 14, 24) (12, 17, 21) 337/6 101010010100
(3, 3, 7) (4, 4, 6) 15 001100000110
(4, 6, 12) (6, 6, 11) 51/2 010100000000
(9, 12, 27) (12, 16, 22) 56 000000010010
(12, 22, 44) (12, 23, 43) 539/6 100000011111
(9, 15, 18) (10, 14, 19) 97/2 010000000011
~~~

Every pair of positions, including equal positions, is covered together by the ones of some row. Given the first budget i, retain the rows with a 1 at i mod 12. In each retained row the common first answer is an integer h>0. Multiply both triples in that row by H/h where H is the least common multiple of all retained h. Bills scale by exactly this factor. All first answers now equal H. Whatever second budget j the algorithm selects on this answer, a retained row also has a 1 at j mod 12. Its scaled triples remain different with distinct full bills, and the two answers coincide. Thus even access to unrestricted budgets cannot replace the third quote.

Evidence uses python3 -B in the SAMcalc 3.5 environment given above. The native menu has no operation for extending finite quote collisions to unbounded price rays. universal.py found a period-four cover with affine cases admitted. An initial missing combinations import was corrected. nonlinear.py retained only nonaffine rows and found a cover at 12 after trials at 2,3,4,5,6,8,10 (matching .log files). cover12.py verifies each row from closed.py and submits the 26 bill vectors plus slope column to SAMcalc ObservationPlan. cover12.log records witnesses for all 144 ordered pairs with slope included, and the inclusion-minimal sufficient observation sets for this finite table. The mask calculation and scaling step explain how a finite experiment controls a decision tree with infinitely many possible queries.


# THREE-059–061 · How much ambiguity can one slope hide?

### THREE-059 · Sharp threefold bound

Even with **real** positive prices, a nonaffine sequence with specified S,s,λ comes from at most three triples. The example at S=92 in THREE-055 attains three. To see this, use two branches.

    L · c≤2p, p=a+s, c=S−2a−s, a≥(S−3s)/4
    R · c>2p, p=(S−s)/2−a, c=(S+s)/2, (S−3s)/4<a≤(S−s)/4.

In both a>s. Write f=2(λ−S−s)>0. The formulas are

    L · f=S+s−3a−s(S−2s)/a,
    R · f=(S+s)/2−a−s(S−s)/(2a).

Each has at most two roots. If R has two, their product s(S−s)/2 is strictly less than ((S−s)/4)², forcing S>9s and s>0. At the R right endpoint the function is (S−5s)/4, so the common level must be at least that. If 9s<S≤10s, even the maximum of L is smaller, since

    S+s−2√(3s(S−2s)) < (S−5s)/4.

Squaring reduces this to (3S+9s)²<192s(S−2s), true by convexity and the endpoint checks. For S≥10s, L decreases on its domain since 3(S−3s)²>16s(S−2s). Its left endpoint agrees with the R formula at the same point, which lies strictly below the level when R has two roots farther right. Hence two R roots exclude all L roots. fibers.py and fibers.log give integer examples of the branch multiplicities through S=400. triples.py and triples.log found no threefold group with a common first dyadic departure through S=550. The argument below works regardless of that last observation.

### THREE-060 · A polynomial allowance bound for four quotes

For integer prices ask 0,1 and b=16S³+1. The correction in THREE-053 is at most S, so V_b determines λ by the spacing in THREE-056. If nonaffine, enumerate at most three triples by THREE-059. Take the product M of their 2a values, and ask M−1. All residuals return to zero at M, so the last answer identifies t and hence the triple. All four allowances are O(S³). Reducing the maximum allowance for three quotes remains open here.

### THREE-061 · Trials toward shorter budgets

The idea to identify S and λ then pick one distinguishing residue meets larger slope groups. groupscan.py 300 found a nine-element group at S=184, λ=213 with no single separator through b=500. That observation covers only the indicated budget range. Fixing S,s instead looked more promising. ambig.py 500 found a separating b≤15 for every group of equal S,s requiring extra resolution within slopes among nonaffine triples of total ≤500. This search only separates equal slopes, so by itself gives no guarantee between slopes.

For a same-branch pair, Vieta's root products above suggest a common multiple of periods. With P=2s(S−s)(S−2s), P is divisible by 2a for either root in every integer same-branch pair with s>0. Cross-branch pairs need separate treatment. For example S=208,s=30 and (33,56,119),(44,74,90) give periods 22 and 11, neither dividing P. Even using P−1 directly fails for S=706,s=56 and (161,164,381),(138,194,374), periods 46 and 23. See cross.py, cross2.py and matching logs. These scripts search only the cross pairs whose two smallest prices have gcd not dividing P. The menu lacks a symbolic common-period selection operation for variable price families, so these are enumerations using THREE-053.


# THREE-062–064 · The effect of removing the integer grid

Allow arbitrary positive real prices and exact real quotes, comparisons and arithmetic. On nonaffine inputs a finite adaptive computation still recovers all three prices, even when the residual never repeats. **There is no uniform finite bound on its number of questions.** Some affine bills cannot even be recognized after any finite number of questions.

### THREE-062 · One observation separates every finite list at fixed S,s

Take a finite list of distinct nonaffine triples with the same S,s. There are arbitrarily large positive integers m with all m(c−p)/(2a) simultaneously arbitrarily close to integers. Indeed partition the unit cube into small boxes and subtract two of sufficiently many orbit points in the same box. As boxes shrink, either these differences are unbounded or a difference repeats and gives an exact common period with all its multiples.

In THREE-053 the residual is continuous on the circle, including the join. Hence along this recurrence V_(m−1)−mλ tends to −t for each triple, using the same calculation at phase −1 as in THREE-055. Distinct slopes separate for m large. Equal slopes separate by their distinct t. Thus some single budget resolves the whole list, and enumeration of budgets with exact comparisons terminates. This also establishes inversion of the full sequence for real prices. It requires no arithmetic test of rationality.

### THREE-063 · Locating a finite list

Ask 0 and 1, then powers of two b=2,4,8,… until F_b=V_b−S−b(S+s)>0. This happens on every nonaffine input since λ>S+s. In the two branches of THREE-059 set

    (j,k) = (a−s,c−p) on L,       (p,a−s) on R.

In both cases 0<j,k<2a, j+k≤2a. On dividing bk=2aq+r with 0≤r<2a,

    F_b = jq + max(0,r−(2a−j)).

On R use the complementary remainder in THREE-053 and subtract b(c−2p) to switch the baseline. Since F_(b/2)=0 we have bk≤2(2a−j). Thus F_b=min(j,bk−(2a−j)). On R, j=p≥a, so bk≤2a and only the second expression is needed. There are at most **three** possible prices a. They solve respectively

    L · F_b=a−s    or    F_b=b(S−2s)−(3b+1)a−s,
    R · F_b=(b−3)(a−s)+(S−7s)/2.

All coefficients of a are nonzero because b is dyadic. Substitute back and discard candidates violating the price order, branch conditions or observed answers. Apply THREE-062 once. The three-candidate stage is attained at S=15,s=2,b=4,F_b=1 by (5/2,4,17/2), (3,5,7), (41/13,67/13,87/13). SAMcalc finds b=3 separates them. dyadic.py and dyadic.log record 7344 checks on triples through 47 with rational candidate reconstruction. The script also tries the redundant R cap and filters by the actual history.

### THREE-064 · Precise finite stopping boundary

If S≤5s then both nonaffine branches are impossible, by a>s and S≥3a+2s on L or S≥4a+s on R. Two quotes certify affinity here. If S>5s take a just below (S−2s)/3 on L. Then p=a+s<2a and c−p is arbitrarily small positive. Any prescribed finite set of budgets can be made to satisfy b(c−p)≤p throughout, giving the affine answers for S,s. At the endpoint c=p those answers are genuine. Thus no observer can certify that affine bill in finite time. Even with a nonaffine promise and any prescribed depth, follow that finite affine transcript and then choose two distinct nearby nonaffine triples. Both follow the transcript, hence there is no uniform depth bound. The distinction from the integer case arises already with rational prices of unbounded denominators.


# THREE-065–069 · A sharp horizon for reconstruction

Two different bills can agree for a long time, but that delay is almost entirely spent waiting for one to leave a straight line. **Once two nonaffine bills first depart together at budget m, two more steps suffice to distinguish them if m≥3, and five more always suffice.** This holds for real prices as well as integers. Both delays occur.

### THREE-065 · Reading the first positive excess

Use THREE-063 with S,s fixed and let m be the first positive F_m. Write h=2a−j. In the two branches, putting w=S−5s and x=a−s on L or y=a−s on R, we have

    L · j=x, k=w−3x, h=x+2s, k≤h.
    R · j=w/2+s−y, k=y, h=3y+s−w/2, y<h≤j, 4y≤w.

Here (m−1)k≤h<mk. The cumulative excess F_n is the length of [0,nk] lying in the intervals [h, h+j], [2h+j, 2h+2j], …, by the quotient formula. Thus F=F_m=min(j,mk−h), and on R it equals (m−3)y+w/2−s. Call L capped if F=x. On uncapped L, F=mw−(3m+1)x−2s. Each L case separately identifies x. R identifies y except when m=3. At m=3, F₄=F+y on R since F≤y and j≥h≥2y, so that exception takes one more step.

### THREE-066 · Resolving the branches

For m≥3, (m+1)k≤2h, so a capped L stays flat and an uncapped L increases. R increases since j≥h≥2y. For m=2 a capped L cannot tie R at departure. Indeed, setting H=w/2−s, L has x≥H/2 by k≤h, while R gives F=H−y<H/2 by h>y.

Consider uncapped L against R at any shared m and F. Use k for the L step. Substituting the two expressions for F gives

    4x=(m−1)k+2(3−m)y+F,     (6m−2)y≤(3m+1)k+3F,

where the inequality uses 4y≤w=3x+k. Thus k>y since F≤y (strict F<y at m=2). Also j_R−x=((m+1)k−2y−F)/2>0. The excesses one budget later are min(x,F+k) and min(j_R,F+y). Indeed, neither can yet reach the next interval since F< x and F≤j_R, with steps bounded by their respective h. Equality requires x=F+y. But then the L excess stays x through m+2 since

    (m+2)k≤2h+x    by    (2−m)k+2F≤x.

The R excess increases beyond x because x<j_R. This last delay is attained by (10,13,31) and (11,19,24) at m=4, first split 6.

### THREE-067 · The exceptional pair at m=2

Only a capped and uncapped L pair remains. Write their respective j as x and x+2e with e>0, and set a=s+x. The common F₂=x forces their k to be a+7e and a+e, with prices of the cheapest bit a and a+2e. The first k≤h forces s≥7e. The interval formula gives

    F₃ = x+min(x,(21e−s)₊)   versus   x+2e.

Equality requires x≥2e, s≤19e, with x=2e or s=19e. At step four the second excess is now 2x and the first at least 2x. Equality requires 2s+x≥28e (the next interval starts at 6a−x). This implies s≥13e given the previous alternatives. At step five we therefore get

    F₅ = 2x+min(x,(35e−s)₊)   versus   2x+4e.

Equality requires x≥4e, hence s=19e and then x=4e. Up to scale only (23,42,72) and (25,44,68) survive. Their excesses through budget seven are respectively

    0,0,4,6,8,12,12,16    and    0,0,4,6,8,12,12,18.

Consequently even with real inputs the first departure followed by a short consecutive window resolves all remaining ambiguity. With a promise of nonaffinity one can use doubling and binary search for m because F_b never decreases.

### THREE-068 · Sharp integer horizons

For sorted positive integer prices with known sum S the prefix V₀ through V_B identifies the whole bill for

    B=floor((S+6)/5)      with a nonaffine promise,
    B=floor((2S+2)/5)     without it.

The first bound is attained at every S=5d−1, d≥2, by (d,d,3d−1) and (d,2d−1,2d). The former departs at d+1, the latter at 2d. The second is attained for **every S≥52**.

Here is the upper bound for S≥29. Different S,s are already distinguished. With two L triples their k differ by at least three, hence the larger is at least four. The earlier departure is at most 1+S/10 because h=p<2S/5. If simultaneous at m≥3, one further step suffices. The case m=2 is covered by budget seven. With any R triple the earlier departure is at most

    4+(s−w/2)/y ≤ 4+max(0,S/5−7w/10) ≤ max(4,S/5+6/5),

using w≥4y≥4. This last estimate needs adjustment for one further step. In fact m_R=1+floor(h/y)=4+floor((s−w/2)/y). When w=4 and y=1, the L choices satisfy 3x<w and hence x=1, k=1. Their departure at 2s+2 exceeds the R departure s+2 for s>0, and R is unique. Otherwise w≥6 since w is even on R. This saves at least one step. In the case of a tie needing two extra steps, THREE-066 gives x=F+y≥2 and k>y, so w=3x+k≥8, saving both. Thus the promised bound holds. Against an affine bill the nonaffine departure suffices. On L, m≤p+1 and 2S≥5p+3 by p<2a and c>p. On R use the preceding bound. Small totals are covered by the finite check below.

For attainment without the promise, set p=floor((2S+2)/5)−1, a=S−2p−1, s=p−a. For S≥56 this gives 0≤s<a and S/7≤s<S/5 since s≥S/5−16/5. The nonaffine triple (a,p,p+1) departs at p+1. The affine triple (s,2s,S−3s) has the same initial line because 2s≤S−3s≤4s. The cases 52 through 55 follow by enumeration.

### THREE-069 · Checks and a correction

prefix.py included a formal affine placeholder for each S,s, even if no integer triple realizes the line. prefixnon.py removed it. Both logs cover totals through 230. classify.py 250 enumerated ties by branch and first departure (classify.log). ll.py varied the exceptional pair parameters (ll.log). No variable-budget symbolic collision classifier is in the menu. These scripts generate inputs and independently check the formula.

For the actual integer problem horizon.py generates all sorted triples at every sum from 3 through 100, merges only equivalent affine bills, and calls SAMcalc ObservationPlan.witness on each prefix up to the stated bound in both models. horizon.log gives S and the two least sufficient prefix endpoints, unrestricted first. For S<29 this is also the finite part of the argument. An initial assertion of attainment from S=35 in horizon0.py stopped at 36 (horizon0.log). The last failure is S=51, where budget 10 suffices instead of 20. The corrected threshold uses the explicit construction and enumeration above.


# THREE-070–073 · When the price quotes themselves can lie

There are now two levels of uncertainty. In a majority game, b answers to bit observations can be false. Outside that game, up to f reported optimal bills can be false. The second observer wants the entire sequence of true optimal bills. Repeated quotes are permitted and have unit cost.

### THREE-070 · Exact fixed quote count

Suppose the positive integer cost sum S has a known upper bound N≥197. **Exactly 6f+3 nonadaptive quotes are needed in the worst case.** For sufficiency use budgets 0,L−1,L+1 with L from THREE-056 chosen using N, each repeated 2f+1 times. For necessity consider these three pairs.

| triples | V₀,V₁,V₂ for each | common slope | only differing b mod 3 |
|---|---|---|---|
| (2,4,4) and (3,3,5) | 10,22,34 and 11,22,34 | 12 | 0 |
| (3,4,8) and (3,5,7) | 15,31,49 and 15,32,49 | 52/3 | 1 |
| (33,60,104) and (39,66,92) | 197,421,651 and 197,421,645 | 228 | 2 |

In every row V_(b+3)=V_b+3λ by THREE-053. If a residue is used at most 2f times, split its corresponding differing answers into two sets of size ≤f. Answer according to one triple on one set and the other on the other set. Both sources remain possible. This also gives a shorter version of the lower bound THREE-058 when affine bills are allowed, using the same scaling trick because any two residues miss a third.

### THREE-071 · Why the third pair was hard to find

Among integer bills the last pair is unique up to common scaling. More precisely, if two distinct bills agree at every b=0,1 mod 3, their prices must be the third pair times the same positive integer.

They share S,s,λ, hence both are nonaffine. Set J=2a−p, α=(c−p)/(2a). The defect is min(J{bα},p(1−{bα})) with braces denoting fractional part. At multiples of three the sampled phases form a cyclic group of size D, the denominator of 3α. Both have the same D by the zero set. If D≥2 the least positive defect is J/D, so J agrees. Furthermore 3α agrees modulo one for the two triples. Indeed if D=2 the step is forced. For D>2 the minimum occurs at just the phase 1/D when p>J, determining the step. At p=J it occurs at two phases, so both must have p=J, giving identical a,p,c already.

With J fixed, s fixes a on each of L,R. For a distinct pair let x be a on L and y on R. Then s=x−J>y−J and y>s, so 0<x−y<J. Equality of λ−S=a−J+Jα forces x−y=Jh, h either 1/3 or 2/3 by agreement of the steps. But c−p=S−5a+2J, so equality of λ also gives 2xy=J(S+2J). Using s=S−6y+2J gives S=x+6y−3J. Thus z=x/J satisfies

    2(z−3)(z−h)=z−1.

After multiplying the quadratic by three its discriminant is 313 or 265. Neither is a square, contradicting rational z.

This leaves D=1. Each nonaffine triple has period three, hence a=3u, p=3u+z, 0≤z<3u, with c−p=2u or 4u. For the first choice (S,3λ)=(11u+2z,36u+8z), for the second (13u+2z,45u+7z). Within each choice this is invertible. Write parameters (u,z) and (v,w) respectively. Then v=5u−2z, w=14z−27u. Equality of s means z=max(v,w). Taking z=v would give w<0. Thus z=w, 13z=27u and the listed pair follows.

### THREE-072 · Adaptive bounds

For bounded prices as above, at least 3f+2 adaptive quotes are needed. Use (2,2,4) as center with bills 8+9b for even b and 7+9b for odd b. The affine alternatives (1,3,3) and (2,3,3) differ on the even and odd budgets respectively. A transcript imitating the center for 2f+1 quotes leaves an alternative with at most f mismatches. Imitate that alternative for f more and both survive. Conversely using the three budgets from THREE-070 as a finite sensor table gives an adaptive upper bound 4f+3 by THREE-036 (certificate of all three entries). Off-table quote replies can be mapped to an allowed answer without increasing the number of errors. The sharp general adaptive count with false quotes remains open here.

### THREE-073 · Evidence and unsuccessful routes

mod3.py and mod3.log record the three-row-pair table, SAMcalc 3.5 ObservationPlan.fixed and verify for f=0 through 8, and the only pair through S=250 passing the 0,1 mod 3 test. For the search trail use python3 -B with the same import path. No symbolic price-mask search or fractional cover optimization appears on the native menu. The following are exact independent explorations of the formula, each with the matching .log retained.

- starquote.py (prices ≤52) found the two-alternative parity example but no three-alternative disjoint star in the sampled period groups. starfib.py found no such two-alternative star also sharing a completely uninformative residue at the tested periods.
- fibsep.py tested which first residues allow one more tailored query with known λ in bounded groups, including failures at first residue zero. largesep.py tested the V₁ and t fibers through prices 140 allowing a formal affine candidate. Negative test indices denote residues of the extended formula.
- agree.py found 80% agreement at period five in its sample. robust.py found no triple of disjoint difference masks with prices through 40 among the periods tried. quotelp.py solved fractional cover problems on minimal masks using exact rational pivots with a matching packing certificate at every tested period through 120 (prices through 42). quotelp2.py used a different pivot through 60. Every optimum in those tests was 2. Raising the search to include the third pair forces 3, attained by residues 0,1,−1 for a common period. The smaller finite optima were correct within their samples.

## THREE-114 · Separate diagnostic on quote certificates

Returning to THREE-072–073, consider all sorted integer triples with largest price at most 55 and period dividing L, grouped by equal slope. Deduplicate sequences and discard target bills identified by one quote. For each remaining target, each of 0,1,L−1 separately could start a two-quote certificate for L=3,4,6,12,24,30,60. Indeed collect all residues at which at least one competitor agreeing at the starting residue also agrees. Any missing residue finishes that certificate. See isolate.py and isolate.log using starquote.py. The second residue can depend on the target. A uniform two-question algorithm would have to choose it without knowing that target. This finite test leaves the general certificate bound open.

# THREE-074–078 · Information hidden from both the initial bill and its slope

Two natural summaries of a strategy are its cost when all observations are correct and its long-run cost per additional false answer. Even for a majority of three bits these summaries together can lose an unbounded amount of information. There is a sharp growth law for how much they lose.

For positive **integer** prices let M(N) be the maximum number of distinct entire bills sharing one initial sum S≤N and one slope λ. Then

    log₂ M(N) = Θ(log N / log log N).

The lower bound holds with λ=8S/7 and with all the bills in the constructed list distinguishable by the single quote V₁. Thus even on one fixed type of binary table, a single short-budget question can reveal an unbounded number of bits invisible to both endpoint summaries. The count concerns distinct bills, so equivalent affine triples contribute only once.

### THREE-074 · The quadratic structure

On the nonaffine region write

    J=2a−p,    K=(2a+p−c)/2,    z=λ−S.

Then 0<J≤a, 0<K<a. Conversely these inequalities reconstruct exactly that region by p=2a−J and c=2a+p−2K. THREE-053 gives

    S=7a−2(J+K),        z=a−JK/a.

This exposes a swap symmetry when both J and K are strictly below a and integrality is preserved. At fixed a, the sum and product specify the unordered pair. At varying a, the discriminant gives

    X=33a+8z−7S,      Y=2(J−K),
    X²−33Y² = (8z−7S)²−33S² = 16(S²−7Sz+4z²).             (7)

Recover a=(X−8z+7S)/33, p=(a+S−Y)/4, c=S−a−p. At real prices the same conic already produces a continuum. For instance the point (a,p,c)=(6,8,14) has S=28,z=4,X=34,Y=2. Multiply X+Y√33 by real numbers r near 1 while multiplying X−Y√33 by 1/r. This preserves (7) and keeps the prices strictly interior. Both X and Y increase with r near 1, so s=p−a=(S−Y−3a)/4 strictly decreases. Thus V₁ distinguishes the whole arc.

### THREE-075 · Integer upper bound

Let d be the reduced denominator of z, at most 2N by THREE-053. Set x=dX,y=dY, and H=d² times the right side of (7). Then x,y,H are integers, x,y=O(N²), and 0<|H|=O(N⁴) since √33 is irrational. Count the representations x²−33y²=H in this box.

For each g=gcd(x,y)>0 divide both coordinates by g and set h=H/g². With the resulting coprime coordinates u,v, v is invertible modulo |h|, and u/v is a root of T²=33 modulo |h| (use one class for modulus one). For any two solutions of the same h and root class, the quotient

    (u+v√33)/(u′+v′√33)
      = ((uu′−33vv′)+(vu′−uv′)√33)/h

has integral coefficients by that congruence and has norm one. Distinct absolute values of u+v√33 in a class are separated by a factor at least 2. Indeed a positive unit r>1 has (r+1/r)/2 an integer strictly above 1. The absolute values lie between a constant times N⁻² and a constant times N² by the nonzero integral norm and the bound on the conjugate. Hence each class contributes O(log N) solutions including signs.

For an odd prime not dividing 33 there are at most two roots at every prime power, since each root lifts uniquely by its nonzero derivative. At 3 or 11 there is only the first-power root, with no higher lift. At powers of two there are at most four, by factoring the difference of two odd squares (one of the sum and difference has exactly one factor of two). Thus the number of classes is at most 4·2^ω(|h|), with ω counting distinct primes. Summing over square divisors gives the useful exact simplification

    Σ_(g² divides |H|) 2^ω(|H|/g²) = τ(|H|),

because a prime of exponent e contributes e+1. Here τ counts positive divisors. For completeness split the primes at T=log N/(log log N)³. Smaller primes contribute O(T log log N) to log₂ τ, since each exponent is O(log N). Larger primes contribute at most their summed exponents, ≤log |H|/log T. This gives the upper bound (4+o(1)) log N/log log N in bits, including the O(log N) class size and possible affine bill. Logs without subscripts are natural.

### THREE-076 · Selecting independent perturbations

Fix 0<η<1. For all sufficiently large integers B we can choose at least c_η B^η integers n in [B,2B) such that each n²−33 has a prime divisor >B^η dividing no other chosen norm.

Here are the details so no prime-distribution estimate is needed. The logarithm of the product of the B norms is at least 2B log B−O(B). For odd primes p≤U=B^η count multiples of each p^j by the two-root bound above, at most 2B/p^j+2 occurrences. Since p^j≤4B² is necessary, their combined logarithmic contribution is ≤

    2B Σ_(p≤U) log p/(p−1) + O(U log B).

The prime 2 adds O(B+log B) using four roots. The sum over primes is ≤log U+O(1). To see this, put m=⌊U⌋ and sum the lower bounds for the exponents in m!, obtained by flooring m/p^j through j≤log m/log p. The total loss against m Σ log p/(p−1) is O(π(m) log m), where π counts primes. The elementary bound π(m)=O(m/log m) follows by noting that all primes in (k,2k] divide the binomial coefficient (2k choose k)≤4^k. Sum the resulting bounds on dyadic intervals above √m, counting the remainder trivially. Now log(m!)≤m log m gives the claim.

Consequently a positive fraction of the n have a prime factor above U. Each such prime occurs at at most 2B/U+2 positions. At each of those n there are at most log(4B²)/log U=O_η(1) such primes. Greedily choose an n and discard every n sharing any of its large primes. This gives the asserted size. With each chosen n associate

    R_n=(n+√33)/(n−√33).

All subset products are distinct. Otherwise cancel common factors and clear denominators. At a remaining n reduce the resulting identity of integer-coefficient expressions modulo its private prime with √33 replaced by n. Exactly one side vanishes since n−√33 vanishes, n+√33 does not, and every other norm is nonzero there. This is impossible.

### THREE-077 · Sharp order and a short readout

Choose k of the preceding integers with B of order k^(1/η), the constant large enough to guarantee k choices. Every subset product lies between 1 and exp(O(k/B)), which tends to 1. Apply these 2^k norm-one perturbations to 34+2√33 in THREE-074. The coefficients are rational with common denominator dividing

    D = ∏_(chosen n) (n²−33),

since R_n=(n²+33+2n√33)/(n²−33). Scaling all prices by 132D clears both inverse formulas and keeps S and λ common at 28·132D and 32·132D. For sufficiently large k every triple lies in the indicated interior arc and V₁ alone separates every subset. Since log S≤(2/η)k log k+O_η(k), taking any k up to (η/2−ε) log N/log log N with fixed 0<ε<η/2 gives S≤N for N large. Letting η approach one gives liminf at least 1/2 for log₂ M(N) divided by log N/log log N. Together with THREE-075 the order is sharp. THREE-080–085 refine this to the sharp leading constant.

### THREE-078 · SAMcalc evidence

Run python3 -B orbit.py with the stated SAMcalc import path. There is no native operation for synthesizing a family of price triples on (7). The script chooses twelve even n starting at 2400 with pairwise coprime norms and recursively forms all products using integer coefficient pairs. It verifies the chamber and common slope for every row by the quotient-rate formula and builds the two-column quote table using closed.py. orbit.log records n, D, endpoints, S, λ and V₁ range. On this 4096-row family S takes 282 bits. SAMcalc ObservationPlan.witness([0]) returns (0,1), witness([1]) returns None and minimal_sets() returns ((1,),). Uniform selection in this finite example therefore gives exactly 12 bits of information at budget one and zero at budget zero or from the slope.

### THREE-079 · Lean checks of the conic calculation

Conic.lean and Conic.log check both directions of the transformation (7) against the cleared price-rate equation, multiplicativity of the quadratic form, the perturbation generator identity and the integral unit norm of two same-class solutions after quotient divisibility. The counting argument, prime selection and chamber conditions are the paper derivations above. Replay with ../../../prep/lean-check Conic.lean from this peer directory.


# THREE-080–085 · The exact leading information loss

The open leading constant in THREE-077 can be determined. For the maximum number M(N) of distinct integer-price majority bills at a common sum S≤N and common limiting slope λ,

    log₂ M(N) = 2 log N / log log N + O(log N / (log log N)²).       (8)

As before, logs without subscripts are natural. A family achieving this precision can be fully separated at budget one. Thus (8) also describes the maximum number of bits that one such quote can supply within the joint fiber, up to the displayed error. For instance, the uniform prior on the constructed list attains the logarithm of its size. The proof exploits that the two quantities being held fixed and the hidden prices themselves satisfy the **same quadratic norm equation**.

### THREE-080 · Recovering the lost factor of two in the upper bound

Use THREE-075 with d the reduced denominator of z and H the nonzero norm of (x,y)=(dX,dY). Write L=log N. The extra information is that all x are congruent modulo d and all y vanish modulo d. Also gcd(H,d²)≤64. Indeed H=(8dz−7Sd)²−33S²d², so odd primes dividing d do not divide H. If 16 divides d, the exact exponent of two in H is six. Otherwise the exponent in d² is at most six.

Group the solutions by sign and dyadic magnitude of r=x+y√33. There are O(log N) bins by THREE-075. For distinct elements within a bin the norm of their difference is nonzero with absolute value

    |H| (r−r′)²/|rr′| < |H|.

It is a multiple of d². A divisor F of |H| can impose further divisibility. For each prime power p^e exactly dividing F label the solutions with at most e+1 labels so that equal labels give a difference norm divisible by p^e.

- If 33 has a square root t modulo p^e, label by the exponent of p in x+ty truncated at e. At label i, x−ty is divisible by p^(e−i). Both divisibilities survive subtraction. This covers p=2 as 33 is 1 modulo 8. Starting at exponent three, adding 2^(e−1) to an odd root toggles its square by 2^e modulo 2^(e+1).
- At an odd prime away from 33 a root modulo p lifts at every step. If there is none, divisibility of the norm forces both coordinates divisible by p^ceil(e/2) by repeatedly removing common factors. One label suffices.
- At 3 and 11 the valuations of x² and 33y² have different parity when both are nonzero. Divisibility by p^e therefore holds term by term and survives subtraction. Again one label suffices.

Choose F>64|H|/d² or F=|H| if the first choice is impossible. Equal labels then force identical solutions within each bin by the difference norm bound, using lcm(F,d²)≥Fd²/64 or simply F=|H|. We can do this with

    log τ(F) ≤ log τ(F₀) + O(L/(log L)²),    F₀≤O(N²).

Indeed, include first all prime powers whose prime exceeds exp((log L)²). Their total exponents are O(L/(log L)²) because |H|=O(N⁴). If necessary, add smaller primes one factor at a time until crossing the threshold or exhausting |H|. Before the last factor the product is at most 64|H|/d²=O(N²). Keep this product as F₀, charging the last factor separately. If large primes already suffice use F₀=1.

For a direct divisor estimate, charge each exponent e at prime p a budget e log p/log L in bits. For p≥L this pays for log₂(e+1). For L^(2/3)≤p<L, the largest deficit is at e=1 since log₂(3/2)<2/3. The total of these deficits is at most

    Σ_(p≤L) log(L/p)/log L = O(L/(log L)²)

by the prime counting bound in THREE-076, summing dyadic intervals. Smaller primes cost O(L^(2/3) log L) even without their budgets. Thus log₂ τ(F₀)≤2L/log L+O(L/(log L)²). There are at most τ(F) label vectors per bin. Including bins and a possible affine bill gives the upper estimate in (8).

### THREE-081 · Enough small primes for the construction

We need k different primes p>1100 for which 33 has a square root modulo p, each ≤C k log k for an absolute C. Here is an elementary derivation.

Let χ(n) be the product of the quadratic characters modulo 3 and 11, zero at multiples of either prime. For odd primes p outside 33, χ(p)=1 exactly when 33 is a square modulo p. To recall the sign calculation, for an odd positive a coprime to p, reduce ai for i=1,…,(p−1)/2 to signed residues of least magnitude. The magnitudes permute those i. By taking products, the sign is a^((p−1)/2) modulo p, which is the square character since the squares are exactly the roots of T^((p−1)/2)=1 by Fermat and root counting. By summing the reductions modulo two, the parity of the negative count is Σ floor(ai/p) modulo two. For a second odd prime q, the two floor sums with p and q exchanged count the rectangle of positive lattice points up to the two half-ranges on opposite sides of qi=pj. Hence the interchange sign is (−1)^((p−1)(q−1)/4). For q=3 and 11 the interchange signs cancel in the product.

The partial sums of χ have magnitude ≤3 by the 33-term period. Using the nonzero squares {1} modulo 3 and {1,3,4,5,9} modulo 11, the sum of χ(n)/n over the first period exceeds 1. The tail is bounded by 3/34 by partial summation. Thus C₀=Σ χ(n)/n exists and is positive.

Set r(n)=Σ_(d|n) χ(d). Summing over md≤x, first with d≤√x and then the remaining terms with m≤√x, gives

    A(x)=Σ_(n≤x) r(n)=C₀ x+O(√x).

Indeed floors and the series tail each cost O(√x) in the first part, and bounded partial sums control the second. Write Λ for log p at p^e, e≥1, and zero elsewhere. Expanding log(md) as log m+log d and using log n=Σ_(j|n)Λ(j) gives

    Σ_(n≤x) r(n) log n = Σ_(j≤x) Λ(j)(1+χ(j)) A(x/j).

The left side is C₀ x log x+O(x) by partial summation. Inserting A on the right has error O(x) since Σ_(j≤x) Λ(j)=O(x) by the prime bound in THREE-076 plus the smaller prime powers, and hence Σ Λ(j)/√j=O(√x) through x. Dividing by C₀ x and removing the bounded higher-power and exceptional-prime terms yields

    2 Σ_(p≤x, χ(p)=1) log p/p = log x+O(1).

Subtract the estimate at x/C₁ for a sufficiently large fixed C₁. The interval (x/C₁,x] contributes a positive constant or more. Each term there is O(log x/x), so there are Ω(x/log x) such primes. Taking x=C k log k gives the required supply.

### THREE-082 · Conjugate choices at half the previous height

For each selected prime p choose t²=33 mod p. Among pairs (i,j) from 0 to floor(√p) there are more than p values counting multiplicity of i−tj, so a difference (u,v)≠(0,0) satisfies u=tv mod p and |u|,|v|≤√p. Its norm is a nonzero multiple of p of absolute value ≤33p. If negative, multiply u+v√33 by √33, obtaining positive norm ≤1089p. Choose the sign giving two positive real embeddings. Denote the resulting element by g_p.

Use either g_p or its conjugate at each prime. Every product has the same positive norm Q≤(1089 C k log k)^k. The 2^k choices are distinct even after arbitrary multiplications by units of norm one. Indeed reduction at √33=t modulo a selected p makes just one of its two factors vanish. Neither coordinate of the original pair vanishes mod p and the possible √33 factor is invertible there. All other chosen primes exceed 1100, so none of their factors' norms is divisible by p. A unit is invertible as well. Thus each choice can be read separately from the product.

### THREE-083 · Using one product as the public information

Multiply each product by a suitable integral power of 23+4√33, of norm one with integral inverse. This puts its first real embedding in [√Q,(23+4√33)√Q). In coordinates u+v√33 this means 0≤v/u<4/23. Group the products by j=floor(65536 v/u). In the largest group multiply all products by the same element 65536−j√33. The new norm Q′ is common, positive and ≤65536²Q. Each new coordinate ratio lies in [0,1/100], since

    (65536 v/u−j)/(65536−33j v/u) ≤ 529/65536 < 1/100.

This loses at most a constant factor in list size. Choose any one resulting product W₀=u₀+v₀√33 to determine the public S,z. Use every resulting product W=u+v√33, including W₀, to determine a hidden triple. Before clearing denominators set

    (4S−14z)+2z√33 = (56+8√33) W₀,
    X+Y√33         = (34+2√33) W.

The two base elements both have norm 1024. The norm of the first left side is exactly 16(S²−7Sz+4z²), so (7) holds. Here S=28u₀+164v₀, z=4u₀+28v₀. Multiply all prices by 132 to clear the inverse formulas. The height of S is now O(√Q), instead of the full product of the individual norms.

For the chamber check divide all quantities before clearing by √Q′. Each u is then between 1 and 1.002, each v between 0 and 0.01002. Thus 28≤S<29.71, 4≤z<4.30, 34≤X<34.74 and 2≤Y<2.35. The inverse formulas give 5.9<a<6.4 and 7.8<p<8.6. Also c>p and c<2p, the latter equivalent to S<7a−3Y. So all bills are nonaffine with s=(S−Y−3a)/4. At fixed norm and v≥0 the coordinates X,Y strictly increase with v. The values of s, hence V₁, are all distinct.

### THREE-084 · Quantitative conclusion

There are at least 2^k/65536 bills at the resulting S, with

    log S ≤ (k/2)(log k+log log k+O(1)).

For L=log N choose k=floor(2L/(log L+C₂)) with a sufficiently large fixed C₂. Since log k+log log k≤log L+O(1), the height fits N. The output has k−O(1) bits or more, giving the lower half of (8). This improves THREE-077. The earlier construction keeps the additional condition λ=8S/7 exactly, while the sharp calculation lets the common slope vary with the family.

### THREE-085 · Finite example

sharp.py uses eighteen small explicit prime norms found by bounded integer enumeration. It checks distinctness and norm of all 262144 normalized conjugate products. For this sample it keeps the 3953 already in the interval 0≤v/u≤1/100, so no common multiplier is needed. The resulting 80-bit S is 753969088571180914150224 and λ is 862670406678741800164608. Every recovered triple passes the chamber and exact rate checks. SAMcalc 3.5 ObservationPlan on the V₀,V₁ columns gives witness (0,1) on the former, None on the latter and minimal_sets ((1,),). See sharp.log for all generators, common norm and extrema of the retained enumeration order. The analytic prime argument supplies the asymptotic construction independently of this particular selection.


# THREE-086–090 · The price ratio controls the amount of hidden information

Fixing a particular slope-to-cost ratio changes the answer even to leading order. Denote L=log N and G=log L. If the rational ratio λ/S is prescribed strictly between 1 and 6/5, the maximum in THREE-074 restricted to this ratio satisfies

    log₂ M_ratio(N) = (log₂ 3) L/G + O_ratio(L/G²).                     (9)

If instead the reduced denominator of λ/S is allowed to be at most h, uniformly for 6≤h≤N the answer is

    log₂ M_h(N) = [(log₂ 3) log(N/h) + 2 log h]/G + O(L/G²).           (10)

In particular h of size N^θ interpolates the leading coefficient linearly. For h≤5 there are no nonaffine cases, so M_h(N)=1 once N≥3. The lower constructions in (9) and (10) still need only V₁ to distinguish all the bills.

### THREE-086 · Ratio interval

Use j=J/a, k=K/a from THREE-074. Then

    r = λ/S−1 = (1−jk)/(7−2j−2k),     0<j≤1,   0<k<1.

We have 0<r<1/5. For the strict upper bound, 2−2j−2k+5jk is positive at both j endpoints for 0<k<1. Conversely for any rational r in this range start with j=1, k=(1−5r)/(1−2r) strictly interior. Take rational j slightly smaller and k=(1−7r+2rj)/(j−2r). This preserves r and strictly satisfies all inequalities. Scaling to S=1 gives a rational arc of the conic data.

We can select a rational point strictly inside one branch with V₁ strictly monotone along a small arc at fixed S,z. Indeed (7) has nonzero right side for rational r. The branch boundary c=2p is a line, and within each branch V₁ is a nonconstant affine expression on the plane in X,Y. Along the hyperbola with real embedding coordinate t=X+√33Y, such an expression is A+Bt+C/t with B,C not both zero. It has at most two stationary points. The boundary line intersects the hyperbola at most twice. Avoid this finite set in the preceding rational parametrization, which is injective since j is recoverable.

### THREE-087 · Upper bound with a denominator constraint

Write r=m/q in lowest terms, g=gcd(S,q), d=q/g and u=S/g. Then d is the denominator of z and

    |H|=u² B,       B=16 |q²−7qm+4m²| = O(q²)

in THREE-080. Keep the entire u² factor in the difference labels. From B select a divisor F by the same procedure there with threshold 64B/d². Then u²F suffices to distinguish every point within each bin, and the contribution of τ(F) is at most 2 log g/G+O(L/G²) bits because 64B/d²=O(g²). This holds even if the two parts share primes, by τ(u²F)≤τ(u²)τ(F).

For τ(u²), charge e log p/G multiplied by log₂ 3 for a prime of exponent e in u. For p≥L this covers log₂(2e+1) since 2e+1≤3^e. For L^(2/3)≤p<L the maximum deficit is at e=1 since log₂(5/3)<(2/3)log₂ 3, and summing as in THREE-080 gives the same error O(L/G²). The smaller primes are negligible at this precision. The resulting bound

    [(log₂ 3) log u + 2 log g]/G + O(L/G²)

implies both upper estimates by ug=S≤N and g≤q≤h, or by q constant.

### THREE-088 · Ternary choices with a prescribed ratio

Take k distinct generators from THREE-081–082. At each prime choose g_p², g_p times its conjugate, or the conjugate squared. These three choices remain distinguishable even after multiplication by units. Reduce at each of the two roots ±t modulo p. Exactly one of the reductions is zero for a squared choice, with opposite orientations, and both are zero for the middle choice. Other primes' generators contribute only invertible factors. Every product has norm D² where D is the product of the individual generator norms.

We use the following elementary recentering step. For positive norm Q and positive embeddings, normalize by integral units as in THREE-083. The first embedding divided by √Q then lies in a fixed compact interval [1,23+4√33]. Given any open interval about one, a finite list of positive rational-coefficient norm-one multipliers suffices to move every such normalized embedding into the interval, by compactness and density. Density follows from (1+t√33)/(1−t√33) for rational t in (−1/√33,1/√33). Some common multiplier therefore places at least a constant fraction of a finite family in the interval. Its denominator is bounded independently of k.

Choose a rational base point from THREE-086. Scale its S,z by D and multiply its X+Y√33 by the recentered products of norm D². After dividing by D the resulting points lie on the small monotone arc if the chosen interval is narrow enough. Clear all remaining denominators with one bounded common factor. Thus Ω_ratio(3^k) distinct V₁ values are obtained at a common S=O_ratio(D). Taking k=floor(L/(G+C)) with C sufficiently large gives (9) by the prime bound. The assumption of a fixed ratio is essential to the constants in this part.

### THREE-089 · Mixing the two types of choices

Take disjoint prime lists, with b binary choices as in THREE-082 and t ternary choices as in THREE-088. Let Q be the common norm of the binary products and D² the common norm of the ternary products. Independently recenter each list into a sufficiently small fixed neighborhood of one after division by √Q and D respectively. Retain the two constant fractions with single common multipliers. Form all pairwise products. After canceling the two common multipliers, the reduction argument at each prime still distinguishes every choice, even though unit normalization was performed separately on each sublist.

Use THREE-083 with W₀ equal to one recentered binary product times D, and W ranging over all the combined products. Common norm is QD². The strict chamber inequalities and monotonicity around the base values persist by continuity in this fixed neighborhood. In particular X+√33Y near 34+2√33 after normalization gives increasing X,Y as its positive embedding increases since its Y stays positive. Clear the bounded denominators. Then

    S≤C₀√Q D,        denominator(λ/S)≤C₀√Q.

Indeed S,z share the factor D after clearing, so the ratio can be formed from the binary product alone. This is why the two types contribute at different rates.

For precision take R=log h. With a sufficiently large constant C put b=max(0,floor(2(R−C)/(G+C))) and t=floor((L−R)/(G+C)). There are enough primes with each log norm ≤G+C by THREE-081–082, since b+t=O(L/G). For R≥C the constants fit both bounds above by C≥log C₀. Empty lists use the identity. This supplies at least b+t log₂ 3−O(1) bits. For R<C use (9) with ratio 7/6, valid at every h≥6. This establishes (10) with a uniform error.

### THREE-090 · Finite examples

ternary.py uses sharp.py to generate the factors. It enumerates all normalized choices before a direct small-angle selection, using no recentering multiplier in these examples. It checks distinctness, equal norm, cost order, common slope and the SAMcalc witness and minimal sets as in THREE-085. Eleven ternary choices give 2638 retained bills at an 87-bit S with ratio exactly 8/7. Ten binary and five ternary choices give 3727 at an 88-bit S with ratio 102408546344/89568101373. See ternary.log.

# THREE-091–097 · A long arithmetic record in a symmetric yes-or-no question

The next phenomenon needs **no variation in query prices**. Ask for the value of a Boolean function of Hamming weight on n arbitrary bits, at unit cost per bit observation with b false replies allowed. As in THREE-038, write V_b for its optimal worst cost. As a function of b this bill is eventually a line with periodic correction. Let P(n) be the largest least eventual period of the correction for any such target. Let Q(n) be the worst number of exact quotes at adaptively chosen nonnegative budgets needed to recover the eventual bill, given n. Two bills have the same eventual bill when they agree for all sufficiently large b. Write K(n) for the number of different eventual bills.

    log log P(n),  log Q(n),  log log K(n)
        are each asymptotic to  (log 2) log n / log log n.                 (11)

All logarithms here are natural. The construction stores independently selectable bits. A single quote can request any one of them by name. The exact price of learning the stored word under f false quotes is (f+1)k+f adaptively and (2f+1)k on a fixed schedule for k bits. The lower bounds allow arbitrary quote budgets, including those that mix many stored bits together.

### THREE-091 · Gap formula

Let the cuts be j in 1,…,n where the target differs between weights j−1 and j. Every cut set is realizable by alternating labels. Constant functions have bill zero. For a nonempty cut set put

    L=max(last cut,n+1−first cut),      d=n−L.

For every gap h between consecutive cuts i,i+h put r=min(L−i−h,i−d−1). Retain only the smallest r_h for each h. THREE-038 becomes

    V_b = n+(L+1)b + max(0, max_h [(d+r_h)⌊b/h⌋−(h−1+r_h)b−(h−1)]).       (12)

Indeed the two outer bands give the baseline. A gap in the forward direction has n−i−h=d+r, with r=L−i−h. Substitute ceil((b+1)/h)=1+floor(b/h). Reversing the weight axis gives the other possible r. The expression decreases weakly with r, justifying the compression.

If h=1 is present the full bill is n+(n+1)b. Otherwise b=1 determines L. A full bill also arises at d=0. Excluding those cases, let σ be the largest of zero and the gap slopes (d+r_h)/h−(h−1+r_h). When σ=0 the baseline alone is exact. When positive, the eventual winners are among the gaps having exactly that slope. Write C=d−σ. For any tied h,

    C=(h−1)(σ+h+r_h),      A_h=(d+r_h)/h=C/(h−1)−1,
    D_h(b)=h−1+A_h(b mod h).

The eventual bill is the line n+(L+1+σ)b minus the minimum of these D_h. In fact this holds at all b≥4n³. The initial constant and residue penalties of each gap together are ≤2n, while different slopes are separated by ≥1/n². Thus a quote at 4n³ identifies σ by rational spacing once L is known. A zero-budget quote can check constancy.

### THREE-092 · Few possible winners despite long periods

Write σ with reduced denominator q. Every possible winner has q dividing h, h−1 dividing the positive integer M=qC, and h(h−1)<C. In particular h≤1+√C. For every such pair of public parameters d,σ the number of candidate h is at most

    exp((log 2 + o(1)) log n / log log n).

Here is why q does not weaken the constant. Select a divisor F of M with M/F≤q. The labels gcd(h−1,F) distinguish candidates. Indeed after division by their common label two candidates have quotients dividing M/F, congruent modulo q since h−1 is −1 modulo q and the label is coprime to q. In [1,q] this forces equality. Choose F by including prime powers of primes above exp((log log n)²) first, then factors one at a time until F≥M/q=C. As in THREE-080 the large primes contribute O(log n/(log log n)²) bits and the last added small prime at most one bit. All other factors together are ≤n, so the stated estimate follows by the same divisor bound.

The least period divides the product of the candidates. The number of eventual bills is at most a polynomial in n for the public parameters times two raised to the largest candidate count, since any subset gives at most one envelope. This supplies the two counting upper bounds in (11).

### THREE-093 · Which candidates actually occur?

To learn the eventual bill, it suffices to ask at most one quote per candidate in addition to the public parameters, for all sufficiently large C. For bounded C the possible periods are bounded and a full common period suffices. All queries below can be made past 4n³ by adding a multiple of the candidates' least common multiple.

First consider a large candidate h>C^(1/4). There is a residue at which its defect is strictly smaller than every competing defect. Set a=1 for even h and a=2 for odd h. Start with a uniform residue b conditioned on b=a mod h, modulo a common multiple of all candidate periods which also includes enough prime powers for the restrictions below. Require the following additional conditions at primes p≤1+√C.

- If p divides h require the exponent of p in b−a to be exactly its exponent in h.
- At other primes avoid 0,1,…,a modulo p. In the case a=2 prescribe b=3 mod 4 at 2, and b=4 mod 9 at 3 if 3 does not divide h, in place of that avoidance.

These conditions have joint probability at least (log C)^(−O(1)) by independence over prime powers. Indeed the factors away from 2 and 3 are at least 1−3/p, and the sum of reciprocals through 1+√C is O(log log C) by the prime-counting bound in THREE-076 and dyadic summation. The special factors are bounded below by positive constants.

On this event no candidate has zero residue. If a=2 then residue one can occur only at divisors of 6, which have defect at least C/5−1 and lose to h. Any candidate with residue a divides h. For any smaller candidate with residue at least a the defect is strictly larger by strict decrease of x+a(C/x−1) on 0<x<√C.

For a larger candidate l, the only possible threat therefore has residue strictly above a and at most 12l/h. This follows from D_h≤6C/h and A_l≥C/(2l) for large C. Before the additional conditions the residue modulo l is uniform among l/g possibilities congruent to a modulo g=gcd(h,l). There are at most 12l/(hg) threatened residues strictly above a, so the probability is at most 12/h. The total across all competitors is C^(−1/4+o(1)), using the same divisor bound with C in place of n. This is smaller than the probability of the additional conditions. The required residue therefore exists, and finite search locates one. At that budget the candidate's presence is observable exactly.

Now the remaining small candidates cannot have a nontrivial mutual tie. Write x=h−1 and u=x−(b mod h), so D_h=C−(C/x−1)u. For two distinct small values x,y equality gives

    C(yu−xv)=xy(u−v).

The right side has absolute value at most C^(3/4), forcing yu=xv and u=v, hence both zero. Thus ties occur only at the common worst value C. With at least one known winner, ask wherever the remaining candidates could improve on the known envelope. There the best remaining candidate is unique. The answer either confirms or eliminates it. If there is no known winner yet, some winner must be present and b=0 modulo all periods gives a unique best among the remaining candidates. Iterate until no improvement is possible. This gives the query upper bound in (11).

### THREE-094 · A programmable family

Let D be a product of k distinct primes and M a positive integer multiplier. In this construction C=MD and d=C+1. Choose any n≥4(C+1), and a collection of pairwise nondividing h=Mu+1 with u dividing D. For each selected h we may independently include or omit a pair of cuts

    i=n−C−C/(h−1),    i+h.

Always include L=n−C−1. Use collections for which all cuts lie in the right half, the paired gaps are disjoint, their lengths are below √C and every connecting gap between pairs or to L exceeds √(C+1)+1. These conditions persist upon deletion. Then the selected gaps have r_h=C/(h−1)−1−h and slope exactly one, while the connecting gaps have negative slope. Suppose also C/(h−1)−1 exceeds the maximum selected length for every h.

At b=h the quote less the common baseline is exactly the indicator of inclusion of h. Indeed its own excess is one and every other gap has nonzero residue with penalty exceeding h. The same bit can be read arbitrarily late for nonempty subsets from the defect at b congruent to h modulo the common period. Its own defect h−1 can come only from that gap at a multiple of h. An empty subset has baseline alone, so all subsets give distinct eventual bills. On the full set, any eventual period must preserve each such occurrence, hence be divisible by every h. The exact least period is their least common multiple.

### THREE-095 · Making nearly the full divisor count visible

Here is a construction large enough for the constants in (11). Fix small δ,ε>0 with ε<1/4. Choose k distinct primes from a pool between k^(1+δ)/A and k^(1+δ) for a fixed sufficiently large A, of size at least k^(1+δ/2) for large k. THREE-081 supplies such a pool. Use the products u of exactly m=floor((1/2−ε)k) of the chosen primes. They all have size D^(1/2−ε+o(1)).

We can arrange that distinct products differ by a relative factor of at least 1+D^(−ε/2). To verify this, sample the k primes without replacement. Given two different m-subsets, cancel common indices. Put j=ceil(Bk/log k) with a sufficiently large fixed B depending on δ. If at most j indices remain per side, distinct integer products bounded by exp(O_δ,B(k)) already have the required relative separation. Otherwise condition on all chosen primes except j on one side. Failure of separation restricts their product to an interval of length less than one. Indeed the product is ≤exp(O_δ,B(k)) and the relative tolerance is exp(−Ω_ε(k log k)), uniformly over the pool. At most one unordered j-subset qualifies by unique factorization. Its probability is bounded by the reciprocal of the binomial coefficient choosing j from at least k^(1+δ/2)−k primes. This is ≤exp(−Bδ k/3) for large k, by the elementary lower bound (pool size/j)^j. Taking B large enough beats a union bound over 4^k pairs.

Next let M be uniform over the integers from 2^(5k) to 2^(5k+1)−1. For a fixed u we bound the expected logarithmic mass of prime factors of h=Mu+1 that are small or shared. At primes ≤T=2^(2k) count powers with multiplicity. Each power p^j up to the largest possible h divides h with probability at most 1/p^j+2^(−5k). Thus the expected sum of log p over those powers is O(log T)+O(T log(DM_max) 2^(−5k))=O(k) by THREE-076. For larger primes, sharing with Mv+1 requires p dividing u−v. Summing over each v≠u and over all powers of those primes gives at most

    2^k [log D/(T−1) + O(log D · log(DM_max) 2^(−5k))] = o(1).

This uses the geometric sum of reciprocal powers, with rounding cost per prime ≤log(DM_max+1) 2^(−5k). In contrast log h=Ω(k log k). Hence there is a multiplier for which at least half the products have a prime >T private to that h. Keep those products. The lengths are pairwise nondividing and their least common multiple exceeds 2 to the number retained.

They satisfy every spacing condition in THREE-094 for large k. In fact M=D^o(1), so lengths are D^(1/2−ε+o(1)). The positions relative to n−C are at distances D/u of size D^(1/2+ε+o(1)), whose pairwise separations are at least D^(1/2+ε/2+o(1)) by the first step. These dominate both the gap lengths and √C. The cuts are all to the right of the midpoint for n≥4(C+1).

Take k=floor(log n/((1+2δ)log log n)). The height condition holds for every sufficiently large n. The number of retained lengths is at least half the binomial coefficient choosing m from k. Its logarithm is k times the binary entropy in natural units at 1/2−ε, up to o(k), by summing log i via integral comparison. Let δ and ε tend to zero. This gives all lower counts in (11), with the query argument next.

### THREE-096 · The optimal cost of reading the record

For k independently selectable gaps, a quote of the full-set bill distinguishes deletion of at most one gap. Only a unique maximizer in (12) can change the value and all newly merged connecting gaps stay ineffective. Thus a deterministic observer reading the entire record requires k quotes, attained by the individual budgets. This argument works for the eventual bill even when arbitrary transient quotes are permitted.

With f arbitrary substitutions of the quoted values, a fixed schedule needs k(2f+1) since the full word and each one-deletion neighbor must differ in at least 2f+1 places, with disjoint supports. Repeating the bit probes attains this. Adaptively, imitate the full word for k(f+1)−1 queries and some neighbor has at most f mismatches. Imitate that neighbor for f more queries. Both remain possible, giving the lower bound k(f+1)+f. For the upper bound query each individual budget until one answer reaches the current remaining fault allowance plus one. It must be correct. Deduct the dissent count from the allowance before moving on. Each coordinate costs at most f+1 plus the dissent count, and the dissent counts sum to at most f.

### THREE-097 · Checks

gaps.py compares (12) with both direct cut evaluation and the existing formula.py implementation of THREE-038 on every nonempty cut set through n=10, budgets 0…9 and 10²⁰+29. All 22396 comparisons agree (gaps.log). The native contracts have no gap synthesis operation on succinct symmetric targets. readbits.py constructs concrete gap sets, checks filler and slope conditions and tests each named budget as well as adding one period and its square. At n=2882884 the 18 lengths give least period 5210082952357169235779430. At n=83691159552004 the 286 lengths give a 1002-digit least period (full value in readbits.log). On the first four selectable gaps in the smaller example, querying the direct cut formula generates 16 possible quote rows. SAMcalc 3.5 fixed, adaptive and verify give costs respectively (4,4), (12,9), (20,14) at f=0,1,2, agreeing with THREE-096. These are computations on the observers' quote table. The derivation of the underlying optimal bit strategy is THREE-038–041.


# THREE-098–101 · Information that disappears completely from late quotes

The entire family of symmetric n-bit bills carries **Θ(n^(1/3) log n) bits** in the sense of the logarithm of its cardinality. This much can be hidden from every budget b≥O(n^(1/3)) simultaneously. Yet identifying an unknown bill by adaptive quotes can require Ω(√n) questions, even given the whole eventual bill. In particular the number of necessary quotes can grow faster than the total number of bits needed to name any of the bills.

### THREE-098 · Packing upper bound

In (12) ignore nonpositive gap slopes. There are at most H different lengths below H. Each retained gap of length at least H≥2 has r_h<d/(H−1). The corresponding disjoint intervals of cuts are near one end or the other. At each end their nearer endpoints are separated by at least H, so at most 1+d/(H(H−1)) intervals per end qualify. Take H of order n^(1/3). Recording L and all the remaining (h,r_h) needs O(n^(1/3) log n) bits.

### THREE-099 · An array of independent digits

Use an integer H≥10, p=3, d=100H^p, n≥5d, L=n−d. Make a left gap of length H with r=65H^(p−1)−H+1. Specifically insert the cuts d+1,d+1+r,d+1+r+H and L. The length-H term has (H−1+r)=65H^(p−1). For all integer h in [1.7H,1.9H] it is negative at b=h because (d+r)−65H^(p−1)h−H+1<0. From b≥3.4H onward it dominates every additional term below. Indeed its slope is at least 35H^(p−1), its defect at most d+r+H, and the other slopes are ≤H^(p−2)+1.

For each integer h in that interval independently pick x_h in {0,…,H−1}. Put

    r_h=floor((d−h²)/(h−1))−x_h

and insert the right pair L−r_h−h,L−r_h. At b=h its excess is

    1+((d−h²) mod (h−1))+x_h(h−1).                             (13)

This follows directly from (12) and gives the claimed slope bound by adding h−1 and dividing by h. That excess is positive but ≤H(h−1), whereas r_h≥50H². Hence the next step is negative and remains so until 2h. Before h its contribution is negative as well. The baseline left gap already dominates at 2h. Thus each x_h affects **only** the single quote b=h.

To check that no stray gap interferes, the outer filler at either end has length at least 50H², and the central filler has length at least d. For the intermediate fillers rewrite the floor as floor((d−1)/(h−1))−h−1. Consecutive r_h decrease by more than 25H after allowing the full digit variation, so the fillers exceed 23H and have depth at least 50H² on the right. All these fillers have negative slope by (12). The placements are on the specified halves since the depths are less than 70H² and n≥5d. The terminal cuts give exactly the desired d.

Taking H=floor((n/500)^(1/3)) yields the matching information lower bound. The digit array is exactly a table of independent H-ary symbols as viewed through quotes. With k positions and f corruptions its adaptive and fixed retrieval prices are k(f+1)+f and k(2f+1) by the same reasoning as THREE-096, choosing any single change per position for the lower bound. In particular an entire tail can be known without revealing any of these digits.

### THREE-100 · Locating one exceptional quote

Repeat with p=2 and insert at most **one** additional right pair, choosing any h as above and x_h=0. The left gap estimates still apply, r_h≥50H, and there are no intermediate fillers. The excess (13) is at most h−1, so it disappears at the next budget, then the left gap masks all later repetitions. Relative to the case of no insertion the only altered budget is h. With k possible positions, following the no-insertion transcript forces k quotes even adaptively. Taking H=floor(√(n/500)) gives Ω(√n). This is a different realization of the single-position observation problem in DRX-000120 FOUR-085, using a symmetric Boolean target and the adaptive bill.

### THREE-101 · Evidence

transient.py evaluates the original symmetric cut expression through direct in gaps.py. For H=10,20,40,80,100 it cycles through every allowed digit at every position, checks (13) and compares three tail samples to the common bill. For the single-position construction it checks all budgets below 5H against every insertion. On three positions with three allowed digits at H=10 the 27-row SAMcalc quote table gives verified adaptive and fixed prices (3,3), (7,9), (11,15) for f=0,1,2. See transient.log. The proof of the common tail is the slope and defect comparison above.


# THREE-102–107 · How long before the periodic bill takes over?

Define the last transient budget of a symmetric bill as the last integer b≥0 at which it differs from its eventual line plus periodic correction, extended backwards. Use zero if there is no such budget. This extension is unique since two eventual representations have the same slope and can be compared on a common period. With X=√(n/2) the largest such budget T(n) over symmetric Boolean targets on n bits satisfies

    T(n)= X⁴ − (1+o(1)) X^(7/2).                              (14)

The leading term is n²/4. Curiously the first correction comes from an integer spacing constraint among nearly equal rates. An extremizing family uses just four cuts.

### THREE-102 · Bounding a late crossing

Use (12) with 0<σ<d and no unit gap, as the other cases have no transient. The minimum eventual defect is at most C=d−σ since every winning term has that maximum defect. If the baseline itself exceeds the eventual expression then b<d/σ≤d(1+√d) by the denominator bound. Otherwise a positive-slope nonwinner beats it. Take the length of that term and of any winning term, denoting the larger by m and smaller by k. They are distinct since only the closest gap of each length is retained. Write t=m−k. Both lengths are below √d+1. Their slope difference is at least 1/(mk), so b<d m k. The bound already gives T(n)≤X⁴+O(X³) since d≤X².

### THREE-103 · The second term cannot be avoided

It suffices to examine sequences with b≥X⁴−O(X^(7/2)). We then have d=X²−O(X^(3/2)), m,k=X+O(√X), t=O(√X), r_m,r_k=O(√X) by positive slope. Also the rate difference must equal exactly 1/(mk), since twice that excludes these budgets. Set

    A=d−(m−1)(m+r_m),
    B=(k−1)(k+r_k)−(m−1)(m+r_m)
     =(k−1)u−t(t+1+r_m),          u=r_k−r_m−2t.

The two slopes are A/m and (A−B)/k, so |mB−tA|=1. Here A>0 is O(X^(3/2)). Thus B≥0, and B=0 would give t=A=1 and (k−1)u=2+r_m, impossible for large X. Hence u is a positive integer.

Pass to any subsequence on which t/√X, r_m/√X, A/X^(3/2) converge to a,b₀,c respectively. Dividing the equations gives B/X→ac and u→a(a+b₀+c)≥1. In particular a>0 and a+b₀+c≥max(a,1/a)≥1. On the other hand

    d−mk=mt+(m−1)r_m−m+A.

Consequently the lower limit of (X⁴−d m k)/X^(7/2) is at least one, since X⁴−d²≥0. This argument applies to every convergent subsequence of the bounded parameters and gives the required upper bound on the last transient.

### THREE-104 · A delayed one-unit excess

Choose a positive integer s, let t=s²+s−1, and take k congruent to s+1 mod t. Set

    m=k+t,    r_m=0,    r_k=2t+1,
    B=k−1−t(t+1),    A=(mB−1)/t,    d=m(m−1)+A.

Indeed mB≡s(s+1)≡1 mod t, giving an integer A. Assume A>B>0 and n≥2d+10m as will hold below. Use cuts

    d+1+r_k,   d+1+r_k+k,   n−d−m,   n−d.

The middle filler is longer than m and has strictly lower slope than m by at least one. The endpoint L=n−d fixes the baseline. The two indicated gaps have the required depths. Gap m wins by 1/(mk) over k. At

    b=(d−k)mk−Ak

we have b≡−1 mod m and b≡0 mod k. Thus the m-defect is d−A/m while the k-defect is k−1. Subtracting b/(mk) leaves exactly one unit in favor of the slower gap. In this family with m,k∼X and d∼X² the other terms are already strictly below. This is the last excess. At b+mk the difference becomes zero, and for intermediate budgets at least one defect moves away from its extremum by at least one since m,k are coprime and penalty steps exceed one.

### THREE-105 · Fitting every sufficiently large n

We need t∼√X, m=X−o(√X) with enough slack for A. Put T=X^(1/4). On the interval [T−2√T,T−√T] there is an integer s with

    T^(−1/8) ≤ fractional_part(X/(s²+s−1)) ≤ 2T^(−1/8).

Here is an elementary mesh argument. Subtract 3s², which does not change the requested fractional part. The resulting function f has second derivative between 20/√T and 55/√T for T large. Indeed the second derivative before subtraction is X(6s²+6s+4)/(s²+s−1)³, giving 6+24(T−s)/T+O(1/T) there. Thus the consecutive first differences on the integers increase by between 20/√T and 55/√T by integration. Within the middle half they cross an integer j. Starting at the first difference at least j, subtract j times the argument too. Over the next ceil(T^(1/4)) steps this adjusted sequence rises by more than two, with individual increments O(T^(−1/4)). These steps stay in the interval and cannot skip every translate of the displayed target interval. This gives s.

Take m=t floor(X/t)+s+1. Then t∼√X, X−m is of order √X T^(−1/8), and k=m−t satisfies the desired congruence. Since X−t² is of order X/√T, B is positive of this order. Hence A=O(X^(3/2)/√T) and A>B. The slack X²−m² dominates A and m, giving n≥2d+10m. We have X²−d=o(X^(3/2)), k=X−(1+o(1))√X, so the budget in THREE-104 gives (14). For an alternative coarse construction, taking t a power of 11 of order √X with t≤√X/2 permits k(k−1)≡1 mod t, lifting the simple root 4 modulo 11. Choose k in that progression a sufficiently large constant times √X below X to absorb A=O(X^(3/2)). This gives the order of the loss. The mesh argument obtains its constant.

### THREE-106 · Correction and the endpoint-balanced variant

An earlier bound assumed that both outermost cuts are at d+1 and n−d. It applies to this restricted class. In the unrestricted problem the first cut can move, as in THREE-104. For the endpoint-balanced class the maximum last transient is instead asymptotic to (√5−1)n²/8.

Indeed if b is of order n² then the two near-tied lengths in THREE-102 are of order √d, with rate difference O(1/d). Let w be the smaller width of the two gaps immediately adjacent to the two endpoints. Its slope is d/w−w+1. Thus w≤√d+1 for these long transients when an endpoint gap competes, and in general the winning slope is at least max(0,d/w−w+1). Two distinct depth-zero gaps differ in slope by at least one, so at least one near-tied length l has positive depth, at least w. Its slope is at most d/l−l+1−w(1−1/l). Put v=w/√d. If w is unbounded relative to √d then no such positive slope is possible. Otherwise comparison gives

    √d/l−l/√d ≥ v+max(0,1/v−v)−o(1) ≥ 1−o(1).

Hence l/√d≤(√5−1)/2+o(1). Together with the other length bound this gives the stated upper constant.

For attainment choose a large fixed integer q. Choose integers a,c coprime to q,q−1 respectively, with a/q just above φ=(1+√5)/2 and c/(q−1) just above 1+a/q. The excesses can be made arbitrarily small as q grows. Indeed inclusion-exclusion gives the count coprime to Q on an interval of length εQ as εQ∏_(p|Q)(1−1/p)+O(2^ω(Q)), positive for every fixed ε>0 and large Q by the divisor estimate in THREE-075 and the product bound ≥2^(−ω(Q)).

Choose t along the arithmetic progression making

    k=(at+1)/q,    r=(ct−q²)/(q−1)

integers. Existence follows by the two coprimalities and consecutive moduli. Also gcd(t,q(q−1))=1, hence k(k−1)r≡1 mod t by substitution. Set m=k+t and B=(k−1)(k+r)−m(m−1), A=(mB−1)/t, d=m(m−1)+A. These are integers with r>m and A>B>0 for large t. Indeed with x=a/q and y=c/(q−1), the leading coefficient B/t² tends to x(x+y)−(x+1)², positive since y>x+1 and x>φ, approaching zero with the excesses. Use THREE-104 with r_k=r and insert d+1 too. The new outer gap r is wider than m, so it cannot compete at the late crossing. Choose the largest t in the progression with 2d+10m≤n. For fixed sufficiently close ratios, n∼2d as t grows. Then let the excesses tend to zero. The ratio mk/d tends to φ/(φ+1)=(√5−1)/2, giving the matching lower bound.

### THREE-107 · Computations

delay.py and delay.log search pairs of candidate terms with first visibility through 10d on six d values. In particular (h,r)=(4,9) first exceeds zero and (2,37) at b=65 for d=40. This is a term comparison, with no claim of simultaneous realization of every pair in that sweep. onset0.py and onset0.log initially tested all filler slopes as negative. The first balanced example triggered an assertion since wider filler gaps can have positive but smaller slopes. onset.py corrects the test to compare widths, giving the ten examples in onset.log. The unbalanced examples there use k=t²+t+1+s. fit.py and fit.log scan the interval in THREE-105 at eight heights, check the one-unit excess and six later samples using direct cut evaluation. The normalized loss at the largest tested height is about 1.00040024. No native symbolic last-crossing search was listed. These are independent exact arithmetic checks with only the displayed ratios converted to floating point.

# THREE-131 · Reproduction and corrections

All local references resolve from the THREE folder of DRX-000120. Use Python 3 with -B and PYTHONPATH=$PROJECT/samcalc3_5. The retained SAMcalc version is 3.5.0. The live Duck controller lists one THREE return, THREE_CUBE8, reported under THREE-001. None of the local failed trials was submitted as a declared native control.

The action-grid filenames from THREE-045 were reused by THREE-121. The original exploratory action file and log are no longer present. The retained pricegrid.cpp and maj.cpp use identical cost recurrences. rebuild_actions.py checks that identity and generates majority_actions.cpp, recalculating the minimizers for the states in pricegrid.cpp. Both pricegrid.log and maj.log matched a new run. The replacement table covers margins x=0 through 7, y=−8 through 6 and z=6,7,9,11 at eleven errors, prices 1,1,2. It supplies the strategy diagnostics. The mathematical derivation in THREE-048–053 uses the separate invariant calculation.

From this folder bash replay.sh >replay.log 2>&1 regenerates selected logs under replay/ and compares them with the originals, using the compiled majority recurrence. The eleven computational replays (six, convolution, repaircheck, trio, threshold, hierarchy, formula, closed, readbits, transient, fit) and six Lean checks (Lemma, Poly, Quotient, Conic, Repair, Runs) returned byte-identical logs. This is a consistency check of the named artifacts. The mathematical scope of each Lean result is given with the corresponding argument and in LEAN_INDEX.md.

For follow-up, the largest unresolved gaps here are the optimal constant at three public-message changes (THREE-128), the feedback order from twelve changes (THREE-118), and exact adaptive price identification with corrupted quotes (THREE-072). A practical improvement for SAMcalc would be a common-record design operation returning both the proposed extra column and a collision witness on failure. When cells are binary linear, a kernel basis or a finite-state table can stand in for exponentially many rows. The six-symbol overhead calculation shows how to check such a table without trusting the search.

# THREE-132–134 · Early handoffs and their final scope

## THREE-132 · One change over a larger alphabet

The field construction sent in outbox.jsonl line 2 also works on q=2^m symbols for positive n divisible by m. Each segment hides a fixed nonzero binary direction in GF(q), or merges just one pair. Split into blocks of m, choose a binary basis w₁,…,w_m and transmit Σ wᵢ xᵢ per block plus **one global** sum of all wᵢ² xᵢ. These use n+m bits. A constant-direction block is resolved by the first equation, as in THREE-001. At most one block contains a switch. Its two runs contribute differences along directions α and β, so equality of both checks requires

    A α+B β=0,       A² α+B² β=0,

where A,B are the sums of basis elements at the changed symbols on their respective sides. If both supports are nonempty A,B are nonzero and distinct by disjointness and independence. The determinant AB(A+B) is then nonzero. If just one is nonempty the first equation already fails. This covers pair mergers by their difference directions. A clique with one coordinate arbitrary and a fixed pair throughout the remainder gives n+m−1 as lower bound in bits. THREE-004 attains that lower bound at m=2 for n≥3, also at odd lengths.

## THREE-133 · A proposed potential for properties

outbox.jsonl line 28 recorded the following test. For each live row x, take τₓ as in THREE-035 but cover only live rows with a **different target**. When at least two targets are possible, Pₓ=rₓ−1+τₓ is a lower bound by imitating x until just before the cover is complete and then imitating a surviving different target. A mismatching reply lowers Pₓ by at least one or eliminates x, since demands only decrease. A matching reply to a query from a minimum multicover also lowers Pₓ by at least one if the situation stays nonterminal. Remove the used copy from the cover, since each covered rival that disagrees lost a life. Thus a query belonging to some minimum multicover for each maximizing row makes max Pₓ drop by at least one. If such a query exists at every reachable nonterminal stage this attains the bound. This is a sufficient condition. The symmetric price in THREE-038 uses a separate proof with first visits and margins.

## THREE-134 · Which preliminary observations were replaced?

The W=2 concern in outbox.jsonl lines 19–22 led to THREE-032–034. At H(1)=2 every triple is separated by some single query, since otherwise assigning unit weights to that triple is feasible in F. The five-row trial has partitions 125|3|4, 345|1|2 and 12|34|5. If a feasible vector had mass above two, each required answer group would have more than half the mass, forcing 125 and 345. This excludes both 34 and 12 as well as the singleton 5 on the last query. The pair lower bound gives equality. The potential sketches in lines 21–22 were superseded by THREE-033. The preliminary claim in line 41 should read **V₁=2S+s**, with the symbols of THREE-055. The four-query route there was superseded by THREE-056. Lines 44–46 are reconciled by THREE-063–064, and the endpoint assumption in lines 61–62 is removed by THREE-104–106.


## Verification record for THREE-131

For the joined report, resolve local evidence relative to GEN7/Run_120/duck_run_20261230T042736Z/peers/THREE. The replay used Python 3.12.3, g++ 13.3.0, SAMcalc 3.5.0, Duck 2.3.5 core 0.11.3 and the run's prep/lean-check launcher. The following commands use the retained evidence. The first two need only the local files.

    sha256sum -c EVIDENCE.sha256
    python3 -B check_evidence.py

EVIDENCE.sha256 covers 296 primary sources, inputs, logs and archives. The report and indexes are outside this fixed list. manifest.sh records how it was created. Do not regenerate it when checking the evidence.

For replay with the installed tools, compile the stand-alone cost programs with g++ -O3 and -o followed by the stem as in THREE-046. Use maj.cpp, pricegrid.cpp and majority_actions.cpp. Then run the scripts from the peer directory.

    bash replay.sh
    bash replay_aux.sh
    bash replay_plans.sh

The second script includes ./native show THREE_CUBE8, which read the saved return without resubmitting. replay.log, replay_aux.log and replay_plans.log give 17, 19 and 12 byte-identical log comparisons respectively, including all six Lean files. The three compressed SAMcalc archives (critical, threshprice and weightcheck) also match exactly **after decompression**, covering 27+33+366=426 plans. The weightcheck recurrence and comparison about the 21 departures from the baseline use the saved price ranges and six-bit truncation described in THREE-046. The replay scripts write under replay/. For results with an expensive or deliberately interrupted search use the per-section reproduction instructions. All 134 result IDs correspond to report headings and have index entries. The early field and potential handoffs are grouped at the end because their scope differs from the main proofs.

As a separate check of the discovery path, fresh stdout matched the original files in all eight direct comparisons below. No extra log copies are needed for these checks. The first three verify the prefix ranking, the residual seven-position lists and the sequence of Walsh search improvements. The others include the unsuccessful shorter-prefix design and the early crossing search.

    export PYTHONPATH=$PROJECT/samcalc3_5
    g++ -O3 -mpopcnt five8.cpp -o replay/five8
    g++ -O3 -mpopcnt repair.cpp -o replay/repair
    replay/five8 | cmp five8.log
    python3 -B seven.py | cmp seven.log
    replay/repair 500 <seven.log | cmp repair.log
    for f in menu odd pentad_exact invariant delay; do
      python3 -B "$f.py" | cmp "$f.log"
    done
