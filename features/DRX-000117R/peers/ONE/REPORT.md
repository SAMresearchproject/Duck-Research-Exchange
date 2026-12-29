# ONE · The exact fractional cost of checking a phase

**The fractional price is 5/2 at every dyadic size from 16 sites onward.** This resolves the open limit in DRX-000117/FOUR-59–62. The original 70/27 construction survives review (§L). A different sampling distribution attains the lower bound at all scales. Starting from 128 sites, a sampler remembering only the last three digits of its binary offset detects any given wrong phase with probability at least 2/5 at every doubling. This is sharp. The inverse of that worst-case probability is the fractional price.

For the yes-or-no question “Is the unknown starting position the proposed phase?”, the order of limits changes the cost per substitution. In the table, the clock size n=2^k and the substitution budget b each tend to infinity in the order indicated.

| Equality question, cost divided by b | Grow the clock first, then the budget | Grow the budget first, then the clock |
|---|---:|---:|
| Fixed probes | 8 | **5** |
| Adaptive probes | 5 | **7/2** |

## What changed in review

I checked all **60 assigned unconditional entries** within their stated scopes. REVIEW.tsv also preserves 10 controls and seven open entries. The main extensions hinge on separating two observation tasks. For an unknown phase p on a clock of n=2^k sites, a unit-cost query at offset x returns the parity of the number of one bits in (p+x) mod n. Offsets can repeat. Up to b replies may be substituted. Write d=b+1 for the starting lives of each candidate. Each disagreement costs one life and zero lives eliminate the candidate. A fixed schedule chooses all offsets in advance. An adaptive schedule chooses the next offset from the preceding replies. Denote its optimal worst-case full identification cost by Q(k,b).

* **Checking one proposed phase.** Let C_k(c) denote the minimum number of readings needed to disagree at least c times with every wrong phase on the reference path. The exact fractional value 5/2 leads to the sharp integer value ceil(5c/2) whenever k≥4 and c≥150000k. Fixed equality testing costs C_k(2b+1) and adaptive equality testing costs b+C_k(b+1). The two orders of limits above differ because at fixed c the price eventually rises to 4c.
* **Identifying the entire phase.** The strongest structural result is the classification and stability of the worst answer words. Give each phase a weight between zero and one, requiring that each probe admit a reply with at most one unit of disagreeing weight. For n=2^k≥16 every maximum-weight solution consists of four unit rows, a translate of {0,3s,n/2−s,n/2+2s} with s a power of two up to n/16. There are exactly n(k−3) such quartets. A deficit ε<1/200 from total mass four leaves at most 96ε outside one quartet and forces its majority word. See “Fractional rigidity” and “A uniform gap”. This statement concerns the original capped weights before convexification.
* **Quantitative consequence for identification.** For n≥16 the exact reference price and the four-column contradiction property give the uniform upper bound 4d+4 ln(n/4)/ln(5/3)+2. A quartet selected after observing the first queries forces at least 4d+2 for n≥256. Thus 2^256 phases and one million substitutions require **4000006 to 4001384** readings. Section J records the intermediate bounds.
* **Finite optima.** The one-substitution cost is exact for k=2..26. Only 4,11,26 need an extra question beyond binary transcript counting in this range. All larger nontrivial perfect lengths are excluded by §E. For b≥2 the table summarizes exact full-phase costs, combining parent checks with new constructions and exclusions. Blank cells lie outside the verified ranges.
* **Weight labels.** On 2m+1 sites with either one or m+1 lit, the adaptive slope peaks at seven sites and the limiting fixed-to-adaptive ratio as d grows has its minimum at 29. More generally, when every support at the selected weights is possible and the minimum opposite-label weight gap g is at least 2d−1, the fixed and adaptive costs both equal n−g+2d−1.

| Sites | b=2 | b=3 | b=4 | b=5 | b=6 | b=7 | b=8 | b=9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|64|13|17|21|25|29|33|37|41|
|128|14|17|21|25|29|33|37| |
|256|15|19|22|26|30|34| | |

Sections A–N reconstruct the parent families. Subsequent sections give constructions and refinements beyond the parent intervals. All paths and commands are relative to this review's ONE folder unless a source root is specified.

## Exact limit · Construction and finite induction certificate

Let t(x) be binary digit parity modulo n=2^k. A phase-zero certificate distributes nonnegative mass on query offsets so that for each nonzero d the mass observing t(x)≠t(x+d) is at least one. Translation handles any proposed phase. On 16 sites put dual mass 1/2,1,1 on shifts 5,6,7 respectively, each split equally over ± shifts. No column separates more than one unit (replay/fracverify.txt, or enumerate the four reflection representatives). Restricting to even shifts at each doubling and merging consecutive offsets preserves all smaller-ring mismatches. This gives price ≥5/2 for all k≥4. For matching covers at k=4,5,6 use the following integer lists, scaling by the denominator specified. Split each weight equally between offset j and n/2−1−j. Direct summation for shifts 1 through n−1 gives minimum one in each case (replay/frac.txt, replay/fracverify.py).

| k | j in increasing order | numerators | denominator |
|---|---|---|---:|
|4|1,2,3|1,3,1|2|
|5|2,4,5,6|1,1,2,1|2|
|6|4,5,9,10,13|1,1,2,4,2|4|

For k=7 take the following probability masses in units of 1/10455806000 and split each equally over j,63−j,64+j,127−j. The exact reduced fractions are in seed7.txt. At each doubling replace x by 2x+e. For j=x mod 8 let e differ from x mod 2 with probabilities

    q_j = (100,100,67,87,87,67,100,100)_j / 100.

We show that every nonzero shift changes the answer with probability ≥2/5, so scaling by 5/2 gives the certificate. Section L gives the limit argument and “Exact integer pricing” gives the finite rounding theorem.

     8     21771133
     9    507603667
    10   1472219800
    11     89566600
    17    224782800
    18   1866378400
    20    788317200
    21   2136810800
    22   1125491400
    23    131703000
    24    109931867
    25    168322133
    26    664591000
    27   1148316200

Write U(d)_j=E[1_{x mod 8=j} (−1)^(t(x)+t(x+d))]. Its coordinate sum is one minus twice the detection probability. The column-stochastic matrix A transfers state j to (2j+e) mod 8 with the probabilities above. On an adjacent pair w=(a,b)=(U(d),U(d+1)), write X=Aa,Y=Ab and let Z_i equal −X_i for even i and −Y_i for odd i. The children are

    Lw=(X,Z),     Rw=(Z,Y).

Indeed an even shift keeps the new low bit. An odd shift toggles it and carries exactly when e=1. Reflection x↦n−1−x exchanges opposite shifts and reverses vector coordinates. The seed and transition preserve reflection, since q_j=q_(7−j). A half-turn of the shift negates the vector. These symmetries also follow directly since reversal of all 16 pair coordinates exchanges L and R, and both commute with negation.

Use the stationary mass vector v and adjacent pair B=(v,z) below. Each displayed vector has denominator 34058.

    v = (429,3300,10000,3300,3300,10000,3300,429) / 34058
    z = (−429,3300,−10000,−3300,−3300,10000,−3300,429) / 34058

Direct computation gives U(0)=v, U(1)=z at the seed and LB=B. For pairs use the maximum absolute coordinate divided by its corresponding v_i, denoted ||·||. Both child maps are nonexpansive since A is nonnegative and Av=v. The absolute sum of either vector is at most this norm. Let score mean the larger of the two absolute sums. The cube ||w||≤1/5 is therefore safe forever.

There are two separate finite checks, both performed by **python3 exact_limit.py** using only seed7.txt, Python integers and exact fractions. The captured output is exact_limit.txt.

1. For RB and all its descendants down five more levels, the largest score is 331057/1702900 <1/5. At the fifth level all 32 pairs have norm ≤1/2. This last bound alone would not suffice for the boundary sequence, whose left endpoint is the zero shift. For that sequence the needed continuation is checked separately below.
2. For interior pairs start at d=1,...,62 on 128 sites. Check score ≤1/5 at every node, retiring a node in the cube or in the following region or its reversal. Write a for the sum of the first eight entries. Require |a|≤1/5 and ||w−aB||≤3/50. This region is preserved by L since the first sum is preserved and LB=B. After any number of L steps followed by R, the first check bounds the next scores by (1/5)(1/5)+3/50=1/10. At five further levels the norm is ≤(1/5)(1/2)+3/50=4/25, inside the cube. The complete interior search has zero unretired nodes at depth 14.

Finally, B itself retains the exempt endpoint d=0 along L forever. For its first R child at full amplitude, apply the interior retirement rule directly. All nodes retire by depth 16 measured from B. The adjacent endpoint at the antipode always gives detection one, and the pairs adjacent to it follow by reversal and negation. Thus all nonexceptional shifts on every doubled ring have absolute sign expectation ≤1/5. This completes the induction.

The first script version checked the scaled boundary neighborhood and interior. Writing out the induction exposed the separate full-amplitude RB case. The appended boundary loop now explicitly checks that case too. Use the final ALL PASS line. The authoritative check needs no optimizer. Search provenance includes marksearch.py, opt.py, synth.py, design.py, getseed.py and corresponding exploratory outputs. The first exploratory design sweep missed even constraints at the initial level and displayed violations. Including those constraints and imposing the stationary boundary led to the 128-site seed. Only the exact integer verification is used for the theorem.

## The last ambiguous reading

**Exactly three bits of shared information arrive at once** for uniform phase on every binary digit parity ring n=8h a power of two, with all translated views present and known offsets. This sharpens DRX-000117/FOUR-1–2. In fact at the last ambiguous length the entire confusion graph is h disjoint eight-cycles.

## A · Consecutive readings

Write 2b=qh+r, 0≤r<h for up to b substitutions per view. Here n=8h is dyadic and the readings are consecutive. For shift s the mismatch word repeats after 4h by simultaneous complementation. Even shifts duplicate each comparison on the halved ring. Strip powers of two from s and n together. On the resulting ring of size m, an odd shift 2a+1 compares consecutive pairs with mismatches
[ t(i)=t(i+a) ] + [ t(i)=t(i+a+1) ],
where t denotes smaller-ring parity. Every transition at i+a contributes one. For m≥16 there are strictly more than m/4 transitions on the smaller ring since all internal pairs change and 3→4 also changes. For m=2,4,8 direct odd-shift mismatch counts in increasing odd order are (2), (2,2), (6,2,2,6). Thus each half has at least h mismatches, with equality precisely for ±3h.

At length L₀=4hq+3h+r we omit h−r sites from q+1 halves. Only those equality shifts can have ≤2b mismatches. For +3h the eight blocks 01101001 decorated by the same internal parity word disagree in blocks 2 and 6 only. Omit h−r consecutive positions inside one such block to attain 2b. Reversal gives the negative shift. One more reading forces distance ≥2b+1 for every pair. This includes r=0 and repeated turns. At n=32,b=2 the minimum is 29, explaining the failure of 17 in FOUR-5.

For any cyclic word a pair at distance ≤2b admits a common reply by splitting the differing sites. All offsets produce all translates of each such edge. Connected components are cosets of the subgroup generated by those shifts, hence residues modulo their gcd with n (n alone for no edges). Every common label is constant along paths, and each view can decode the component because different components have disjoint reply sets. Here ±3h generate cycles of length eight, giving entropy log h before and log n after. The eight phases form one component across all observers. A single transcript can admit a smaller list.

## B · Truthful choices

DRX-000117/FOUR-15–17. Read the baseline and descend from bit k−2 to zero. Plus 2^i toggles one bit if bit i is zero and two otherwise when the upper neighbor is zero. Minus with neighbor one exchanges those cases by borrowing. At the first step overflow is discarded so the top neighbor always toggles on carry. Hence bit i is agreement XOR the selected minus flag, then parity determines the top. The transcript count requires k, and the fixed union uses 2+2(k−2). At k=2 both costs are two.

A fixed bijection requires each pair of columns balanced jointly. For sign correlation S, splitting starts by parity yields S₂ₘ(2a)=2Sₘ(a), S₂ₘ(2a+1)=−Sₘ(a)−Sₘ(a+1). On eight sites odd correlations are ±4 and even ones 8,0,−8,0. Thus odd correlations stay 4 mod 8, evens 0 mod 8, and zeros only double. The quarter-turn graph has no triangles, ruling out k fixed readings for k≥3. Fold complementary columns modulo n/2, delete duplicates and translate the point after a largest gap to zero. Translation permutes rows and folding flips entire columns, preserving collisions. Exhaustion in replay/truth.txt excludes 11, 607 and 116970 candidates at sizes 5,6,7 on rings 16,32,64 respectively and gives witnesses for costs 4,6,7,8 starting at n=8.

## Reproduction

From ONE use bash run.sh NAME.py with scan, demo, decode or truth. Python3 loads samcalc3_3 with bytecode disabled. Sources inspected and copied from FOUR, truth restricted to k=3..6. Outputs replay/NAME.txt. scan and decode matched parent text exactly. scan compares every length 0..n for n=4,8,16 and b=0..3 to common_record, using a sliding sweep for larger n through 512. demo checks n=64 including b=4 lengths 56,57 and b=8 length 64. decode checks all phases k=2..11 with inference through 8. FOUR-4 at n=64 gives eight equal masses 1/8, hence −8(1/8)log(1/8)=log 8. Duck 2.3.5 core 0.11.3 GEN5_ENTROPY key ONE_PHASE8, 128 bits, entropy.json, entropy.submitted.json and entropy.return, COMPLETED CERTIFIED_ENTROPY, control_outcome none returned.

## C · The same exceptional shift forces fixed schedules

DRX-000117/FOUR-6–11. With D=2b+1 each reading separates a quarter of starts from their 3h mates. Summing the distance requirements costs at least 4D. Equality forces every cyclic interval of h folded sites to have mass D, since their mean is D and all meet it. Adjacent subtraction forces period h. Conversely one still needs to check the other shifts.

Quantify §A by counting transitions T(2u)=u+u−T(u), since the interpair edges flip exactly at equal smaller neighbors. Thus T(s)=(2s−2(−1)^log₂s)/3 by induction from one. For s≥8 dyadic this is ≥5s/8 (check 8 separately). Nonexceptional shifts therefore have ≥5h/4 mismatches per half by §A. This also extends the eight-cycle conclusion backwards by every integer t≥0 with t≤3h+r and t<(q+1)h/4. Deleting h−r+t sites from q+1 halves still leaves distance >2b for every other shift, and the exceptional edge persists by truncation.

For c=ceil(D/h) and z=ch−D remove the same z sites per h-block in the last of c halves. Exceptional distance is D, others at least 5ch/4−4z≥D when ch≥12z, equivalently D≥11z. Thus D≥11(h−1) suffices and n=128,D=15 works with 60 vs consecutive 63. Appending a full half adds cost 4h and distance ≥h so excess cannot rise at D+h (even h keeps D odd).

Replays via bash run.sh sparse.py and repeated.py verify four blocks over subsets through 128 and multisets through 64 at odd D≤h. Only (8,1) and (128,15) occur in the subset sweep, and (8,1) in the smaller multiset sweep. For 128 the vector of four-block mismatch sums against each pair tests the dot product with residue counts. Entries all ≥1 make a constraint automatic. The remaining 416 distinct vectors are tested in folded.py. Independently, conditioning on the final maximal gap g reduces the number of gap-normalized candidates to the sum over g=1..16 of coefficients of x^(16−g) in (1+x+…+x^g)^(D−1), preserving ties. replay/gap.py uses inclusion-exclusion, giving 3095038 and 13281526 at D=13,15.

Descent checks both parities of starting phase for even differences. At even starts the offset pair (2i,2i+1) compares identically on the halved ring. At odd starts the pairs shift by one. Hence adjacent sums a,b must both survive. Writing δ_i as the prefix sum of b−a before i, all lifts have entries u+δ_i,a_i−u−δ_i. Equal totals close the cycle and the integer interval −min δ≤u≤min(a−δ) is necessary and sufficient for nonnegativity. Even rotation fixes a representative of a while b ranges through all rotations. Odd differences then require all rotations of the mismatch vectors for positive odd shifts below half by swapping starts. Canonical rotation discards no class. The base h=1 follows from §A.

bash run.sh descend.py 15 17 19 produced replay/d.txt. At h=16 the 1440 trials for D=15 yield only the one-hole schedule and its 16 trials at h=32 all fail. For D=17 the 46 classes give 6586 failed lifts. For D=19 seven classes at h=32 leave no survivor from 40 trials at h=64. Thus together with descent from the D≤13 exclusions at 128 the first equality at 256 costs 76. All replay outputs use matching .txt names except d.txt. No control_outcome returned.

## D · Prefix bounds

DRX-000117/FOUR-12–14. Discard vectors positive everywhere. Each remaining vector has average ≥5/4 by §C since the exceptional vectors are constant one. Put mass z^score on each, 0<z<1. For an entry x in [0,4], z^x≤1−x(1−z⁴)/4. Thus averaging the updated total over choices contracts by at most A=(11+5z⁴)/16 and a minimizing choice does at least as well. At z=11/12, multiplying 16z−11−5z⁴ by 12⁴ gives 2827. Hence M(A/z)^D<1 eventually, forcing each score >D. M≤n² and the same prefix rule works for all sufficiently large odd D. If M=0 any choice works. Conversely binary injectivity needs 4D≥log₂ n. Thus first equality is Θ(log n). Differentiating A/z shows the best chord bound at z⁴=11/15. This optimizes the bound only.

For z=u/v, replay/greedy.py multiplies integer weights by u^x v^(4−x), so the common scale after D steps is v^(4D). Ties select the first residue. replay/greedy.txt reproduces first odd hits in order 1/2,1/10,11/12 as (9,9,9),(15,15,15),(25,25,25),(31,31,39) for n=64,128,256,512. Each success passes verify. At 256 the optimum 19 separates greedy from exact.

For D=17 independent inclusion-exclusion and expanding rotations of the descent survivors, retaining precisely those with final gap maximal, give 50164787 candidates and 67 hits from 46 classes (replay/gap17.py, replay/check17.py 17 and replay/17.txt). The trie stores all rotations of b. Once e_i is set each next edge v forces e_{i+1}=e_i+v−a_i, so pruning an out-of-range value cannot lose a lift. The last edge must equal a_last−e_last+e₀, exactly the closure condition.

The SAMcalc 3.3 trie replays (bash run.sh trie.py D 64, replay/t21.txt, replay/t23.txt) yield 604 and 5379 classes at n=256 and zero at n=512 after 22136 and 1187448 trials there. Thus the first odd equality at 512 lies in [25,31].

## E · No perfect one-fault tree at any nontrivial perfect length

**DRX-000117/FOUR-18,19,66 extend to every q=2^s−1, k=q−s, s≥3. At least q+1 questions are needed.** This rules out perfect packing for the whole remaining sequence, including k=57,120 and beyond. The exception s=2,k=1 admits three repeated readings.

Pad a tree to depth q. For each phase the q+1 fault patterns yield distinct transcripts by first differing fault time. At equality every prefix must be full. With r questions left, a truthful survivor has r+1 continuations and a once-wrong survivor one. Its child-count difference for column j is therefore the column sign times r−1 or 1 respectively. A truthful survivor still has one continuation on a mismatch. After rotating the first question to zero and taking reply zero, the signed sum reduces to (r−2) times the sign sum on the truthful half since whole columns balance. This is proportional to autocorrelation. By §B force the quarter turn up to complement, then choose normalized zero again.

Compute scores on 16 sites keeping q fixed. At a doubling with past offsets doubled the maps i→2i and i→2(i+m/2)+1 modulo 2m preserve histories by parity and complementation. Thus a neighboring score pair x,y becomes 2x,−x−y,2y. Unequal 2-adic valuations (zero has infinite valuation) force the middle to have the smaller finite valuation, hence both subintervals inherit inequality. No interior zero can ever occur there.

For offsets 0,4 and replies 00 the third score vector through the half-turn endpoint is 2(q−3) times (2,0,−2,0,2,−1,0,1,−2). Adjacent valuations differ. Only 1,3,6 scaled by 2^(k−4) survive. Choose normalized zero once more. For those three choices the fourth score vectors are respectively the following rows plus (q−7) times the corresponding slopes. Entries follow by summing signs of the 16 phases with weights q−4 for zero mismatches and 1 for one. replay/balance.py and replay/balance.txt give q=7 and 15, determining each affine function.
    
    6   8 −10 −4 10 −4 −2  8 −6     slope  2  2 −2 −2  2  0  0  2 −2
    10 −4 −10  8  6 −8  2  4 −10           2 −2 −2  2  2 −2  0  0 −2
    12 −2  −8  2  4 −6  8  2 −12           2  0 −2  0  2 −2  2  0 −2

Every nonconstant entry grows in absolute value. Each row alternates 0 and 2 mod 4 in one order or the other since q−7 is divisible by eight. Thus adjacent valuations differ and no fourth choice works at any depth. A complement only interchanges answers. This also explains the original 52 false zeros in FOUR-20 at q=31, third 6: using r instead of r−1 destroys the alternation. The independent recurrence reproduces 52 and the corrected zero, and opposite third reply counts 1,1,0. FOUR-21 concerns a separate mixed-offset bug in the superseded fifth calculation. At odd fourth offset, even phases gain a low bit one, shifted odd phases lose the low bit but retain a half-turn complement, hence both replies reverse. No fifth computation enters the lower bound.

For upper bounds replay/lie.py run(k,int(k in (4,11))) for k=2..11, replay/lie.txt and replay/policy{k}.json. The two bit masks update by intersecting each with agreeing phases and transferring disagreeing fresh phases into the spent mask. A constant column has a branch preserving both masks and cannot improve worst-case cost. Cached subtrees in the exported policy are checked by SAMcalc verify including cost. The costs 5,6,8,9,10,11,12,13,14,16 meet the counting bound except k=4,11 where §E supplies the missing unit. The compressed policy below supplies the exact upper at k=26.

## F · Why protecting one answer matters

DRX-000117/FOUR-22–28 use the signed decoder in §B. With the baseline known, let m be the preceding inferred digit (initially zero). True digit m causes no propagation. True digit 1−m flips w additional bits, counting through the stopping bit or the top. A truthful answer distinguishes the two iff w is odd. Otherwise both infer m. If wrong on this truthful step, the actual bit was 1−m, and the same direction at the next position now propagates through one additional bit, restoring odd w. A correct inferred bit gives w=1 next. This argument counts the top flip regardless of overflow. Thus each error can corrupt at most one more digit, and for a prescribed set of e faulty digit replies only steps immediately after faults can branch, giving ≤2^e phases since the baseline fixes the top. For one digit error at j the XOR mask is 2^j plus the top bit or 3·2^(j−1) if j>0. replay/repair.txt attains 2k−3 total nonbaseline alternatives for k=3..10.

If the baseline alone is false, the first lower digit is wrong. With B denoting opposite last bit and odd true terminal run, A equal and even, a recorded change permits B→B,A and A→B, a stay only A→B. Indeed from B, propagation flips an odd run plus its stopper so both true choices give a change under reversed parity. From A the higher neighbor stops immediately so only the nonpropagating choice changes the inferred bit. Start (1,0). All changes maximize the sum strictly since any first stay loses a positive B contribution and future change matrices preserve strict total dominance. Thus maximum F_k on four records. Valid transition strings start with change if nonempty and avoid consecutive stays. Their counts at lengths 0,1 are 1,1 then add by final change or change-stay. This gives 4F_(k−1) nonempty records including free top and first digit. Each phase maps once, giving mean one and worst delayed cost ≥ceil(log₂ F_k). replay/fib.txt checks k=2..10 including 888 empty at k=10.

Protect the baseline twice, resolving disagreement with a third answer, then decode. Repeat the top three lower queries at the same offsets. A disagreement spends the fault and leaves ≤3 candidates by the masks above. Separate two live candidates at a time by §B. FOUR-25's discarded-anchor loop is avoided because the live set strictly shrinks. Otherwise remaining nontrivial offsets from decoded x have the form d·2^i plus a possible half-turn with i≤k−5. Single flips give ±1 with half-turn and paired flips give ±1,±3 without. For each of seven repeated words in FOUR-23, every rotated five-bit block is in [3,28]. Addition stays local even for the topmost complete block. Half-turn XOR commutes with addition modulo n. replay/sign.py independently checks all 30 nonzero distinct signatures and lists binary marking choices in replay/sign.txt. Thus a zero signature returns x, a nonzero one spends the fault, and x remains possible for weight one. Remaining alternatives have indices congruent mod five, so disjoint blocks can mark any half excluding x. At most 1+ceil((k−4)/5) candidates remain. Total k+1+3+7 plus binary halving matches FOUR-23. A third baseline reading instead finishes at k+2. The transcript bound gives k+log₂(k+1).

SAMcalc 3.3 replay/robust.py checks the signed separator version for k=2..10 including inference through 7. Fault positions beyond the honest termination cannot affect the run, and the replay loop includes that termination. replay/stress.py uses seed 117, four fixed plus 16 sampled phases per size and every reachable single fault. Maxima 23,29,45,79,143,273 at k=11,16,31,64,127,256. Outputs replay/robust.txt and replay/stress.txt.

For b≥1, baseline majority stopping at b+1 equal answers costs ≤2b+1. Weight by ρ per disagreement for ρ=min(k,b)/(k+min(k,b)). Ignoring baseline penalties only increases total weight, bounded by (1+2ρ)^(k−1) via the prescribed-set bound. Pair products total at most its square. Averaging offsets separates ≥1/4 of pair mass by §A, also at n=4 by direct distances. Maximizing separated product equals minimizing absolute imbalance since 4LR=(L+R)²−(L−R)². Each separated product contracts by ρ or disappears, so total contracts by ≤7/8. Below ρ^(2b) at most one phase remains. Taking logs gives O(b log(2+k/b)) additional readings since kρ≤b. Fixing b initial replies leaves all phases possible and forces q≥k+b. Counting disjoint fault sets gives 2^(q−k)≥binom(q,b)≥(q/b)^b by termwise ratios, matching order uniformly. replay/allbudget.py uses integer-scaled weights, skips constant digit questions by supplying the common bit, and verifies reused continuations. replay/allbudget.txt confirms all 20 policies k=2..6,b=1..4 including 27 readings and 53907 nodes at (6,4). All scripts here use bash run.sh and matching names for .py and .txt except as specified. No control_outcome returned.

## G · Full identification from fractional covers

DRX-000117/FOUR-29,30,35,36. In a finite table of at least two distinct rows and repeatable unit-cost columns let W maximize total row weight in [0,1] with a reply at each column whose disagreeing weight is ≤1. With d=b+1 lives per row, claim dW−1≤Q≤dW+O_table(1).

For the lower bound answer according to the selected word up to the first impending terminal step. Each step costs ≤1 weighted life. If one row would remain with r lives, all other live rows have one life and combined weight ≤1. If the survivor also disagrees, all active weight is ≤1 and pre-step weighted lives ≤r+1 as well. Restrict to this pair of a survivor and another row before the terminal step. Answer common symbols for free and on separation preserve the single-life row until the other dies, forcing r more. If the proposed step kills all rows the pre-step mass is already ≤1. This argument permits alphabets larger than two.

Independent check on FOUR-30's binary upper bound. For s=√d the regularized support function on the convex hull K has optimizer g=projection of r/s. K is downward closed by coordinatewise scaling of every member of a convex decomposition. Dead coordinates therefore vanish. If every column has a side of mass strictly below one, g satisfies the original constraints. Two coordinates with lives >s cannot both equal one since some column separates them. Increasing an uncapped one slightly preserves finitely many strict slacks and has positive derivative. Thus otherwise a probe forces mass ≥1 on either side. For decrement u, projection optimality bounds the change by −g·u plus the maximum of −u·v−s||v||²/2, namely ||u||²/(2s). The regularized value drops by ≥1−n/(2s). At the switch to one large coordinate, remaining total lives ≤P+s/2+(n−1)s by testing the largest coordinate unit vector. Summing for s>n gives dW+O_n(√d), using W≤n. Small d at fixed n can be absorbed by finite separation.

A constructive stronger bound uses each complete word y. Cover nonmatching rows once with columns witnessing mismatch. The finite fractional cover dual is exactly the mass problem for that y, except for a free unit on y if present, since every other coordinate is automatically capped. Maximizing over y yields W. Scale each rational cover to integer multiplicities and coverage c. Stock each column to its maximum required multiplicity across words. Each contradictory pair costs two and removes one life everywhere (W≥2 by any two rows). A full absent word yields a packet costing ≤Wc and removing ≥c lives. A full present word yields a certificate costing ≤(W−1)c on every other row. Accumulate further matching copies in order, saving contrary answers. Exchange c contrary answers plus a complete copy for c lives, costing ≤Wc. A partial copy fits back into the initial vacancy when the queue empties. Current d bounds remaining possible disagreements plus one for the true row, so deleting an absent packet of coverage ≥d is impossible on legal histories. Stop when copies cover ≥d, identifying the matching row. An exchange reduces queued coverage and d equally, so first crossing occurs on completing a copy. With total capacity S and largest denominator C, undeleted cost then ≤S+(W−1)(d+C−1)+C−1. This gives an explicit excess bound S+W(C−1), independent of d.

On the parity clock every locally realizable four-coordinate word is globally realizable in the following sense. If all subsets of size ≤4 agree with some phase each, alternation is impossible by three equal positions at stride two. Equal adjacent pairs must all start in one parity by their union. Pair on the other parity, obtaining complementary pairs. The chosen first positions inherit four-site consistency on the half ring as either subword is a phase there. Induct from size four and expand. Hence an absent word has a contradiction of size ≤4. For a present center use translated blocks (1,2,2,1) of length h divided by 2h. At eight sites weighted distances are (0,2,1.5,1,3,1,1.5,2). Even shifts preserve distances on doubling and odd shifts give three minus the average of neighbors by low-bit complementation. The neighbors of 0 and 3 stay 2 and 1, all other nonexceptional values remain in [1,2]. This gives price ≤3 plus one. Conversely the scaled quartet 0,3,7,10 on sixteen never splits equally, hence unit weights attain four. replay/certificate.py and replay/certificate.txt verify the recursion and quartet through 1024. Thus 4d−1≤Q≤4d+O(n) with S=n,C=2h. The fixed eventual price is 4(2b+1) by §C, also at n=16 because odd shifts on 16 have ≥3 mismatches per half and the same deletion argument applies.

## H · Extending truthful fixed schedules

DRX-000117/FOUR-31–34. After folding, adjacent columns on the 128 ring can rotate to 0,1. On even starts these are redundant and every other column is a smaller-ring column or its complement. Thus eight with adjacency contradict §B. The compiled search fixes 0, keeps a final gap at least as large as all earlier ones and prunes when the minimum remaining gaps plus this final gap exceed the circumference. Normalizing each row by its bit at zero makes equality equivalent to collision up to complement. Opposite rows are known complements so testing distinctness on the first half suffices. replay/fixed.txt gives zero hits of 27143270 and 369 of 460460621 with ties, confirming nine via the witness (0,1,5,10,19,29,39,46,54) in replay/blocks_direct.py.

With low block length m=64, an upper schedule translated to include zero and scaled by m reads the upper phase times a common parity sign. The decoded upper phase therefore differs at most by the half-turn, which preserves left and right neighbor changes l,r. At least one changes by complementary adjacent pairing. A signed offset j in (−m,m) changes the upper phase by at most one and its low effect relative to zero is t((x+j) mod m) XOR t(x). Add l on underflow or r on overflow. replay/blocks_direct.txt gives exactly m signatures in all three cases for the nine offsets (1,5,−54,19,29,−25,46,54,34) of FOUR-32 and both eight-offset examples at m=32, including the missed FOUR-34 example. Knowing x removes the upper ambiguity. The recurrence f(k+6)≤f(k)+9 and base f(1..6)=1,2,4,6,7,8 imply f(k)≤1.5k+1.

Simultaneous adjacent-ring witnesses (replay/blocks.txt sizes 2,4,6,8,8) can lose polarity when r=0 because a low half-turn complements all low readings for positive offsets. For l=r=1 one necessarily has a doubled-ring separator including zero. At the tested optimum sizes there can be no folded duplicate. Every translation orbit is enumerated and every choice of baseline re-anchors at zero. The normalized doubled-ring bit already includes overflow. For a positive offset XOR 1⊕r on overflow, for a negative representative cancel overflow or add l if no overflow. replay/list64.txt and list128.txt contain 144 and 369 lists. Both replay/signs64.txt and signs128.txt give none with no extra column.

The supplied menu has no packed schedule enumerator. The relevant files are under replay/. bash run.sh emit.py n from ONE produced ring64.txt and ring128.txt using SAMcalc 3.3. Compile inspected fixed.cpp, listing.cpp, signs.cpp with g++ -std=c++17 -O3. Feed ring128.txt to fixed 8 2 and fixed 9 1. Feed ring64.txt to listing 8 1 and ring128.txt to listing 9 1. First n/2+1 lines of each ring file followed by the list go to signs 0. blocks.py ran via run.sh. blocks_direct.py is a separate direct check.

## I · Stock refinements and moving answers

DRX-000117/FOUR-37–40. Any binary triple has minority size ≤1, giving 3d−1. On eight sites a translated 0,3,5 triple agrees on the chosen first column, gaining a free reading for the adversary. On four, both folded columns identify. On eight, primaries 0 and 2 leave two rows, and a separating odd column together with one primary identifies a phase. The unused primary and any partial copy (primary first) refill the opening stock when a certificate and conflict are deleted. Each deletion costs three for one life, and at stopping residual d' costs 2d' plus the spare if present. This gives exactly 3d−1 and 3d respectively. replay/mini.py verifies with SAMcalc 3.3 for b=0,1,2,3,4,8,12 (replay/mini.txt). The self-loop fix checks successor values and advances simulated stock on forced answers. Retaining cheaper plans and recalculating costs on reachable states resolves merged-state costs.

For §G clock stock, stopping at one certificate occurs on initial withdrawal and costs ≤4(d₀−d)+n. Otherwise m copies require d≥(m−1)c+1, no partial copy and ≤c−1 contrary readings. Thus cost ≤4(d₀−d)+n−3c+3mc+c−1≤4d₀+n−5. The uniform bound is 4d₀+n−4.

**Changes of declared answer (FOUR-40).** Let there be N rows, M repeatable unit probes with finite alphabets, and identical rows always sharing a target label. Write V(d) for the optimal adaptive cost with d−1 substitutions. In the auxiliary game the opponent declares an answer word at each round, then the observer allocates one real unit among probes. Each row loses the mass of columns on which it disagrees. Start each row at m lives and end when at most one target has positive-life rows. Write C_m for the minimax round count. Keep signed lives even for eliminated rows in both models. Then

    lim V(d)/d = sup_m (C_m−1)/m.

A cross-label pair differs somewhere so 2m full sweeps spend ≥2m lives across each pair. Finite-horizon backward elimination of real allocations uses linear feasibility, with disjunctions for terminal labels and conjunctions for finite declarations. Thus C_m≤2Mm. During each floor(d/m)-length block, a declaration enforcing survival through C_m−1 rounds also enforces real survival by taking empirical allocations, since signed real lives dominate the scaled game. For the reverse simulation take m>√(NC_m) and B=ceil(d/(m−√(NC_m))). Set z=real/B+(m−d/B)1−game and w=z positive part, initially zero. Choose for each column a reply of minimum w-disagreement. Repeating the maximin column B times incurs at least the game mixture's weighted loss, so w·Δz≤0. Coordinatewise (z+Δz) positive part is bounded by the positive part of w+Δz, giving squared norm increase ≤N. At termination m−d/B≥√(NC_m), so every real survivor survives in the game. This gives liminf ≥(C_m−1)/m for each m and limsup ≤C_m/(m−√(NC_m)) for sufficiently large m. The gap is O(m^−1/2) at fixed N,M, giving the supremum formula. A constant target ends immediately. This argument allows repeated changes of the declared word.

replay/stock.py via run.sh (replay/stock.txt) confirmed 240 absent words on 16 and 4480 SAMcalc inference paths at n=16,32,64 and d₀=1,9,33,100, one 3h mimic and nine seeded modes per phase. At 100 the maxima 408,424,456 are each four below the corresponding bounds 412,428,460.

## J · Exact 16 and 32, and a smaller million-fault bound

DRX-000117/FOUR-41–47,65. A unanimous first column on a translated quartet buys the adversary an extra reply over 4d−1. replay/cert16check.py tests every truthful path (all paths by bijectivity) and finds a triple retaining both final columns after dropping a primary. Thus spare plus partial triple always fits the opening order, including when the third choice depends on both primaries. A contrary answer and a whole triple delete four for one life. Stopping costs ≤4(d−r)+3r+1≤4d. At 32 phase zero no such triple exists (replay/cert16check.txt).

For 32, replay/replay32.py with copied compact.json audits 690 states. Normalization translates offsets and toggles answers on folding, a phase permutation. Each ask increases stock, both children present. Each discard is inconsistent and removes ≤4 entries. A triple isolates one row and each suffix deletion represents consuming the last complete copy with a partial prefix retained. All resets have a truthful continuation within 5 minus stock size, while empty start has §B. This handles r=1 precisely on entry. With r≥2 queue completion costs ≤4(d−r)+3r+3≤4d+1. Each nonterminal cycle either lowers lives or advances toward completion. Conversely after normalized first zero, 32 quartets survive the one-loss filter. For each second question some answer works against every third question by choosing the third answer and a quartet at combined loss ≤1. At least three remain even at d=1, and §G's terminal argument needs ≥4d−2 more. Thus equality for every d. replay/replay32.txt confirms the finite audit and 4096 sampled paths, all eight maxima attained. FOUR-43's six-place graph development explains the need for reset-specific terminal checks. replay/quartet.txt verifies missing unanimous gaps 2,14 at 32 and none at 64,128. Hence two free questions and lower bound 4d+1 above 32 by scaling. A failed longer score search is not used. FOUR-65's majority stop follows by triangle inequality between weight one and four, but charges no time for reaching that stop. See the rank work below.

For FOUR-45 maximize g·r+Σg_i(1−ln g_i)/η on §G's convex hull with signed lives. Mixing with a positive feasible point rules out zero coordinates by infinite right derivative. If no sensor forces unit disagreement mass then a strict-slack reply exists everywhere. Of two live rows at least one coordinate is uncapped, so the positive derivative contradicts maximality. Supporting-plane subtraction leaves, for each update u_i, the supremum of −u_i x−(x ln(x/g_i)−x+g_i)/η at x=g_i exp(−ηu_i). Thus loss is ≥δ=(1−exp(−η))/η including dead rows. At mass t entropy is at most t(1+ln(N/t)) by concavity, increasing through W≤N. Initial P≤W[d+(1+ln(N/W))/η]. Using exp(η)≥1+η and η=√((1+ln(N/W))/d) gives W(√d+√(1+ln(N/W)))². For b/k→∞, §D guarantees fixed equality uniformly since M≤n² and A/z constant, so the adaptive/fixed ratio tends to 1/2 by §G.

**New terminal bound for binary tables with N≥3.** Immediately before the first transition from ≥3 survivors to ≤2, any three live rows have feasible unit weights. If two survive let R be their combined lives afterwards. Before the transition P≥3+3/η+(R−2) by taking them and one other. Finish in ≤R−1 further separating questions. Since δ≤1, charging the transition and finish adds at most two after crediting (R−2)/δ. With one survivor only the transition is needed. Thus

    Q ≤ 2 + [W(ηd+1+ln(N/W))−3(η+1)]/(1−exp(−η)).

For N=2^256,d=1000001,W=4 this gives **4000004 ≤ Q ≤ 4075586** using η=ln(10189/10000). replay/enclosure.py with copied log_eval.full.json and bound_eval.full.json confirms parent FOUR_LOG254_EVAL and FOUR_LOG_BOUND_EVAL against SAMcalc 3.3 at 160 trits (replay/enclosure.txt, original upper 4075749). Duck GEN5_LOG_EVALUATE ONE_TIGHTER at 192 bits encloses 4000001η+1016 ln 2, COMPLETED CERTIFIED_LOG_EVALUATION, control_outcome none returned. See tighter.json, tighter.submitted.json, tighter.return and rebate.py, rebate.txt. Both rational endpoint floors agree. The first parser attempt failed on display text following JSON, fixed using raw_decode.

replay/costs.py builds mismatch masks against zero. Updating twice before once prevents double use of a single observation and repeated offsets are allowed. replay/costs.txt confirms zero triples and 828 six-reading double covers at 64, with k=3..7 for singles and through 6 for doubles. All Python replays in this section used run.sh except standalone rebate.py.

## K · Complete fixed table and large policies

DRX-000117/FOUR-48–56,63,64. The fixed excess over 4D at odd D is as follows. Entries omitted within each row have zero excess. For n=4 two independent folded bits instead require D copies each.

|n|D and excess|
|---|---|
|8|none|
|16|1→2|
|32|1→3, 3→1, 7→1|
|64|1→4, 3→2, 5→1, 7→1, 13→1|
|128|1→5, 3→4, 5→2, 7,9,11,13→1|

§§B,H give D=1. At 8 repeat all folded columns D times. replay/levels.txt (descend.classify(D,8) for 1,3,...,17 and 21) gives the exact equality decisions through 64. First successful D by odd residue at h=2,4,8 are respectively (3), (5,11), (9,11,21,15). At h=4, D=3 and 7 fail and D=11 succeeds. At h=16 replay/floor128.py verifies all odd D=15..31 (floor128.txt), with smaller exclusions in §C. Appending half-turns propagates every success in its residue class.

A cyclic folded multiset with L≥4D must hit every h-window D times. Starting after the last copy of each occupied site shows equivalence to x_(i+D)−x_i≤h with indices extended by circumference. Earlier copies can only shorten the span, and starts inside an empty gap cannot worsen the count before the next occupied site. Summing gives slack h(L−4D). In replay/gaplist.cpp the first gap caps later gaps by rotation. Each full D-block consumes ≤h and a remainder at the front consumes at most h minus its preceding complementary suffix, also capped by gap count times first gap. Prefix slack cannot exceed total. The wrapped test permits x=m, folded to zero. E.g. gaps (h,h,h,h,0) at D=1 require keeping the final copy in that orientation, illustrating the FOUR-50 defect. Completing every pair check uses starts i<m and j=i+1..i+m, sufficient by swapping and simultaneous half-turn. At 64,D=3,L=13 all 20567 fail. replay/checkgaps.txt verifies 32-site lengths 13,29 and 64-site lengths 14,21,29 plus 53 by extension.

At 128 use §C's two-projection lift on the full folded list. Even differences are covered by the two smaller schedules. Odd differences require the row masks and their complements since shifting just one phase by half a turn flips its entire word. Multiplicity is implemented by a bit mask for each copy level. Enumeration normalizes the first projection and inserts all rotations of the second in a trie. For D,L=(3,14),(3,15),(5,21),(5,22) the smaller lists give 2,1604,2,4619 classes and 50,130850,64,14819081 lifts with 0,0,0,80 successes. These and compression to 64 exclude all smaller costs for D=3,5. replay/witnesses.txt independently accepts lengths 16 and 22,23 respectively and rejects both attempted 15s and the initial 22. All 80 outputs at 22 pass SAMcalc 3.3. Each has 22 distinct residues and period 64. Canonicalization leaves 40 rotation and 23 dihedral classes. Reflection works by bitwise complement at n−1−x. Thus 40·64·2^22=10737418240 unordered time sets with fixed origin.

**The FOUR-52 surplus construction is exhaustive for the window condition.** At L=4D+1 partition the circle into four h-windows at each boundary residue. Exactly one has D+1. Rotate blocks to start the surplus at 0. Advancing a step transfers each copy at that residue from block j to j−1. The four transfer counts are nonnegative flow with divergence old surplus minus new surplus. Subtract the simple directed path between these vertices (empty if equal). The remaining flow is constant on the cycle, nonnegative since the path omits an edge. Hence at each tie the copies can be ordered as one walk from old to new, including full cycles. Concatenation forces precisely the sorted residues assigned 0,3,2,1 repeatedly. Conversely that walk maintains all constraints. The remaining pair distances matter. replay/witnesses.txt verifies D=7,9,11,13 at 128. The failed D=5 random trials are superseded by the exhaustive lift exclusion.

Reproduce from replay with g++ -O3 -std=c++17 on gaplist.cpp and listfast.cpp. For L=13,14,15,21,22 use D=floor(L/4), gaplist D L L on ring64.txt into gL.txt and listfast D L gL.txt on ring128.txt into liftsL.txt. Copy lifts22.txt as catalog.txt for catalog.py (catalog_stats.txt). checkgaps.py and witnesses.py read copied FOUR input lists named in those scripts. Python as in §B. The native menu has no packed gap or lift enumeration.

For adaptive upper bounds replay/tfcheck.py and widecheck.py reconstruct both reachable branches from live masks, retain smallest remaining budget at duplicate states, recalculate depths and submit complete policies to SAMcalc verify. replay/tf.log records b=2..5 on 64 with 3255,15977,77587,366483 states and costs 13,17,21,25. These meet §J. replay/wide.log gives b=2..4 on 128 with 8051,45175,244461 states and costs 14,18,22. Since 128·92>8192, depth 13 fails for b=2. For b=3,4 these parent policies give [17,18],[21,22], both closed by the new 128-site policies below. FOUR-63's state ceiling and restricted searches cannot exclude the lower endpoints. Inputs tfQ.txt and wideQ.txt use the listed cost Q, passed with b,Q to the corresponding script.

replay/viewer.py regenerated clock.html byte-identically from the local policy6.json and copied viewer.template. Node viewer_test.js verified 768 selections with mock controls, including 7560 frames counted by the generator (viewer.txt). No rendered layout claim. replay/tour.py default and --bits 7 --phase 25 --faults 2 (tour.txt and tour128.txt) verify decoder, reference test and the 16→128 transition at 52→53.

## L · Testing one proposed phase

DRX-000117/FOUR-57–62. Write C_k(c) for the least size of a multiset giving c disagreements from every other phase against zero. Quarter-shift XOR follows the pattern 1010 on the four equal blocks by the top two bits. A rising boundary fixes the start modulo half and the baseline resolves its complement. Hence four readings at 0,n/4,−1,n/4−1 suffice. By §J three fail from k=6 via even-start restriction. replay/center.py lifts each of six entries with each binary low bit and deduplicates sorted tuples. Restriction establishes completeness, beginning at n=2. replay/center.txt gives 828,731,126,2,0 double covers at n=64..1024 dyadic, hence none thereafter.

For fixed c and s<4c offsets, record at each disjoint adjacent bit pair the two bits and both parity changes for ± the upper bit. The nonpropagating sign is determined, leaving ≤8 possibilities per offset. Lower changes follow by stopping at the second bit or propagating through it. If floor(k/2)>8^s two pairs i<j agree jointly. For u=2^i+2^j the shifts ±u,±2u are nonzero. On a nonconstant intervening block, each subinterval from a matched bit to its counterpart is nonconstant (otherwise the other matched bit forces constancy), with equal endpoints. Thus two transitions stop the first propagation before the second operation, and parity changes cancel. On a constant block the nonpropagating sign toggles two isolated bits. For the other sign the first change propagates through both high bits, so the second operation toggles one bit. Moving up one position shortens propagation by exactly one even at overflow. Thus at most one shift registers per offset, giving some distance <c. This yields eventual C_k(c)=4c. replay/pairsig.txt confirms the local lemma through k=14 and seeded lists, via replay/pairsig.py.

Fixed equality testing costs C_k(2b+1) by ball intersection. On the reference path just before every competitor is eliminated at least C_k(b+1)−1 readings have occurred. A survivor and the untouched reference force b+1 more by the pair bound. Retrying until each prescribed reference reply arrives or b+1 contrary replies occur attains C_k(b+1)+b. Rounding fractional counts upward costs at most the number of columns at fixed k. Therefore the two iterated limits per b are (8,5) for k first and (2τ∞,1+τ∞) for b first, where τ_k is the fractional single-cover cost, nondecreasing by restriction.

**New exact prices through 4096 sites.** Reflection j↦n−1−j reverses shifts and preserves mismatch. Half-turn folds times. replay/fracverify.py independently evaluates every primal and dual constraint in replay/frac.txt from FOUR with averaged ± shifts (replay/fracverify.txt). Thus τ₂=τ₃=2 and τ₄ through τ₉ equal 5/2. For k=10,11,12 the same lower follows from restriction. No installed fractional cover optimizer was listed. bash scipy.sh lp.py 10 11 12 uses SciPy 1.17 HiGHS to suggest supports only (lp.txt, lp.err, lp10.npz through lp12.npz). The threads option generated a pass-through warning. bash scipy.sh certify.py 10 11 12 recovers weights by rational elimination, verifies positivity, total 5/2 and every symmetrized shift through the antipode. newfrac.txt lists exact pair totals j:weight split equally between j and n/2−1−j. Thus τ_k=5/2 for 4≤k≤12 independently of the numerical proposals.

For the uniform 70/27 upper, start with the k=5 seed normalized by its price. Reflection exchanges low-bit components while reversing shift, and shifting a difference by half negates both. The new low bit flips from the old with probability 5/7. For consecutive signed expectation vectors apply the symmetric transition matrix independently, giving (x,y),(z,t). Even shifts preserve comparison and odd shifts toggle parity with a carry for the odd new bit. Hence the child pairs are (x,y,−x,−t) and (−x,−t,z,t). The boundary fourth coordinate maps to 5/14−2y/7 within [19/70,3/10], starting at 3/10. Only the nonboundary child needs both endpoints tested. The cube of radius B=4/35 is invariant by convex averaging and signs. On the extra rectangle (B+u,B−u,−B−u,v), |u|≤1/1000 and 1/25≤v≤2/25, both sums have modulus ≤2B. The first child has third coordinate minus its first, explaining the FOUR-62 correction. Checking corners suffices because every later fixed descendant is linear. Reversal interchanges the child maps up to reversal, so the reflected and negated regions work too. replay/cone.py using replay/markov.py and replay/sharpbound.py gives six active vectors then zero after the initial 20 subdivisions (replay/cone.txt). Thus the direct interior and antipodal checks guarantee mismatch ≥(1−8/35)/2=27/70. This gives the original upper bound. The opening construction now settles its exact value.

## M · Changing the target to Hamming weight

DRX-000117/TWO-68–78. Here n=2m+1, k=m+1≥3, either one site or k sites lit, every subset possible, one repeatable unit binary probe per site and d−1 substitutions. Distinguish the weights. This k is unrelated to clock bit length. After canceling contrary pairs let R be remaining lives, x sorted decreasing net lit votes and E=2(d−R)+Σ|x|. The cheapest weight-w explanation lights the first w sites by exchange, paying negative magnitudes there and positives elsewhere.

**Seven sites.** The two preliminary policies query rank 2 then 3 to negative thresholds, then 4 up to zero. Compare (3d/11,3d/11) with (2d/11,4d/11) at multiples of eleven. replay/rank.py's recursion exhausts both replies after each resort and subtracts one from R precisely for opposite signs. On terminal entry the fifth vote is ≤−R (asserted in every reached case), so only the first four can be the large pattern. If singleton minimum loss is A, covering every top-four triple at demand R−A costs ceil(4(R−A)/3) by equalizing counts. Retrying to obtain ones costs ≤R−1 extra or rejects on R zeros. This may overcount early resolution. replay/rank.txt returns 39,78,117,156 under equal thresholds vs 38,75,112,149 under TWO-67 for d=11,22,33,44. replay/sharpen.txt returns 34,68,102,135 at d=10,20,30,40 with ceilings of 7d/40 and 15d/40.

**General slope.** In TWO/sharp.md lines 14–22 write S_(m+1)=0, h_i=1−S_(i+1)/(mi), S_i=S_(i+1)+h_i backwards, G_i=h_i/S_1 and P_j=∏_(i=1..j)(1−1/(mi)) with P_0=1. Since S_{i+1}≤m−i, the h_i are positive, and the subtracted ratios decrease strictly. Rearranging gives
     
    mG_i + (1−Σ_{r≤i}G_r)/i = mG_m = L−2.

Unrolling S₁ and summing jP_j−(j−1)P_{j−1}=(1−1/m)P_{j−1} gives L=2+1/∏_{i=2}^m(1−1/(mi)). For m=3 the thresholds are (7,15,18)/40 and L=67/20.

For the lower bound start with one lit position. Through stage j<m give positive replies on the j selected sites and negative elsewhere. Add a least queried outside site at cumulative outside count T_j=floor(d Σ_(i=1..j)(n−i)(G_i−G_(i−1))), G_0=T_0=0, as in TWO/sharp.md line 28. At m continue the pattern without a count limit. At entry to j let t=Σ_{r<j}G_r, Q earlier outside votes on now selected sites. At each removal the remaining outside total is at least the old total times the ratio of the new site count to the old one. Iterating this lower bound on the combined total gives coefficient (n−j)/(n−r) for the outside increment at stage r<j. Thus Q≤Σ(T_r−T_{r−1})(j−r)/(n−r). The coefficients decrease with r so summation by parts permits replacing cumulative floors by exact arguments. Telescoping yields Q≤dt. Since T_j≤d[t+(n−j)G_j], average loss of k-completions is ≤d[t+(k−j)G_j]<d before j=m, the final inequality using strict increase of remaining G. Stage one preserves the initial singleton.

If singleton extinction threatens at j≥2, weight each selected singleton 1/(j−1) and all completions by total one uniformly. A lit probe now charges one and an outside probe ≤1. Earlier outside votes on selected sites cost 1+1/(j−1), the rest (k−j)/(n−j). Thus elapsed plus weighted lives at entry is at least
     
    (2+1/(j−1))d+m(T_{j−1}−Q)/(n−j)−Q/(j−1)
    > d[2+mG_{j−1}+(1−t)/(j−1)]−1 = dL−1.

This uses m≤n−j and T_{j−1}>d[t+(n−j)G_{j−1}]−1. On threatened extinction singleton weight remaining is ≤1 and some completion has at least its side's weighted lives. Preserve that pair, losing at most one more from the estimate. If instead completions die in stage m, use the initial singleton and all k completions at unit weights. Earlier excess charge is ≤mQ and the first site never paid an outside vote. Thus (1+k)d−mQ≥Ld and the same pair argument works. These restricted families always witness ambiguity until the indicated threat. This gives >Ld−2 directly.

To recover Ld−1 check TWO-58 (TWO/net.md). If uniformly subtracting t lives leaves ambiguity, prune 2t levels since two surviving opposite labels would still have ≥t+1 original lives each. For a virtual state r of depth H and actual ar−x, 0≤x<a, repeat the first virtual query to gap a. With u minority replies write x+u=at+y. The new state is a(r'−t)−y after majority child r', truncated at zero. Inducting on H gives a(H+1)−2x−1 since the block costs a+2u and pruning saves 2at. If resolved in the block, an opposite pair alive just before the last probe has r_i+r_j≤H+1 by pair delay. Different true replies spend one life per probe. Equal replies imply r_i+r_j≤H since the virtual first answer can preserve both, and before the last probe the gap is <a, adding at most a−1 to twice the contrary count. Both meet the bound. Hence V(ad)≤a(V(d)+1)−1. Taking a large gives the sharpened lower.

For the upper probe sorted rank j=2..k to negative depth ceil(dG_{j−1}) except the final rank runs until decision. In a phase let Z be the largest negative magnitude reached at rank j, t the sum of previous integer thresholds, Y negative mass in the top j, P,H the positive parts at ranks 1,j. The tail has magnitudes Z,Z+1 because a drop enters the tail only at a tie and a new extreme forces the preceding tail to be at least that deep. A first threshold hit gives a uniform tail. The invariant
     
    (P−H−1)_+ + t+Z−Y ≤ d−R

follows because lowering Y or lowering a positive H pays cancellation, increasing Z increases Y, and a new positive maximum requires a top tie. A phase change adds the entering magnitude to Y and the same increment to t+Z. Equal ceilings just pass through. While unresolved R≥Y+(k−j)Z, and E≤2d−R+P+Y+(n−j)(Z+1). For H=0 substitution gives E≤3d−t+(j−2)Z+n−j+1. For H>0 without maximum growth since rank j last equaled −Z, returning all top j to nonnegative required ≥the previous Y cancellations, giving the same estimate. Otherwise just before last growth the top j tied at P−1, hence (j−1)(P−1)≤R'≤d−t−Z, and
     
    E≤2d+mZ+(d−t−Z)/(j−1)+n−j+1.

In the first bound use d−t≤d(k−j+1)G_m and Z≤dG_m+1. In the second use Z≤dG_{j−1}+1 and the threshold identity. At j=k use Z≤d−t≤dG_m from the invariant and Y≤R. Rounding and the resolving query fit within 3k. Thus Ld−1≤V≤Ld+3k.

The slopes for m=2,3,4 are 10/3,67/20,1282/385. For m≥3 the log decrease of L−2 is ≥(H_m−1)/(m(m+1))−1/(m(m+2)) by integrating 1/(1−x)≥1 over common arguments and charging x/(1−x) for the extra term. Positive at 3 by 5/6>4/5 and thereafter by H_m−1>1. Summed quadratic log errors are O(1/m²), so exponentiation gives L=3+(H_m−1)/m+O(log²(m)/m²). Seven is the unique peak.

The TWO scripts in replay/ ran via run.sh. See family.py, rank.py, sharpen.py, family_check.py, gain.py and matching .txt files. Rational zero at an empty suffix in family.py avoids the earlier float conversion (TWO-73). family_check.txt checks ranked k=3..6,d=1..6 and SAMcalc 3.3 at d≤2. Eight fixed and six adaptive completions, two adaptive limits at 40000 states (k=5,6,d=2). k=4,d=2 has ranked 8 vs optimum 7, showing the slope policy need not minimize a finite budget.

## N · Fixed prices, joint limits and a sharper rank choice

DRX-000117/TWO-75–78. An opposite pair differs on at least m sites and every m-subset occurs by adjoining a common lit site. The smallest m column counts must sum to ≥D=2d−1. The other m+1 counts are at least ceil(D/m) each, and balancing the first m with sum D attains the resulting price F=D+(m+1)ceil(D/m). At fixed m the limiting ratio F/V is (4+2/m)/L. replay/gain.txt uses exact fractions through m=19 and locates the unique minimum at 14. For m≥19 write c=L−2. Since c_{m+1}≥1, L_m/L_{m+1}−1≥ln(c_m/c_{m+1})/3. The log decrease bound in §M divided by three exceeds 1/[m(2m+3)] using H_19>7/2, and that is exactly the relative excess of the fixed slope. Thus the ratio increases thereafter to 4/3. The minimum occurs on 29 sites.

Follow an actual singleton. The k-completions containing it require d hits in every m-subset of the remaining 2m sites, hence at least d+m ceil(d/m) probes. Before the final exclusion a competitor survives and the singleton has d lives, adding d−1 by pair delay. Conversely always probing rank j bounds positive maximum by ceil(d/(j−1)) since growth needs a tie of j top votes with singleton loss <d. The negative maximum similarly cannot exceed ceil(d/(m+2−j)) by a tail tie and survival of some k-row. At unresolved prefixes, positives beyond the maximum and negatives in the first k each cost at most R−1. Summing and adding the final query gives
     
    2d−1+m ceil(d/m) ≤ V ≤ 2d−1+ceil(d/(j−1))+m ceil(d/(m+2−j)).

**Explicit rank choice.** For any positive integer h≥d/m take j=2+m−ceil(d/h). Then j lies in [2,k] and
     
    V ≤ 2d−1+mh+ceil(d/(1+m−ceil(d/h))).

For h=ceil(d/m) this leaves bounded additive error over the lower bound whenever d/m stays bounded away from the next ceiling. Thus for nonintegral α>0 with d/m→α the limit V/m is 2α+ceil α. Approaching integer g strictly above gives 3g+1. At d=gm−s with s→∞ and s=o(m), take h=g, leaving O_g(m/s+1) extra and limit 3g. Fixed d gives F/V→1. At exact d=gm, or below it by fixed s, h=g+1 gives V≤(3g+1)m+g(g+1)−1. This strengthens the upper side of the adjacent review DRX-000117/TWO-79. The corresponding lower constructions and partial deactivation argument are shared work with reviewer FOUR, see ../FOUR/offsets.md. The subsequent bounded-offset solution is in ../FOUR/offset_solution.md. It matters which side of an integer is approached.

## New exact adaptive costs · 128 positions

**The exact costs at 0 through 5 faults are 7,11,14,17,21,25.** The final three meet the 4d+1 lower bound, d=b+1, from unanimous quartet pairs (§J). This resolves both DRX-000117/FOUR-56,63 intervals and adds b=5. The original bounded and restricted search outcomes remain recorded in §K.

A binary triple always has a majority. With any residual lives, the three largest positive life counts must sum to ≤q+1 at remaining depth q by §G's pair-ending argument on that triple (likewise for two survivors). Thus a probe whose child violates this inequality can be rejected before recursion when that child remains ambiguous. For an unsplittable quartet with total q+1, a unanimous question cannot advance its lower bound. A query unanimous on many quartets with total q or q−1 risks making the next step difficult. Use that count as a penalty on transcript imbalance. None of these search filters is needed to validate the resulting upper bound. In particular a sole survivor may have arbitrary lives, and rejecting extra branches during proposal search would not establish infeasibility.

| b | Depth | Search visits | Verified reachable states |
|---:|---:|---:|---:|
| 3 |17|55018|45371|
| 4 |21|260291|244127|
| 5 |25|1361379|1271407|

The native menu lacks this constrained depth search. Adapted the inspected FOUR/wide.cpp in replay/parentwide.cpp via replay/generate.py. In replay/, python3 generate.py writes fastwide.cpp. For each b compile g++ -O3 -mpopcnt -std=c++17 -DERR=b fastwide.cpp -o fastb substituting the numeric b. Run ./fastb q 4 2500000 with ring128.txt on stdin, stdout fQ.4.txt and stderr fQ.4.log where Q is the depth. At q≥8 search only up to four ordered choices. Depth 17 with width two failed (fast17.log), so width is an implementation choice. Only affirmative policy certificates are used. SAMcalc 3.3 verification from ONE:

    bash run.sh widecheck.py f17.4.txt 3 17
    bash run.sh widecheck.py f21.4.txt 4 21
    bash run.sh leanverify.py 128 5 25 f25.4.txt

replay/f17.check, f21.check and f25.check record actual returns. The last verification constructs a read-only node mapping generating branch dictionaries on demand. SAMcalc verifies exact reachable keys, costs, terminals and both observed answers. Peak reported process size was 694244 KiB. The search remains a proposal instrument, with all assertions about optimality relying on the separate quartet bound.

## New exact thresholds · Phase verification under one substitution

**C_k(2) steps from 4 to 8 and first reaches 8 at k=12.** The adaptive cost for checking a proposed phase with one fault is C_k(2)+1 by §L. Thus the eventual cost of nine is required already at 4096 sites.

| k | 2,3 | 4,5 | 6..9 | 10,11 | ≥12 |
|---|---:|---:|---:|---:|---:|
| C_k(2) |4|5|6|7|8|

To extend DRX-000117/FOUR-57, encode the disagreement of s ordered offsets against shift d by an s-bit word w_d. At n=2 all folded offsets are zero and (w₀,w₁)=(0,all ones). On doubling lift each time x_i to 2x_i+e_i. The even comparison 2d still gives w_d. At odd 2d+1 both low bits toggle and a carry enters precisely at indices with e_i=1. The new comparison is therefore the complement of the bitwise selection of w_d on zero bits of e and w_(d+1) elsewhere. Retain shifts 0 through n/2 including endpoints. Opposite shifts separated by a half-turn give complementary masks, so every interior weight must lie in [c,s−c]. This condition also applies to the selected word before complementing. For every adjacent pair precompute the bit set of e satisfying this range. Intersect over all pairs, and require e nondecreasing among equal offsets to retain sorted multisets exactly once. The projection by integer division is unique, so the resulting tree is exhaustive. No reflection or translation reduction is needed.

Compile seven.cpp with g++ -std=c++17 -O3 -mpopcnt -o seven and run ./seven s 2 20000000 for s=4..7. four_counts.txt through seven_counts.txt give final nonempty levels 3,5,9,11, respectively. The s=6 counts agree throughout with the independent SAMcalc lift in §L. At s=7 the last three nonzero counts are 240578,14442,770. No run reached its cap, as the final level summaries are printed only on complete return. Padding excludes shorter lengths when a length fails. At k=2 the fractional lower gives four, and two copies of the four-reading test always give eight. For c=3 run ./seven 8 3 20000000 and use generalize.py to expand the bitset in centerlift.cpp, g++ -std=c++17 -O3 -mpopcnt -DWIDTH=9 centerlift.cpp -o width9, ./width9 9 3 100000000. eight_counts.txt and nine_counts.txt finish at k=8 and 9. Thus C_k(3)=8 on 4..8 by fractional lower, and 9 at 9. replay/verify_center.py independently checks final witnesses by direct phase comparisons and SAMcalc 3.3 rows (verify_center.txt). The installed operations lack multiset enumeration with adjacent bit-mask constraints.

## A shorter repair for one substitution at every bit length

**For k≥2 the adaptive cost is at most k+6+ceil(log₂(1+ceil((k−1)/5))).** This improves DRX-000117/FOUR-23's additive term using the same seven reference words. The top three digit readings need no repeats and five adaptive comparisons suffice before binary halving. At k=256 the bound drops from 273 to 268. The counting lower bound remains §E.

Read the baseline twice (break a disagreement with a third reading, then finish truthfully). Otherwise decode, obtaining x. By §F the alternatives are exactly covered by the two lists x XOR (2^i+2^(k−1)) for 0≤i≤k−2 and x XOR (3·2^i) for 0≤i≤k−3. Their displacements from x have the form d·2^i+b·2^(k−1), respectively d=±1,b=1 or d=±1,±3,b=0. For each given i and b the actual x fixes the sign and magnitude. This last observation lets a decision tree leave some different abstract displacements together.

At an internal node a of replay/five_repair.py's Tree, repeat the five-bit word a upward on k+u bits where u=(2−k) mod 5, then discard u low bits. Call the result z. Ask z−x, branch on discrepancy against t(z), agreement first. The tree has depth five. Keep x even on discrepancy and filter other alternatives by their predicted reply. If no discrepancy, no alternative remains. Otherwise the error is spent, including when it occurred in the new questions themselves.

The finite check audit(17) certifies the uniform claim. For i≤k−5 the entire rotated block lies in [3,28] and no carry escapes it, so each answer depends only on d,b and the position counted from the top modulo five. The three possible shorter blocks depend only on their distance to the top. Every pair of indices at separation 0..4 occurs with these same types at k=17. Keep distances to the top when a short block occurs, otherwise move both indices together by multiples of five toward the top until the higher block starts within nine places of the top. For each leaf, the check requires distinct displacements either to have spacing ≥5 or to share i and b. The latter leave at most one alternative for a given x. Equal displacements represent one phase. Every shift reaches a leaf with at least one discrepancy, so this check also handles the all-agreement path.

Thus at most ceil((k−1)/5) alternatives besides x remain. Mark any half excluding x by assigning local words with either desired parity change, as in §F. The finite check includes shorter top blocks of widths 2,3,4 for the admissible displacements. This realizes binary halving. replay/five_repair.txt checks every starting phase and possible single fault through k=11 with SAMcalc 3.3 trajectories, inference through 7, and seeded samples through 256, via bash run.sh five_repair.py. The finite check and transfer argument establish the bound independently of the sampling.

In the initial search, short.py enumerates top collisions. The first compatibility filter in adapt.py could wrongly exclude opposite signs when a double flip changes 01 to 10. adapt2.py instead treats every same-index mixed type as potentially compatible and produced the retained tree (adapt2.txt, depth five, seven words). decision.py and adapt.py are superseded searches. A fixed six-word attempt using all 6m abstract signatures plus zero failed for m=5..8 with each rotated word confined to [3,2^m−4]. replay/sign.py checked m=5,6 before its slow m=7 sweep was stopped. colors6.cpp replaces brute force with bit masks, splitting equivalence classes and pruning any class larger than the number of suffixes. colors6.txt records m=5..7 and colors8.txt records m=8. The printed path on failure is leftover search state. This negative result concerns only that restricted fixed design.
## Uniform full identification · The cost of growing both parameters

**For every binary digit parity clock n=2^k≥16 and every d=b+1,**

    4d ≤ Q(k,b) ≤ 4d + 4 ln(n/4)/ln(5/3) + 2.

The lower bound is the unanimous quartet in §J, improved to 4d+2 for n≥256 below. The upper bound uses the new exact center price to remove the square-root dependence on the budget from DRX-000117/FOUR-45. Its cost beyond 4d is at most about 5.428(k−2)+2 uniformly. For 2^256 phases and a million substitutions this gives **4000006 through 4001384** inclusive, improving both the original and the intermediate §J bounds.

The same upper proof applies to any finite distinct-row binary unit table with n≥4, center fractional prices ≤5/2, and every absent complete reply word contradicted on ≤4 columns. The clock has the latter property by §G. Retain negative lives. Set η=ln(5/3), z=3/5 and

    P(r) = max { g·r − Σ g_i ln(g_i)/η : 0≤g_i≤1, Σg_i=4 }.

The optimizer is positive by mixing toward the positive uniform vector. Initially P=4d+4 ln(n/4)/η. P always dominates the sum of the largest four lives by testing their indicator. For a whole sequence of probes let u count each row's disagreements. The first-order inequality at g bounds P(r−u)−P(r) by the maximum of −x·u−Σ x_i ln(x_i/g_i)/η over x≥0 of mass four. Removing the caps here is safe for an upper estimate. Normalizing x proportional to g_i z^u_i gives

    P(r−u)−P(r) ≤ (4/η) ln(Σg_i z^u_i /4).

While ≥4 rows live, if some probe has mass at least a=6/5 on each answer, ask it. The mean inside the log is ≤1−a(1−z)/4=22/25 and (22/25)^4<z. This pays one reading. Otherwise choose the heavier answer on every column. The resulting word cannot be a row. If it were, the mass of other rows would be ≥3, but integrating their disagreement masses against its fractional certificate gives strictly less than (6/5)(5/2)=3.

Choose a contradiction on at most four columns. Ask them until the first answer contrary to that preferred word or until all have matched. If all match, every row loses at least one life, paying four readings since total mass is fixed. If the first contrary is at position t, rows disagreeing with the preferred word there have mass ≤a and may pay zero. Among the others, those with no earlier disagreement must disagree on a later contradiction column. Their mass is ≤(4−t)a and they pay one. All remaining rows pay at least two. Consequently the mean is bounded by

    [a + min(4−a,(4−t)a)z + max(0,4−a−(4−t)a)z²]/4.

For t=1,2,3,4 these are 18/25,87/125,78/125,69/125. Their fourth powers are ≤z^t, so each such sequence pays its full length. The optimizer is held fixed throughout this short sequence. A policy may complete the sequence even after uniqueness becomes apparent.

At the first sequence leaving fewer than four live rows, use the potential just before that sequence. It is ≥4. If two or three survive, their total remaining lives are at most the preceding potential minus one, since at least one other row then had positive integer life. Any separating questions finish in at most that sum minus one. Including the crossing sequence costs at most the preceding potential plus two, also true for one survivor. All earlier costs telescope, giving the bound and termination.

The files uniform.py and uniform.txt check the rational inequalities and final integer floors. Duck 2.3.5 core 0.11.3 GEN5_LOG_EVALUATE ONE_UNIFORM, 192 bits, ln(5/3), COMPLETED CERTIFIED_LOG_EVALUATION (uniform.json, uniform.submitted.json, uniform.return), combined with the retained 254 ln 2 interval in replay/log_eval.full.json, DRX-000117/FOUR_LOG254_EVAL. Both directed endpoint floors are 4001384. No control_outcome returned.
## The 26-bit obstruction and the policy that attains the next length

DRX-000117/FOUR-18,19,23,66. The parent excludes 31 readings with one substitution at k=26. Section E generalizes that exclusion to all perfect lengths. Attaining 32 at 26 bits requires a construction. The following compressed policy avoids a table of 2^52 entries.

**Normalization.** For n=2^K the first question is at time zero. If the baseline is one, invert every answer including it, and undo a half turn on the final phase. A half turn changes every sign. At K=26 protect the baseline by asking twice. If the replies differ, the third settles it and the remaining K−1 decoder questions are truthful. Otherwise the normalized baseline is known and the fault remains possible. Call a phase fresh if it has matched every reply, spent if it has disagreed once. During the prefix every answer branch has exactly one fresh high prefix, plus a set of spent ones.

**Block of five.** After normalization, take five queries at offsets divisible by 2^(K−6). For each high prefix H of five bits below the top, lower bits may be arbitrary. Its representative with true baseline e is

    y(H,m,e) = H·2^(K−1−m) + (parity(H) XOR e)·2^(K−1),   m=5.

Setting the unassigned low bits to zero is exact here. Any other low word toggles the top bit by its parity, and both changes cancel at all offsets divisible by its block size. Use e=0 for a fresh prefix. For an unprotected first answer, also include e=1 with one disagreement already paid. The table chooses questions that halve fresh prefixes. Its entries at binary heap indices 1..31 record actual offsets. The verifier recomputes all 32 possible answer paths directly on every representative, retaining exactly the unique truthful one and all with one disagreement.

**Single digits.** At depth m below the top, 5≤m<K−1, store a query at index 2^m+H for the unique fresh H. The next question has offset divisible by 2^(K−2−m), so each candidate has exactly two extensions 2H and 2H+1, evaluated by the same representative formula at depth m+1. The fresh extensions must answer differently. For either reply the matching one remains fresh and the other becomes spent. Retain each extension of an already spent prefix only on its matching branch. This is a disjoint partition, so no candidate is double counted. Fresh prefixes label all nodes at their depth bijectively. For an offset (2a+1)·2^(K−2−m), the normalized answer at extension bit b is

    e XOR parity(H) XOR parity((H+a+b) mod 2^(m+1)) XOR 1.

The planner uses this expression to choose translations making fresh separation exact while balancing the number of spent extensions. For the protected baseline at K=26 at most m+1 spent prefixes are permitted at depth m. Indeed there are 2^(25−m) low words per prefix and 30−m answers left. The fresh row consumes 31−m suffixes per low word while each spent row consumes one. Dividing by 2^(25−m) leaves 32−(31−m)=m+1. This explains why simply fixing every sign of the carry decoder can miss the needed depth.

**Five terminal questions.** At m=K−1 the representatives are full phases. A state with fresh reference x, f∈{0,1} indicating its availability, and s spent phases requires at least s+f(r+1) binary leaves for r questions left. Try actual offsets modulo a half-turn in deterministic order, stopping at the first whose two children close. The reference remains fresh on its matching branch and joins the spent set on the other. Each spent phase goes only to its truthful child. A spent pair needs just one question by §B. This rule terminates with one phase. The finite list of up to 32 proposals per node is a search convenience. All reported successes require recursively successful legal readings on both branches.

**Verification.** The independent verifier reads only the prefix offsets from the planner. For the five prefix questions it uses actual parity, with no reliance on the planner's selected masks. For subsequent digits it evaluates the phase representative directly, verifies separation, and constructs both successor lists. It then builds suffix policies by direct parity and the recursive rule above. No optimizer or external policy file is needed for those suffixes. As a consistency check, summing spent counts across leaves must give one path per possible earlier fault and normalized phase. At K=26 this is 25·2^25, since a fault in a matching pair of baseline answers is impossible. For an unprotected first answer it is K·2^(K−1), including a possible wrong baseline.

**Exact results.** Q(k,1)=k+5 for every 12≤k≤25 and Q(26,1)=32. The counting inequality excludes k+4 throughout 12..25 because k+5>16. Section E excludes 31 for k=26. Together with §E's small policies this gives all one-fault optima k=2..26. The only failures of the counting lower bound in this range are k=4,11,26, each by exactly one.

The protected policy at K=26 uses 2+5+20+5=32 readings on the longer branch. verify26.txt records 33554432 normalized fresh paths and 838860800 spent possibilities. At K=12..25 use the unprotected first reading, hence 1+5+(K−1−5)+5=K+5. check12.txt through check25.txt record both totals, ending at 16777216 and 419430400. Every verification was exhaustive over the prefix candidates. Only the first possible fault is spent in this counting model.

**Reproduce in ONE.** No installed operation admits this symbolic dyadic prefix form and a full 26-bit trajectory matrix would contain 2^52 entries. The supplied small-table 3.3 verifier was used for §E. For the compressed construction use the following inspected local C++17 programs. Data are native little-endian uint32 offsets on this machine, index zero unused. Compile each with g++ -O3 -std=c++17 -mpopcnt NAME.cpp -o NAME. The order is planner then independent verifier.

    ./emit26 26 5 64 32 5 policy26.dat > emit26.txt 2> emit26.log
    ./verify26 26 5 5 policy26.dat > verify26.txt 2> verify26.log
    bash free_run.sh 12 13 14 15 16 17 18 19 20 21 22 23 24 25

Compile free.cpp and freecheck.cpp before the last command. free_run.sh writes freeK.dat, freeK.txt, freeK.log, checkK.txt and checkK.log for each K. The verify programs use neither stored candidate sets nor stored suffix success flags. policy11.dat and verify11.txt are a cross-check against the earlier exact K=11 result. Programs single.cpp, initcpp.py, hybrid.cpp, instrument.py and freegen.py retain planner development. The prefix search selected five high questions after a pure digit translation attempt failed already at depth two for K=26,R=5. An earlier direct terminal search (single26.txt) returned depth 33. An early pretest version omitted the fresh row from the spent child, corrected in single.cpp before the retained construction. A loose unprotected pruning limit admitted one extra spent candidate and generated many failing subtrees (free25_loose.log); freegen.py tightens it. The initial freegen build also had an unmatched parenthesis and the verifier correctly failed to open the absent input. Only the successful independent checks above determine the upper bounds.
## Exact integer pricing above a linear budget

**For k≥4 and c≥150000k the least length of a phase-zero certificate of distance c is exactly**

    C_k(c) = ceil(5c/2).

This strengthens the limit. With D=2b+1 the fixed equality cost is 5b+3 when D reaches this range. The adaptive cost is b+ceil(5(b+1)/2) when b+1 reaches it. The constant is sufficient. Its least possible value remains open. The converse is the fractional lower bound. Here is a construction by existence, using the new three-bit sampler.

**Only 24 shifts can be tight.** At 256 sites, enumerate the shifts of mismatch probability 2/5. They are

    20 40 54 60 66 75 80 85 96 106 112 120
    136 144 150 160 171 176 181 190 196 202 216 236.

At larger k multiply these shifts by 2^(k−8). They depend only on the first eight high bits of an offset. Every other nonzero shift has mismatch probability at least 321/800=0.40125. To check the uniform gap use integer.py with exact_limit.py and seed7.txt. It checks the 256-site table and bounds the absolute signed sums of newly born odd shifts thereafter by 79/400. Even shifts preserve old sums. The same induction as the exact limit uses the smaller cube of radius 1/6. In a previously accepted neighborhood of aB the old endpoint can stay tight, but the newly inserted midpoint and its descendants after departure from that endpoint have absolute sums ≤1/10. Indeed the first departure by R is bounded by |a|/5+3/50 for five further levels, then the invariant radius is ≤4/25. Reversal handles the other orientation. The stationary pair B itself is treated separately, including its full R branch. Its repeated L moves change nothing. The largest explicitly visited later odd magnitude is 12843473567/65348787500; the traversal closes at depth 16 (integer.txt). An initial exploratory margin check inadvertently allowed B to retire as its own scaled neighborhood. The retained loop explicitly excludes it and checks the amplitude of every neighborhood.

**Round the leading eight bits.** Fold offset half-turns on 256 sites, giving probabilities μ on 42 sites. This folding preserves all later comparisons since low-bit transition probabilities are unchanged by a half turn. Form the matrix with constant row one and the 24 tight-shift mismatch rows on these sites. Append right side (5,2,...,2). The vector 5μ solves these equations. Exact elimination in integer.py using decreasing μ, ties by site, gives rank 21, with all reduced coefficients and right sides multiples of 1/3. For c'=6 floor(c/6) and N=5c'/2, scale the system by c'/2 on the right. Round the 21 free coordinates of Nμ to nearest multiples of three and solve for the pivots. They are integers. The error bound per free coordinate is 3/2 and per pivot is 3/2 times the sum of absolute free coefficients. These bounds sum to 412 and their maximum is 30. Since min μ>1/2000 the counts are nonnegative. Thus exactly N offsets cover the tight shifts c' times, with absolute count error at most 412 in total.

For c−c' use a copy of (41,54,87,91,108) per two remaining units and (37,76,84) for a final single unit if needed. Both meet every tight constraint directly. These lists may use arbitrary suffixes. Total length is exactly ceil(5c/2).

**Complete the lower bits.** Independently extend each of the N main offsets by the conditional sampler. For any nontight nonzero shift, the mean hit count is at least (321/800)N−412. Its excess over c is at least N/800−417. For k≥8, N≥375000k−13, so this exceeds N/1000. A sum of N independent indicators falls this far below its mean with probability at most exp(−2N/10^6). Indeed the centered log moment generating function has zero value and slope at zero and second derivative at most 1/4 per indicator (the variance under exponential reweighting). Integrate twice and apply the exponential bound at parameter −4/1000. Since 2N/10^6>k ln 2, the union of all failures has probability less than one. For 4≤k<8 do the deterministic 256-site rounding at the same c. There is no suffix randomness there and N/800>417 already at c=600000. Project down by even-start restriction. This completes the integer argument.

Exploratory SciPy proposals in lattice.py and basis.py suggested small remainder lists and the rounded basis. pack.py's search for a mixture of five-reading tight designs on this support returned infeasible, so the calculation uses direct lattice rounding instead. Only the standard-library integer checks and the displayed inequalities enter the result.

## Six signatures suffice for eventual saturation

The sufficient condition of DRX-000117/FOUR-58 improves to **k−1 > 6^(4c−1)** for C_k(c)=4c. Take every doublet start from 0 through k−2, including overlaps. For each offset record the two bits. Only on 00 and 11 also record the parity effect of the propagating upper sign (minus on 00, plus on 11). This gives six symbols. Two starts i<j then agree across all s≤4c−1 offsets.

For each offset with an equal-bit doublet use §L directly. The nonconstant case has two transitions in each matched interval, so the propagating change stops strictly before its partner. An overlap here forces the constant case, where even adjacent places give the same shortening by one. For an unequal doublet, overlap is impossible. At lower level the propagation stops on the second bit and the opposite sign flips one bit, identically at both places. Thus neither lower shift registers. At upper level the matched interval has equal endpoints and a transition at its last step, hence at least two transitions. The nonpropagating sign cancels, leaving just one possible detection. The four distances still sum to ≤s.

Independent enumeration six_sig.py, six_sig.txt checks k=3..15 including 504868 matches at k=15. Retaining only the two single-place signed parity responses at each level also gives six possible profiles, but fails at k=6, offset 56, i=0,j=2 (tern.py, tern.txt, exploratory sig_graph.py). The digit information matters.

For c=3 the table extends in both directions. At k=2,3 the price is six by the fractional bound and tiny6.txt (./seven 6 3 10000, tiny7.txt checks width seven). At k=10..12 it is ten. The width-nine exclusion above combines with the k=12 witness 137,245,265,373,546,549,978,1058,1485,1490 by projection. Build centerlift.cpp with WIDTH=10 and run ./width10 10 3 400000000. Only positive rows of ten_counts.txt enter this assertion. bash run.sh verify_center.py ten_counts.txt gave minimum three by direct comparison to every nonzero shift (replay/verify_ten.txt).

## Three extra questions at 256 sites

**For all dyadic n≥256 and b≥0, full phase identification requires at least 4b+6 questions.** This extends DRX-000117/FOUR-44. At 256 take all quartets with no two-two split by any column. Translation allows starting the enumeration with phase zero. A two-two split exists precisely when some pair matching has both pairs split in the same column. Two of the three matchings suffice since two matchings work for each split. This gives 1280 quartets after all translations.

Keep sets Z and O with accumulated disagreement zero and one on the four phases combined. For reply a let U,V be quartets with zero and one disagreement to a in that column. Update to Z∩U and (O∩U)∪(Z∩V). Start with all and empty. For every next column, some reply reaches a win recursively, with a win defined by nonempty Z at step three or nonempty O at step four. Half-turn columns just complement answers. bash run.sh threefree.py checks the complete finite recursion on replay/ring256.txt with 3882922 distinct states including terminals (replay/threefree.txt). At either stop at least three phases remain. The quartet total is at least 4d or 4d−1 respectively, d=b+1. Its remaining cost is at least total minus one by §G. Adding elapsed questions gives 4d+2 in either case. For larger rings restrict phases to multiples of n/256. Every probe there equals a 256-site probe up to known low-bit parity.

At n=256 **b=2 costs 15, b=4 costs 22, and the first searches bracket b=3 in [18,19] (closed below)**. For b=2, 256 times the radius-two volume at 14 is 27136>16384. For the other two use the new quartet bound. The upper policies pass SAMcalc 3.3 verification on 19283,704311 and 116911 reachable states respectively. In replay/ use python3 expand.py, compile fast256.cpp as for fastwide.cpp with ERR=b to genb, then ./genb q 6 cap on ring256.txt. Files n256b2.txt (cap 1500000), p4.txt and p3.txt (cap 1400000) have matching .log and .check files. Verification from ONE is bash run.sh verify256.py 256 b q filename. The search missed depth 18 at b=3 even with width 24 (n256b3.log, b3w24.log). At depths 21 and 25 the negative searches for b=4,5 (n256b4.log, all4.log, n256b5.log) are explained by the new bound. The depth 26 b=5 proposal hit its visit limit (p5.log).

## Streaming larger fault budgets

**At 64 sites for b=6..9 and at 128 sites for b=6..8 the exact depth is 4b+5.** The lower bound is §J. The upper uses an explicit deterministic policy evaluated on both children at every node without a stored graph. bash greedy_batch.sh 64 6 7 8 9 and bash greedy_batch.sh 128 6 7 8 use greedy_depth.cpp with SAMcalc rows replay/ring64.txt and replay/ring128.txt. Each used bit is checked against digit parity. Logs g64_6.txt through g64_9.txt and g128_6.txt through g128_8.txt record success and per-depth counts, up to 109153759 recursive calls.

State layer i contains phases with i mismatches. For a reply keep matching phases in place and advance others one layer, dropping overflow. Stop on ≤1 phase or when total remaining lives ≤q+1, since any question separating two survivors consumes at least one life under either reply until unique. Otherwise use the volume and quartet proposal above with cost 20000 times absolute child volume difference plus seven times parent volume times the hazard count (weights 40 and 1 for unanimous quartets of residual total q and q−1 when enabled). The recursion returns success only when both replies succeed. Thus neither the precise ranking nor soundness of negative pruning enters the certificate. This exchanges additional visits for memory bounded by the recursion stack and input tables.

**The depth-18 gap closes at 256 sites.** The b=3 price is **19**, using the verified upper above. Full width 128 (./gen3 18 128 3000000 with ring256.txt) completed at 675344 visits (replay/all3.log). To certify the negative outcome, replay/reject.cpp emits only failed nonterminal states from that search. Compile as for fast256.cpp at ERR=3 and run ./reject 18 128 3000000 with the same input, saving reject.txt and reject.log. The independent bottom-up check bash run.sh rejectcheck.py verifies all 68405 entries from SAMcalc 3.3 rows (replay/rejectcheck.txt).

For each ambiguous state with q questions left, reject immediately if a quartet has more than q+1 lives. Otherwise for every column either it is constant on survivors (a free reply leaves the same task with one less question), constant on a quartet with q+1 lives, or some reply gives a previously checked losing child, excessive binary volume, or a top-three sum above q. A constant column can be deleted from a successful policy by following its common reply, so a shortest policy needs a nonconstant choice. If a child with excess top-three sum were already unique, the parent had a row with at least q+1 lives and another with at least one, violating the pair bound directly. Likewise an ambiguous parent with a single live member of a tight quartet already loses by the same pair argument. All other quartet and triple tests follow from §G. Half-turn complements are checked explicitly. Only at the initial state use column zero by translation. The first verifier omitted the top-three test and stopped at depth five. Adding that test and including tight quartets at depth 15 yields the complete closure. Neither search order nor cutoff is used for this lower bound. A stricter replay explicitly checks layer disjointness, handles the large single life at the parent by the pair condition, and applies the top-three rejection only to ambiguous children. bash run.sh rejectcheck_strict.py again verifies all 68405 entries (replay/rejectcheck_strict.txt).

**At 256 sites b=5,6,7 cost exactly 26,30,34.** A purely greedy rule missed the target (makegreedy.py, greedy256.cpp, gbig.sh, g256_5.txt and .err). For q>16 try up to five ordered columns until both replies succeed, using the same streaming recursion for smaller q. bash retry.sh 256 5 6 7, retry256.cpp, r256_5.txt, r256_6.txt, r256_7.txt give respectively 4063093, 20642377 and 103187791 calls. As before, these positive returns include both replies and meet the independent lower bound.

## Every quartet that resists a balanced probe

**Complete classification.** On the dyadic digit parity clock with n=2^k and k≥4 there are exactly n(k−3) four-element phase sets admitting no two-against-two column. They are all translations of

    {0, 3s, n/2−s, n/2+2s},     s=1,2,4,...,n/16.

This identifies every four-unit integral witness for the full phase lower bound of DRX-000117/FOUR-29,35,36,41–44. It also explains the sizes 192,512,1280 of the tables above.

First divide by s, absorbing the low bits of the probe into a common parity. At scale one the half-turn reverses both high answers. A split would require t(x)+t(x+3)=t(x−1)+t(x+2). Thus t(x)−t(x−1)=t(x+2)−t(x+3). Both differences cannot vanish since one pair is aligned even-odd. If both are equal and nonzero, the five-bit block is a,b,?,b,a for opposite bits a,b. A central b makes three equal bits. A central a makes five alternating bits, also impossible since the three same bits at stride two reduce to a constant triple on the half clock. This works through wraparound. Scales are distinct by the greatest common divisor of the phase differences with n. Within each scale all n translations are distinct, since any nontrivial period on a dyadic group would imply a half-turn period and there is no antipodal pair.

For completeness count ordered distinct triples of phases adjoining phase zero. Read the three phase bits together from low to high as a three-bit number a. For a trial probe, keep the three carries c and the accumulated parity differences p from phase zero. The next parity triple is p XOR a XOR c because the common probe digit cancels. The next carry triple is c AND a or c OR a according to probe digit zero or one. The forbidden final parity triples are 3,5,6 (exactly two differences). Discard last carries on modular reduction.

Determinize as follows. For each c store the set of additional parity triples that would give a split for at least one probe prefix reaching c. Initialize only carry zero with the forbidden set (mask 104). Translate each set by XOR with a XOR c and union into both successor carries. A full set at any carry is permanently rejecting because all prefixes represented there have the same continuation for any fixed future probe digits. Track also six flags for phase pairs still equal in the digits read, initially all set. Accept if all flags clear and no set contains zero. Thus every input word is counted exactly once.

Let T sum over the eight input choices from each reachable state, and v_j=T^j applied to the acceptance indicator. python3 quad_count.py gives 1496 reachable states including a rejecting sink. At the initial state the first five entries for j=0..4 are 0,0,0,0,24. Crucially **v₅−2v₄+v₃=0 in every state** (quad_count.txt). Multiplication by T propagates this identity indefinitely. Thus there are 24(k−3) ordered triples at the anchor for k≥3. Multiplying by n and dividing by 4! gives the claimed count. This is an exact finite induction check independent of the explicit construction.

A first direct subset enumeration in quad_dfa.py grew too large for a short interactive call. Storing forbidden continuations permits immediate rejection. The first compressed draft quad_bug.py let the rejecting sink re-enter a live state, giving 216 instead of 24 at k=4. Making the sink absorbing restores the small tables and yields the vector identity above.

## Fractional rigidity at the full identification bound

**Every maximizer in the original row-weight problem of §G is integral, for every dyadic n≥16.** Thus the preceding classification also exhausts all extremal weight assignments before taking the convex hull in the potential argument. The full-identification optimization differs from the phase-zero test of price 5/2. Here the observer may answer according to an absent word. The equality case at mass four forces the entire support, even though arbitrary real weights in [0,1] are allowed.

Write n=2m. Complement the odd columns. A phase then acts on the even and odd columns respectively as two phases of the m-clock. There are exactly two types

    E_i = (i,i)       from phase 2i,
    D_i = (i,i+1)     from phase 2(i+m/2)+1 modulo n.

Aggregate the weights separately on each side. Each marginal has mass four and disagreement at most one to some word on its clock. If any marginal atom exceeds one, its phase necessarily gives the preferred word. If one marginal has all atoms ≤1, induction makes it a quartet. For the base m=8 this latter case is impossible. Indeed a present word accounts for at most 1+τ₃=3 by §L. On the four columns up to complementation, each absent word has precisely two phases at distance one by direct enumeration (rigidity.txt). All others have distance at least two, incompatible with total disagreement ≤4 at mass four with unit caps.

If one marginal is a quartet at m≥16, the other has all atoms ≤1 as well. Each receiving atom can only draw from two adjacent sites and the explicit quartet has no adjacent sites. So both are quartets, and neither can split one of its unit atoms between adjacent sites in the other. The original weights are integral.

It remains to consider two marginal atoms exceeding one. Translate the first to zero and denote the second by r. The preferred answers in the complemented table are t(j),t(j+r) on columns 2j,2j+1 where t now uses modulus m. If r=0 or 1 this is a row, impossible by the center price and cap (total ≤1+5/2). The heavy first atom sends all its mass to 0 and 1 on the other side. Hence for every j

    t(j)=t(j+1)  implies  t(j+r)=t(j).                            (I)

Consider a positive E_h. In the original table a pair of equal preferred answers starting at 2j+1 occurs when t(j+r)≠t(j+1). There also exists an equal pair starting at an even position since r≠0. Every E phase disagrees at least once with the even pair, and every D phase at least once with the odd pair. Combined disagreement is therefore at least four and at most four, counting occurrences even for overlapping pairs. Every positive E_h must agree completely with the odd pair. Consequently

    t(j+r)≠t(j+1)  implies  t(j+h)=t(j+r), t(j+h+1)=t(j+1).       (II)

For m≥16 the complete list of (r,h) satisfying (I),(II) with r outside {0,1} is

    r=m/2−1 or m/2+2,   h=0 or r.

Here is a finite induction certificate. Use the same forbidden-continuation construction as for quartets, now for phase list r,1,h,h+1. A four-bit parity pattern relative to j is forbidden if either implication fails. Read one bit each of r and h, supplying the constant digit of one and the digit of h+1 with its increment carry. Track whether r has differed yet from zero and one. At end require both differences and no forbidden zero continuation. In rigidity.py, rigidity.txt the transition sum T has 164 reachable states. The vector after four iterations from the acceptance indicator takes value four at the initial state and is fixed by T, so this count persists at every greater length. For the displayed choices (I) follows from the impossibility of three equal consecutive bits. Under the premise of (II), t(j+r)=t(j) by (I). Thus h=0 works. For h=r the last equality follows by the half-turn for r=m/2−1, and for r=m/2+2 the bits at j+1 and j+2 are both opposite t(j), forcing t(j+3)=t(j). This supplies all four possibilities.

Shift the full phase by one and translate both half clocks so the new heavy first atom is zero. This exchanges E and D, changes r to 1−r and sends D_i to E_(i+1−r). Therefore only E_0,E_r,D_(r−1),D_0 may carry weight. At m=8 the direct list (rigidity.txt) allows one additional E_3 when r=6, or its shifted counterpart for r=3. Normalize to r=6. The first marginal at j=2 bounds the combined weight of E_3,E_6 by one. The second at j=3 bounds E_0,E_3 by one. The two D sites weigh at most two together. Thus E_3 has zero weight. In all cases four remaining sites and the unit caps force integrality. The no-split condition then puts them in the preceding list, closing induction.

The initial HiGHS scans (bash scipy.sh mass.py, massfixed.txt and dualmass.py, dualmass.txt) suggested rigidity by small-table optima and strict off-quartet cover margins. An early rotation label used a truncated cyclic slice (mass_bug.py, mass.txt, testmass.py), repaired by extending the word before slicing. HiGHS issued the threads option pass-through warning. A direct state-set implementation rigidraw.py grew unnecessarily large. Only the two integer automata and the arguments above enter the classification.

## A uniform gap and stability theorem

Let feasible weights for §G have total 4−ε, with **0≤ε<1/200**. Then their preferred answer word is the majority word of a unique unsplittable quartet Q, and

    weight outside Q ≤ 96ε.

Thus any absent word other than these n(k−3) words has fractional disagreement-cover price at most 4−1/200 by duality. Two different quartets cannot give the same word, since their average would contradict fractional rigidity. This separates the worst reply words from every other word by an absolute amount independent of clock size. The constants are sufficient.

**Two heavy marginals.** Use the notation of fractional rigidity. A marginal atom over one forces a preferred phase and has mass at least 3/2−ε by the center price. If both sides have one, implication (I) is still exact. In fact use just j=4i+1, where adjacent bits agree. Writing r=4u+v, the relation t(j+r)=t(j) for all i requires a constant or complemented shift of the m/4-clock. Only zero and the antipode do this by distinctness and half-turn complementation. For v=0,1 this gives u=0. For v=2 it gives u=m/8, and for v=3 it gives u=m/8−1. Exclude r=0,1 as before. In the two remaining cases the candidate quartet E_0,E_r,D_(r−1),D_0 gives the desired word. Indeed these sets are translates of the scale-one quartet (for r=m/2+2 translate by m+1, for r=m/2−1 by m−2), and each projected heavy site carries two units on the quartet, forcing its preference.

For any one odd equal pair, the combined charge of four columns in the earlier argument leaves at most ε weight of E phases violating (II) there. For m≥16 take the following starts j of odd pairs (physical positions 2j+1), using uniform i on the m/8-clock.

| r | j | required agreement positions for E_h |
|---|---|---|
| m/2−1 | 8i+3,8i+4 | 8i+{3,4,5} |
| m/2+2 | 8i,8i+4 | 8i+{0,1,4,5} |

At those positions t(x+h) must equal t(x), by the low three bits and half-turn. For h=8u+v each listed residue a requires a shift of the m/8-clock by u+floor((v+a)/8) to match parity up to sign t((v+a) mod 8) XOR t(a). A nonidentical comparison fails at least one quarter of the time by the distance bound, including the two- and four-site cases. All comparisons can be identities only if those carry-sign pairs coincide, since two consecutive shifts cannot both be identical with the same sign, and the low-digit table has no case with just opposite signs on consecutive carries. Enumerating v=0..7 gives common pairs only at v=0 or 7 for the first row and 0 or 2 for the second (stability.py, stability.txt). These give h=0,r. Thus at least one quarter of i expose each other E_h. Averaging the two ε bounds gives ≤8ε weight on those E sites. Swap sides for D. At m=8 at most eleven sites outside the five listed earlier have mass ≤ε each by one failed implication apiece. The two stated marginal inequalities and D caps bound the extra E_3 by ε plus this outside mass. Thus ≤24ε lies outside the quartet in all heavy cases.

**Induct without multiplying errors at every doubling.** At m=8 a capped marginal is impossible already by the same four-column count (distance sum ≥2(4−ε)−2>4 for absent words). Otherwise if one side is capped, induction on that side gives ≤96ε mass outside a separated quartet. Each atom on the opposite side therefore weighs at most 1+96ε, below 3/2−ε, so both sides are capped. Apply induction to both. Each quartet site has mass at least 1−97ε>96ε, hence sends positive weight to the other quartet. There is at most one such neighbor in either direction by separation. The four matching edges give a quartet of original phases whose projected majorities are the two preferred words. It has no balanced split, as each column is on one side or the other.

To bound outside mass, translate that quartet to the displayed canonical type with scale s. Put M=n/s. Restrict to columns sj+a with 0≤a<s and complement by the parity of a. On the M-clock the preferred word is that of the scale-one quartet. Aggregated weights there are automatically capped because that word is absent (a present word at four units contradicts the center bound). Both of its next marginals have preferred phases, hence are heavy by the center price. The preceding heavy case gives outside mass ≤24ε for every a.

Finally write an original phase as sh+u with 0≤u<s. Its projected site is h+C+(M/2)P modulo M with C=floor((u+a)/s) and P=t((u+a) mod s) XOR t(a), using low-digit parity. If u=0 a wrong site always misses. Otherwise for each C there is at most one acceptable P by absence of antipodal pairs. If both carries have an acceptable choice, these choices must be opposite by absence of adjacent sites. If only one does, extend it by the opposite choice. Hence membership requires one fixed value of P XOR C. This is the parity difference at shift u on the 2s-clock, sampled over half its period, sufficient by half-turn symmetry. Both values occur at least one quarter of the time since neither u nor its half-turn is zero. Every outside phase therefore misses in at least a quarter of the projections. Averaging gives ≤96ε and closes the induction with a uniform constant.

## A second route to the classification without automata

The stability argument also supplies a short independent induction for the exact case. Apply it at ε=0 with the elementary three-bit checks instead of either finite-state enumeration. In the heavy case the resulting quartet has scale one. In the two capped projections case the matching shifts each quartet point forward by zero or one on the m-clock. Cyclic order is preserved. Corresponding gaps differ by at most one. Their minimum is 3s for a scale-s quartet (cyclic gaps 3s,m/2−4s,3s,m/2−2s). Thus the scales coincide. The largest gap is unique, exceeding the next by at least two, so it occurs in the same position. All corresponding gaps now coincide, forcing the point shifts all equal. The lift is therefore entirely E or entirely D, a translated doubling of the smaller quartet. This verifies the classification and rigidity together by induction starting at the elementary eight-site check. The carry automata are independent ways to check the two structural counts.

## Exact low-budget equality across weight labels

This extends DRX-000117/TWO-75–78 and complements the general weight-pair analysis of reviewer FOUR. Take any selected weights on n binary sites with every support at those weights available. Assume unit repeatable site probes, a label determined by weight, at least two labels, and d−1 arbitrary answer substitutions. Write g for the minimum difference of weights with distinct labels and D=2d−1. Then

    D≤g  implies  adaptive cost = fixed cost = n−g+D.

Choose closest weights a and b=a+g. On first visits mark a sites lit and the next n−b sites dark, consistently answering repeats. Until n−g distinct visits there are extensions of opposite labels. At that point the remaining g sites can be all dark or all lit, with d lives on both rows. This forces D additional probes. Conversely read n−g+D distinct sites. Every opposite pair differs at least g times, hence at least D on the observed sites. This proof also gives a constructive adversary when the observer revisits sites early.

For arbitrary d continue with the a-row after the first a lit sites, forcing d observations of every g-subset among n−a outside sites before the b-completions are gone. The last-pair delay adds d−1 as in §N. Complementation gives the second inequality. Together,

    V ≥ D + max{a+(n−b)ceil(d/g), n−b+a ceil(d/g)}.

The singleton case of §N therefore has V≥2d+m ceil(d/m), one above the earlier general lower bound, and V=F=m+2d for d≤(m+1)/2. This resolves the two values left by the 40000-state limits in §M. At d=2 the k=5,6 optima are eight and nine. bash run.sh family_extend.py raises the adaptive ceiling to 1800000 states and verifies both policies with SAMcalc 3.3 (replay/family_extend.txt, peak KiB 59840 and 316804). This cost equality is about labels. It does not require recovering the support.

## Review record and open questions

I examined **60 unconditional entries individually**, all checked within their stated scopes, plus **10 controls and seven open entries** retained as context. These are 77 claims and records, including related versions and corrections. They are grouped by mathematical dependence above. The original classifications remain in the prepared inventory. The new deductions are identified separately in RESULTS_INDEX.md. Each row of REVIEW.tsv gives the parent locator, decisive step, and local evidence. CONNECTIONS.md records conversions and failed joins. UPDATE_INDEX.md lists concrete tool changes.

Parent root is PROJECT_ROOT/GEN7/Run_117/duck_run_20261228T223158Z/peers/ followed by FOUR or TWO and the indicated source. Local paths use the current review's peers/ONE root. The checked version is SAMcalc 3.3 throughout. run.sh sets PYTHONPATH to PROJECT_ROOT/samcalc3_3 and disables bytecode writes. Duck 2.3.5 core 0.11.3 completed ONE_PHASE8, ONE_TIGHTER and ONE_UNIFORM. No control_outcome returned for these operations. The installed menu lacks the constrained dyadic lift, depth search, symbolic policy verifier and fractional optimization used here. Local scripts handled enumeration and exact certificate checks, with SciPy for proposal search. C++ handled the larger bit masks, multiset lifts and recursive policy traversals. The coverage helper checks inventory structure only.

The title-based DI question on FOUR-23,27 prompted a check of overlapping fault scenarios. A singleton substitution may be in the repair itself, so a weight-one signature still admits the decoded phase. For several substitutions §F counts possible phases separately for each prescribed fault set and allows adjacent faults. The TWO-53,59 arbitrary-alphabet suggestion did not match the allocated binary weight model. The general-alphabet statement in §G comes from the row-cover argument. Independent cross-check ../THREE/replay/check_one.py and check_one.txt uses the same seed with a separate fraction implementation through boundary depth 16. The rank bounds in §N and the last weight-label section connect to ../FOUR/offsets.md and ../FOUR/gaps.md. Overlapping deductions there share the same adversary.

Open problems include the first budget of exact integer rounding as a function of k, and the next saturation threshold for C_k(3). The width-ten enumeration was interrupted during reconciliation after the k=12 witness. It supplies no exclusion at k=13. The full adaptive costs at larger fault counts beyond the displayed ranges and the sharp uniform dependence of the additive cost on k remain open here. The stability constant is sufficient. The next structural question is whether a policy can exploit the gap between quartet words and all other words to bound its initial overhead more sharply. The most reusable computational lesson was to separate proposal from verification. Small support and exact recurrence identities settle infinite families, and depth-first traversal avoids storing millions of states when a positive policy alone is needed.

**Independent arithmetic reconciliation.** check_rounding.py starts again from seed7.txt, forms the 256-site law and performs column-ordered elimination independently of integer.py. The same rank 21, denominator divisor three and error bounds 412 and 30 result. It constructs all 30 rounded designs for k=4..8 and c=150000k through 150000k+5 and compares every shift (check_rounding.txt). check_display.py compares the printed seed, stationary vectors, affine fourth-score rows, prefix totals and larger-cost table against direct arithmetic and retained traces (check_display.txt). These checks complement the induction arguments.

### Parent evidence by family

The first twelve family rows refer to DRX-000117/FOUR/REPORT.md with the indicated lines. The last two refer to DRX-000117/TWO. Local evidence is named in the corresponding section and indexed individually in REVIEW.tsv in this order.

| Section | Local TSV rows | Parent entries | Source |
|---|---|---|---|
| A | 1–5 | FOUR-1–5 | lines 50–86 |
| B | 6–8 | FOUR-15–17 | 32–46 |
| C | 9–14 | FOUR-6–11 | 88–122 |
| D | 15–17 | FOUR-12–14 | 124–138 |
| E | 18–22 | FOUR-18,19,66,20,21 | 140–172 |
| F | 23–29 | FOUR-22–28 | 174–231 |
| G | 30,31,36,37 | FOUR-29,30,35,36 | 233–263 and 287–303 |
| H | 32–35 | FOUR-31–34 | 265–285 |
| I | 38–41 | FOUR-37–40 | 305–333 |
| J | 42–49 | FOUR-41–47,65 | 335–389 |
| K | 50–60 | FOUR-48–56,63,64 | 391–444 and 519–521 |
| L | 61–66 | FOUR-57–62 | 446–517 |
| M | 67–73 | TWO-68–74 | rank.md, sharp.md lines 5–90, net.md Pruning and Induction, family.py, family_check.py |
| N | 74–77 | TWO-75–78 | joint_limit.md lines 5–40 and gain.py |

The controls were FOUR-5,7,20,21,25,33,34,38,50 and TWO-68. The parent open records were FOUR-43,44,62,63,65 and TWO-73,74. R-ONE-001 through 027 in RESULTS_INDEX.md index the initial examinations. Later entries include the all-scale results, finite extensions and their development checks.

### Independent replay of the large policy trees

A second implementation reads only a preorder sequence of offsets, one byte per question, without search state, pruning predicates, or quartet tables. The verifier carries explicit lists of phase numbers and remaining lives. It computes parity directly by clearing successive set bits, decrements lives on disagreement, and follows both replies. A leaf is permitted only on uniqueness, emptiness or when the remaining depth accommodates total lives minus one. It checks that the file ends exactly at the end of the tree. Counts from this traversal omit rejected search choices.

For 64 and 128 sites regenerate with python3 export_small.py, then bash audit_small.sh 64 6 7 8 9 and bash audit_small.sh 128 6 7 8. The programs are export_small.cpp and audit_small.cpp. For 256 sites use bash audit_policy.sh 5 6 7 with export_policy.py, export_policy.cpp and audit_policy.cpp. Each exporter also compares the search log with its original via cmp in the script. At 256 sites the reply-one branch comes first above 16 remaining questions. All other levels and sizes use reply zero first. The initial reader audit_order_bug.cpp incorrectly used reply one first throughout, exhausted the depth and stopped at b=5. Correcting that traversal order verified the same saved file without changing any decision.

All ten policy files passed. In each row substitute the file suffix for X in streamX.dat, exportX.txt and auditX.txt. check_streams.py reconciles lengths and counts against the original planning logs and generates check_streams.txt.

| Sites | b | Depth | Verified visits | Decision bytes | Terminal calls | File suffix |
|---:|---:|---:|---:|---:|---:|---|
|64|6|29|1071107|535553|535554|64_6|
|64|7|33|4588787|2294393|2294394|64_7|
|64|8|37|19663579|9831789|9831790|64_8|
|64|9|41|83662815|41831407|41831408|64_9|
|128|6|29|5223247|2611623|2611624|128_6|
|128|7|33|24216895|12108447|12108448|128_7|
|128|8|37|109153759|54576879|54576880|128_8|
|256|5|26|3382103|1691051|1691052|5|
|256|6|30|17277687|8638843|8638844|6|
|256|7|34|86157423|43078711|43078712|7|

For a transferable subset of the evidence, EVIDENCE.sha256 fixes 54 selected policy witnesses, inputs, receipts and checkers. Run sha256sum --check EVIDENCE.sha256 from ONE to verify those files. retain.sh lists the selection. This checks file identity. The mathematical checks are the arguments and verification commands above. Local tools were Python 3.12.3, g++ 13.3.0 with C++17 and Node v22.24.0 for the viewer test. The coverage helper and local reconcile.py check identifiers and references separately. The prepared queue returned 77 of 77, with 60 checked and 17 context rows. The local index contains 58 grouped records, including controls and open items.

The combined local check is bash closeout.sh, captured in CLOSEOUT.txt. It verified the three native statuses, the inclusion of the quartet, rigidity and stability arguments in this report, the selected evidence files, and the policy counts before running the prepared helper final. The two tasks meet in a simple inequality. If the preferred replies come from an actual phase, that phase contributes at most one unit of weight and its verification certificate bounds the rest by 5/2. The total is at most 7/2, strictly below the attainable four. The extremal words instead come from the precisely classified four-phase sets.
