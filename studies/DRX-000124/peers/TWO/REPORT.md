# TWO · Make the price of observation executable

**Recommended first release** — add a compact continuation price for independent sensors, then a verifier that distinguishes persistent worker faults from isolated substitutions. The former removes a product-sized search. The latter changes the answer even on three workers. Both can reuse the existing strategy and certificate interface. Proposed API names below are design suggestions.

**Why start here.** In a seeded 360-case test, the current generic solver reached its default state limit on 67 cases. A sort and prefix scan priced all 67, and raising the search cap independently confirmed 41 of them. The same arithmetic can return all optimal next moves. Separate comparisons matched 235,935 forced-query prices and 161,373 opening-batch quotes. With persistent faults, changing how workers may respond changes the three-worker example from six calls to seven, and removing feedback raises it to nine.

| Delivery order | User question | Implementation |
|---|---|---|
| 1 | What should I ask next, and what will waiting for feedback cost? | ProductPlan price, all optimal choices and mandatory batch quote. Supporting checks follow section 6. |
| 2 | How many calls or synchronized steps are necessary? | Separate worker and chain scheduling models in sections 2–3. |
| 3 | How large will the search be? | GLn orbit estimate and reversible state reduction in section 5 and the cache example. |
| 4 | Which interventions, precision requests or feedback signals are worth buying? | Stateful receiver and specialized query models in sections 4 and 6. |

Baseline inspected in `samcalc41/SAMcalc/samcalc_v4_1.py` (4.1.0). `ObservationPlan._plan36` caches tuples of source masks by fault count, loops over fixed sensor columns and minimizes worst total integer cost. Keep that exact finite solver as an oracle. `Strategy`, `PriceCertificate`, `SafetyPolicy`, `ProjectionRank` and `CyclePhase` already cover substantial parts of this territory. References below identify sections in GEN7/Run_N/DUCK_REPORT_*.md and files relative to each run's duck_run_*/peers. The Run 124 menu supplied with the reading was used for orientation. The root capabilities launcher lacked CURRENT_REVISION/capability_menu.py. The version comparison below directly exercises the requested SAMcalc source.

## 1. Continue a product observation from vote counts

Run 120 ONE-004 gives a closed price after contradictory histories. Add `ProductPlan(alphabets,costs).remaining(votes,b)` for full reconstruction with independent unrestricted symbols, unit substitutions, repeatable individual coordinate reads and positive integer costs. Store only each column's vote histogram. Subtract total votes minus plurality count in each column from b to get r. Reject r<0. Include unseen symbols at count zero when finding the plurality gap g to second place. Remove columns with g>r. Sort survivors by decreasing cost c. With z=[g=0], h=r+1−g return zero for no survivors, otherwise

    sum(c_j z_j) + max_k {r c_k + sum_{j<=k} c_j (h_j-z_j)}.

Return the maximizing prefix and original coordinate IDs for inspection. This needs one sort and one scan after tallying. Keep constrained products and partial targets on their own solvers. Run 122 THREE-019 supplies a second use through its chosen-pair reduction. With Q=n(n−1)/2 pair probes and f wrong whole replies the fresh adaptive price is (f+1)Q+f against fixed (2f+1)Q. For n=4,f=2 expect 20 and 30. Count a corrupted reply once even if several fields change.

## 2. Price verification under a declared worker model

Run 121 ONE-023–027 motivates `WorkerPlan(P,persistent=f,transient=e)`. Carry all feasible excluded worker sets across blocks. Within a block track each proposed label's disagreement count outside each set, including a possible unseen label. After resolution retain residual transient budgets by exclusion set. Keep worker identities even after a correct reply. A faulty worker may change answers at any time.

| Three workers, one persistent fault | e=1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Fixed inversion table, adaptive reads |6|9|12|15|
| Arbitrary persistent behavior, adaptive reads |7|11|15|19|
| Arbitrary persistent behavior, fixed allocation |9|15|21|27|

I reproduced row one in 4.1.0 using the Run 121 ONE/worker_cat.py construction. All four round trips returned True. Rows two and three come from ONE-023, workers.py/log and the accompanying formulas. Replay row one with Python 3.12 and samcalc41/SAMcalc on PYTHONPATH.

~~~python
import samcalc_v4_1 as s
from itertools import product
rows=[x for x in product(range(2),repeat=3) if 0<sum(x)<3]
t=s.ObservationPlan(rows,[sum(x)>1 for x in rows])
for e in range(1,5):
    q=t.certify(e,max_states=40000)
    print(s.__version__,e,q.cost,s.PriceCertificate.loads(q.dumps()).verify())
~~~

For binary fixed allocation and P>2f use 2e+1+2f ceil((2e+1)/(P−2f)). Return an indistinguishability witness for P≤2f. At P=2f+1 adaptive single-block cost is 2f(e+1)+2e+1. Keep the model tag in every serialized plan.

## 3. Expose work and parallel latency as separate objectives

For a chain of n transitions with b transient faulty calls, implement Run 121 ONE-016–017 as a scheduling primitive independent of the arithmetic callback. In synchronized waves P workers repeat the same block until r+1 agree, r the residual budget. For a committed block length L maximize over d=0..r the quantity L ceil((r+1+d)/P) plus suffix latency at r−d. With free synchronization and unrestricted committed cuts write b=qP+t. The optimal latency for n≥1 is (q+1)n+q+min(n,floor(log2(P/(P−t)))). Report step units separately from elapsed time, checkpoints and setup. Use ONE/parallel_model.py and its 90,024 latency checks as a regression source. For constrained cuts retain the recurrence.

## 4. Add a stateful receiver planner with separate resource caps

Run 123, “The running receiver can identify 256 tiles with three adaptive contacts and two signs”, supplies the acceptance suite. Expose a transition callback that returns an output and successor state for each possible source and chosen copy. Permit a fresh start, continuation of any retained copy and a read of an original sign. Include copy progress, live candidates and remaining resource caps in the search key. Optimize maximum signs first and then maximum contacts under that cap. Count a zero-turn step. With free starts among the 32 settings and no added prerotation, reproduce the following minima.

| Output | Signs | Fixed contacts | Adaptive contacts |
|---|---:|---:|---:|
| Action and trit |2|4|3|
| Action alone |3|4|3|
| Trit alone |2|6|6|

Permit separately priced setup or rotation only under an explicit intervention model. With free prerotation, one sign and three fresh contacts suffice using the same B=2, e=k=0 setting throughout. Preserve the original source labels in the belief state. Run 123's pair 136,187 remains indistinguishable under the original joint mechanical channel. Use the closed paired graph of 88 states in dark.py as a witness that those outputs alone cannot separate the pair.

## 5. Accelerate adaptive search by reversible symmetry reduction

Run 117 ONE-16/16a, binary.txt and symmetry.txt give an immediate benchmark. Two four-site faces, first switch pinned on each, within-face parity probes, two substitutions. Direct search hit its state limit. Canonicalized search found depth 15. Store disagreement counts per assignment per face, subtract each minimum from all counts on that face and debit it once from the shared budget. Cap excess counts at budget plus one. Sort interchangeable faces and quotient by assignment translations and site permutations. Retain inverse maps for questions, answers and targets so the resulting policy executes on the original table. Use only symmetries preserving costs and allowed actions.

Run 115 ONE-27 gives a diagnostic for extending this optimization to evolving systems. On nine sites histories [(0,0,2),(0,1,5)] and [(0,0,3),(0,1,2)] have identical nested equality laws. Appending (0,0,3) then (0,1,2) separates their outputs, four versus three. Require agreement of successor classes under the mapped actions before merging two dynamic states. A current histogram alone loses future distinctions.

## 6. Extend specialized policies beyond recorded scalar answers

* Run 116 THREE-114 and compact.cpp. SAMcalc 4.1 one_lie_capacity already gives exact values through 49 questions. Add a strategy cursor for ordered one-lie search exposing the next threshold and both successor states on demand. Test depth eight with 22 candidates, including each possible single lie and truthful traversal. Return the bound excluding 23 from the same capacity calculation. Keep the existing quick lookup.
* Run 118 ONE-192. Allow power-sum queries (p,b) with adversarial absolute error at most 2^(−b), charged b bits. Accumulate total requested precision and distinguish the promised alternatives using outward enclosures. Use the symmetric clustered model's first 2n moments, Newton reconstruction and polynomial evaluations at cluster centers as the test workload. The quadratic worst-case bit result applies to that model. This separates requested measurement precision from internal working precision.
* Run 119 TWO §§1–17 and I1. Give feedback a declared budget. Fixed clock schedules under an axis cap and feedback measured by mutual information are different optimizations. Record the input law, the direction variable, the conditional schedule law and the information value. Exercise an intermediate budget strictly between zero and one bit under the positive limiting amplitude assumptions. Use ψ uniform modulo π and enforce I(ψ;ν)≤R in nats for the random schedule ν. One bit corresponds to R=ln 2. The I2 rotation formula suggests a scalar outer minimization of (log Z(β)+R)/β over β>0, where Z is the maximum over schedules of the uniform phase average of exp(β F(s X_ν(ψ))) in the run's notation. The inner maximum still needs a schedule solver. Return the model's error exponent separately from finite error probabilities.

## Independent 4.1 product-price regression

The section 1 formula matched **3,202** exact prices, each with a verified certificate. Both implementations rejected the same **644** inconsistent histories. Reproduce with Python 3.12, SAMcalc 4.1.0 and the following complete check. The formula is an independent check of the proposed compact operation. The existing generic solver supplies the reference.

~~~python
from itertools import product
from collections import Counter
import samcalc_v4_1 as s
def price(a,c,b,H):
    pairs=[]
    for j,k in enumerate(a):
        votes=Counter(y for i,y in H if i==j)
        u,v=sorted((votes[i] for i in range(k)),reverse=True)[:2]
        b-=sum(votes.values())-u
        pairs.append((c[j],u-v))
    if b<0:return None
    prefix=base=best=0
    for w,g in sorted(pairs,reverse=True):
        if g>b:continue
        base+=w*(g==0)
        prefix+=w*(b+1-g-(g==0))
        best=max(best,prefix+b*w)
    return base+best
counts=Counter()
for a in [(2,2),(2,3),(3,2,2)]:
 for c in [(1,)*len(a),tuple(range(len(a),0,-1))]:
    t=s.ObservationPlan(product(*map(range,a)),costs=c)
    letters=[(j,y) for j,k in enumerate(a) for y in range(k)]
    for b,d in product(range(3),range(4)):
        for H in product(letters,repeat=d):
            p=price(a,c,b,H)
            try:q=t.certify(b,history=H)
            except ValueError as err:
                assert str(err)=='Inconsistent history' and p is None
                counts['reject']+=1
            else:
                assert q.cost==p and q.verify(),(a,c,b,H,p,q.cost)
                counts['match']+=1
print(counts)
~~~

### Where the generic solver reaches its limit

A second test used 360 seeded cases with costs 1–19 and fault budgets 3–6. At 20,000 states there were 205 verified matches, eight matched rejections and 147 SearchLimit returns. At 100,000 states there were 285 verified matches, eight matched rejections and **67 SearchLimit returns**, including 45 of the 120 six-bit product cases. The scan produced prices on all 67. A state limit leaves the generic comparison open. Keep price-only queries separate from requests for a fully expanded policy.

At 500,000 states on the same seeded panel, the generic solver verified 326 matches and rejected eight inconsistent histories. Two four-trit cases and 24 six-bit cases still reached the cap.

For replay, retain the imports and price function above, replacing the driver from counts=Counter() onward by the following. Change max_states to 20000 for the smaller cap.

~~~python
from random import Random
r=Random(124)
for a in [(2,2,2,2,2),(3,3,3,3),(2,2,2,2,2,2)]:
 counts=Counter()
 for trial in range(120):
    c=tuple(r.randrange(1,20) for _ in a)
    b=r.randrange(3,7)
    H=[(i,r.randrange(a[i])) for i in r.choices(range(len(a)),k=r.randrange(12))]
    t=s.ObservationPlan(product(*map(range,a)),costs=c)
    p=price(a,c,b,H)
    try:q=t.certify(b,history=H,max_states=100000)
    except ValueError as err:
        assert str(err)=='Inconsistent history' and p is None
        counts['reject']+=1
    except s.SearchLimit:
        counts['limited']+=1
    else:
        assert q.cost==p and q.verify(),(a,c,b,H,p,q.cost)
        counts['match']+=1
 print(a,counts,flush=True)
~~~

## New GLn application · Estimate the size of a policy cache before solving

The GLn distribution in $HOME/Downloads/GLn contains `Index/files.tsv` and `source.tar.gz`. Within the archive rooted at gln-2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474, see `AnabelianGeometry/Foundations/Curves/FixedPlaceCount/OrbitCounting.lean`, especially card_stab and the invariant/transitive fiber hypotheses of count. Its distinction between an invariant and a single orbit suggests an implementable check. For each proposed compressed key, require a witness mapping each member to its representative. Verify that the inverse transports the next question and replies. Checking the sizes of stabilizers alone would leave the distinction in Run 115 unresolved.

**Proposed operation** — `orbit_budget(actions, residual_budget, copies)` returns a bound for cache keys at one fixed residual budget plus a check on the correctness of the quotient. For the Run 117 parity example I obtained the following counts by finite enumeration. The group has 192 distinct actions on eight source assignments. They come from 24 site permutations and eight changes of binary origin. The answer bit on an edge is relabeled by XOR with the corresponding origin bit difference. Every action passed the column and answer transport check, and every product was in the set.

At residual budget b an assignment's clipped mismatch count ranges from 0 to b+1. At least one count is zero after normalization. With m=b+2, a permutation with k cycles fixes m^k−(m−1)^k allowed vectors because entries must be constant around a cycle. The cycle-count frequencies for k=2,4,6,8 are 92,81,18,1. Average the fixed counts over the 192 actions to get N. Each orbit contributes exactly one to this average since its size times the stabilizer size is 192. Two interchangeable faces give N(N+1)/2 unordered pairs.

| b | Normalized vectors per face | Orbit keys N | Two-face keys |
|---:|---:|---:|---:|
|0|255|15|120|
|1|6,305|125|7,875|
|2|58,975|700|245,350|
|3|325,089|2,934|4,305,645|
|4|1,288,991|9,911|49,118,916|

At b=2 the compressed one-face table fits 700 entries. At b=4 the two-face space already favors lazy allocation. These are ambient counts before reachability, terminal pruning and shared-budget transitions. The check below independently enumerates all vectors through b=2 and verifies uniform transport multiplicities. It is a Python check of the finite analogue. The supplied native menu has no general orbit-count operation for clipped mismatch vectors.
~~~python
from itertools import permutations,product,combinations
from collections import Counter
E=list(combinations(range(4),2))
T=[tuple(x[i]^x[j] for i,j in E) for x in ((0,)+z for z in product(range(2),repeat=3))]
G=set()
for p,a in product(permutations(range(4)),range(8)):
    col=[E.index(tuple(sorted((p[i],p[j])))) for i,j in E]
    g=tuple(T.index(tuple(T[i^a][j] for j in col)) for i in range(8))
    assert all(T[g[i]][j]==T[i][k]^T[a][k] for j,k in enumerate(col) for i in range(8))
    G.add(g)
assert len(G)==192 and all(tuple(g[i] for i in h) in G for g in G for h in G)
def cycles(g):
    seen=set()
    c=0
    for i in g:
        if i not in seen:c+=1
        while i not in seen:
            seen.add(i)
            i=g[i]
    return c
C=Counter(map(cycles,G))
print(C)
for b in range(7):
    m=b+2
    N=sum(v*(m**k-(m-1)**k) for k,v in C.items())//len(G)
    print(b,m**8-(m-1)**8,N,N*(N+1)//2)
    if b<=2:
        seen=set(); reps=0
        for x in product(range(m),repeat=8):
            if 0 in x and x not in seen:
                reps+=1
                orb=Counter(tuple(x[i] for i in g) for g in G)
                assert len(set(orb.values()))==1
                seen.update(orb)
        assert len(seen)==m**8-(m-1)**8
        assert reps==N
~~~

## Return every optimal next move in the same scan

Run 120 ONE-006–008 makes the price shortcut actionable. While computing section 1, save the maximum prefix price before each active column, including the global tie term. If the current leader is unique, the forced price is the greater of the optimum and that saved value plus the column cost (the first column is optimal). A tied leader gives the optimum. An inactive column adds its cost to the optimum. Offer STOP if already resolved. With costs (6,3,2), two faults and one zero reply per binary sensor, the forced prices (26,27,26) rule out simply listing a prefix of the sorted sensors.

**4.1 independent check** — all 235,935 forced prices matched the worst feasible continuation across 79,911 consistent cost, budget and vote combinations. This includes forced extra queries after resolution. Each case uses a multiset of at most four votes, since order does not affect this model. The script below combines the two executed budget grids 0–2 and 3. I also reran the combined grid directly from this report. The reference recomputes the residual policy for each possible next answer.

~~~python
from itertools import product
from collections import Counter
import samcalc_v4_1 as s
def forced(a,c,b,H):
    pairs=[]
    for j,k in enumerate(a):
        votes=Counter(y for i,y in H if i==j)
        u,v=sorted((votes[i] for i in range(k)),reverse=True)[:2]
        b-=sum(votes.values())-u
        pairs.append((c[j],j,u-v))
    if b<0:return None
    F=sum(w for w,j,g in pairs if not g)
    prev={}
    V=0
    for w,j,g in sorted(pairs,reverse=True):
        if g>b:continue
        prev[j]=V if g else 0
        F+=w*(b+1-g-(g==0))
        V=max(V,F+b*w)
    return [max(V,w+prev.get(j,V)) for w,j,g in pairs]
for a in [(2,3),(2,2,3),(3,3,2)]:
 stats=Counter()
 for c in product((1,2,4),repeat=len(a)):
    t=s.ObservationPlan(product(*map(range,a)),costs=c)
    letters=[(j,y) for j,k in enumerate(a) for y in range(k)]
    from itertools import combinations_with_replacement as multisets
    for b,d in product(range(4),range(5)):
        for H in multisets(letters,d):
            v=forced(a,c,b,H)
            if v is None:continue
            for j,k in enumerate(a):
                scores=[]
                for y in range(k):
                    try:q=t.adaptive(b,history=H+((j,y),))
                    except ValueError as err:
                        assert str(err)=='Inconsistent history'
                        continue
                    scores.append(c[j]+q['cost'])
                assert max(scores)==v[j],(a,c,b,H,j,v,scores)
                stats['forced']+=1
            stats['histories']+=1
            stats['tie']+=v.count(min(v))>1
 print(a,stats,flush=True)
~~~

## Add a feedback delay quote to ProductPlan

Run 120 ONE-009–010 covers an opening batch followed by unrestricted adaptation. Given mandatory initial counts m and costs c sorted together by decreasing c, define L=max(1,m), P=max(b+1,m), H=max(2b+1,m) entrywise. The price including the opening is

    max_k (sum_{j<k} c_j P_j + c_k H_k + sum_{j>k} c_j L_j).

A prefix and suffix scan gives the quote. Subtract mandatory cost to display worst remaining spend. For exactly two rounds with one fault use ONE-011 instead. If C is total cost and a the largest cost, the optimum is 2C + min_L max(L,a−L) over subset sums L excluding a chosen maximum item. The finite round limit adds a subset decision that the first scan does not address. Return the chosen subset as well as its cost.

I checked the opening-batch formula against 4.1 adaptive continuation for **63,218** mixed-alphabet cases spanning **951,114** feasible representatives. Reproduction grid follows. For alphabet sizes (2,3), (2,2,3), (3,3,2) use every descending cost tuple with repetition from {4,2,1}. For (2,2,2,3) and (2,2,3,3) use (4,2,2,1) and (1,1,1,1). For each b from 1 to 3 use every count tuple in [0,2b+2]^n. For every coordinate enumerate weakly decreasing nonnegative vote counts summing to its batch size, including zeros through the alphabet size. Combine coordinates and keep total votes minus sum of largest counts at most b. Expand each into (coordinate, symbol) votes. Take the maximum of ObservationPlan.adaptive(b,history=votes)['cost'] over these representatives, then add the opening cost. This reduction uses independent symbol relabeling and a full reconstruction target.

Two further panels matched throughout. Four ternary sensors under the same four-coordinate cost choices gave 19,174 cases and 437,614 representatives. Alphabet sizes (2,2,2,2,3) with costs (9,5,4,2,1) gave 78,981 cases and 2,105,247 representatives. The combined total is **161,373 batch quotes** checked over **3,493,975 feasible transcript representatives**.
