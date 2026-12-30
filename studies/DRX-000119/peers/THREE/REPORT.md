# THREE · When ranks determine the price of faulty observations

## THREE-034–036 · Four singleton positions suffice for rigidity. Five permit a split.

Imagine a table of possible worlds. Each reading names one column and returns the symbol in that world. We must identify the entire row, even if up to b answers are replaced. Repeats cost one each. Suppose we know the number of possible records left on every subset of columns. How much does that tell us about the number of readings we need?

For the projection tables below there is a sharp answer in terms of columns without a two-position repair partner. **With at most four such positions the leading number of readings per additional error follows from the projection ranks alone. Five suffice for different prices.** The two nine-column examples below give exactly 9/2 and 13/3. The result concerns the limiting slope. It complements the exact finite and asymptotic separations of 119/FOUR-025–033.

### Model and statement

A nontrivial finite table consists of distinct rows over an alphabet of size Q≥2. Its projection to each set J has size Q^ρ(J), for a matroid rank ρ. Let A(b) be the minimum worst-case adaptive depth with b substitutions. Separate h coloops (independent free columns). Of the remaining n physical positions let k be the number in singleton series classes. Equivalently the classes are the parallel classes of the dual after removing dual loops. Two different positions in one class permit changing exactly that pair in a row. Singleton positions have no such partner.

For k≤2h+4, the limit V of A(b)/(b+1) depends only on ρ. This includes nonlinear tables. The uniform threshold four over all h is sharp at h=0. We give the argument because it explains why the additional room for error can disappear under a change in how records are distributed.

### Reduction to repair costs (THREE-030–031)

For a possible answer string y, give columns nonnegative weights so that their sum on the differences from any distinct table row is ≥1. Write p(y) for minimum total weight. By 117/FOUR-36, checked in 117R/ONE/REPORT.md §G,

    V = max_y ( p(y) + 1_{y present} ).

Briefly the dual places weight on candidates with disagreement mass at most one per question and individual weights ≤1. Following the proposed answers spends at most one weighted life per step. Keep the last two candidates to their last lives. Conversely integer multiples of the fractional covers give packets. An absent packet charges its coverage in errors, a present packet charges the same when paired with that many conflicts. A finite initial inventory and the final packet contribute bounded overhead. See SLOPE.md for the explicit bound and source references.

All projection fibers have the sizes given by rank differences, by extending a basis of the fixed coordinates. A difference support between admissible rows is a union of circuits in the dual because each differing coordinate is outside the closure of the equality set, so extend that set to a hyperplane avoiding the coordinate. Conversely for each dual circuit, fixing the complement and changing a single prescribed member gives a row differing on exactly the circuit. These facts are about counts and do not require an additive representation.

For present y, p(y)=h+P where P is minimum fractional weight meeting every dual circuit on the n positions. For missing y at distance one the price is also determined by rank. Contract all but one member of each series class, giving N, and let L_i denote class sizes. If a one-coordinate repair lies in i the exact price is

    R_i = L_i + min ∑_{j≠i} L_j λ_j
    subject to λ≥0 and ∑_{j∈C except i} λ_j ≥ 1
    for each cocircuit C of N through i.

Each position of i can repair the word alone. For a row agreeing with y there, its changes elsewhere must include the rest of a cocircuit through the original mismatch. Every lift choosing one position per other participating class is realized by the hyperplane argument. Thus only minimum weights per class matter. Each i arises by changing one symbol.

Write V₀=max(1+h+P,max_i R_i). Empty maxima may be omitted. A center at distance ≥2 can be covered with halves on the n positions and zero on the h free columns. Hence V=V₀ if V₀≥n/2. In particular P≥(n−k)/2 by the pair constraints, which gives this whenever k≤2h+2. If there are no singleton classes, P=n/2 exactly. In general, two realizations differ in slope by at most max(0,k/2−h−1), by the same upper and lower bounds.

### Pair transfer (THREE-032,034)

Work on the n positions, since every coloop can match y. At a center of distance two connect a pair of positions if a row differs precisely there. The following facts single out the structure that transfers across realizations.

1. Every minimal repair support is dual independent. A contained circuit would let us restore one of the changed symbols while keeping the outside fixed. If a pair spans a rank-two flat in the dual, all physical positions in that flat form a complete multipartite component with series classes as parts. Indeed fixing the exterior from y is possible. Any two independent positions in the flat can serve as the missing pair because their dual rank is that of the flat. By conditional projection counts every assignment to the rest of the flat extends. Pairs sharing a position must belong to the same flat. Otherwise their two repairing rows differ within an independent triple. Two pairs from different components are disjoint and form a dual four-circuit because the four positions all differ between the repairing rows, their rank is three and the restriction has no coloop.
2. If the union of repair pairs has dual rank at least four, the entire family is simultaneously realizable at a center in any table of that rank function. Choose an anchor pair A, a row x in the new table and a different symbol at one member of A. For every pair B from another component, the dual four-circuit A∪B gives a unique change on those four positions. The resulting two symbols on A are common to all such choices. To see this, take a third pair C such that the union has rank four. Holding the exterior of the six positions fixed gives Q² choices by dual nullity. After fixing A there are Q choices because B∪C has nullity one. Thus the two four-circuit variations project to the same Q choices on A. If A∪B∪C has rank three, including when B,C come from the same other component, use an auxiliary pair meeting the exterior of the rank-three closure. Each comparison now has rank four by the pairwise four-circuit property. Change just A in x to these common symbols. The resulting center has A and all the other components' pairs as repairs. It is absent, and a one-position repair would have to belong to both of two disjoint supporting flats, impossible. The within-flat rule restores all anchor-component pairs.
3. If {f,g} is a repair pair and T contains f but not g, then T supports a correction (allow changes on a subset) exactly when g is in the dual closure of T. Relative to the pair-corrected row, a correction in T must change g relative to that row, and conversely a dual circuit through g within T∪{g} restores g to its required value. This transfers every correction touching a paired position once the pairs transfer.

### Why the number four arises

Assume V₀<n/2. When k=2h+3 or 2h+4, all singleton points are dual independent because a circuit there would cost an additional unit above the nonsingleton baseline. If V₀≥(n−1)/2 and a center beats V₀, every position must occur in a pair, since setting one uncovered position to zero and the rest to halves saves 1/2. The union then has rank ≥4 whenever k≥4. In the remaining case k=3,h=0, if any nonsingleton point were spanned by the three singletons, its least weight z combined with the singletons would force an additional 1/2. Indeed the singleton sum is ≥1−z, and if z>1/2 the class of size L has excess ≥L(z−1/2). This contradicts V₀<n/2. Some nonsingleton point must exist, else the table would have a single row. Thus the rank is again ≥4. Steps 2 and 3 transfer all repairs.

It remains to consider V₀<(n−1)/2, so k=2h+4. Here P has less than 1/2 to spare over the nonsingleton baseline. The same argument with z shows **no nonsingleton point lies in the span of the singletons**. If there are no nonsingletons, the n positions are all constant and the conclusion follows directly. Otherwise the dual rank is ≥5.

Take a center beating V₀. Its price exceeds n/2−1. It has some pair since otherwise thirds cover, and n≥6. Call the unpaired positions U. They are singletons, since if a whole nonsingleton class were unpaired we could zero two members, leaving halves elsewhere. No minimal repair uses both parallel members. Also **each two positions of U occur together in some repair triple**, since otherwise setting those two to zero would cover at cost n/2−1.

No repair lives wholly inside U. If there were one, a paired singleton is impossible. Compare the repair with a pair containing such a singleton. Two singleton partners violate independence, and a nonsingleton partner would lie in the singleton span. So all k singletons would be in U. A triple containing any two of them must then also consist of singletons, by comparison with the alleged pure repair and the same span obstruction. There can be at most one correction row supported within the independent singleton set. One triple cannot contain every pair of k≥4 singles.

Consequently, modulo the span of all paired positions the remaining rank is at most one. Indeed every pair in U lies in a repair triple with a paired third member. Compare that triple's row with any pair repair. The two U positions each occur in their difference, hence in a dual circuit within those two positions and the paired set. Each lies in the closure of the paired set and the other. The assertion also holds for at most one unpaired position. Therefore the paired set spans rank ≥4. Steps 2 and 3 transfer every minimal repair. The maximum price cannot decrease in any other realization. Interchanging the tables gives equality.

### Five positions suffice (THREE-035)

Over the field of seven elements take the full kernel table of the following three-row matrix, writing columns as triples. The last pair is either u=(1,1,5) or u=(1,5,3).

    100  101  102  010  011  114  114  u  u

Both dual ranks agree because apart from the parallel copies the only dependent triple is the first three, and the rank is three. Thus n=9,h=0,k=5. For both tables P=10/3. Give the first three positions 1/3 each, the next two 1/6 each, and the last four 1/2 each. This meets all dual circuits. Conversely the parallel pairs cost two, the first triple costs ≥1, and the three four-circuits comprising two of the first three plus the next two force ≥4/3 on the first five in total. A missing one-coordinate center costs at most 13/3. For a doubled point use units on both its positions and thirds on all others. For a point in the first triple use unit there, halves on the two partners and thirds elsewhere. For a remaining singleton use unit there and thirds elsewhere.

At u=(1,1,5), syndrome (0,0,1) has as pair groups the first triple, the next pair and the two doubled points together. The respective pair covers cost 3/2,1,2, totaling 9/2. At u=(1,5,3), exhaustive enumeration of projective syndromes outside the columns finds only (1,0,3) with every coordinate paired. Its groups are the first triple and two stars, each with one singleton and two parallel leaves. Use **one** star at weights (1,0,0) and halves everywhere else. A minimal repair uses at most one zero, giving a cover of cost four. All other remote centers omit a position and cost ≤4. Thus the slopes are exactly 9/2 and 13/3.

Reproduce with python3 -B rank/five.py. The code enumerates all 57 projective points via normalized triples, checks the rank data and covers and records the full-support repair graphs in rank/five.log. The initial rank/five_first.py expected no full-support center for the second example. Its failure in rank/five_first.log exposed the two stars. A full-support graph can still have a cheaper cover when its parts are unbalanced.

The check in rank/five_native.py independently builds both 117,649-row tables by solving for columns 0, 1 and 3 with zero-based indexing. For each of the 50 projective points v outside the column set, the reply word starts with (v₀−v₂,v₂,0,v₁) followed by zeros. This has syndrome v. Translation by a kernel row and simultaneous nonzero scaling preserve the repair supports, so these representatives suffice. SAMcalc 3.4.0 ObservationPlan.infer with faults=2 returned empty first two layers and exactly the predicted pair supports for all 100 histories. A common target label keeps only row compatibility relevant to this check. See rank/five_native.log and rank/five_{115,153}.json. Run python3 -B rank/five_native.py from the peer root.


## What is retained in this report

The rank threshold above grew out of a second question. How does the cost change when one observation is distributed across many positions? The answer has two scales. For a fixed table and many errors, only the fractional covers above enter. For fixed errors and long classes, which groups of positions can correct the same discrepancy matters separately. The sections below give that law, an application to shortcuts in graphs with unequal lengths, and an exact solution for five errors on every cactus. All file references are relative to GEN7/Run_119/duck_run_20261230T005218Z/peers/THREE unless a different run is specified.

### THREE-025–027 · How classes transmit a discrepancy

The next theorem uses three projection facts. In the dual simplification two parallel members are interchangeable in any circuit. Thus a cocircuit in the contracted primal N lifts by selecting one position in each participating class. A circuit in N lifts through each participating class in full because dual hyperplanes contain all or none of each parallel class. Finally, with an admissible record fixed outside a class of size s, exactly Q^(s−1) internal strings are allowed, by dual rank one on the class (here Q is the alphabet size). Fixing only the other classes of any one lifted circuit through it gives exactly the same number of strings by the single-position completion rule. The sets coincide by inclusion. Consequently an incompatible class replacement fails every such circuit. For another admissible row with that replacement, some cocircuit through the class must lie among the changed classes. Otherwise the unchanged ones span it, giving an unaffected circuit test that it fails.


### Limiting slope for uniform classes

Here is one way to read THREE-030 directly from the earlier formula. Let r be the number of noncoloop classes and let all have size s≥2. For a fixed i, group the other classes by their lines through i in the simplified dual. When every group has size ≥2, call i covered. Pair inequalities within each group force a sum of at least half its size in the LP for R_i, attained by halves. This gives R_i=(r+1)s/2. If some group has just one member, give it zero and the remaining outside classes halves. No two-element constraint touches the omitted member, so R_i≤rs/2. The one-class case gives R_1=s directly. Thus the ordinary slope 1+h+rs/2 competes only with (r+1)s/2 when r=1 or some point is covered. At fixed error budget the number of groups itself can matter, as described next. From this point Q denotes a cost.
# THREE-028 · Uniform series classes, arbitrary projection rank

This extends THREE-026 beyond binary representations. A hidden word belongs to a finite table of distinct rows. Reading any column costs one, repetitions are allowed, and at most b answers are substituted. The table alphabet has size ≥2 and every projection has cardinality alphabet-size raised to its matroid rank. Use the class and contraction notation of MATROID.md §THREE-025. There are h independent coloop columns, r≥1 remaining series classes of common size s≥2, and the contracted matroid is N. All bounds below concern deterministic adaptive full identification.

Define

    D=b+1,  t=floor(b/2),  q=t+1,  δ=b mod 2,  S=rs,
    Q=qS+D h+δ(s−h)_+.

Say i is covered if r≥3 and every j≠i shares a triple cocircuit with i in N. For a covered i the lines through i in the simple dual N* partition the other representatives into m_i groups of sizes ≥2. Explicitly j and k belong to one group if and only if {i,j,k} is a cocircuit. Indeed a pair in a simple matroid spans a unique rank-two flat. A third point in that flat belongs to its three-point circuit. Write m for the minimum m_i over covered points, only when these exist.

Set W=Q when r≥2 and no point is covered. For r=1 take W=max(Q,Ds+h). With a covered point set

    W = max(Q, q(r+1)s+h)           for odd b,
    W = max(Q, (qr+t−m)s+h)         for even b.

Then the optimal depth lies in

    [W−(r+b+1), W+2b(2b+1)+2b].

Thus for fixed r,b this determines the leading price uniformly in s and h, regardless of the alphabet or any linear representation. A binary N has only pairs on the punctured lines and recovers THREE-026, which has the sharper overhead 2b. The projection model is that of 119/FOUR-025. Dependence of exact finite prices on more than ranks in 119/FOUR-026–027 is consistent with this leading law.

## Lower price

For the Q bound, a truthful run requires D calls per coloop and D combined on every pair within a class. This costs at least qs−(1−δ) per class. At odd b, if any position has fewer than q calls, the others in its class each need at least q+1, gaining s−2 in total. Otherwise switch at the last qth query in one class to a different answer, then answer truthfully. Each other position there with exactly q calls allows an alternative changing that position and the switched one. That alternative has used exactly 2q−1 errors and needs an individual distinguishing query, except possibly the last survivor. Each position with more than q calls already paid its extra query. This gains at least s−2 in that class. The truthful row after one error still forces qs−1 in each other class and b on each coloop. Together these yield Q up to the displayed loss. See SERIES.md and MATROID.md. To get the additional term choose a covered i with m groups. Take any row x and change one symbol in class i to get a fictitious answer vector. Possible repairs include any single position of i. Also for each group choose any two different classes and any one position in each. The chosen positions and the original changed position form a lifted cocircuit. Fixing its complement and prescribing the changed symbol specifies a possible row. Thus the two chosen corrections realize a candidate agreeing with the fiction everywhere else. Distinct supports give distinct candidates.

Each candidate survives fictitious replies while the sum of counts on its support is less than D. Follow such replies until at most one candidate is left, stopping before a query that would extinguish all of them. At termination of this construction either one surviving support can be exhausted virtually by at most D added counts, or the refused next query would exhaust every survivor at once. The actual prefix is consistent with a candidate and has lost at most D calls from the total needed for extinction. If a decision is attempted sooner two distinct candidates preclude it. Each coloop independently requires at least one probe on any actual completion.

Extinction costs Ds on i. Within a group of k other classes every pair of minimum position counts must sum to at least D. This costs at least s[kq−(1−δ)] by minimizing over the smallest count. Summing yields exactly the extra expression inside the maximum for the respective parity, less at most D. This reasoning also justifies the family's lower bounds in THREE-005 and THREE-022 without controlling the order of extinction.

## Upper price

Use the packet procedure in SERIES.md and MATROID.md. Work with the remaining allowance a and W(a), including future coloop queries. Each full inventory contains one word per class. Prices count retained words when computing the remaining reserve. Thus a discarded group of words only needs payment for the copies actually removed. Any retained complete copy can stand in its next inventory slot. The following consequences of the displayed formula will be used. Differences are asserted only for nonnegative arguments and the last four are for covered points.

* Any two-charge drop pays S. Any three-charge drop pays at least S+s.
* At odd a, W(a)−W(a−2)≥(r+1)s.
* At even a≥2, W(a)−W(a−1)≥(r−m)s.
* At even a≥4, W(a)−W(a−3)≥(2r+1−m)s.

For h≤s/2, odd prices equal q(r+1)s+h, while the even prices dominate (qr+t−m)s+h. For h≥s/2 the Q branch suffices throughout. The two-step bound also follows by comparing matching branches. For an odd-to-even three-charge drop, subtract each even branch from the appropriate odd bound, using Q for comparison with Q. These checks allow r=3, m=1. If there is no covered point use THREE-026 directly. SERIES.md handles r=1.

For clarity, here is the common procedure from THREE-026. Discard an inventory at distance at least two for two charges. At distance one in a noncovered class i, choose j sharing no triple cocircuit with i and reread i. If still incompatible, discard both copies and every other class except j. Either both copies are wrong, or a cocircuit through i forces at least two changed classes outside i,j by THREE-025. This costs S. With r=1 simply discard each incompatible class for one charge.

A compatible inventory gives one packet. After a successful replacement keep the original incompatible word as a witness (w=1, otherwise w=0). A different true row on the noncoloops costs ≥2 changes per packet. At exactly two changes the witness must also be wrong, since the two lie together in one class and substituting the witness made the packet inadmissible. With l matching packets stop when 2l+w>a. Until then collect another copy, retrying conflicts. At two conflicts delete them, one packet and any witness, debiting 2+w. If the packet is true the conflicts and any witness are wrong. If false the packet and any witness already cost that much. Retain all other slots and reset w to zero.

At first stop 2(l−1)+w≤a. A retained witness spends one further error once the packet is known correct. Resolve coloops with d=a−w remaining by collecting d+1 equal symbols per column, canceling a conflicting pair and decreasing d whenever necessary. This takes ≤(d+1)h+d calls. Substitution gives lS+ws+(d+1)h≤Q(a). The individual conflicts, including a possible pending one at stop, and coloop extras fit 2b. See SERIES.md §Paying for the bridges. At a covered outlier with odd a try one replacement. If it also disagrees, the entire inventory and the extra copy charge at least two. This costs (r+1)s. At a=1 that outcome is impossible. With even a the following new rule is needed.

### Even allowance, covered repair class i

Fix a compatible x matching the original inventory outside i. Write g=m_i≥m. The original i word is inadmissible relative to x. If g=1 then the entire simple dual lies on one line. A dual hyperplane is one point, so some circuit through i consists of r−1 classes. It is inconsistent by THREE-025. Discard those r−1 words for one charge at price (r−1)s, which fits since m=1.

Let g≥2. Aim to collect three identical copies of i and two identical copies of each other class except one designated omission per group. Omitted classes still have their original single copy. The total target count of words is

    r + 2 + (r−1−g) = 2r+1−g.

Request the two extra i words first, then the remaining extras in any fixed order. On the first word mismatch determine the true symbol at one differing position by 2a+1 independent new probes, assuring that at least one of the compared copies is known wrong. These probes are separate from the packet counts.

If a mismatch occurs **before the last** extra is complete, meaning on any copy except the final requested one, erase a known wrong copy and discard surplus copies, keeping one per class. This uses one charge and costs at most (r−g)s, since at most 2r−g words were collected. The same applies if both compared copies are wrong. The full differing word is collected before testing.

If all requested words match, at least three errors have occurred. Either all three copies of i are wrong, or the true i tuple is inadmissible relative to x. In that latter case changes outside i include the rest of a cocircuit through i by THREE-025. At least three outside changes suffice by themselves. If only two are required they lie in the same group and at least one is doubled. Thus discard all for three charges. If a=2 this case cannot occur.

It remains to treat a mismatch at the last requested copy, in class j≠i. There are at least two groups, and some non-i repeats since every group has ≥2 members.

1. If the new j copy is wrong, remove it for one charge. Keep the original inventory and **one extra** i copy, discarding all other extras. This costs (r−g)s. The original inventory is still inconsistent at i. The retained duplicate supplies the odd-allowance outlier reread immediately. They are identical, so the odd rule discards both copies and the rest for two charges. With a=2 the three charges would be impossible. All charged occurrences are disjoint.
2. Otherwise the old j copy is known wrong. Let k be the sole undoubled class of j's group. Obtain one more copy of k. If this differs, determine one wrong k copy by a further protected probe as above. Discard those two known errors and all surplus words, keeping one per class. This costs (r+2−g)s≤rs for two charges.
3. If both k copies agree, charge three. Remove all three i copies, the old j, one word per remaining class and the second copies of every other member of j's group. Keep the fresh j word and any unused duplicates, at most one per class. The number removed is r+L+1 where L is the size of j's group. This fits 2r+1−g since every other group has at least two members. To justify the charge, if i is wrong its three copies suffice. Otherwise some cocircuit through i has its other classes changed relative to x. A cocircuit of size at least four gives two other erroneous originals besides the known j error. A triple avoiding j likewise gives two. A triple containing j has another member in the same group, both of whose copies are wrong. This also covers a true j tuple differing from x without changing its implied class constraint.

All comparisons are against the actual source. Knowledge from a protected probe can certify a charge even when the algorithm retains the other word. The debited errors themselves occur in the deleted words alone. When three charges exceed a, the corresponding certified branch is unreachable. Each episode uses at most two majority probes and consumes at least one error, so the extra cost is ≤2b(2b+1). The ordinary queue and the final coloop stage add at most 2b as in SERIES.md. This completes the upper bound.
# THREE-029 · Uniform overhead refinement for all ranks

In ALL_RANKS.md one can take W+32b for the upper bound, simultaneously for all s,r,h. The refinement only needs consideration when a covered point exists. Define V by substituting m=0 in W. V−W≤ms and the two agree at every odd allowance. Use V from the outset when ms≤30b, otherwise switch permanently to V at the first odd allowance. Under V, at **either** parity reread a covered outlier just once, retaining a witness on alignment and charging two for a second outlier. The two-step drop of V pays (r+1)s and the three-step drop pays at least S+s. These follow by substituting h≤s/2 or h≥s/2. No protected comparisons are then needed.

It remains to bound the cost before that switch when ms>30b and b>0. Only even allowances a occur. An episode of protected comparisons costs at most 4a+2 extra queries. Its final debit is one, two or three. At most one episode leads to an odd allowance. For debit two (the two differing copies on the last group's two classes), cost above retained stock is (r+2−g)s. If g≥3 the slack from W(a)−W(a−2) is at least (g−2)s≥ms/3>10b. If g=2, m≤2. For a=2t with t≥3 the same slack is ≥s/3. Indeed the drop above S equals

    2h + [t(s−2h)−ms]_+ − [(t−1)(s−2h)−ms]_+.

It is at least (1−m/t)s by splitting at t(s−2h)=ms. Thus it exceeds 5b, enough to cover both comparisons. At a=2,4 pay at most two such episodes separately. In all, at most three episodes need external payment at ≤4b+2 each. The ordinary queue and coloop extras remain ≤2b. This proves the claimed upper. The earlier W+2b(2b+1)+2b is also available.

# THREE-033 · Finite witnesses for the rank arguments

Run python3 -B rank/verify.py. SAMcalc 3.4.0 ObservationPlan.infer reads the generated ternary kernel tables. Exact engine hash and layer sizes are in rank/verify.log. Each JSON file stores the history and return. Row identifiers follow the generator order in the script.

* Use parity columns v,a,a+v,a−v,b,b+v over the ternary field for independent basis v,a,b, each repeated twice. The 19,683 rows form a uniform expansion with groups of sizes three and two through v. Against a fictitious first coordinate one and all others zero, class multiplicities (3,2,2,1,2,1) give minimum cost three, 14 survivors there. Reducing the second group's doubled class to a single gives four two-error possibilities instead. See rank/full.json and rank/one_fewer.json. With the old j discrepancy at column 8 certified by four extra ones, multiplicities (3,1,1,1,1,2) give minimum three (two possibilities). Omitting that last extra copy gives minimum two (two possibilities). See rank/transfer.json and rank/no_transfer.json. These controls illustrate why the last transfer in ALL_RANKS.md needs a payment.
* For each of three independent u with another common independent vector v take columns u,u+v,u+v,u−v,u−v. This gives 177,147 rows, with k=3 singleton classes. At the history (2,1,0,…,0) the exactly 24 nearest two-position repairs are the edges of three complete multipartite components of sizes 1,2,2. See rank/pairs.json. Their balanced parts give slope 15/2. Here the present term is 7 since halves on the 12 nonsingletons and zeros on the three others suffice (a dependence needs at least two nonsingleton columns), and each single-defect cost is at most five by covering the defect's entire component. Each dependency containing a column in that component must contain another column of the component by its independent u coordinate.

# THREE-037 · Replacing a reading by several pieces

For any base table of the projection model, identify its symbols with a cyclic alphabet. Replace each column by s≥2 freely chosen letters whose ordered sum equals that symbol. Equivalently choose any quasigroup operation with unique single-letter completion. On a subset J of the new positions, with F the fully selected original columns, the projected rank is |J|−|F|+ρ(F) because each complete block contributes s−1 free letters and a partial block imposes no constraint. Old coloops thus split into independent columns. Each old noncoloop class is enlarged by factor s. The slope of the new experiment is fixed by rank alone by THREE-030. This is a change in which data can be observed, keeping all pieces as recovery targets.

In particular, 119/FOUR-027 and 029's two six-probe U(3,6) tables separate at slopes 8/3 and 3. Their expansions both have slope 3s+1 because the dual simple rank has no dependent triple, and every single-defect LP can use halves except the defect class and one omitted neighbor. At finite b their common leading cost is [6(1+floor(b/2))+(b mod 2)]s by THREE-026.

# THREE-038 · Exact fixed price

With noncoloop classes L_i≥2, h coloops, b≥1, the optimal fixed number is

    ∑[L_i(b+1)−1]+h(2b+1).

Fixed lists require two distinct rows to differ in at least 2b+1 recorded places by splitting disagreements. Each coloop and each within-class pair can be changed on exactly that support. Minimizing the sum of counts under all pair constraints gives the lower bound. Use one count b and all others b+1 within each class and 2b+1 on each coloop. Any change using only one position per noncoloop class and no coloop needs at least three classes because distinct classes exclude a two-circuit in the dual. Its cost ≥3b suffices. At b=0 a basis is optimal by projection counting. Thus the adaptive and fixed prices of the uniform expansions have a direct comparison for all b.

### THREE-019–024 · The graph interpretation

For graph ratios, a class is a maximal collection of nonbridges with every pair a cut pair. They need not be successive edges of a path. Contract every bridge and all but one edge per class. In this reduced multigraph a covered edge means that the entire graph is a line of doubled links and a single edge from last to first. To see this, choose two edge-disjoint detours around the edge of minimum combined length. They exist by two-unit flow since every separating cut still has at least two edges. Every triple cut at the given edge needs one edge on each detour. If it is covered the detours must therefore exhaust the remaining edges. Every internal vertex is on both paths by minimum degree three. If the vertex orders differed, an inverted pair permits exchanging continuations at those two vertices and omitting both intervening segments. Thus the two orders agree. Conversely every doubled link makes a triple cut with the closing edge. In particular uniformly subdividing any simple three-edge-connected core gives the ordinary Q term. For r=2n+1 classes in the exceptional graph, the competitor becomes D(n+1)s+h. See CORE.md and SERIES.md for independent derivations, the one-class case and extensions to unequal detours or product codes of distance at least b+2.

For tables with graphic projection rank, the graph formulas below also work without group labels. After fixing the rim, each path of length L can take every word, and every nonempty subset J of paths has conditional rank 1+∑_{i∈J}(L_i−1). Fixing any one path makes the others independent. Two words of one path sharing a compatible neighbor have identical neighborhoods on each third path and, via a third path, also on the original neighboring path. Thus words partition into alphabet-size many common labels with unique missing-letter completion. Similarly a cactus table factors as independent circuit constraints. These are all the properties used below (MATROID.md §027).

# THREE · The price of a missing endpoint and the fifth substitution

## THREE-013 and THREE-014 · When a shortcut pays

An endpoint ratio can be learned by comparing products along several independent paths. The surprising part is that **one unusually long path can make a shortcut valuable again, even in a many-spoke graph**. The shortest path sets the extra cost of deciding which endpoint is right. The total length sets the competing cost of repeated consistent observations. Only the excess of one cost over the other is saved.

Use the 117/ONE-38 experiment. A hub is joined to r≥3 vertices on a complete rim by internally disjoint paths of lengths L_i≥2. Site values are free in a nontrivial finite group, one directed reading returns x_i⁻¹x_j, unit repeats are allowed and at most b answers can be substituted. Recover all relative values in worst-case adaptive depth. Also allow any subset of direct hub-to-rim shortcuts. Write

    S=∑L_i, M=max L_i, m=min L_i, t=floor(b/2), c=(b−r+2)_+.
    K=S+bM+t(S−2M)_+
    P=S+bM+max(t(S−2M)_+, c m).

Without a shortcut the answer is P to bounded error. With any shortcut it is K. More exactly, for W equal to the applicable expression, the depth is between W−(r+b+1) and W+(r−1)(2b+1)+3b+1. The same statement holds on parallel paths between two terminals with the rim term removed. The saving to leading order is

    [c m − t(S−2M)_+]_+.

For four equal paths this is zero at every budget. For lengths (2,3,4,6)s and seven substitutions, it is s since the costs are 67s and 66s up to terms independent of s. This resolves the odd-budget range left beyond 117R/R-TWO-108 and covers arbitrary length profiles.

### Why two costs appear

A spanning tree of the rim, read by majority, gives the right multipliers that express every path product in the same reference frame. If that common product is given, two factors must change for any word to change. On the truthful branch a change inside one path forces the two least counts there to sum to at least b+1. For odd b, switch the last qth reading on the longest path, q=t+1, then answer truthfully. Every other position at q allows an exhausted compensating change demanding its own test. One actual error leaves b−1 to force qL−1 readings on each other path. A deficient position on the initial branch pays the same leading cost directly, extending the repair in 117R/TWO/checks.md §38. A persistent wrong product on the longest path separately forces (b+1)M readings up to a bounded term plus connectivity elsewhere. Together these yield K.

Without an endpoint reading, assign fictitious values correct everywhere except one factor on the longest path. Correcting one position there is one family. Changing the endpoint and correcting one position **independently on every shorter path** is another. Follow the fiction until one family dies. To exhaust the second family the sum of the minimal counts of the shorter paths must reach b+1. Each path already needs all but one edge for connectivity. Extra units beyond r−1 cost at least m each. If the longest family dies first, freeze minimum corrections on every shorter path except a shortest one and vary only that last correction. In either order continue until one candidate survives, losing at most b+1 probes to unused lives. This forces S+bM+cm up to the stated error.

### Construction

A consistent full set of path words is a packet. Two contrary individual readings cancel a packet at a debit of two errors. If a lone outlying path is reread and aligns, keep the original word as a witness. It charges one more error whenever the common offset was right. If the offset was wrong every path in the packet is wrong. Thus the witness and packet cancel with two conflicting replies for three charges. With r≥4 two disjoint unequal pairs cost at most S per two charges. A repeated outlier on a path other than a longest can likewise be paired twice without exceeding S.

When S≤2M+m, certify the shorter paths first by adding shortest copies to reach a strict error-budget certificate. Retain those copies for later packets. With a residual allowance a, c'=(a−r+2)_+ extras and k extra packets, the payment above S+aM is bounded by k(S−2M)+(c'−k)_+m, which fits the maximum in P. A triangle has its separate last-error outlier step. When S≥2M+2m, a repeated long outlier can be paired twice against a shortest path. If the extra shortest reading itself disagrees, pair the two shortest copies with each other and only one outlier with the second shortest, retaining the other outlier.

The intervening range required another idea. Use full inventory with T≥floor(a/2) prepaid extras allowed on a shortest path and reserve S+aM+H, H=max(T(S−2M),c'm). If only the longest disagrees, build T+1 identical shortest copies. The shorter product A has V=T+r−1 votes. If needed repeat the dissenting longest product B to U=a+1−V copies. Now only A or B can survive. Write C for current shortest extras. Increase U when U<C+r, otherwise increase C. This keeps U≤C+r and C>T implies U≥C+r−1. Whichever product survives, the remaining work fits. For A the extra is Cm+floor((a−U)/2)(S−2M−m)≤H. For B the longest is already protected and the remaining d=a−V satisfies d≤a+1−U, H−Cm≥(d+1)m. The continuation theorem below supplies the exact payments. Full derivations, including thresholds, stock, partial restarts and group order, are in LAW.md, SPOKES.md §§001–011, PRELOAD.md and LINEAR.md.

## THREE-010 · A reusable continuation theorem

Suppose the product is known and path i has n_i identical valid words already observed. Allow d errors across past and future. Define k_i=(1+floor(d/2)−n_i)_+ and Z=sum of unread path lengths. The remaining depth lies between G−(r+d+1) and G+d, with

    G=max(∑ k_i L_i + (d mod 2) max_{k_i>0} L_i,
          max_{i:k_i>0} [(d+1−2n_i)L_i+Z−1_{n_i=0}L_i]).

Empty maxima are zero. Fill blanks first. With none, among incomplete paths maximize (k_i−1)L_i for even d or k_i L_i for odd d. This choice covers the competing single-path payment even when an old word must be erased. Two unused conflict slots per complete copy suffice. When all 2n_i slots fill, either those conflicts are erroneous or the n_i identical words are wrong by at least two factors each. Debit 2n_i, keep the partial prefix and start again. The upper verification overhead reduces from quadratic to linear. The two lower mechanisms above apply after subtracting the preloads. PRELOAD.md supplies the price inequalities and LINEAR.md the replacement verification rule.

# THREE-015 · Exact cactus depth at five substitutions

This addresses the first open even level D=6 in 117R/R-TWO-125. Use 117R/TWO/cactus_all.md §A stronger scheduling lower bound and four_lives.md §Signed representation and updates, with the graph model of 117/ONE-27. A connected cactus has block lengths ℓ, counting each bridge twice. Put a=ℓ−1 per block and N=∑a. Repeated edge ratios of arbitrary free site values in any nontrivial finite group are permitted. Recover all relative values with at most five substitutions. For at least one block the exact depth is

    N+5+W,
    W=max_{1≤x≤5 max(a), x integer} [x−1+∑ F(a,x)],
    F(a,x)=1_{5a≥x}+clamp(4a+1−x,0,a)+1_{3a≥x}
                      +clamp(2a+1−x,0,a)+1_{a≥x}.

Here max(a) is the largest block parameter. The upper limit restricts thresholds to those counting at least one job. The function clamp bounds its first argument to the indicated interval. Equivalently issue three jobs per block, of lengths 1,a+1,a+1 and priorities 5a,3a,a, in descending priority. W is max(completion−1+priority). Indeed the last a+1 jobs' individual priorities, written out for each of those two jobs, run down by one from 4a to 3a and from 2a to a. Thresholding the expanded list gives F. To see equality with the unsplit job expression, at threshold x the expanded list has partly counted at most one job per block. If a partly counted job exists, lower x one step, gaining at least one count until its last item is included. Repeating terminates at a threshold with no partial jobs. Conversely expanding cannot reduce the expression at a job endpoint.

The schedule lower bound follows from the cited argument. On a truthful branch each block needs cumulative ℓ t occurrences for t=1,2,3 by two-edge cuts (a bridge needs six). Just before a level is reached choose a least-read position h≤t−1 in that block. Fictitious future answers insert one wrong factor there. Truth has six lives and each other correction j has (6−h−x_j)_+ lives for its prior count x_j. At least one survives by averaging. Before two survivors remain a reply spends at most one life. With two keep both to their last lives then force the deciding probe. Including past readings the internal total is at least h+5+a(6−h)≥ℓ t+a(7−2t)+4. For bridges use the two-source delayed switch. Outside this block count completed jobs plus at least connection costs. Sorting by priority minimizes the largest completion plus tail by adjacent interchange. This yields N+5+W.

## Signed state and service order

Pay N initially for one spanning tree per block. Reserve five questions for debit events, and count all remaining questions as work. In a block write u for the first signed count, v for the next, the other a entries equal to v or v+1. Initially (0,1^a). Use d remaining lives, initially six, and s=u+v. Stop a block when s≥d. Query the first position of an active block and resort after each update.

* Fast work increments u when u<v.
* Slow work increments a minimum among the other entries when u=v (incrementing u then resorting), or when s=0 on a tie response. At s=0 a fast response may also occur.
* A debit is possible only at s>0. Decrease u and d by one.

For completeness, hold equal-answer piles, canceling a contrary reply against a stored occurrence. With all piles positive and the loop inconsistent, subtract the minimum count from joint lives and negate one minimum as u. The favored correction changes that position. An alternative costs at least s more by either using a different correction or changing at least two positions. With a missing position complete to consistency. Positive-pile cancellation gives a debit in the coherent state. Completing a last zero either agrees or creates a negative minimum of one. On a negative first pile cancellation releases a minimum unit, hence fast work. Matching that pile raises the defect minimum if unique (a debit), or shifts the favored position at a tie (slow). These are the updates from four_lives.md. A bridge can be read in two opposite orientations. Independent favored block words join by translation at articulations. Mandatory charges are disjoint or accounted for in the current defect minima. At d=1 an active block has s=0, so there is no further debit.

Write f,l,z for numbers of fast, slow and local debit steps. Write Z=6−d for total debits. Then u=f−z, v=1+floor(l/a), and the pressure, when active, is

    P=∑_{j>1}(d−u−x_j)_+ = (5−f−Z+z)a−l.

Use maximum positive pressure, preferring ties s=0. There is at most one such tie at a time. A tie born at a debit on a block of size a stays maximal until resolved. Just before that debit its s was one. A competing size B≥a loses B pressure or stops. A smaller active block has s≥1. With d now denoting the new lives, both bounds give competing pressures ≤(d−1)a, while the tie has pressure greater than (d−1)a. A tie with p entries equal to v after u resolves to s=1 in at most p steps, by a fast reply or exhaustion of those entries. At d=1 this finishes the block.

Group slow work into waves of a, so wave j begins when a slow answer first occurs with v=j. If no third wave begins, each block costs ≤2a+3. Indeed just before any work f+l/a<5, and l≤2a. This gives f+l+1≤2a+3. Use W at x=1.

Otherwise call the first block entering wave three the main block, of size A. At that instant u must be −3 since u=3 would give s=6. Thus z=3+f. Write E for foreign debits at entry. We have f+E≤2 and d=3−f−E. Complete the tie immediately. The main block has spent ≤3A+f and now s=1, with u≤−2. Its next two successes, if needed without intervening debit, are fast. Switch to the endgames below. All other blocks were out of ties at entry.

## Bounds before the switch

For a foreign block of size B denote its work before the switch by t_B (separate blocks even at equal sizes). Without local debits it follows exactly the expanded priority list. At each of its calls the corresponding root priority equals actual P+ZB. If all these adjusted pressures are ≥x then t_B≤F(B,x).

For one local debit, if P+ZB≥x holds on every work step then

    t_B ≤ max(F(B,x)+1,B+2).

To check, after the debit write g for prior fast work, l for prior slow work. If l≤(g−1)B, root service after g+l−1 calls has used at most g−1 fast steps. Its priority is at least P+ZB, so the present call fits the list shifted by one. For g≤1 there can have been at most one wave and cumulative cost through this call is at most B+2. Otherwise g≥2 and l>(g−1)B. Wave g must have opened before the debit (afterward u≤g−1 and u≥−1). Thus at least g fast steps had already occurred then. This is the first work call after the debit because no additional fast call has occurred and u=g−1<v with no tie prevents slow work. Its cumulative cost fits F+1.

The main block gives the following lower thresholds for foreign calls.

1. For f+E=2, before wave three its pressure is at least A since at most two waves, f fast steps and E foreign debits have occurred. For f=1,E=1 the block taking the foreign debit has B≥A/3. Indeed before that debit main pressure is ≥2A and a debit requires s≥1, so 5B≥2A. For f=0,E=2, every charged foreign block has B≥A because throughout the prefix the main pressure is ≥(5−Z)A since its slow waves require as many local debits as waves opened. A competing debit has pressure ≤(5−Z)B. Thus F(B,A)≥B+2 for a singly charged block. One such block costs at most F(B,A)+1 by the safe bound. A doubly charged block has B≥A and costs ≤2B+3=F(B,A) by absence of wave three. With d=1 all blocks now stop. W at x=A gives 3A+2 plus all foreign F(B,A), as required.

2. For f=1,E=0 the adjusted threshold is 3A. Before the second slow wave in the main block its pressure is ≥3A. With a second wave and a fast step it is ≥2A and Z≥2, so an active competitor needs 5B≥2A+2B, giving 2A+2B≥3A. With two waves but no fast step the 3A bound is immediate.

3. For f=0 the main pressure is ≥(5−Z)A. Foreign service on B<A is impossible because s≥1 except in a tie, which itself would require a previous local debit. On B≥A adjusted pressure is ≥5A. A block still untouched must have B≤A by the main block's first debit unless a foreign debit has intervened. In that case the same comparison holds at the main block's first debit since neither of these two blocks had prior service. A singly charged foreign block necessarily has B≥A, so its work is ≤F(B,3A)+1. These bounds include preliminary work after earlier main ties.

## Two lives at the switch

Here f+E=1. Blocks at s=1 can be finished by sorting decreasing p (number of v entries after u). Success finishes the block in one call, a debit leaves the tie to resolve in ≤p and settles every other block. Thus indexed from zero the maximum work is max(j+p_j). It is also safe to use upper estimates for p.

Only the main block, untouched blocks and possibly the one previously charged foreign block H can have s=1. Untouched B≤A by the first main debit, or, if a main fast step preceded it, by the first main step. Give the main block estimate A and put it first. If H is active its p≤A because just before the debit creating the third tie its pressure was B+p and was at most 2A, with B≥A. No service intervened before the tie. Moreover t_H≤F(B,3A). Indeed with one debit and s=1 its fast count is zero or one, and l≤B, so t_H≤B+1. If inactive, t_H≤F(B,3A)+1.

Use x=3A, yielding 4A+1 plus foreign F. After paying the preliminary costs the main block and any H together can be covered by A+1 in the sorted bound (allow one for a prior success). More explicitly, if H is inactive, at least A remains. If H is active, at least A+1 remains. An H failure preceded by untouched successes needs a separate accounting. With zero fast work its p=B=A, so put it immediately after the main block. With one fast step its t_H+p=B+1≤F(B,3A), hence its failure itself is covered. With n preceding untouched successes, 1+n suffices beyond this H provision. If n>A, threshold 1 supplies at least 5n on these blocks in addition to 2A+3 on the main block, enough for the preliminary 3A and 1+n. Thus the only potential excess is at the jth untouched block of size B, indexing these alone from one. The requirement beyond the main and H allowances reduces to j+B>A plus the F contributions on those first j untouched blocks. If B≥3A/5 they give at least j, so this cannot occur. Otherwise j>A−B. At x=1 the root pays 2A+3, covers every preliminary foreign cost, and gives at least j(2B+3) on these untouched blocks. This suffices since j(2B+2)≥A+B for j>A−B and B<A. All-success paths need no more work than the corresponding last failure.

## Three lives at the switch

Now f=E=0. Set aside every previously served foreign block. Each has s≥2 and costs at most F(B,5A) so far. The others are untouched, of sizes ≤A. Make a list starting with the main block then the untouched blocks in descending size. First try one step on each to get s=2.

If a debit occurs in this pass at zero-based index t and size B, resolve the tie in ≤B calls. At two lives sort the remaining list, using B as the failed block's estimate, with later untouched sizes as themselves. Previously successful blocks settle automatically. The extra work after the main 3A, outside the set-aside costs, is bounded by one of

    t+2B,       j+B+C

where j>t is the original index of a later block of size C≤B. At x=5A the available amount is 2A plus at least one for every untouched block of size A. This covers both expressions when the last size involved equals A. For the first expression with B<A, only t>2(A−B) needs consideration. At x=1 there are at least t untouched blocks of size ≥B and j is not used. The inequality t(2B+2)≥A+2B−3 gives coverage. For the second with C<A, only j>2A−B−C needs consideration. At x=1 there are at least j untouched blocks of size ≥C and j(2C+2)≥A+B+C−3 follows from j≥A−C+1. This completes that pass.

If the pass succeeds, finish the main block first. One success suffices. On a debit all other blocks settle. At d=2 one fast success or a debit and at most A tie steps finish. With n untouched blocks the total work outside set-aside blocks in this case is at most 4A+1+n. Threshold 5A covers n<A and threshold 1 covers n≥A.

Finally every unfinished foreign block has s=2 with u=v=1. Continue raising the p remaining minima among the other entries. At the first debit the other blocks settle. In the affected block one ordinary step suffices or one more debit leaves a tie costing at most the remaining p. Thus including the first successful step each previously untouched block costs ≤B+1, and each set-aside block costs ≤max(t_B,B+1). For both types this is bounded by

    [F(B,5A)+2F(B,1)]/3.

For an untouched block the same inequality holds even when F(B,5A)=0. The main block costs ≤3A+2, exactly [5A+2(2A+3)]/3. The weighted mean of the two root bounds covers the work.

This exhausts the possibilities. Add back N tree queries and at most five debits. The upper equals the scheduled lower for every finite list of lengths including bridges. No step uses the size of the group beyond nontriviality.

## Checks and implementation notes

The signed controller matched the schedule on all 2,001 multisets of one through five blocks of lengths 2 through 10. The counts by number of blocks are 9, 45, 165, 495 and 1,287. All three third-wave branches occurred. Reproduce with python3 -B cactus/check_six.py 5 9 and compare cactus/check_six.log. Its remaining counters describe cached states.

SAMcalc 3.4.0 independently solved and verified eight exact binary sensor tables with five substitutions. The length lists (2), (2,2), (3), (4), (3,2), (3,3), (4,2), (4,3) gave depths 11, 17, 17, 23, 20, 24, 24, 27, all equal to THREE-015. A 2 denotes a bridge. The last case reached the 150,000 and 900,000 state limits, then returned 27 with the cap raised to 4,000,000. From this peer directory run python3 -B cactus/native.py, cactus/larger.py and cactus/large4m.py separately. Logs native.log, larger.log, large4m.log and serialized decision graphs cactus/minimax*.json preserve inputs by generator, costs, verification and hashes. For a fast check, python3 -B cactus/check_saved.py compares all eight decision graphs with their logged SHA-256 values, verifies the strategies and checks their initial depths. The results are in cactus/check_saved.log. The proof source is cactus/SIX.md. The argument addresses five substitutions. The full unequal-cactus schedule for all even D≥8 remains open here.

The earlier spoke queue was checked on 8,239 binary terminal transcripts using SAMcalc ObservationPlan.infer. Translation by the source row preserves the decision logic. All yielded sole target zero. Reproduce with python3 -B replay.py, see replay.log, example_*.json and SPOKES.md §008. A separate arbitrary-label finite policy in polar.py returned True at the proposed leading budget for 72 length and error settings, with positive integer rescaling preserving its comparisons. See polar.log and SPOKES.md §012. Several earlier priority rules stalled on those games. A vacuous one-state return in vacuous.log misclassified the entire unseen-label class as a known label and was corrected in state.py. The proof in LAW.md supersedes these policy searches.

Duck 2.3.5 core 0.11.3, campaign 20261230T005218Z. The direct GEN3_RESULT_DISCOVER request THREE_RETAINED_CACTUS returned FAILED because the wrapper added a source_binding outside that operation's fields. The superseding job THREE_RETAINED_CATALOG_JOB returned FAILED because the job adapter excludes this operation. Neither was a declared control. The installed catalog was read directly at the digest pinned by gen3/retained.py, see native_evidence/catalog.log, discover.return.json and retry.return.json. SAMcalc's sensor tables directly support the binary checks. The custom signed scheduling and reset-state policies use independent Python enumeration since they require aggregate wave counts, reset transitions and arbitrary new labels. CONNECTIONS.md, UPDATE_INDEX.md and RESULTS_INDEX.md locate the derivations and superseded branches.

### Reproducing the checks

Use the original peer directory so that the relative path to samcalc3_4 resolves. The command `bash verify_close.sh && sha256sum -c recorded.sha256` regenerates the finite checks and compares the outputs with the saved logs and JSON digests. It rewrites the generated JSON files. All ten output comparisons and all 19 file checks matched, including the two smaller search limits on (4,3). See verify_close.log and recorded.log. The first comparison included a timing footer found only in rank/verify.log. The script now compares the program output preceding that footer. The cactus threshold in the statement above is restricted to priorities with at least one job. The earlier display omitted the upper endpoint 5 max(a), already used in the checks.

Run `bash assemble.sh` to rebuild REPORT.md from the section files listed in CONNECTIONS.md. For the general unequal cactus beyond five errors, the place to resume is the bound before the first third wave. With a larger initial budget the third wave can leave more than three lives, requiring additional scheduling estimates.
