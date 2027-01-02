# THREE | From readings to the next measurement

**First release recommendation.** Accelerate ObservationPlan with a transcript capacity check (item 6) and a closed price for sensitive rows (item 2). Pair a rotated SAM work decoder (item 1) with the existing general planner for ternary sites. In the six-source binary test family below, a specialized bounded solver with the transcript check cut aggregate policy construction time from 121.55 to 15.36 seconds while all 126,651 policies passed the installed verifier.

**Shortcut for the hardest menus.** For n≥3 sources separated by n−1 repeatable nonconstant binary sensors distinct up to complement, count how many sources answer yes to each. With unit costs, a fixed substitution budget and full reconstruction, exactly the menus where every sensor isolates a single source reach the maximum price. Item 6 gives the derivation, an upper bound for every other menu and executable policy code.

**Next additions.** Preserve phase and uncertainty through measurement and inversion (3, 7), and reuse the dissent counter in sequential computations (9). The exact matrix trace diagnostic (4) and cyclic histogram completion (8) can ship independently. Carry decoding (5) has verified transition and message tables, with a larger data footprint.

Paths below use GEN7/Run_N/DUCK_REPORT_*.md line numbers and the sibling samcalc41/SAMcalc/samcalc_v4_1.py. Proposed API names are illustrative. The project ./capabilities --context Duck launcher could not locate CURRENT_REVISION/capability_menu.py. The supplied 00b menu covers GEN2 information planning. The checks here concern the actual 4.1 Python implementation, including its distinct worst-case objective.

## 1. Decode rotated work and suggest repairs

Run 123 lines 13–75, ONE. Build ring_candidates(modulus, reports) over indexed cyclic windows of a static trit word of length at least four. Reuse face_scan (7687) for the local table. Derive residues from work. Its wheel field already reduces modulo 54 and cannot supply arbitrary residues. Return incompatible, unique or all compatible trit words with their separating sites. Keep equal-sign lifts separate.

For modulus 7 try all 27 starting triples. Extend by x[i+3] = 2*x[i+2] − 2*x[i] − reports[i] modulo 7, rejecting residues outside {0,1,6}. Check all wraparound equations. This costs linear time for fixed alphabet. Generalize via the local transition table, retaining branching when needed. Modulus two calls for compressed counting because all sign-only strings coincide.

Pass each nonempty fiber to ObservationPlan with unit site costs. Keep the site chosen after seeing the record distinct from a fixed site set chosen before any record. At length eight modulo seven require 6169 singleton, 184 double and eight triple fibers. The worst adaptive cost is one, the universal fixed cost two. A third option if preprocessing is available is one fixed nonlinear trit on sites 0,2. Return 1 for exactly one zero, 2 for both nonzero with first negative, otherwise 0. Charge the two source accesses separately from the single transmitted trit.

## 2. Recognize weighted sensitive rows

Run 120 lines 72–95, ONE. Add ObservationPlan.sensitive_price(b) for an empty transcript and b nonnegative integer substitutions. Check that identical rows have consistent targets. Find one source with a different-target neighbor differing only at each requested column, using a separate witness per column. Return witness indices and the sorted permutation. When there is no such source defer to the existing general solver (5689–5706).

For positive integer prices c in ascending order and S the cumulative sums starting with S[0]=0, return fixed cost (2b+1)S[n] and adaptive cost (b+1)S[n]+b max_i(c[i]−S[i−1]) with one-based i. Execute in descending price order until one answer gets r+1 votes with r errors remaining. Deduct dissent before moving on. The neighbor witnesses force the matching lower bound even when probes interleave. This gives compact evidence independent of the number of policy branches. CompletionPrice.validate (6614 onward) already addresses a different class with unit costs and unique projections.

### Joint checks for items 1 and 2

With samcalc41/SAMcalc on PYTHONPATH, import samcalc_v4_1 as s. For each trit quadruple x, call s.face_scan([i or 1 for i in x],[-i or 1 for i in x])['work']. Group every ternary word by its vector of cyclic table entries modulo seven. At lengths 7, 9, 10 all 2187, 19683, 59049 words respectively were unique. At eight I reproduced the three counts above. For all 192 ambiguous groups g, s.ObservationPlan(g).adaptive()['cost'] returned 1 and the nonlinear auxiliary label separated every member. Checking all within-group pairs gave no universal single site and confirmed sites 0,1 together suffice.

With rows 000,100,010,001, targets 0,1,1,1 and costs 1,2,7 the existing fixed(1) returned cost 30 and adaptive(1) returned 24. The latter selected column 0 first. Expensive-first is an optimal construction here, so test equality of price and validity of the strategy without requiring identical tie choices.

### How to report cost alongside information

Under a uniform prior on the 6561 length-eight words the adaptive receiver only asks for help on 392/6561 inputs. The conditional uncertainty is (368 log 2 + 24 log 3)/6561 nats. Show this only under a specified prior and keep it separate from expected and worst-case site counts. Run 124 Duck 2.3.5 core 0.11.3 task THREE_RING_UNCERTAINTY, GEN5_LOG_EXPRESSION, 128 bits, arguments 2 and 3 with coefficients 368/6561 and 24/6561 respectively, returned COMPLETED, EXACT_LOG_EXPRESSION with second coefficient 8/2187. Receipt SHA256 dc0e6e4c34d14c4725ecb3234215168151125126c16a8351c264bffd1a3a26fd. No declared control.

### When the fast price matters

I checked 2274 prices against adaptive(b,max_states=40000) on the zero vector plus all unit vectors, with OR targets. Generate all nondecreasing price lists over {1,2,4,9,17}, dimensions 2 through 5 with b=1..4, dimension 6 with b=1..3 and dimension 7 with b=1..2. All agreed. At (6,4), (7,3), (7,4) I stopped each sweep at its first SearchLimit('Adaptive plan state limit') on unit costs. The formula gives 34,31,39 respectively. The state budget was a local test setting. Use this route also for a property of a sparse table where the full Cartesian continuation method in Run 120 ONE-004 would require extra assumptions.

## 3. Preserve sampling phase and support noisy pilots

Start with sampling_error (5009). It builds every phase count and discards the vector after computing mean squared error and worst error. Add an optional phase output retaining occurrence IDs even for repeated sizes. With q positions and m samples write g=gcd(q,m), d=q/g. Store the d block values C(gj) and the phase origin. Recover folded counts F(k) by differences C(mk)−C(mk−1)=F(k)−F(k−1), indices cyclic, fixing the constant by the total. Provide a consistency check against the original phase scan.

Run 116 ONE-01–04 (111–141) gives a sparse decoder. For at most k occupied sites, take r=min(number of distinct prime divisors of q,1+floor(log₂ k)). Compute D as the minimum over r prime coordinates of the number of scan occurrences coprime to all those primes together. With b corrupted vectors and e missing vectors, D>2b+e allows majority recovery of the corresponding marginals. Split on smaller positive classes, isolate one site and subtract it. Expose a witness for the minimizing coordinate set. An error here affects a whole scan. The profile noise parameter below instead bounds each reported real value.

Extend pilot_measure and pilot_decode (7808 onward) with explicit offsets, absolute error and returned compatible candidates. Preserve the (1,−2)/11 default. Add the Run 122 ONE-011 (168 onward) setting (1,3)/8 with strict uniform radius 1/200 for binary data modulo the constant pair. Start with exact candidate enumeration for small q. A fast decoder must state its own range. The FFT demonstration at lines 27–48 uses power-of-two lengths and a simpler 1/256 rounding rule. Retain exact jump_correlations as a small-input comparator and report any numerical residual separately from acquisition noise.

I independently checked the new setting by replacing z with 8x+(1,3,0,…) in the phase-count formula at 7812 and using denominator 64q³. For q=2..12 the exact minimum nonzero maximum-coordinate distances among distinct profiles were 1/8, 1/36, 1/16, 1/100, 1/24, 3/196, 1/32, 1/36, 1/50, 9/484, 1/48. A regression at q=5 must admit both 10000 and 00011 at (149/800,83/400) with inclusive error 1/200. Their measured profiles are (153/800,81/400) and (29/160,17/80). Reject a uniqueness claim at the boundary.

Across all binary words of each length 2..19 the new profiles gave 2^q−1 distinct outputs with the two constants as the only collision. On the existing default, pilot_decode(q,pilot_measure(x)) contained x for all 65,532 inputs of lengths 2..15, giving two candidates for constants and one otherwise.

### Sampling test vectors for item 3

Independent direct enumeration used all binary layouts with at most k occupied sites. I generated C(j) by the systematic floor formula in Run 116 ONE-01, verified constant blocks, recovered folded counts from differences plus the total and found the first duplicate record while deleting increasing numbers of scans. Distances below count entire scan vectors. Repeating a size must preserve each occurrence.

| q | Sizes | k | Layouts | Minimum scan distance |
|---:|---|---:|---:|---:|
|30|2,3,5|2|466|1|
|30|2,3,5 twice|3|4526|2|
|30|2,3,5|4|31931|0|
|210|2,3,5,7|2|22156|2|
|210|2,3,5,7 twice|2|22156|4|

At q=30 the supports {0,16,21,25} and {1,6,10,15} coincide on all three scans. Return ambiguity with both witnesses. At q=210 and k=2 the doubled design tolerates one substitution plus one missing vector since 4>2+1.

## 4. GLn extension | Recover a monic polynomial from complete traces

The archive $HOME/Downloads/GLn, snapshot 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474, MIT/Challenge.lean 19678–19686 and Index/Spectral.tsv motivate an exact rational analogue of powerSum and monic. Provide trace_profile(A) and monic_from_traces(n,p). Use these alongside operator_order and observe (7636–7663). The first measures the degree of a minimal polynomial. A trace list preserves algebraic multiplicities. Neither a single start nor an arbitrary scalar recurrence is a complete trace list.

Compute p_j=tr(A^j), j=1..n, by reusing the powers in operator_order, including its final multiplication. Set c₀=1 and c_k=−Σ_{j=1..k} c_{k−j}p_j/k. Return [1,c₁,…,c_n] in descending degree, keeping the dimension even with trailing zeros. Check any surplus traces by the recurrence. Example diag(1,1,−1) has p₁,p₂,p₃=1,3,1 and coefficients [1,−1,−1,1]. Each coordinate alone has order one, the operator has order two. An identity and a nontrivial Jordan block with eigenvalue one have identical traces in the same dimension but distinct operator orders.

Fresh finite test with 4.1.0: enumerate all 3^9 matrices with entries −1,0,1 in row-major order. Sum s.observe(A,e_i,e_i)['samples'] across all three basis vectors. I checked the resulting polynomial against direct trace, principal minors and determinant, then checked the recurrence through sample five. All 19,683 agreed. Counts by (operator order, maximum individual diagonal scalar order) were (3,3) 11184, (3,2) 5328, (3,1) 2430, (2,2) 228, (2,1) 510, (1,1) 3. Thus 8268 cases show an order loss even for the best single diagonal sensor. The check concerns finite rational matrices. The archive supplied definitions and indexing.

A second sweep over all 65,536 binary 4×4 matrices recovered the polynomial by four basis calls per matrix. Evaluation at −2,−1,0,1,2 agreed with a direct permutation expansion of det(yI−A) and the recurrence held through sample seven for every matrix. The maximum individual diagonal order was strictly smaller than operator order in 39,848 cases.

## 5. Decode without telling the encoder which sensors were used

Run 119 TWO C1 onward (1496ff) and TWO/carry/codec.py. Keep the existing schedule_ambiguity (5489) and carry_observations (6703). Add carry_encode(input_pairs), carry_decode(indexed_sensor_record,message) and a table checker. Pin the rotation, zero start, balanced digit order, count and table digest. The encoder receives no schedule. One collision on a shared record invalidates a code. Return the two words, schedule and shared label when that happens. Checking all fixed schedules also covers feedback since a shared adaptive transcript has the same realized schedule.

Begin with length seven. Number six input pairs in base nine in lexicographic order and look up the lat85 byte. Send three times the byte plus (x+y) mod 3 from the seventh pair. This uses 255 messages. Decode by walking compatible transitions and checking the label. Keep the seven-, eight- and nine-step tables separate (255,513,1023 messages respectively). Use a lazy loader because the length-nine fix341 table alone takes about 83 MiB. For longer inputs report a construction bound separately from an exact optimum.

### Independent compatibility checks against 4.1

I compared all 21×9 carry transitions to Run 119 TWO/carry/transition.txt. For each transition (q,(x,Y),(y,X)) compare (q,3x+Y+4,3y+X+4). All matched. Then I propagated the base-nine sensor record from state zero for every length-seven input and each of 128 schedules. For each record accumulate a bitset indexed by the 255-message code, rejecting any repeated bit. All 612,220,032 combinations passed. Every maximum record size matched schedule_ambiguity. The two alternating schedules attained 255.

For the larger tables a more efficient test uses the existing common graph in carry_observations. Implement Run 119 direct.cpp's traversal using the actual 4.1 common edges. Start both state IDs and prefix indices at zero. Branch over each jointly compatible input pair, retaining lexicographic order to count each unordered pair once. At depth n−1 compare labels for distinct prefixes when their endpoint states have any common edge. Require different labels. With identical prefixes the final observed input trit and transmitted sum determine the other digit. This is a sufficient collision check and avoids enumerating every schedule. I found zero equal-label conflicts in the following fresh tests. The larger two files use unsigned 16-bit little-endian labels.

| File | Prefix length | Pairs checked | SHA256 |
|---|---:|---:|---|
| lat85 | 6 | 50,511,420 | 26d98269e358a68ec27c69bf2cdfa20cb2eb4feb46cbc92efae51bdab09af2af |
| fix171 | 7 | 976,424,166 | 184de29d289dc4b85aac05dd80fa67ea28b414ba640c7030f7ea12b3c392aa59 |
| fix341 | 8 | 18,846,842,184 | c603d13e5e9a3614ad4ef880f4e52ee695829fcab099c7f4a0996e45b3470b45 |

## 6. Prune binary measurement searches by remaining transcript capacity

Run 117 FOUR-18, FOUR-66 (lines 859–886) gives a direct acceleration candidate for ObservationPlan._plan36 (5701 onward). Add a bounded-depth feasibility mode for binary unit-cost sensors with distinct targets. After a history let A be sources with no disagreements and B those with one. At most one substitution is allowed here. With r queries left, reject a state when (r+1)|A|+|B| exceeds 2^r. Optionally order the sensors by closeness to equal child volumes. For signs f=±1 the imbalance equals (r−1)Σ_A f + Σ_B f. The earlier coefficient r omitted a possible mismatched continuation and generated spurious choices. Retain that example as a regression. A passing volume test still requires both children to succeed. A reported optimum should carry the completed policy and the failed shallower search evidence.

I checked the bound inside an independent memoized feasibility recursion against 4.1 adaptive(1). For n=3,4,5 list all subsets of nonconstant binary columns with last bit zero, using each at most once in the menu and allowing repeated measurements. Keep tables with all rows distinct. This exhausts the menus up to column complements, repeats and ordering. All 4, 96 and 31,692 prices respectively agreed. For each reply, keep matching rows in their current mismatch class and move dissenters up one class, dropping those beyond budget. Skip constant-on-live columns. Increase depth until feasible. For a property shared by several rows the disjoint-transcript count for individual sources can overcharge. Keep the generic property solver available.

I also extended this check to two substitutions. Assign a row with h remaining substitutions the weight Σ_{i=0..min(h,r)} binom(r,i). This counts the padded transcripts available from that row because each subset of flip times uniquely determines a reply path and vice versa. Sum over live rows for a necessary capacity check, then recurse on both branches. All 31,792 menus gave the same minimum depth as adaptive(2).

### Measured implementation choice

I recommend making the capacity check the default for eligible one-error tables. Keep probe ordering configurable. These are local elapsed times in Python 3.12.3 with 4.1 source SHA256 0d4ae924f4fe899045325cac12816afa5674a6c1d2a7b16df11330e27559b722. Each row below is a separate paired run. Alternate execution order between cases, sum monotonic time around each solve including policy construction, and exclude input generation and verification.

| Six sources, five binary columns, one substitution | First route | Second route |
|---|---:|---:|
| Installed adaptive vs bounded search | 121.55 s | 15.36 s |
| Bounded search without vs with volume pruning | 59.69 s | 17.17 s |
| Pruned search in input order vs sorting all columns by absolute imbalance | 18.40 s | 24.79 s |

Use each five-element combination of masks 1..31, with row i equal to the vector of bit i across masks, i=0..5. Drop repeated-row tables, leaving 126,651. All bounded policies matched installed prices and passed ObservationPlan.verify(plan,1). This is about 7.9 times faster on that menu family. The solver used preformed masks. The separate comparison isolates the effect of capacity pruning within this implementation. The general solver supports additional targets, budgets and costs.

The following minimal reproduction uses this test domain, prechecked distinct rows, integer binary replies and unit costs. With a live mask of size u there is always a nonconstant splitting sensor for u>1. Taking three votes per split gives the 3(n−1) depth bound.
~~~python
from itertools import combinations
from functools import lru_cache
from time import monotonic
import samcalc_v4_1 as s
def bounded(n,cols):
 full=(1<<n)-1
 best={}
 @lru_cache(None)
 def f(a,b,r):
  if (a|b).bit_count()<=1:return True
  if not r or (r+1)*a.bit_count()+b.bit_count()>1<<r:return False
  for j,c in enumerate(cols):
   if (a|b)&c in (0,a|b):continue
   left=(a&~c,(b&~c)|(a&c));right=(a&c,(b&c)|(a&~c))
   if f(*right,r-1) and f(*left,r-1):
    if (a,b) not in best or r<best[a,b][0]:
     best[a,b]=(r,j,left,right)
    return True
  return False
 cost=next(r for r in range(1,3*n) if f(full,0,r))
 nodes={}
 def visit(st):
  if st in nodes:return nodes[st]['cost']
  live=sum(st)
  if live.bit_count()==1:
   nodes[st]=dict(target=live.bit_length()-1,cost=0)
   return 0
  r,j,l,h=best[st]
  value=1+max(visit(l),visit(h))
  nodes[st]=dict(cost=value,column=j,branches={0:l,1:h})
  return value
 root=(full,0)
 assert visit(root)==cost
 return dict(first=nodes[root]['column'],root=root,cost=cost,policy=nodes)
~~~

A minimal call uses one singleton sensor per noncentral row. Input masks and table columns must have the same order.

~~~python
cols = (1, 2, 4, 8, 16)
rows = [tuple((c >> i) & 1 for c in cols) for i in range(6)]
table = s.ObservationPlan(rows)
plan = bounded(6, cols)
assert plan["cost"] == 11 and table.verify(plan, 1)
~~~

### Which menus are hardest?

I extracted the code block above from the report and reran it. The 31,792 menus with three through five sources all passed verification and price comparison. For the 126,651 separating six-source menus, every returned plan passed verification again. Their depth distribution gives a compact regression test.

| Depth | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|
| Menus | 49317 | 75822 | 60 | 1446 | 0 | 6 |

**All six maximizers are exactly the sensitive-row cases in item 2.** Encode each row as a five-bit integer x and test membership of every x XOR 2^j in the row set for j=0..4. Across all menus, at least one successful x was equivalent to depth 11. Each of the six labeled sources occurred once as that center. This identifies the entire hardest stratum for this finite family and suggests checking for one-bit neighbors before expanding the search. The full-menu result concerns six labeled sources, five different nonconstant binary columns up to complement and order, full reconstruction, one substitution and unit costs.

### General dispatch rule from the finite pattern

For n≥3 distinct binary rows and n−1 distinct nonconstant columns up to complement, full reconstruction, unit prices, repeatable sensors and budget b, the largest possible adaptive price is (b+1)(n−1)+b. A table attains it exactly when every column isolates one row.

To see the upper bound for any separating table on t rows with budget r, use at most t−1 successive nonconstant splits along each path. At each split wait for r+1 matching votes and deduct all dissent. Each split costs at most the initial budget plus one in winning votes. All dissent together costs at most the initial budget. If any column has at least two rows on each side, ask that one first. Either child has at most n−2 rows, hence the entire path has at most n−2 splits and costs at most (b+1)(n−2)+b, strictly below the maximum.

Otherwise the n−1 singleton columns isolate n−1 different rows since duplicates up to complement are excluded. The remaining row has a different-target neighbor in every column. Run 120 ONE-001 then attains the claimed maximum. In code, inspect each column count once. When a nonsingleton split exists, its larger branch of size h gives an immediate upper bound (b+1)h+b. This argument extends the observed six-row pattern and supplies a feasible initial budget for item 6.

A further 4,188 calls to adaptive(b) checked both the upper bound using the smallest possible h and the exact maximizer criterion. For n=3,4,5 the same mask construction with n−1 columns produced 3, 29, 1015 separating menus respectively. Each was tested at b=0,1,2,3. Exactly 3,4,5 menus respectively were stars, independently of budget.

### Where ordering earns its cost

I also ran Run 117 FOUR/lie.py with scan.py importing samcalc_v4_1 and policy file output disabled, then repeated with sorted(todo) replaced by todo. For k=4..11, run(k,int(k in (4,11))) gave verified depths 8,9,10,11,12,13,14,16 in both variants. These use parity of binary digit count on a 2^k clock and restrict to half the offsets by complement symmetry. Both variants check child capacities before recursing.

| k | Cache misses sorted | In offset order |
|---:|---:|---:|
|8|13102|4051|
|9|9834|10201|
|10|17603|13716|
|11|32187|54836|

The first two k=11 calls exceeded my 20-second timing limit. A rerun with a 150-second allowance in parallel completed in 22.49 and 34.18 seconds respectively. The solver should distinguish a time limit from infeasibility and retain the selected ordering in the receipt. For a short menu I would start with input order. At a tight depth bound, letting the user compare both orders is useful.

## 7. Expose sensitivity of an exact solve to rounded readings

Run 118 ONE-201 (726ff) uses the private rational _inverse at 2691. Provide solve_readings(A,y,error) with rational center solution, exact residual for that center and per-coordinate radii |A⁻¹| error for a fixed invertible matrix and componentwise absolute input bounds. This last vector uses entrywise absolute values and matrix-vector multiplication. It describes measurement error, excluding uncertainty in A and model truncation. Allow a caller to supply the linear transformation from raw readings to y so shared input errors are propagated before taking absolute values.

I reran Run_118/duck_run_20261229T010738Z/peers/ONE/clearance.py with only split_model.py's samcalc_v3_4 import changed to samcalc_v4_1. Both clearance.json files hashed to daea969850c1e33ea051711794cfcd9e6f73510c7cabf088cd3d0e4ffaa092b9. At k=24 and 32 the normalized maximum errors were about 0.0001533 and 0.0001105. Removing 16 input bits raised these to 12.744 and 10.584. The calculator can solve the rounded system exactly in both cases. Showing the uncertainty identifies which measurements deserve more precision.

## 8. Complete a cyclic histogram from a known block

Run 115 ONE-54–55 (688 onward). Build histogram_complete(total,base,width,residue,known_block,start) over balanced_polynomial (3763). Rotate the unknowns to the low r positions and transform the residue by the corresponding power of the base B modulo M=B^width−1. Subtract the prescribed mass and value, leaving L and U. For r≥1, reject negative L. Set S=L+((U−L) mod M), H=B^(r−1). Reject if S−L is indivisible by B−1 or if floor(S/H)+digitSum_B(S mod H)>L. Split high denominations into B lower ones until mass L is reached. Return the witness rotated back and check its total and residue. A fully prescribed word needs only direct validation. Counting every compatible histogram is a separate option using circulant_matvec (3589) per ONE-55, with explicit allocation limits since the residue ring grows exponentially.

I used complete from Run 115 ONE/partial.py with the 4.1 balanced_polynomial for verification. For total 0..9 enumerate multisets of bin indices, convert them to count vectors and keep every distinct fixed suffix of each length 0 through width−1. For each suffix try every residue and compare existence with direct grouping. For (width,base)=(4,3),(5,2),(4,4) the positive/total counts were 2278/80000, 6619/93062, 2499/255000. All 428,062 decisions agreed and every returned witness had the required entries, nonnegative counts, mass and residue.

## 9. Share one dissent counter between planning and reliable execution

Run 121 ONE-002 (25–36) and Run 120 ONE-001 share more than a price formula. A reusable vote accumulator can return the winning symbol, dissent count and new budget for both weighted measurements and sequential deterministic block calls. With r remaining substitutions, commit once a value has r+1 votes and update r by deducting nonwinning votes. Hidden faults with unchanged output consume no recorded dissent. A block workload has a required sequence. Its actual cost is (b+1) times total length plus the sum of dissent counts times (current length minus all later lengths). The order may be chosen freely only in the measurement application. Require trusted comparisons, storage and committed inputs for the block guarantee. Persistent worker faults call for a different state representation.

For a regression test, lengths 4,2,1 at b=2 give 21 clean updates and at most 23, with two dissents anywhere costing exactly 23. Lengths 1,2,4 under the same rules give 29 worst case. Use both to catch accidental sorting of sequential work. This is a scheduler test with arbitrary deterministic block outputs.
