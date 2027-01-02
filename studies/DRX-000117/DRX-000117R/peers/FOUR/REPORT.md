# FOUR · Exact adaptive observation for separated weights and all full-cube weight properties

The review connects the switched reply patterns and ranked probes of DRX-000117/THREE-44–52 and TWO-82–90. **Every separated pair of complete binary weight classes now has an exact adaptive price and matching strategies. On the full binary cube, every label function of weight also has a closed exact price. Only single transitions and neighboring pairs enter it.** Rational piecewise-linear calculations also give exact asymptotic slopes for 120 tables, including cases outside the earlier rank method. The first formula below resolves all 16 earlier inconclusive finite tests. I also obtained exact five-, six- and seven-site laws for complementary weights and resolved the bounded-offset limit in TWO-81.

The parent inventory remains intact. REVIEW.tsv examines 53 unconditional claims individually and links 13 controls and 12 open directions. The 78 rows include alternate derivations and corrections. The main gain from reading them together is that the same sorted vote record supports three different calculations.

| Given data | Question | Result and local evidence |
|---|---|---|
| Full boundary weights a,k with only exterior extra rows | Exact worst depth and how to play | Split recurrence, span_theorem.md and allspan.py |
| Fixed boundary sizes, varying budget | Cost per life and exact large prices | Continuous profiles, 120 rational certificates and 120 bracketing computations at d=100000 in profiles.md and narrow.txt |
| Every word allowed, labels determined by weight | Exact worst depth from the label list | Single transitions plus one term per neighboring pair in fullcube.md |

The final sections cover the small complementary games, bounded offsets, cyclic common records and finite solver limits. In particular all twelve previously exhausted adaptive searches now have independently checked prices.

## Theorem and scope

Fix n≥2 and 0≤a<k≤n. Every binary row of weight a or k is possible. Optionally admit any further rows of weight ≤a or ≥k. The observer decides which side of the gap contains the true row. Single-site binary probes cost one, are repeatable and may receive up to d−1 substituted replies. For d≥1 the following computes the exact least worst-case number of probes and supplies an optimal observer and a matching adversary.

If a=0 or k=n put w=k−a. Then V=2d−1+(n−w)ceil(d/w). Otherwise put b=n−k and w=k−a. For trial integer c≥0 use states indexed by P,Z≥0 with P+Z≤c. At each state put p=floor(P/a), z=floor(Z/b). Use split indices a≤j,t≤k. For a vector f define

    (M f)_j = min_t [ f_t + (j−t)_+ p + (t−j)_+ z ].

Here M always uses the **current** p,z even when applied to a child vector. Define

    F_j(P,Z) = 1 + max((j−a)p, (k−j)z)                      if P+Z=c,
    F(P,Z) = max( M F(P+1,Z), M F(P,Z+1) )                  otherwise,

where max is componentwise. At the root all entries equal a common value R(c). Then

    V(d) ≥ 2d+c    iff    d ≥ R(c),
    V(d) = 2d + max{c≥0 : R(c)≤d}.

Apply M in two linear passes. Propagate f_{j−1}+p upwards, then f_{j+1}+z downwards, retaining smaller values. Moving back and forth cannot improve the minimum. A trial needs O((w+1)(c+1)^2) integer operations and O((w+1)(c+1)) working storage by diagonals. A full policy table stores all diagonals. Doubling then bisection terminates since reading all sites 2d−1 times each is a finite upper bound. This is a new reduction of the adaptive game, extending DRX-000117/THREE-44,45,46,49–52 and TWO-82–90 across table sizes and both weights.

A simple part of the answer extends ONE’s first-site argument for TWO-78. For b=n−k and w=k−a, answer yes on the first a distinct sites and dark elsewhere. All w-subsets outside those a sites need d darks to exclude the completions containing all a. Thus the dark count reaches at least d+b ceil(d/w), and the truthful row supplies another d−1 by the pair delay below. Reflect to obtain V≥2d−1+min(a,b)+max(a,b)ceil(d/w). For w≥2d−1 this is exact. Any a+b+2d−1 distinct probes leave every pair with opposite labels separated in at least 2d−1 read positions.

## Signed votes and the price of an ambiguous prefix

Write X for total positive replies, W for total dark replies, E=X+W. Sort signed yes-minus-no votes x_1≥...≥x_n after each step. The fewest discrepancies of a weight-j word equal

    D_j = X − sum_{i≤j} x_i.

Indeed choosing a one at site i saves its net vote compared with the all-zero row. Let P=sum_{i≤a}x_i and Z=−sum_{i>k}x_i. Then D_a=X−P and D_k=W−Z. Each D_j is nondecreasing along any history. When the two boundary weights survive, opposite-label rows attaining these minima have d−D_a and d−D_k lives left. A pair with u,v lives forces at least u+v−1 further queries. On any distinguishing query spend a life from a row having more than one until both have just one. Queries where they agree can be answered truthfully for both. Hence depth is at least

    E + 2d − D_a − D_k − 1 = 2d−1+P+Z.

Conversely, any such ambiguous prefix satisfies E≤2d−2+P+Z. The lower construction needs only the two complete boundary slices. The upper construction keeps x_a≥0 and x_{k+1}≤0, so no extra allowed row improves either minimum, even on the resolving step.

## Two envelope facts

Write B_j=1+max((j−a)p,(k−j)z). Every F_j≥B_j by descending induction on P+Z. Both floors can only increase in a child, and adding the movement cost to B_t covers B_j for every t. Also at j=a the negative child attains the larger of the two transformed values. At j=k the positive child does. To see the first assertion about direction, write U=F(P+1,Z), V=F(P,Z+1). We claim

    (M V)_a ≥ U_a ≥ (M U)_a.

The second inequality uses t=a. If the children are on the boundary, U_a=1+wz and every V_t+(t−a)z covers this. Otherwise by induction U_a=min_u[F_u(P+1,Z+1)+(u−a)z]. For V_t use its positive child. It is bounded below by the minimum of F_u(P+1,Z+1)+(t−u)_+p+(u−t)_+ z over u, since the negative-side floor at V is at least z. Adding (t−a)z makes this ≥U_a. Exchange signs and reverse indices for j=k. Consequently when p=z=0 both transformed child vectors are constant and equal. This tie fact is needed even for asymmetric weights.

## Lower policy

Assume R(c)≤d. Maintain P,Z≥0 and a witness split j with D_j+F_j(P,Z)≤d. This holds initially. Sorting gives x_a≤p and x_{k+1}≥−z even without balanced votes. Therefore

    D_t ≤ D_j + (j−t)_+ p + (t−j)_+ z

for every eligible t. The boundary bound on F_j ensures D_a,D_k≤d−1. Reply positive exactly on the current top j sites (break ties consistently). This leaves D_j unchanged. A positive reply preserves Z and can increase P by zero or one. A dark reply preserves P and can increase Z by zero or one. On no increase keep the witness. On an increase to a child with sum ≤c, take a minimizing split t in that child's transformed vector. The preceding inequality, applied **after** the response with old costs, still holds because every D_t is unchanged on this step. Indeed increasing P means a top-a vote was incremented, possibly through a tie, so every top-t sum increased by one as did X. The dark case is symmetric. Hence the witness persists.

On increasing the sum to c+1 both labels still survive since their minima are unchanged. The pair bound forces ≥2d+c. The adversary cannot stay forever inside the triangle. Every such prefix is ambiguous and has E≤2d−2+c.

## Upper policy

Suppose R(c)>d. We maintain P+Z≤c and **no** witness split. Keep the top a votes nonnegative and differing by at most one, bottom b nonpositive and differing by at most one. Thus x_a=p and x_{k+1}=−z. This holds initially. Only ranks a+1..k are queried, preserving the two balances. Any increase in P increments one of the smallest top votes, and likewise for Z.

If an intermediate vote lies strictly between −z and p, ask it. Neither aggregate changes, and no D_t can decrease, so no witness appears. Otherwise all intermediate votes are endpoints. When p+z>0 let j count the top a plus the intermediate votes equal to p. When p=z=0 take any split. In this situation

    D_t = D_j + (j−t)_+ p + (t−j)_+ z

for every eligible t. If P+Z=c, ambiguity would give D_j+B_j≤d, contradicting absence of a witness. Thus a child is available. Choose the direction attaining F_j. With p+z>0 the two envelope facts let us choose a maximizing direction with j>a for a positive choice or j<k for a negative one, breaking ties accordingly. Ask rank a+1 for positive or rank k for negative. The inward answer leaves both aggregates unchanged. The outward answer enters the chosen child and leaves all D_t unchanged. Each D_t plus the corresponding child entry exceeds d by the displayed equality and the maximizing direction. When p=z=0 either answer expands, and both directions have identical transformed values, so any intermediate rank works. The invariants persist.

This bounds every ambiguous prefix by 2d−2+c and total depth by 2d+c−1. In particular this constructs an optimal observer by using the first failing trial.

## Constant boundary

For a=0 answer all zeros. All k-subsets require at least d probes in total within each subset to eliminate weight k. Sorting counts requires d+(n−k)ceil(d/k) probes. The last pair contributes d−1 more. For the upper policy ask the largest signed vote. An increase in the negative maximum Z0 requires all n votes tied beforehand, so k(Z0−1)≤d−1. The bottom n−k votes stay nonpositive. Thus ambiguous length ≤2d−2+(n−k)ceil(d/k) by the same two loss bounds. This includes k=n. Complementation handles k=n and a>0. Extra rows beyond the boundary do not alter the relevant minima.

## Evidence

No installed native operation in the supplied menu implements the split recurrence. allspan.py contains minlife, price and Span (observer and adversary). The latter's read() returns surviving boundary labels and a zero-based physical site, answer(site,bit) updates counters and duel() runs the matched policies from a fresh instance. check_span.py compares 287 direct signed minimax values at n=3..9 and d≤4 for n≤7, d≤3 otherwise, plus all 40 SAMcalc 3.3 adaptive/verify comparisons with n≤6,d≤2 on nonconstant boundary slices. It also checks mirror.txt for weights 1 and n−1. policy_check.py matches 1314 full duels n=2..10,d=1..6 including constant endpoints and replays all branches for 68 full separated families n≤5,d≤2 with SAMcalc infer. See check_span.txt and policy_check.txt. For example, run `PYTHONPATH=../../../../../samcalc3_3 python3 -B policy_check.py` from FOUR. Native control_outcome absent. span.py tried a terminal filled configuration without accounting for the last pair and used child prices for switches. span2.py corrected this for complementary weights. The general implementation is allspan.py.


## Price calculation with two integers per grid point

The full vector has an exact compression. Write w=k−a, b=n−k. Use only integer p,z≥0 with ap+bz≤c. In descending order compute

    A=1+wz if ap+b(z+1)>c, else A'−floor((A'−B'+wp)/(p+z+1)) from (p,z+1),
    B=1+wp if a(p+1)+bz>c, else B'−floor((B'−A'+wz)/(p+z+1)) from (p+1,z).

At the root A=B=R(c). On each full grid point the vector is exactly F_{a+i}=max(A−iz,B−(w−i)p). Projection of the negative child clips its decreasing line to slope −z. Its new intercept minimizes max(A'−t,B'−wp+t(p+z)), attained at the floor of the crossing. The positive child is symmetric. The endpoint direction inequalities select these two intercepts. Since every projected vector already obeys the directional difference bounds, the same floors require no fresh projection. The first floor change is maximized with the other coordinate as small as possible, giving the grid above. The arithmetic cost per trial drops to O((1+c/a)(1+c/b)) independently of w. See endpoints.md, endpoints.py and endpoints.txt. rectangular.py tests the intermediate compression, retaining partial coordinates when recovering a point inside a rectangle. Rounding both down before looking up a child failed at n=4,a=1,k=2,c=6 and (P,Z)=(0,5). The corrected reconstruction matched 159885 vectors.

This resolves every previously inconclusive extended test in THREE-55,62. The original 16 misses stay in the control record. With singleton lower weight, exact costs in the same order as d are

| n,k | d | V |
|---|---|---|
| 6,4 | 2 | 6 |
| 9,5 | 3 | 11 |
| 11,6 | 4,11 | 14,38 |
| 13,7 | 4,5,13,14 | 15,18,45,48 |
| 20,7 | 4,5,8,9,10,14,15,19 | 22,25,43,46,49,68,71,91 |

The distinction between an inconclusive test and a wrong estimate matters here. Of the 16, **nine raw crossings are one probe too low**, at (11,6) for d=11, at (13,7) for d=13,14 and at (20,7) for d=8,9,10,14,15,19. Seven agree with the optimum. Each of the 7984 passing guards gives the exact price. overlap_check.py and overlap_check.txt reconcile all 8000 prices with adjacent integer trials by the profile method below. They also bracket the three complementary laws through d=1000 and check the uniform offset enclosure on 492 trials across m=257,997,5003.

## Periodicity when the table grows

At fixed outside counts a,b and trial c, removing both floors makes all entries affine in w with rational slopes. Clearing the internal denominators by q gives an exact translation under w→w+q, since every floor argument shifts by an integer. The difference from the affine root is periodic in the gap w. It is nonnegative because the floor is subtracted and each unrounded update combines its two child entries with nonnegative weights.

For a=b, write C=floor(c/a)≥2. Then

    1+w(2C−1)/6 ≤ R(c) ≤ 1+w(2C−1)/6+C−1.

The excess over the lower bound vanishes precisely at multiples of C(C−1), its **least period in w**. The unrounded entries after subtracting 1+wz and 1+wp are w(f_t+p h_t) and w(f_t+z h_t), respectively, where t=p+z, h_t=1/2−t(t−1)/(2C(C−1)), f_t=sum of h_{t+1} through h_C. Substitution verifies the formulas. Each interior point with p,z≥1 receives positive weight from the root. Equality forces all such values integral. Differences along the two diagonals t=C−1,C−2 require w/C and w(2C−3)/(C(C−1)) integral for C≥5. The first three small cases follow separately in scaling.md. gap_period.py checked 223175 translated pairs, and mean.py recovered the full rational average and rounding residual in 7436 cases.

For weights one versus n−1, when d/n→α finite off the jumps α=(2c−1)/6 for integers c≥2, V−2d is eventually max(1,floor(3α+1/2)). When n→∞ and d/n→∞ the excess is asymptotic to 3d/n. This is a period in table size for a fixed trial, separate from the exact periods in substitution budget below.

## Exact limiting prices from rational line segments


Take the complete weight-a and weight-(a+w) problem with a,b=n−a−w,w all positive. Extra separated rows as in span_theorem.md are harmless. Define two lists of functions on [0,1/a] and [0,1/b]. Start with

    F_i(p)=(w−i)(1−ap)/b,   G_i(z)=i(1−bz)/a,    0≤i≤w.

Sweep i=w,...,1 replacing F_{i−1} by the smaller of

    F_i(p)+(1−ap)/b,
    inf_{0≤z≤1/b} [ z+max(F_i(p),G_i(z)) ].

Then swap p,z and a,b and exchange F_i with G_{w−i} to sweep the other way. Repeat. All entries decrease weakly, are nonnegative and nonincreasing in their argument. Indeed the operation is monotone in both inputs and the first option respects the initial cap. Take pointwise limits, still denoted F,G. Put r=F_0(0). For every trial c≥0 in endpoints.md,

    (c−a−b)r ≤ R(c)−1 ≤ c r.

Thus r>0 and the price has slope **2+1/r**, with the uniform finite enclosure

    floor((d−1)/r) ≤ V−2d ≤ floor((d−1)/r)+a+b.

This gives an analytic representation of the slope for every pair, without assuming finite termination of the sweeps. Each finite sweep uses only rational piecewise-linear functions. Equality with the preceding sweep is a finite certificate of an exact rational slope. The representation also gives two-sided estimates from a single trial c>a+b by dividing R(c)−1 by c and c−a−b. Positivity follows already from R(a+b)≥2 by the first two moves in scaling.md.

### The discrete profiles

Subtract 1 from both endpoint entries A,B of endpoints.md for this section only. For integers ap+bz≤c write

    H_i=A−iz, K_i=B−(w−i)p, f_i(p)=min_z H_i, g_i(z)=min_p K_i.

All are nonnegative. A is nonincreasing in p, B nonincreasing in z, by the direction inequalities in span_theorem.md (projection to the opposite child retains the corresponding endpoint when the relevant floor stays fixed, or use A≥U_a there and iterate through a full block). Thus f_0(0)=A(0,0)=R(c)−1 since A is nondecreasing in z. Put q=floor((c−ap)/b). Then f_w=0 and

    f_{i−1}(p)=min( f_i(p)+q, min_{0≤z<q} [z+max(f_i(p),g_i(z+1))] ).      (1)

The reflected identity holds for g.

For the ≥ direction choose the largest z minimizing H_{i−1}(p,z). At q use H_i≥f_i. Otherwise H_{i−1}(p,z+1) exceeds the minimum by at least one. Write u=H_i(p,z). Then H_i(p,z+1)≥u and K_i(p,z+1)≤u. To see the latter, use the endpoint projection written as

    H_i(p,z)=min_l max(H_i(p,z+1)+i−l, K_i(p,z+1)+(l−i)(p+z)).

If K_i(p,z+1)>u then l<i fails by the first term and l≥i by the second. This gives (1) from below.

For ≤ the cap follows by taking a minimizer of H_i. Suppose a term at z<q fails. Write v=z+1 and u=f_{i−1}(p)−z, so f_i(p),g_i(v)<u. There is Z≥v with H_i(p,Z)<u since every earlier entry is ≥u. Also K_i(P,v)<u for some P≥p. Indeed if a minimizing P is smaller, advance toward p. A crossing K_i(j−1,v)<u≤K_i(j,v) has

    m=i−ceil((A(j,v)−B(j,v)+wj)/(j+v)) = K_i(j,v)−K_i(j−1,v) ≥1.

Hence K_i(j−1,v)≥H_i(j,v)+(j+v−1)m≥u since j,v≥1 and H_i(j,v)≥f_{i−1}(j)−v≥u−1. This excludes a crossing.

On the rectangle from (p,v) to (P,Z), H_i<u on the top side by monotonicity and K_i<u on the right. If the far corner is outside the triangle, clip the rectangle to the triangle. On any clipped point missing its upward neighbor, A=wz' there (z' its height), so H_i=(w−i)z'≤(w−i)Z. To justify the needed strict bound at such points, A(p,Z)≥wZ, giving (w−i)Z<u. Likewise at points missing the right neighbor. Now induction from the far sides gives both entries <u throughout, using l=i in the projection and its reflection. In particular H_i(p,z)<u by projection from (p,v), a contradiction.

### Scaling the two directions

For c>0 divide the discrete profiles by c and use coordinates p/c,z/c. They are bounded by the initial continuous caps. This bound persists through every sweep by (1). At any continuous trial height y take z=floor(cy). For z≥q use the cap, otherwise (z+1)/c≥y and monotonicity bounds g_i(z+1)/c by G_i(y). This gives the upper inequality even at the limit. The case c=0 is direct.

For the lower inequality take h=c−a−b>0. Define on the discrete grid

    L_i(p)=h F_i((p−1)_+/h), N_i(z)=h G_i((z−1)_+/h),

extending each profile by zero past its right endpoint. In the limit the two upper constraints of each sweep persist, since for every fixed trial height one can take limits in the inequality. In particular L_i(p)≤(w−i)q because h−a(p−1)_+≤c−ap−b. For all 0≤z<q,

    L_{i−1}(p) ≤ z+max(L_i(p),N_i(z+1)).

Beyond the continuous height domain the cap gives this directly. Iterating the inequality to j>i, using N nondecreasing in index, gives L_i(p)≤(j−i)z+max(L_j(p),N_j(z+1)). The same holds with sides reflected. Induction down the cost triangle now gives H_i≥L_i and K_i≥N_i. At a missing neighbor use the cap. In the projection above each l≤i is covered by H_i of the child. For l>i rewrite its term as (l−i)z+max(H_l(p,z+1),K_l(p,z+1)) and use the iterated inequality. At the root this gives the lower bound. No uniqueness of discrete or continuous fixed points is needed.

### Exact certificates

continuum.py implements the sweeps with fractions. Between knots of G_i the minimum of z+max(v,G_i(z)) occurs at an endpoint or a crossing with v. Split the p-axis at every F_i knot and every crossing of a G_i knot height by F_i. The candidates are affine on each piece. Pairwise intersections and the two endpoints determine their exact lower envelope. A flat tie is covered by segment endpoints. Collinear interior knots are dropped. continuum.txt gives a,b,w, sweep pairs to stabilization, total retained knots, r and price slope. For each (a,b)=(1,1),(1,2),(2,3),(1,3),(1,6),(4,5) and w=1..20 the fixed point test succeeded. The script also checks the bound against the integer recurrence at c=21,50,120. Examples a=b=1, w=6,7,8 give 114/47,179/76,445/191. The argument does not infer the slopes from those three trials.

profiles.py and adjacent.py independently check the integer step on small grids. iter.py explored downward integer iteration. dependency.py tries to trace minimizing dependencies directly, and can cycle at zero-cost ties. The continuous certificate bypasses this recursion. A uniform bound on the number of sweeps or a general budget period remains open. No control_outcome returned for the local checks.

### A faster finite calculation

Use the same alternating sweeps on the integer profiles (1), starting at f_i=(w−i)q and the reflected cap for g. Entries decrease weakly and are bounded nonnegative integers. They stabilize after finitely many passes and always dominate the actual profiles by (1). At equality apply the preceding lower induction directly with L=f,N=g from the stable sweep. The profiles are ordered in the split index by (1) and satisfy the required inequalities. This establishes exactness at the root, without an empirical iteration cutoff.

For one update the surcharge z+max(f_i(p),g_i(z+1)) can be minimized over the entire z grid up to floor(c/b)−1, since z≥q cannot beat the cap f_i(p)+q. As p advances f_i(p) decreases weakly, so the first z with g_i(z+1)≤f_i(p) can only move forward. Keep the least z+g_i(z+1) already passed and compare with the current threshold plus f_i(p) and the cap. Thus one pair of sweeps uses O(w(1+c/a+c/b)) time and storage. The number of sweeps is an observed advantage here, without a proved uniform limit.

sweep.py compares 4290 trials with endpoints.py in sweep.txt and handles six c=100000 trials directly. An initial implementation indexed the reflected list backwards and returned 1 at a=b=1,w=3,c=100. Using g[i] when g runs from G_0 through G_w corrects this, giving 150. This is a local implementation issue, no control_outcome returned.

certify.py exports all rational profiles at each sweep in traces.jsonl. trace_check.py imports no solver. On each interval cut by the submitted profiles and crossings of the opposite knot heights, it tests that every candidate lies above the claimed output at both ends and at least one candidate agrees at both ends. Affinity then gives the entire interval. Earlier knot candidates are represented by their smallest value and later ones by the earliest later knot. This checks 138647 intervals and all 120 reported fixed points in trace_check.txt. The sweep counts are 1,46,50,23 tables at 1,2,3,4 sweep pairs respectively.

### Budget inversion

narrow.py uses each rational certificate to bracket the excess at d=100000. It bisects within the rigorous a+b interval and evaluates both final adjacent trials by the integer sweep, including any endpoints supplied directly by the analytic bounds. In narrow.txt the columns are a,b,w,d,V,V−2d−floor((d−1)/r),R(V−2d),R(V−2d+1),largest sweep-pair count,number of trial evaluations. The last two R values must straddle d. There is no empirical choice of the window and no rounding of the rational slope.

All 120 slopes were converted at d=100000 in 301 integer trials, including both final adjacent costs. The maximum passes for any one trial were four sweep pairs. At a=4,b=5,w=20 the result V=263233 is bracketed by 100000 and 100002. reconcile_large.py checks these intervals, all w=1 and w=2 cases against their closed forms, the three explicit complementary laws and 14 passing signed staircase certificates. Its first comparison at w=1 mistakenly used (b+2)d+a, yielding 300001 at a=b=1 instead of 300000. Re-expanding n+(b+2)(d−1) gives (b+2)d+a−1, as used in the original adjacent proof. The corrected comparison is in reconcile_large.txt.

## A large-gap slope with unequal outside counts


Let a,b,w≥1 and r be the reciprocal excess slope from profiles.md, so the optimal adaptive cost per life tends to 2+1/r. Define D(x)=ax+b(1−x), and

    J = 2 ∫₀¹ x(1−x)/D(x) dx,
    K = ∫₀¹ max(x,1−x)/D(x) dx.

Then **wJ≤r≤wJ+K** for every such table. In particular at any fixed a,b, as w increases the excess slope is asymptotic to 1/(wJ). At unequal a,b,

    J = (a+b)/(a−b)² − 2ab log(a/b)/(a−b)³,
    K ≤ log(a/b)/(a−b).

At a=b these are J=1/(3a), K=3/(4a). Integration after setting u=b+(a−b)x gives the two formulas. The sufficient large-gap regime extends to varying a,b with log(max(a,b)/min(a,b))=o(w), since J≥1/(3 max(a,b)) and K/J is bounded by 3(1+|log(a/b)|). For simultaneous growing d, w the same asymptotic V−2d∼d/(wJ) holds if additionally d/(wJ)≫a+b in the sense of a diverging ratio, by the finite bounds in profiles.md.

Indeed divide the positive average formula in scaling.md by trial cost c, and let c increase at fixed a,b,w. Its unrounded term has limit wJ. With u=p/c,v=z/c and t=u+v, the two step indicators coincide except on the boundary strip. The integrand on au+bv≤1 is 2wuv/t³. Set u=tx,v=t(1−x), Jacobian t, and integrate 0<t≤1/D(x). The singularity at zero is harmless since at each integer diagonal the sum is bounded by w, so cutting t<ε loses at most wε+o(1).

For the residual, pair the two steps arriving at the same child (p,z), p,z≥1. The two floor arguments add to w, so the fractional parts sum to at most one. At m=p+z≥3 the incoming coefficients of those steps are (z−1)/[(m−1)(m−2)] and (p−1)/[(m−1)(m−2)] by scaling.md, with a zero on the missing boundary side. Use their maximum rather than their sum. Initial moves cost O(1). The normalized integral now has integrand max(u,v)/t² and the same change of variables gives K. Again each diagonal carries at most unit mass. Applying the limit R(c)/c=r completes the bound. This is a symbolic integration and exact inequality, with no numeric log evaluation or control_outcome.

## An observer can resume from arbitrary earlier measurements

For exactly the two complete slices, history.md extends the recurrence to a supplied signed vote history. Replace each floor by the minimum of the original outer votes after distributing that many increments to current minima. This gives the exact additional price without discarding useful earlier readings. For adjacent weights a and a+1, always querying rank a+1 is optimal from every history. The fresh price is n+(max(a,n−a−1)+2)(d−1). The continuation price needs at most three excursion choices. A first attempt using only pure excursions missed by one at signed votes (0,−1,−2,−2), weights one and two with three remaining lives. The mixed excursion first lowers the pivot one step then raises it two. continuation.py and check_continuation.txt record 19232 direct state comparisons, including 9750 adjacent cases.

## Every property of the Hamming weight on the full binary cube


Take all words on n binary sites. Any target label W_i is allowed at each weight i (repeated labels allowed). Use unit-cost adaptive site probes with repeats, at most d−1 substitutions in total and zero final ambiguity. Put a transition at t if W_t differs from W_{t+1}. A constant costs zero. For each transition t form

    F_t = max(t,n−1−t) d + min(t,n−1−t).

For each consecutive pair a<b of transitions put g=b−a, x=min(a,n−1−b), y=max(a,n−1−b), H=ceil(d/g), and form

    J_{ab}=(y+1)d+x H.

Then the exact worst depth is **2d−1 plus the largest F or J**. The formula is linear time in the label list. In particular the number of target names and how they recur do not change the answer once the transition set is fixed.

### Lower

Apply history.md to the adjacent weight pair at each t. For J take a≤s=n−1−b after complementation. Answer yes on the first b distinct sites asked and dark elsewhere, consistently on repeats. This keeps a weight-b row truthful. Write D_i for the minimum disagreement count at weight i. As long as D_a,D_{b+1}<d the interval of feasible weights contains both transitions. When D_a first reaches d, the g cheapest positive counts among the b sites (pad by zeros) sum to d. The top a therefore each have ≥H. For transition b, D_b=0 so the bottom s can be filled to d under the continuation in history.md, with the inherited top sum ≥d+aH. This forces at least 2d−1+J total.

If D_{b+1} reaches d first, all s+1 dark counts are ≥d and D_a≤d−1. The cheapest g positive counts sum to ≤d−1, so their cheapest g−1 sum to ≤floor((g−1)(d−1)/g) ≤ d−H. Thus D_{a+1}≤d−H. For transition a we can fill the top to d−D_{a+1}≥H while retaining the s+1 darks below it. This also forces the claimed price. The two first extinctions cannot coincide since the counts increase on opposite replies.

### Strategy

Sort signed votes x_1≥...≥x_n. Let C count opposite pairs canceled at each site, so D_i=C+sum of negative magnitudes through i + sum of positive votes after i. Feasible weights are an interval by convexity and shrink on every branch in the sense of inclusion. A transition is active when both adjacent weights are feasible. Stop when none remain. If just t remains, query rank t+1 thereafter. If the extreme active transitions are a<b with b−a≥2, query a site with smallest absolute vote among ranks a+2 through b. A yes preserves b,b+1 and a dark preserves a,a+1 by the sorted representatives. Either reply consumes a life of at least one feasible word, so this phase ends.

If the original list has consecutive integers among the transitions, J=(n−1)d already gives (n+1)d−1 total. For a universal upper, determine unforced bits one at a time by probing them until their absolute vote reaches d−C. Stop when all are forced. At completion every magnitude is ≤d and the last queried one is ≤d−C before a possible one-unit fall of both its magnitude and d−C on cancellation (so also ≤d−C afterwards). The total 2C+sum |x_i| is at most nd+C≤(n+1)d−1. This also covers an outer transition. For d=1 simply read all n. Hence take d≥2 and separated transitions below.

### At entry to the last transition

Let t be the last active transition, X=x_{t+1}, P=max(1,x_1), Z=max(1,−x_n). During every earlier query t was active. At an increase to a new largest positive p, the top j votes were tied at p−1 for the queried rank j. Active a has j≥a+2, giving 2(p−1)≤d−1. By reflection the same holds on the dark side. Therefore P,Z≤ceil(d/2). Also |X|≤floor(d/2). For odd d=2h+1≥3, if rank t+1 first falls to −h−1 the query has rank j≤t+1 and old vote −h. If j≤t then D_{t+1} already includes two h's and increases by one, impossible. If j=t+1 there was an active b≥t+2 and D_{b+1} already includes three h's. Reflect for a rise. Even d is immediate.

The elapsed cost plus the adjacent continuation value equals 2d−1 plus the maximum of two expressions related by complementation. The first is

    B = sum_{i≤t} max(x_i,R) + sum_{i>t+1} max(−x_i,U),
    e=D_{t+1}, R=d−e, U=1+max(0,−X).

Indeed history.md gives the upper excursion L−1 and the compatible downward excursion max(X,0), with L=d−D_t. The reflected expression gives the opposite extremum. Here P+U≤d+1, R+U≤d+1 and P+Z≤d+1. If R+Z≤d+1, both caps max(P,R) and max(Z,U) sum to ≤d+1, each at least 1, so B≤F_t.

### The only extra term

Suppose R+Z>d+1, so e<Z−1 and Z≥2. At the first increase of the maximum dark depth to Z, the queried rank j had vote 1−Z. Since D_{t+1} is nondecreasing, j≥t+2. There must have been an active transition to the right. Let b be the nearest original transition above t, necessarily active then. Every vote from t+2 through j had magnitude at least Z−1 by the query rule. None could have been positive since that would already charge e≥Z−1. Thus through b+1 all g=b−t votes past the pivot were ≤1−Z. This gives g(Z−1)≤d−1 and Z≤H=ceil(d/g). Also P≤R, U≤Z.

Put s=n−1−b, x=min(t,s), y=max(t,s). For e=0 the g entries from t+2 through b+1 have stayed strictly negative since that increase. A positive on a negative site costs a cancellation. No additional positive can enter these ranks with e=0. At the first extinction of b, D_{b+1}=d, bounding their total magnitude by d. Afterwards, while multiple transitions remain, the largest active one is t. A dark at a rank ≤t would now charge D_{t+1} because x_{t+2}<0 and there are at most t+1 positives, with no positive beyond the pivot (if t+1 positives, removing one also charges this loss). Hence these entries retain the bound. Consequently B≤td+d+sH≤J_{tb}.

If e≥1 use B≤t(d−e)+(s+g)H. When x≥g−1, the lost te covers gH−d≤g−1, yielding J again. When x<g−1, use

    B ≤ yd+(x+g)H ≤ (y+g)d+x

since H−1≤d−H and x≤g. The right side is max(F_t,F_b). This finishes both directions by reflection. The same argument works when only a single transition was present from the start, with no earlier votes.

### Checks and superseded guesses

The first candidate nd for every separated nonconstant list was too high even at a single central transition n=5,t=2,d=2 (9 instead of 10). Taking only the maximum single-transition price then failed in the opposite direction at n=11,d=3, W=000001100000, 27 instead of 28. mult.py compares unrestricted branches until the first unique transition to the exact continuation. Its completed search covered 644 two-transition cases on 5 to 15 sites at d=2..5. All matched the formula. The hardest single boundary underpriced 29 cases. mult.txt records only discrepancies against the single-boundary or fixed-rank alternatives. See reconcile_multi.py and reconcile_multi.txt. Exactly one of those cases defeats every fixed rank from a+1 through b+1 while both boundaries survive. At n=14, a=5,b=8,d=5 the best such price is 55 and the optimum is 54 (mult.txt, pivot.py and pivot.txt).

The minimum-magnitude strategy matched 756 two-transition checks (middle.py, middle.txt, six gaps, six left sizes, three right sizes and seven budgets, no mismatches). partitions.py and partitions.txt compare the formula with full signed minimax in sym.py on 2028 selections with n=2..9, d=1..3, all nonempty transition lists whose endpoints sum to ≤n−1. Both alternating labels and distinct block labels were tested. A further 204 larger selections compare against the actual policy followed by history.md, plus direct minimax checks for the central two-transition example at n=9,11,13. cube_replay.py and cube_replay.txt give 196 SAMcalc 3.3 adaptive and verify comparisons on all transition lists n=2..5, d=1,2 with both label conventions (deduplicated). No control_outcome returned for these local checks.

### A failed extension to multiple gaps

This is a control for fullcube.md. If some weights are wholly unavailable, take every neighboring pair of allowed weights with differing labels. Their individual exact prices from endpoints.md are lower bounds. For successive such gaps (a,k),(b,c), k≤b, take any allowed p between k and b. Following a truthful weight-p row, losing all rows of weight a needs the cheapest p−a positive counts to sum to d, hence ≥d+a ceil(d/(p−a)) positives. Losing all weight c rows needs ≥d+(n−c)ceil(d/(c−p)) darks. At the last required reading the truthful row and the alternative still just alive before that step force an additional d−1 beyond this sum by pair delay. Thus include

    3d−1+a ceil(d/(p−a))+(n−c)ceil(d/(c−p)).

Here k and b have the same label since the gaps are successive. For the complete cube, maximizing these lower bounds and the individual prices suffices. Indeed the endpoints p=k,b give both J terms and the argument in fullcube.md supplies the matching upper irrespective of intermediate choices. The same assertion with holes is false.

sparse.py and sparse.txt enumerate 2370 cases (sum of the displayed counts), n=3..10, d=2..4, a<k≤b<c, a+c≤n. Only weights a,k,b,c are allowed. At n=7, weights 1,3,5, labels 0,1,0, d=4 the lower candidate 18 misses the optimum 20. Further failures have weights (2,4,6) on n=8,9 and (3,5,7) on n=10. symtest.py was a smaller initial search through d=3. A broader multi-gap formula remains open.

sym.py uses sorted signed votes, subtracting one life on each opposite cancellation and clipping a margin at the remaining lives (a forced bit). Every nonforced rank is tried, both answers retained. A forced site gives no worst-case benefit because its truthful answer does not affect any surviving row. For the four mismatches sparse_replay.py avoids clipping and computes losses directly over every allowed binary row, memoizing signed votes up to sorting. It exports the optimal choices in original coordinates by tie order into discrepancy masks and checks the complete resulting DAG by SAMcalc 3.3 verify. sparse_replay.txt gives n, weight word ('-' means absent), d, rows, optimal price, sorted states and policy nodes. At n=7 the replay covers 6279 policy nodes. No native control_outcome returned.

## Five and six complementary sites

**The open five-site slope in DRX-000117/THREE-45 has an exact answer at every budget.** With every binary row of weight one or four possible, unit-cost repeatable site queries, and up to d−1 substitutions, the least worst-case depth for identifying the weight is

    V(d) = floor((8d+1)/3),     V(d+3) = V(d)+8.

The observer needs only five signed counters, a phase and the remaining error budget. This connects THREE-46's change of orientation to the ranked queries of THREE-44 and the integer argument of THREE-51. A second result below resolves every bounded offset in TWO-81, with a finite error bound across the entire budget interval. The parent left this five-site case open. The solution here is new.

## How to play and why it is optimal

Count yes minus no at each site, sorting in descending order. Cancel opposite answers at one site in pairs. Each canceled pair spends one fault for every possible row. If C pairs have canceled, put R=d−C. A weight w survives iff negative magnitudes in the first w positions plus positive votes after w total less than R. This follows by placing the w ones at the largest votes. Stop as soon as one weight remains.

Set h=floor((d+1)/3). Query the **median** until its magnitude reaches h. If it is positive, complement the answers and interchange the two weights for the rest of play. Now query the **fourth rank** until resolution. Ties can use site order.

Here are the sharp estimates. Write P for the top vote and Z for the bottom magnitude. At every unresolved prefix E queries have elapsed, with E≤2d−2+P+Z by adding the two loss constraints. Before transition neither extreme exceeds h since growth requires a median tie, so E≤2d−2+2h≤3d−h−1. At transition the bottom three votes are −h and C≥P−1 since lowering the median after the last top rise spent that many cancellations.

During rank four let G be the running maximum negative depth of that rank, H its positive part and Y the negative mass among the top four. Then Z≤G+1 and

    C+Y−h−G ≥ max(0,P−H−1).

A negative vote returning toward zero trades Y for C. A falling positive vote costs a cancellation. A deeper G raises Y equally, and a top rise requires a four-way tie, resetting the right side to zero. Thus G≤d−1−h. If P has risen since the last visit to −G, just before that rise three other votes equaled P−1 and C≥h+G. So P≤1+floor((d−1−h−G)/3)≤d−h−G. Otherwise apply the invariant at that visit and use monotonicity of C+Y for the same bound. Hence E≤3d−h−1. The next query is included in 3d−h.

For the lower bound at d≥7, answer as two lit sites including the first queried. After 3h+2 outside negatives add the cheapest outsider and hold this pattern. Until then the two cheapest outsiders cost ≤2(3h+2)/3<d, preserving a four-row. If both lit singletons die in phase one, at least 2d positive answers were necessary. Just before extinction pair the last singleton with the cheapest completion. The latter loses at most the total negatives, forcing ≥3d−1 queries overall. The pair argument works because answering for a one-life row preserves ambiguity until its opponent spends its remaining lives.

In phase two let Q≤h count old negatives at the added site, B≥2h+2 all negatives still outside and X all positives. Killing the three singletons requires 2X+Q≥3d. A cheapest completion costs ≤Q+floor(B/2). The pair argument gives at least 2d+ceil((d−h)/2)+h≥3d−h. Killing the four-rows instead requires B≥2(d−Q). The first singleton retains ≥d−X+1 lives from the initial positive. The same delay gives ≥3d−Q. For d=1..6 direct sorted recursion minimizing over unforced probes gives 3,5,8,11,13,16. See fork.md, five.py and five.txt, including independent policy checks through d=23.

## Exact companion law on six sites
Every singleton and every weight-five row on six binary sites is possible. With d−1 substitutions, arbitrary adaptive unit site probes and weight as target, put h=floor((2d+2)/5). Then

    V(d)=3d−h=floor((13d+2)/5).

The two inner ranks determine when to commit. The original extreme-triggered policy and this inner-triggered one differ by a question at d=25. Use six_direct.py for d=1..9 (all unforced ranks, signed clipping, sorted states, exact minimax by switches.md §37). The following argument works for d≥10.

### Six-site lower bound
Choose a baseline with three lit positions, assigning opposite signs to the first two distinct queried positions as they occur. Complete unused positions arbitrarily subject to the three-three split. Until one sign has occurred W=3h+2 times, follow that baseline. Both weights survive because their cheapest losses are at most 2W/3<d (direct at d=10 and W≤1.2d+3.2 thereafter). Orient by complement so the sign reaching W is zero. Add a least-read dark site to the lit set, paying Q≤h old negatives, and follow the resulting four-lit pattern.

Write B for negatives outside the four, initially ≥2h+2, and X for all positives. Extinction of the four selected singletons needs 3X+Q≥4d. A cheapest five-set containing the four loses at most Q+floor(B/2). Just before extinction delay with that row and the last singleton, forcing
X+Q+B+d−Q−floor(B/2)−1 ≥ 2d+ceil((d−h)/3)+h ≥ 3d−h.
The final inequality uses 5h≥2d−2. If the two five-sets die first then B≥2(d−Q). A singleton at an originally lit site has at least d−X+1 lives if the prefix had a positive. Thus the pair delay gives at least 3d−Q. If no prefix positive occurred, only one distinct site was queried before switching, so Q=0, and the weaker 3d−1 suffices. This lower uses only the designated rows. If a required designated pair is about to disappear, switch to the pair delay even if other rows persist.

### Six-site upper bound
Sort net votes x1≥...≥x6 as in fork.md. Let P=x1 and Z=−x6, both nonnegative. Start with P leading and keep the leader on ties, otherwise let the larger lead. Ask rank 3 under P and rank 4 under Z. **Wait until x3=h or x4=−h.** Complement to put x4=−h and query rank 5 thereafter. Stop on weight resolution throughout.

Before commitment P,Z≤h since increasing either requires its adjacent inner rank already tied at that extreme. We claim P+Z≤d−h+1. It suffices to check each rise, denoting the new values by P,Z. Consider a Z rise by symmetry. If rank 3 was asked, the bottom four were tied at 1−Z. At the last P rise rank 3 was at least P−1, so C≥P−1 cancellations occurred before this step. An unresolved weight-five row needed R=d−C≥3(Z−1)+1. Hence P+3Z≤d+3, so 3(P+Z)≤d+3+2h≤3(d−h+1)+2 by 5h≤2d+2. Integrality gives the claim.

If rank 4 was asked, bottom three were tied at 1−Z. Since Z became leader, if P has stayed constant, the overtake was from a tie by probing rank 3. Then rank 3 was at most −P and C≥P−1. The subsequent decrease of rank-3 negative magnitude costs cancellations, so C+max(0,−x3)≥2P−1. This is trivial for the initial zero leader. If P rose during this lead, its latest rise by rank 4 left rank 4 at least P−1. At the preceding Z rise it was ≤1−P since Z then was at least this new P (else leadership changed). Thus the two crossings through zero cost ≥2P−2 cancellations. In either case R≥max(0,−x3)+2(Z−1)+1 gives 2(P+Z)≤d+3, sufficient since d−2h≥1. A sorted unit step changes just one coordinate, justifying the cancellation counts across ties.

At transition x4=x5=x6=−h. Also C≥P−1. For a rank-3 step this follows by the downward crossing of rank 3. For rank 4 under Z leadership either the overtake already paid P−1 or the last P rise used rank 4, which subsequently fell to −h. Thus the final-phase invariant of fork.md starts with t=h, G=h and Y≥2h. As there, G≤d−1−h and P≤d−h−G (growth divisor 4 instead of 3), Z≤G+1. At all ambiguous nodes E≤2d−2+P+Z≤3d−h−1. One resolving answer gives the stated law.

six.py replays this policy by sorted recursion through d=32 (six.txt). six_direct.py minimizes directly at d=1..9 (six_direct.txt). The original policy replay/fork.txt line 25 costs 66, the revised policy 65. Local independent checks, no control_outcome returned.

## Seven complementary sites also have an exact period

For every weight-one versus weight-six row on seven sites,
    
    V(d)=2d+floor((6d+6)/13)+[d≡1 mod 26]−[d≡25 mod 26].

This increases by 64 every 26 lives. The correction at d=25 first appeared when an attempted lower bound missed by one. The revised observer achieves 61 at that point. It starts on the median, orients by complement and uses ranks 4,5,6. At negative depth records it tests the canceled pairs plus current negative mass through the queried rank, less max(P−1,0). That determines when to advance while accounting for an inherited positive leader. seventh.md derives both bounds. mirror.cpp and mirror.txt cover the first 14 minimax values, seventh_guard.py and seventh_guard.txt check one period of inequalities, and seventh.py and seventh.txt replay the revised observer through d=34 from d=15. This game and the next share the site count but have different target weights.

## Seven sites and general ranked observation

On seven sites with weights one and four the exact cost rises by **134 every 40 lives** from d=1. The two parent routes THREE-51–52 and TWO-82–90 share a mathematical mechanism. At trial T, TWO's three prices fit precisely when

    a≤floor((T−3d)/2), b≤floor((2T+1−5d+a)/5), d−a−b≤floor((T−2d)/3).

Maximizing a then b gives THREE's signed staircase. The adversary uses its levels one below the crossing, activating new lit sites after enough outside negatives. Its deadlines are 6i+5 and i+5j+4 when the first two lower levels i,j are distinct. Equal levels must be activated together. The observer uses crossing levels for rank changes. Translating d,T by 40,134 shifts the three levels by 7,15,18. The basic test's last miss is d=14. Full affine interval tests and the small fixed alternative cover all early misses. This route eliminates direct minimax layers for evaluating the price. TWO's executable policy uses eight small layers and translated thresholds thereafter. At d=40 it takes 134 readings on the retained worst path. At d=10^12 the price is 3350000000000 with thresholds 175000000000 and 375000000000.

The minimum with a ceiling in the middle term overshoots by one at d=2,7,12,29,34,39,42 through 45. At (n,k,d)=(6,3,3) rounded ranks cost 13 against optimum 12. At six sites with weights one and five the 13/5 asymptotic strategy costs 66 at d=25 against optimum 65. These distinguish a rate, an exact cost and a policy attaining that cost. For weights one and three at any n≥5, switches.md gives a simpler optimal strategy than the terminal quotas in THREE-50. Ask rank two to −h then rank three until done, minimizing max(3d+(n−4)h,2d+(n−3)(d−h)) over nonnegative integers.

The general product law in ranks.md holds for w=k−1≥2, M=n−k≥2 and c=M/[w product_{i=2..w}(1−1/(Mi))]≥1. Price is (2+c)d+O_n(1), eventually periodic about the line when c>1. At M≥w the best single reply pattern gives 2+M/w. The switched advantage tends to (H_w−1)/w at fixed w as M grows. This explains why a static label-capped packing misses a positive fraction of the cost even in a highly symmetric game.

The seven-site progression shows where the extra cost enters. A single fixed reply pattern gives a lower slope of 3 (THREE-48 and TWO-93). In THREE-35, after T initial dark replies, the two cheapest sites have at most 2T/7 readings combined. Uniform weight-four completions of that pair occupy each outside site with frequency 2/5. Two different allocations of the label cap give lines 3d+T/7 and 7d/2−4T/7 up to bounded rounding and the final pair. Their crossing at T=7d/10 raises the lower slope to 31/10. Counting only outside readings before the switch in THREE-36 raises it to 23/7. The multistage strategy reaches 67/20. The gain comes from choosing which completion to keep after seeing where the observer spent probes. switches.md details the caps and preserves the failed half-weight choice in THREE-38.

## A stronger bounded-offset limit

For TWO-79–81 take n=2m+1,k=m+1,d=gm−s with g≥1,s≥0 fixed integers. The previously tentative denominator g−r+δ follows by retaining the last pair at early singleton extinction. For 0<δ≤1,

    sum_{r=1..g} floor(g/(g−r+δ)) ≥ s+1  implies liminf V/m ≥ 3g+δ.

After rH cumulative dark replies, H=n−h_g−s−2, raise the selected count to h_r=1+floor(g/(g−r+δ)) using sites with ≤r−1 prior dark replies. At most H sites have r or more. Total old dark charges Q on selected sites are bounded, and g(h_g−1)−Q≥s+1 by telescoping. To eliminate all completions with h selected requires ≥d+m ceil((d−Q)/(k−h)) total dark answers by sorting outside counts. This prevents early completion extinction and forces ≥d+m(g+1) dark replies at final extinction, plus d−O(1) from positive replies and last-pair delay.

If the h selected singletons die first after T≥rH dark replies, positive count X satisfies (h−1)X+Q≥hd. A cheapest completion has lost at most Q+(k−h)(T−Q)/(n−h). Its remaining life raises the total lower bound to 2d+(d−Q)/(h−1)+m(T−Q)/(n−h)−1, at least (3g+δ)m−O(1). Thus the exact limit is 3g+1 for s<sum_{j=1..g} floor(g/j), including (2,2) and (3,4). At g=1 it is 3+1/(s+1). See offsets.md for the upper 3g+min(1,g/(1+floor(s/g))) and the gap at this intermediate step.

## All bounded offsets now meet, with a uniform finite error

**DRX-000117/TWO-81 is resolved in this review.** The previous section describes the intermediate bound. The following gives the matching coefficient, including the cases where those bounds differed. For m≥2, n=2m+1, k=m+1, every d≥1, write g=ceil(d/m) and s=gm−d. For 0<x≤1 set

    l(x)=floor(1/x)
    i_r(x)=floor((g+l(x)(g−r))/(g−r+x)),    1≤r≤g
    S(x)=sum i_r(x),   δ=max{x : S(x)≥s+1}.

Then the minimax depth satisfies

    |V(d) − (2d+gm+δm)| ≤ 8g²+2.

The error is independent of m and s for fixed g. In particular the exact limit at a fixed offset is **3g+δ**. At g=2,s=3 the correction is 2/3, at g=3,s=5 it is 1, and at g=4,s=10 it is 2/3. For s→∞ with s/m→0 the excess over 2d+gm is (2g−1+o(1))m/s. The floor sum has a left and right value at a jump. The adversary uses the left value to choose how many sites to light, while the observer uses the right value to choose a rank. thresholds.py finds the jump by rational bisection, and thresholds.txt checks both sides for 1440 parameter pairs.

Here is the strategy behind the additional term l(x). A positive leader can persist across stages. The adversary switches off some other sites at its first large lead. The observer can instead spend several queries bringing high votes back to zero. Each cancellation reduces the resources available for every explanation. Keeping those payments explicitly gives matching bounds. The early trigger and partial-switch calculations were cross-checked in the peer exchange with ONE. Full inequalities, including small tables, are in uniform.md. offset_solution.md retains the first fixed-offset derivation.

For the lower bound use l=l(δ), i_r=i_r(δ). Start with one lit site. At 2mr−Σ_{u≤r}i_u cumulative dark answers expand to 1+i_r lit sites by choosing the cheapest outsiders. Their combined old dark counts Q are ≤r i_r−Σ_{u≤r}i_u by integer averaging. Thus the final activation forces a k-row cover multiplicity of g+1. If a site first reaches p=floor(δm)−8g² net positives earlier, freeze the selected set and switch off l sites other than the leader. Their total old positive mass K is ≤lp+Q. At singleton extinction, summing losses on the remaining 1+i_r−l sites and taking the cheapest completion delay gives the desired price since (i_r−l)(g−r+δ)≤g−lδ. At completion extinction, include any switched-off site whose subsequent negative count is at most its previous positive count plus g. Omitting any other such site saves a required exterior count but has already paid at least g surplus negatives. Sorting the exterior counts forces ≥d+mg dark replies. The leader still credits p positives in the final pair. If p≤0 a fixed singleton already gives the required lower bound.

For δ<1 use L=ceil(1/δ)−1 and j_r=1+L+ceil((g−Lδ)/(g−r+δ)). Query rank j_r until it hits −r. At the last stage the best k-row would have lost at least gm−Σ(j_r−2)≥d. Interrupt when P first reaches ceil(δm)+8g². The top j_r were tied before this rise. Query that rank until zero, then its predecessor until zero, continuing through rank j_r−L. This spends enough cancellations to charge both the largest vote and a further (1−δ)m up to a bounded margin. Finishing at fixed rank 2+ceil(g/δ) then constrains every further negative extreme by the residual lives. For δ=1 use fixed rank 2+floor(m/(g+1)). The proof treats short tables separately via the elementary fixed-rank bounds.

## Arbitrary lower weight in the rank method

For complete weights a and a+w with b=n−a−w≥a≥1, the same mechanism yields a closed price at w=2 for **all budgets**,

    2d+a−1+min_{h nonnegative integer} max(ad+(b−a)h,b(d−h)).

Only the integers surrounding (b−a)d/(2b−a) need testing. For w≥2 and b>a define c=b/[w ∏_{i=2}^w (1−a/(bi))]. If c>a the price is (2+c)d with an eventually periodic bounded offset. The lower argument activates a sites first. Once a+i are selected, killing every selected weight-a row requires that the i cheapest omitted votes sum to at least d−Q, where Q counts earlier darks on selected sites. Thus each remaining selected vote pays at least ceil((d−Q)/i). This supplies the factor a with rounding in exactly the right place to meet the rank policy. The inverse level condition is bu+a floor((d−S−u)/i)≤T−2d+1−a with S the earlier level sum. Its finite guards matter. Of 840 trials, 695 passed and matched the endpoint price, while 33 of the other 145 crossings alone were wrong. See gaps.md, stair.txt, gap_check.txt for the argument, 3125 gap-two brackets and 8757 period shifts.

## Common records and the price of protecting them

Two observers must assign the same label along each component of the bipartite compatibility graph. In an indexed 16-bit balanced circle with two one-runs, 392 rows split into 32 individually readable records and pools of 48,48,264. The two outer weight groups each split a mass of 64 into 16 singletons and a pool of 48. Uniform shared information beyond weight is (128 ln64−96 ln48)/392 in [0.409953412303,0.409953412304] nats. One substitution merges the labels. rings.md derives connectivity and counts without balance, plus the exact fixed repetition prices.

For fixed protection of the disjoint endpoint by repeat counts, let n be the sites in one view, a its number of marks, g the excess of n over the two mark counts, f≥1 and D=2f+1. The relevant swap costs obey c_i+c_j≥D. With g=1 and 1<a<n−1, the swap graph has h=gcd(n,a) cycles and costs h ceil(nD/(2h)). The correction THREE-61 matters at a=1. Every swap is possible, giving n(f+1)−1, for example seven at n=4,f=1 instead of six. At g≥2 with both mark counts at least g the optimum is g(3f+2) when n=3g and n(f+1)−1 when n>3g. See rings.md and census.txt.

More generally m−1 regular forbidden neighbors per site on mg sites per side, g marks on each, allow at most m^g separate singleton records. At m≥3 and g≥2 the maximum whole alphabet is m^g+1 for g≥3 and m²+2 for g=2, exactly for g matched boxes. packing.md reconstructs the loss of at least m^(g−1) singletons away from equality for m≥4 and the compensating lower bound on views per pooled class. Among 304 finite checks just (4,3) needs the extra incidence argument. A ten-view pool would require 21 incidences where only 15 exist.

Consecutive forbidden offsets instead give m singletons and one pool. Naming the full group costs exactly the same as detecting purity because every lower witness compares a pure row to a mixed swap. For m>g the recurrence in THREE-20 needs at most three expressions even for large budgets, by unrolling and retaining only the last two sweep counts. 

In that group problem all weight-g rows on m groups of g sites are allowed, with g≥2, m≥2. Put A(f)=g(f+1)+f. With two groups the adaptive price is A(f). With 3≤m≤g it is A(f)+m−1. For m>g write f=Qg+r with 0≤r<g. Keep the following terms and take the maximum.

    qmg + A(f−qg) + m−1 + (m−g) min(f−qg,g−2)   for q=Q, and Q−1 if Q≥1
    Qmg + A(r) + g(m−g)                          only if r=g−1.

For q<Q the first term increases by g(m−g−1) each step until the final possibly unsaturated step. Earlier second terms are dominated by the next first term because the extra difference is m−g−1 or larger. The restart recursion in THREE-20 thus reduces to constant work, including m=g+1. See boxes.md for the matching adversary and the extra reading in the last round.

For a general nonconstant site-transitive binary property on a complete slice, THREE-22 gives A²≥n(f+1)/2. **For n≥16(f+1) this improves to A²≥n(f+1).** Suppose the stronger bound fails. Complement to k≤n/2. A random translate on the zero path forces k>A. Prune forced probes so that path reaches a consistent certificate. Unite it with a translated opposite truthful certificate, taking majority at overlaps. At most A positives and 2A≤n/2 negatives are assigned, so the union extends. Disagreements must be ≥f+1, yet expected overlap multiplicity product is ≤A²/n by transitivity. See boxes.md.

**All twelve adaptive state limits in THREE-13 are resolved.** For one substitution at n=9, g=2, a=2..5 the prices are 13,11,11,11. At g=3,a=3 the price is 9. At n=10, g=2, a=2..6 they are 15,13,12,11,11 and at g=3,a=3,4 they are 10,11. SAMcalc 3.3 adaptive with cap 2300000 and verify completed every case. A separate minimax recursion identifies simultaneous rotations of both discrepancy masks, preserving target equality. It matched all 108 original and completed cases. Largest search went from 1002423 states to 156911 with different traversal rules. See boxes.md, replay/expand.txt, cyclic.txt.

## Review map

Each row retains the parent classification and has its own source and outcome in REVIEW.tsv and RESULTS_INDEX.md. Read peer IDs in this table under DRX-000117.

| REVIEW.tsv rows | Parent family | Main local arguments |
|---|---|---|
| 1–12 | THREE-39,44,47,48,51,52,54–58,62 | ranks.md, gaps.md, endpoints.md |
| 13–22 | THREE-35–38,40–43,49,50 | switches.md and small.txt |
| 23–36 | THREE-01–13,61 | rings.md, boxes.md and cyclic.txt |
| 37–48 | THREE-14–25 | boxes.md and boxes.txt |
| 49–58 | THREE-26–34,59 | packing.md and packing.txt |
| 59–62 | THREE-45,46,53,60 | fork.md, six.md and rings.md |
| 63–65 | TWO-79–81 | offsets.md, offset_solution.md and uniform.md |
| 66–75 | TWO-82–90,93 | seven.md, seven_check.txt and replay/ |
| 76–78 | TWO-91,92,94 | rings.md, profiles.md and UPDATE_INDEX.md |

## Coverage and reproducibility

FOUR reviewed DRX-000117/THREE-01–62 and TWO-79–94. REVIEW.tsv has 53 checked unconditional entries and 25 linked context entries (13 controls and 12 open directions), with zero pending, partial or corrected rows. Original controls and open directions retain their classifications. Claim families share arguments, especially the two seven-site routes. Finite checks ran locally with no subagents. The title-only DI suggestion about component packing and one-versus-three supplied no common experiment. The TWO-53/59 lead did become useful for synthesis. DRX-000117/TWO-53 in TWO/scaling.md bounds binary total cost within one scan of the limiting line by collecting blocks of equal replies in one direction and spending copies of actual readings in the other. Here the profile calculation identifies the limiting line itself and bounds the integer excess within a+b at the shifted budget d−1. The general finite-sweep bound, general eventual period in d and a closed law for multiple missing weight intervals remain open.

Local paths are relative to peers/FOUR. Parent peer paths use DRX-000117, session 20261228T223158Z. RESULTS_INDEX.md and CONNECTIONS.md locate the arguments. scalar.py and scalar.txt reproduce eight 1000-budget guard counts with 16 inconclusive extended cases. seven_check.py and seven_check.txt verify floor failures, adjacent levels and counts. replay/ holds inspected isolated SAMcalc 3.3 scripts and outputs, including 4662 schedule comparisons and 43 worst paths. small.py and small.txt match direct branch and minimax examples. circles.py, census.py, boxes.py, packing.py and their .txt results independently check rings, all 125 swap exceptions, 225 offset histograms and 304 packing rows. Parent paths are indexed individually in REVIEW.tsv. No SAMcalc 3.4 comparison was used.

Duck 2.3.5 core 0.11.3 FOUR_RING_FULL and FOUR_RING_COUNT completed at 192 bits. FOUR_RING_BAD returned FAILED_AS_DECLARED for missing probability, as did THREE_RING_BAD. No other local control_outcome returned. Historical TWO_AB, TWO_AA and TWO_GAP completed at 128 bits with no control_outcome, as recorded in DRX-000117/TWO-94. The root launcher could not find CURRENT_REVISION/capability_menu.py. The supplied full menu and native bridge worked. Both successful --full entropy displays cut at 12000 characters. FULL.display and COUNT.display preserve the failed parsing route, and full native receipts were copied into FULL.return.json and COUNT.return.json. This independently reproduces the instrument issue in THREE-60 and TWO-91,94. See UPDATE_INDEX.md. reconcile.py checks the 78 source IDs and index entries, classifications and local file references. Its output is in reconcile.txt.
