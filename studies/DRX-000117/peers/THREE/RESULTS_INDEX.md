**THREE-52 | Exact every-budget seven-site price**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-51 with n=7,k=4. V=T* for all d≥1 and V(d+40)=V(d)+134. Fixed base or phase endpoint tests cover ten early basic-test misses, then levels shift by (7,15,18) from d=15..54.  
**Artifacts:** guard_proof.md, guards.py, guards.txt, staircase.md, staircase.py, staircase.txt, family.md, product.md, outbox.jsonl line 40, certified.py, certified.txt, price.txt line 3, deeper.cpp, deeper.txt line 5, REPORT.md §How to play the opening example. Companion route TWO-82–90 in ../TWO/REPORT.md, ../TWO/integer.md, ../TWO/observe.py and ../TWO/worst.txt.  
**Priority:** highest

**THREE-51 | Scalar price and eventual periodicity**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-47 with c>1 and d≥1. For signed h_i=floor((i(T−2d+1)−1−d+S_{i−1})/(Mi−1)) at i<w, h_w=floor((T−2d)/M), S_i cumulative from zero, let T* be least T with S_w≥d. V=T* if both trials T*−1,T* have nonnegative nondecreasing levels, the latter has h_{w−1}<h_w and either M≥w or T*≥3d+M−1. These hold eventually, with periodic V−(2+c)d.  
**Artifacts:** staircase.md, staircase.py, staircase.txt, family.md, product.md, extended.py, demo.py, five.txt, five.cpp, deeper.txt, deeper.cpp, outbox.jsonl lines 34–40.  
**Priority:** highest

**THREE-47 | Product formula and expanded domain**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-44 game with w=k−1≥2, M=n−k≥2, c=M/[w product over i=2..w of (1−1/(Mi))]≥1. Then V(d)=(2+c)d+O_n(1), including shorter tables passing this test.  
**Artifacts:** product.md, family.md, extended.py, extended.txt, demo.py, outbox.jsonl line 32.  
**Priority:** highest

**THREE-44 | Matching many switches with ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation, all weight-one versus weight-k binary rows, n≥2k−1, k≥3, unit repeatable probes, d−1 substitutions. For increasing levels summing to one, c=(n−k)G_i+(1−sum through i of G)/i independent of i, V(d)=(2+c)d+O_n(1). Seven at k=4 gives 67/20, resolving THREE-39.  
**Artifacts:** family.md, thresholds.py, demo.py, demo.txt, extended.py, extended.txt, outbox.jsonl lines 25–30.  
**Priority:** highest

**THREE-50 | One versus three**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-44 for k=3, n≥5, M=n−3, d≥1. V(d)=min over integers h≥0 of max(3d+(M−1)h,2d+M(d−h)). Policy checked n=5..12,d=1..13 and SAMcalc optimum n=5..7,d=1..3.  
**Artifacts:** triples.md, triples.py, triples.txt, five.md, five_exact.md, switch.md, demo.py, samcalc_v3_3.py, outbox.jsonl line 33.  
**Priority:** highest

**THREE-30 | Largest entire common alphabet**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-26 regular exclusions, m≥3,g≥2. Maximum including nonsingletons m^g+1 when g≥3, m²+2 at g=2. Equality precisely matched boxes.  
**Artifacts:** total.md, maximal.md, transversal.md, estimate.py, packcheck.py, packcheck.txt, outbox.jsonl, REPORT.md §Can a different pattern win by pooling records?  
**Priority:** highest

**THREE-21 | Free identification**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM m,g≥2, all weight-g rows in m groups of g, unit probes, f≥0 substitutions. Pure vs mixed has identical optimal cost to full-group identity or mixed, both adaptively (THREE-16,17,20) and fixed mg(f+1)−g.  
**Artifacts:** binary.md, sweep.md, wide.md, boolean.py, boolean.txt, outbox.jsonl, REPORT.md §Knowing which group is full comes free.  
**Priority:** highest

**THREE-22 | Sharp square-root order**  
**Status:** Unconditional  
**Summary & key equation(s):** Combinatorics of observation. Complete binary weight-k slice, nonconstant binary property invariant under a site-transitive group, unit site costs, f≥0 substitutions. Adaptive A²≥n(f+1)/2. Fixed/adaptive ratio O(sqrt(n)) for fixed f, attained in order along n=g².  
**Artifacts:** symmetry_bound.md, binary.md, sweep.md, REPORT.md §How large can the saving be?, outbox.jsonl.  
**Priority:** highest

**THREE-20 | All group counts**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-16 assumptions extended to m>g≥2. With A=g(f+1)+f, B(f)=max(A+m−1+(m−g)min(f,g−2), A+g(m−g) if f≥g−1, mg+B(f−g) if f≥g).  
**Artifacts:** wide.md, wide.py, wide.txt, sweep.md, REPORT.md §Knowing which group is full comes free, outbox.jsonl.  
**Priority:** highest

**THREE-35 | Switching beats a constant baseline**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM seven binary unit sites, all weight-one vs weight-four rows, d−1 substitutions. Maximum over baselines of minimum terminal-label capped packing equals 3; zeros then pair gives ≥31d/10−8/7.  
**Artifacts:** switch.md opening, outbox.jsonl, REPORT.md §Why a changing answer pattern matters.  
**Priority:** highest

**THREE-06 | Arbitrary total weight**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM indexed binary cycles 2n≥4, fixed weight and runs, alternating views. After swaps and complements with 1≤a≤b≤n−a, interior incidence 0<t<2a connects. Reduce 2a to zero by complementing B. At zero incidence g=n−a−b≥1, classes n binom(a−1,g−1) binom(b−1,g−1)/g+[g≥2]. Constant sides give one class per fixed weight pair. Fault rule THREE-04 extends.  
**Artifacts:** arbitrary.md, slide.md, extreme.md, unbalanced.py, unbalanced.txt, REPORT.md §Unequal weights and an exact census, outbox.jsonl line 4.  
**Priority:** highest

**THREE-02 | Full recovery from either half**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation. For THREE-01 with n=2k+r, k≥1 even-site ones, r≥1, either half individually identifies the same I=(n/r) binom(k−1,r−1)² singleton records. Jointly shared classes number I+[r≥2]. Complement gives the opposite extreme.  
**Artifacts:** extreme.md, rings.py, rings.txt, larger.txt, outbox.jsonl line 2.  
**Priority:** highest

**THREE-03 | Block slide connectivity**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, indexed balanced 2n-bit rings n≥2, alternating views and known circular runs r. Every interior weight |n−2k|<r<n forms exactly one common class at zero faults.  
**Artifacts:** slide.md, extreme.md, REPORT.md §A slide connects the interior, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**THREE-04 | One substitution collapses the common record**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, THREE-03 setup with f≥1 substitutions per view, 1≤r≤n. One class except two if r=n>2f.  
**Artifacts:** REPORT.md §One substitution, slide.md, audit.py, audit.txt, rings.py, outbox.jsonl line 3.  
**Priority:** highest

**THREE-10 | Price of fault protection**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM disjoint endpoint n=a+b+g, a,b≥g≥1, one view of size n with a ones, fixed unit readings f≥1 substitutions, recover zero-fault shared label. Minimum n(f+1)−1 except g≥2,n=3g gives nf+2g and g=1,1<a<n−1 gives h ceil((n/h)(2f+1)/2), h=gcd(n,a).  
**Artifacts:** repeat.md, arbitrary.md, swaps.py, swaps.txt, fixed.py, fixed.txt, REPORT.md §Restoring the shared labels.  
**Priority:** highest

**THREE-14 | Three-box adaptive theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM binary individual sites, g ones among three boxes of g sites, g≥3, full box identity or mixed, unit adaptive cost with f≥0 substitutions. Optimum g(f+1)+f+2.  
**Artifacts:** adaptive.md, sweep.md, sweep.py, sweep.txt, symmetric.py, symmetric.txt, REPORT.md §A new question from the exception, outbox.jsonl line 5.  
**Priority:** highest

**THREE-16 | Adaptive sweep across boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM, g≥2 ones over m boxes each of g binary sites, 3≤m≤g+1. Full box identity or mixed costs g(f+1)+f+m−1+max(0,m−g) min(f,g−2) adaptively, f≥0 substitutions, unit costs.  
**Artifacts:** sweep.md, sweep.py, sweep.txt, REPORT.md §A new question from the exception, outbox.jsonl line 6.  
**Priority:** highest

**THREE-24 | Boxes realized by disjoint circular views**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM m≥3,g≥2, n=mg sites per observer, each marks g positions, offsets 0..m−2 forbidden between views. Exactly m singleton records plus one pool. One substitution collapses all. Enumeration g=2,m=3..13; g=3,m=3..8; g=4,m=3..5; g=5,m=3.  
**Artifacts:** shadow.md, shadow.py, shadow.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**THREE-26 | Maximum separately identifiable records**  
**Status:** Unconditional  
**Summary & key equation(s):** Combinatorics of observation. Regular bipartite forbidden graph degree m−1, n=mg sites per side, m≥3,g≥1, all compatible g-subsets on each side. At most m^g singleton records, equality exactly g copies of complete bipartite graphs of size m per side minus a matching. Derived maximal independent set bound (N/k)^k for size k on N vertices.  
**Artifacts:** maximal.md, offsets.py, offsets.txt, transversal.py, transversal.txt, outbox.jsonl, REPORT.md §Same number of marks.  
**Priority:** highest

**THREE-31 | Singleton loss**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 with m≥4 outside matched boxes. I≤(m−1)m^(g−1) by encoding against one fixed singleton and counting forbidden choices.  
**Artifacts:** total.md §THREE-31, maximal.md.  
**Priority:** highest

**THREE-32 | Amplification**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30. Each pooled component has at least C(t,g) views per side, where t starts at g+1 and grows by the convex averaging recurrence in total.md. Terminal t(t−1)≥(m−1)g(g−1). Preliminary count-only and intersection estimates lacked the singleton loss term.  
**Artifacts:** total.md §THREE-32, estimate.py, estimate.txt.  
**Priority:** highest

**THREE-36 | Singleton prefix improvement and correction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-35. Singleton then pair forces ≥23d/7−4/3. First handoff used a+b instead of b for stopping; count only outside probes.  
**Artifacts:** switch.md §THREE-36, outbox.jsonl, verifyseven.py, verifyseven.txt.  
**Priority:** highest

**THREE-01 | Alternating views**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM finite observation. Indexed binary circles of length 2n with n ones and fixed circular run count r, even and odd views, zero faults. All 2≤n≤10 enumerated. At n=8,r=2 there are 35 common classes on 392 rows.  
**Artifacts:** rings.py, rings.txt, larger.txt, samcalc_v3_3.py, version.txt, READING_NOTES.md, REPORT.md §What two observers, outbox.jsonl line 1.  
**Priority:** high

**THREE-05 | Complete balanced enumeration**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local control, no control_outcome returned. All 54 cases n=2..10, r=1..n match predicted zero-fault classes and singletons by weight and one-fault class totals.  
**Artifacts:** audit.py, audit.txt, rings.py, samcalc_v3_3.py, version.txt, REPORT.md §Evidence.  
**Priority:** high

**THREE-07 | Unequal weight checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local enumeration, no control_outcome returned. Normalized scan lists every nontrivial partition for n=2..9. All binary rings in that range matched THREE-06 counts at zero and one fault.  
**Artifacts:** general.py, general.txt, unbalanced.py, unbalanced.txt, rings.py, arbitrary.md.  
**Priority:** high

**THREE-08 | Shared entropy beyond the count**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM uniform indexed balanced length 16, two one-runs. Gain (128 ln 64−96 ln 48)/392 in [0.409953412303,0.409953412304] nats.  
**Artifacts:** entropy.py, rings.py, sizes.txt, admission.txt, FULL.json, FULL.submitted.json, THREE_RING_FULL FULL.return.json, COUNT.json, COUNT.submitted.json, THREE_RING_COUNT COUNT.return.json, read_entropy.py, entropy.txt, REPORT.md §How much is hidden in the gaps?  
**Priority:** high

**THREE-12 | Schedule replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local, no control_outcome returned. THREE-10 schedules verify through n=12 for f=1,2. Built-in fixed optimum matches for f=1 through n=8.  
**Artifacts:** fixed.py, fixed.txt, repeat.md, samcalc_v3_3.py.  
**Priority:** high

**THREE-13 | Adaptive exploration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** SAM THREE-10 target, f=0,1 and 3≤n≤10, adaptive exact values on successful rows. Twelve one-fault cases at n=9,10 exhaust default state budget, no control_outcome returned.  
**Artifacts:** adapt.py, adapt.txt, fixed.py, REPORT.md §Restoring the shared labels.  
**Priority:** high

**THREE-15 | Six-site sweep**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-14 with g=2. The representative estimate leaves a gap; two-round sweep gives optimum 3f+4 for all f≥0.  
**Artifacts:** adaptive.md §THREE-15, branches.py, branches.txt, symmetric.py, sweep.py, sweep.txt, outbox.jsonl line 5.  
**Priority:** high

**THREE-17 | Two boxes**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-16 for m=2. Optimum g(f+1)+f via one group alone.  
**Artifacts:** sweep.md §THREE-17, sweep.py, sweep.txt, outbox.jsonl line 6.  
**Priority:** high

**THREE-18 | Policy replay**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local infer checks for all feasible replies in 29 settings (m,g)=(2,2),(2,3),(3,2),(3,3),(3,4),(4,3),(4,4),(5,4), f=0..3 for g≤3 and 0..2 otherwise. Maximum depths attained, every leaf correct. No control_outcome returned.  
**Artifacts:** sweep.py, sweep.txt, samcalc_v3_3.py, sweep.md.  
**Priority:** high

**THREE-19 | Independent symmetry minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM additional Python minimax for THREE-14–15. Three groups g=2..12,10,6,4 respectively for f=0,1,2,3, exact matches. Sort signed votes within and across groups, cancel opposite answers, clip forced signs, compute cheapest mixed competitor by selecting best 1..g−1 inside and remainder outside. Six-site zero branch traces f=1..4 inspired the sweep.  
**Artifacts:** symmetric.py, symmetric.txt, branches.py, branches.txt, adaptive.md, REPORT.md §A new question from the exception.  
**Priority:** high

**THREE-23 | Wide sweep and binary checks**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM local, no control_outcome returned. All feasible leaves matched at g=2,m=4..7,f=0..5 and g=3,m=5..8,f=0..3. Built-in binary optima agree for (m,g)=(2,2),(2,3),(3,2),(3,3),(4,2),(5,2), f=0,1.  
**Artifacts:** wide.py, wide.txt, boolean.py, boolean.txt, samcalc_v3_3.py, binary.md, wide.md.  
**Priority:** high

**THREE-25 | Offset census**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-24 with arbitrary forbidden offset sets of size m−1 modulo affine relabeling, 225 representatives, g=2,m=3..8 and g=3,m=3..5. All group size histograms retained. At m=4,g=3 there are examples with 0,4,16,64 singletons.  
**Artifacts:** offsets.py, offsets.txt, REPORT.md §Same number of marks.  
**Priority:** high

**THREE-27 | Complete labels at equality**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-26 equality case. Additional nonsingleton classes 0,2,1 for g=1,2,≥3 respectively. Total records [x^g y^g]((1+x)^m+(1+y)^m−1+mxy)^g.  
**Artifacts:** transversal.md, maximal.md, transversal.py, transversal.txt.  
**Priority:** high

**THREE-28 | Full radix convolution**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-27. Encode bidegrees at radix mg+1; exact convolve counts ten parameter pairs, cross-checked by common_record for the seven pairs with mg≤16. At (12,10) 2487265297803836943704136 records, 61917364224 singleton.  
**Artifacts:** transversal.py, transversal.txt, offsets.py, transversal.md, REPORT.md §Same number of marks.  
**Priority:** high

**THREE-33 | Packing inequality closure**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 m≥4. Analytic bounds outside 4≤m≤19,3≤g≤21. Exact integer/rational bounds inside, 304 pairs. Only (4,3) requires the 11-view strengthening.  
**Artifacts:** total.md §THREE-33, estimate.py, packcheck.py, packcheck.txt.  
**Priority:** high

**THREE-34 | Degree-two components**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-30 m=3,g≥3. Every regular forbidden graph has all nonsingletons in one component by connecting successive pairs on alternating cycles.  
**Artifacts:** total.md §THREE-34, transversal.md.  
**Priority:** high

**THREE-37 | Sorted seven-site minimax**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-35 finite exact depths d=1..26; two implementations agree 1..10. SAMcalc adaptive and verify agree 1..3. Depth 88 at d=26.  
**Artifacts:** switch.md §THREE-37, seven.py, seven.txt, deeper.cpp, deeper.txt, verifyseven.py, verifyseven.txt, samcalc_v3_3.py, outbox.jsonl.  
**Priority:** high

**THREE-40 | Switching family**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM observation, all weight-one versus weight-k binary rows on n=2k−1, k≥3, unit repeatable site probes, d−1 substitutions, integer d≥1. A singleton then pair forces leading lower coefficient 3+(k−2)/(k²−3k+3) versus single-pattern packing 3.  
**Artifacts:** five.md §THREE-40, switch.md, outbox.jsonl line 19.  
**Priority:** high

**THREE-41 | Rank policy for five**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-40 at k=3. Asking second then third rank with final quotas gives V(d)=10d/3+O(1). Each opposite pair consumes a substitution.  
**Artifacts:** five.md §THREE-41, rank.py, rank.txt, outbox.jsonl lines 20–22.  
**Priority:** high

**THREE-42 | Exact cost on five sites**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-40 at k=3. V(d)=ceil(10d/3) for every d. The initial singleton follows the first query and the final one-life branch saves a question. Independent minimax and policy bounds agree for d=1..44.  
**Artifacts:** five.md, five_exact.md, switch.md, rank_exact.py, rank_exact.txt, five.cpp, five.txt, outbox.jsonl lines 20–24.  
**Priority:** high

**THREE-46 | Choose orientation during play**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-45 with n=6. V(d)=13d/5+O(1) by changing orientation at extreme magnitude ceil(2d/5) and a three-light initial adversary. Explicit strategy checked through d=31. At d=25 local cost 66 versus optimum 65, no control_outcome returned.  
**Artifacts:** fork.md, fork.py, fork.txt, family.md, mirror6.cpp, mirror6.txt, demo.py, demo.txt, outbox.jsonl line 31.  
**Priority:** high

**THREE-48 | Persistent switching advantage**  
**Status:** Unconditional  
**Summary & key equation(s):** Under THREE-47 with M≥w the maximum over baselines of the smaller label-capped packing price is 2+M/w. The excess c−M/w strictly decreases to (H_w−1)/w at fixed k, where H_w is the harmonic sum.  
**Artifacts:** product.md §THREE-48, five.md, switch.md, outbox.jsonl line 32.  
**Priority:** high

**THREE-49 | One versus two**  
**Status:** Unconditional  
**Summary & key equation(s):** All weight-one and weight-two binary rows, n≥3, unit repeatable site probes, d−1 substitutions, d≥1. Querying the second signed vote gives V(d)=nd. SAMcalc branch replay n=3..8, d=1..3.  
**Artifacts:** adjacent.md, family.md, adjacent.py, adjacent.txt, demo.py, samcalc_v3_3.py.  
**Priority:** high

**THREE-54 | Scalar calculator prototype**  
**Status:** Unconditional  
**Summary & key equation(s):** Outside SAM, Python exact arithmetic implementing THREE-49–51. On n=1000,k=17,d=10^12 the certified price is 63586494518238. Null at (7,4,5) from insufficient separation, extended in THREE-55. No control_outcome returned for local cases.  
**Artifacts:** price.py, price.txt, staircase.py, extended.py, demo.py, staircase.md, adjacent.md, triples.md.  
**Priority:** high

**THREE-56 | Stage deadlines repair the integer argument**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-51. Local derivation only, no control_outcome returned. An early B-exit argument used S_w<d as though replacing later levels by H preserved that inequality. When the current level is smaller, the deadline excludes the exit instead. Separate equal-level deadlines decrease by one, requiring simultaneous activation.  
**Artifacts:** outbox.jsonl lines 34–40, staircase.md §Lower certificate, guards.txt.  
**Priority:** high

**THREE-09 | Omitted probability**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** SAM THREE-08 count distribution with 264/392 removed. THREE_RING_BAD control_outcome FAILED_AS_DECLARED, probabilities must sum to one.  
**Artifacts:** entropy.py, rings.py, sizes.txt, admission.txt, BAD.json, BAD.submitted.json, THREE_RING_BAD BAD.return.json.  
**Priority:** medium

**THREE-11 | Distances of missing swaps**  
**Status:** Unconditional  
**Summary & key equation(s):** SAM THREE-10, 3≤n≤18. For g≥2 only n=3g has missing swap distances, precisely multiples of three. For g=1 see raw exceptions.  
**Artifacts:** swaps.py, swaps.txt, repeat.md.  
**Priority:** medium

**THREE-29 | False agreement under radix truncation**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Local SAM convolve, no control_outcome returned. Using radix g+1 aliases bidegrees. Agreement at (3,2),(3,3),(3,5) coexists with seven errors, including 97 vs 88 at (4,2).  
**Artifacts:** transversal.py, transversal.txt columns 3 and 5, transversal.md.  
**Priority:** medium

**THREE-38 | Misweighted first check**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-36 local check, no control_outcome returned. Cap B implementation used 1/2 instead of 1 on each singleton, yielding mass 2. Corrected check yields 3 and matches all stated loss vectors.  
**Artifacts:** verifyseven_first.py, verifyseven_first.txt, verifyseven.py, verifyseven.txt, switch.md.  
**Priority:** medium

**THREE-43 | Excess terminal charge**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-41, no control_outcome returned. Local original quota charge ceil(3D/2)+D−1 at D remaining lives yields one excess at multiples of three through d=60. Paths at d=3,6,9 and optimal branches isolate the D=1 positive leader case corrected in THREE-42.  
**Artifacts:** rank.py, rank.txt, rankpath.py, rankpath.txt, seven.py, fivetree.py, fivetree.txt, rank_exact.py, rank_exact.txt, five_exact.md.  
**Priority:** medium

**THREE-45 | Short symmetric tables**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Same game as THREE-44 except k=n−1. Local sorted minimax at n=5 through d=35 ends at 93, at n=6 through d=26 ends at 68. The tentative n=5 slope 8/3 remains open here. Tentative n=6 slope 18/7 is superseded by THREE-46. No control_outcome returned.  
**Artifacts:** mirror.cpp, mirror.txt, mirror6.cpp, mirror6.txt, seven.py, sixpath.py, sixpath.txt, fork.md.  
**Priority:** medium

**THREE-53 | Rounded policy versus literal source tables**  
**Status:** Unconditional  
**Summary & key equation(s):** SAMcalc replay for d=1..3 in THREE-44,46,47 at (n,k)=(5,3),(6,3),(7,3),(7,4),(8,4),(9,5),(6,5),(6,4),(8,5),(10,6),(12,7). Rounded policy at (6,3,3) costs 13 against exact 12. Local comparison, no control_outcome returned.  
**Artifacts:** demo.py, demo.txt, extended.py, extended.txt, samcalc_v3_3.py, version.txt, triples.txt, triples.py.  
**Priority:** medium

**THREE-55 | Extended certificate and unresolved small cases**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-51 lower test retained, upper accepts T*=2d+M if k≥2d or ordered nonnegative levels with both affine endpoint checks in each nonempty earlier phase. Among eight listed pairs at d=1..1000, (7,4,5) now returns 17. (6,4,2) fails lower ordering/nonnegativity and (9,5,3) fails the rank bound. No control_outcome returned, local tests only.  
**Artifacts:** guard_proof.md, guards.py, guards.txt, certified.py, certified.txt, price.py, price.txt, staircase.py, staircase.txt, staircase.md, extended.py, demo.py.  
**Priority:** medium

**THREE-57 | Single-pattern conjecture and early slope estimates**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-35. The idea of deriving an upper bound by smoothing the one-pattern packing was superseded by the switched counterexample. Early d≤9 data suggested 3.5, the subsequent handoff compared 67/20 to 37/11. THREE-44 and THREE-52 settle the seven-site coefficient at 67/20. No control_outcome returned for these local estimates.  
**Artifacts:** outbox.jsonl lines 10–18 and 25–28, switch.md, seven.py, seven.txt, family.md, guard_proof.md.  
**Priority:** medium

**THREE-58 | Short-table extension boundary**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-47. An initial suggestion to skip early phases whenever n<2k−1 was too broad. The product derivation requires M≥2 and c≥1 for nonnegative real levels. The M=1 fork of THREE-46 is separate. No control_outcome returned.  
**Artifacts:** outbox.jsonl lines 29–32, product.md, family.md, fork.md, extended.py, extended.txt, certified.py, certified.txt.  
**Priority:** medium

**THREE-61 | Boundary of the cycle formula**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-10 with g=1. Local derivation, no control_outcome returned. Consecutive cyclic intervals alone miss required swaps when a=1, since every distinct pair then differs by one swap. The corrected complete-graph price is n(f+1)−1, including 7 at n=4,f=1. The complement a=n−1 has the same graph but lies outside b≥1 here.  
**Artifacts:** repeat.md §Boundary correction for g=1, swaps.py, swaps.txt, fixed.py, fixed.txt lines 3–4, REPORT.md §Restoring the shared labels.  
**Priority:** medium

**THREE-62 | Finite guard census**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-51 with d=1..1000 and pairs (5,3),(6,4),(7,4),(8,4),(9,5),(11,6),(13,7),(20,7) in that order. Basic sufficient tests missed 2,7,10,13,23,50,86,190 cases respectively. Extended tests missed 0,1,0,0,1,2,4,8. These are counts of inconclusive certificates. No control_outcome returned for the local checks.  
**Artifacts:** staircase.py, staircase.txt, guards.py, guards.txt, staircase.md, guard_proof.md, demo.py, extended.py, five.cpp, five.txt, deeper.cpp, deeper.txt.  
**Priority:** medium

**THREE-39 | Seven-site slope**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-35. Lower leading coefficient 23/7; exact limiting cost undetermined by these finite searches. Resolved by THREE-44 and THREE-52.  
**Artifacts:** switch.md, seven.py, seven.txt, deeper.cpp, deeper.txt, outbox.jsonl, family.md, guard_proof.md, REPORT.md §Why a changing answer pattern matters.  
**Priority:** low

**THREE-59 | Preliminary component packing**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-30. For a guaranteed set of t sites per pooled class with all g-subsets present, distinct sets intersect in ≤g−1. Counting incidences and applying Cauchy gives at most n(t−g+1)/(t²−n(g−1)) such classes for t²>n(g−1). The auxiliary scan m=3..30,g=2..30 left gaps against its preliminary allowance, superseded by THREE-31–34. No control_outcome returned.  
**Artifacts:** estimate.py functions size and upper, estimate.txt, total.md, packcheck.py, packcheck.txt.  
**Priority:** low

**THREE-60 | Interface and evidence custody**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Runner interface. The standalone capabilities route was unavailable here. The supplied operation menu and live native bridge supplied the route. Full displays truncated long returns, so the original JSON was retained separately. No control_outcome returned for those local interface observations. THREE_RING_BAD control_outcome FAILED_AS_DECLARED (THREE-09).  
**Artifacts:** READING_NOTES.md, GUIDE.md, CAPABILITIES.md, version.txt, samcalc_v3_3.py, admission.txt, THREE_RING_FULL FULL.return.json, THREE_RING_COUNT COUNT.return.json, THREE_RING_BAD BAD.return.json, UPDATE_INDEX.md, UPGRADE_INDEX.md.  
**Priority:** low
