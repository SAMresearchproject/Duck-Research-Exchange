**FOUR-32 | Jump to four**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First saving of at least three equals four at N=6,692,786,099. Two 3×3 character tables on orders 9,25 and six dummy prime coordinates realize this optimum.
**Artifacts:** REPORT.md §A jump from two to four, jump.md, jump.py, jump.out, outbox.jsonl, FOUR_JUMP JUMP.json, JUMP.submitted.json, JUMP.return, boxes.md
**Priority:** highest

**FOUR-29 | Record growth**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1, maximum radius saving in samples over N≤M is (log 2 /2+o(1)) log M / log log M as M grows. Uses the prime number theorem with FOUR-21 and FOUR-28.
**Artifacts:** REPORT.md §How fast the best saving grows, rate.md, general.md, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-35 | Exact causal lift**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, arbitrary signs ε and N≥3. Real causal right-only order at gain ≤1 is m+R((−1)^j ε_j) for m=N+1, R the minimum gain-limited radius. At N=2 opposite signs cost four, equal signs seven. At N=1 either sign costs one.
**Artifacts:** REPORT.md §Causal filters with selectable signs, lift.md, causal.md, outbox.jsonl
**Priority:** highest

**FOUR-23 | First saving at 2309**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First sign-flexible saving at N=2309 from radius 4617 to 4616. S₁=9,S₂=0,S₃=3,S₄≠0. Corrects FOUR-24.
**Artifacts:** REPORT.md §§The first saving is at exactly 2,309 frequencies, Verification of the first two savings, boxes.md, first.py, first.out, signs.py, signs2309.txt, search.md, outbox.jsonl
**Priority:** highest

**FOUR-25 | Second saving at 4619**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. First two-sample saving N=4619 by signed optimal quadrature at radius 9235, iS₁=3iS₃=9(λ+λ²+λ³), S₂=S₄=0 for order-eight component λ. Resolves FOUR-26 and FOUR-27.
**Artifacts:** REPORT.md §§The first two-sample saving, Verification of the first two savings, two.md, second.py, second.out, signs.py, signs4619.txt, search.md, outbox.jsonl
**Priority:** highest

**FOUR-28 | Arbitrary savings**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1. For each K≥3 infinitely many odd m allow radius ≤2m−K−1. Encode χ(k)/k ratios by integer Fourier inversion, trit patterns and complementary odd functions.
**Artifacts:** REPORT.md §The saving can grow without bound, general.md, outbox.jsonl
**Priority:** highest

**FOUR-11 | Sharp stability grid**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, real buffers as FOUR-03, N≥1 mixed power bins after known static subtraction, right filter gain ≤1. Minimum squared Euclidean gain on lag differences ≤(N+1)/2 with equality exactly on jπ/(N+1) at unit imaginary sensitivity. Sharp maximum-bin reversal contrast lower bound 4√((N+1)/(2N)) ||b||.
**Artifacts:** REPORT.md §Sharp stability bound and its only frequency grid, outbox.jsonl, FOUR_GRID GRID.return, GRID.json, GRID.submitted.json, filter.py, filter.out, readgrid.py, readgrid.out, ../../reading/03_F-P2.md lines 380–391
**Priority:** highest

**FOUR-12 | Shortest same-sign filter**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Real finite filters bounded in magnitude by 1 on the circle taking +i on all N optimal positive bins have minimum relative tap radius 2N−1. Corrected Fejér interpolation realizes it with unique imaginary response at that radius.
**Artifacts:** REPORT.md §A shortest filter that reads every optimal bin with the same sign, outbox.jsonl, FOUR_GRID GRID.return, GRID.json, GRID.submitted.json, filter.py, filter.out, readgrid.py, readgrid.out
**Priority:** highest

**FOUR-51 | Exact sign graph**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes at squarefree period P. Flipping A is possible iff the odd part projected on A is integral. Join d,pd when their components have p denominators (orientation in FOUR-63). Connected components give independent bits, exactly the worst-case adaptive and fixed extra bin count after static data.
**Artifacts:** REPORT.md §Squarefree clocks, loops.md, outbox.jsonl, ../TWO/outbox.jsonl record 31, HANDOFF.md
**Priority:** highest

**FOUR-54 | Cube-free graph and sharp count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, P≥2 with no prime cube divisor. Local order fibers have ≤3 entries so integral selections form partition blocks. Worst component count over fixed exponent pattern is Σ over complementary support pairs max(2^i,2^j) with i,j counting squared primes inside and outside, attained at sufficiently large distinct primes.
**Artifacts:** REPORT.md §Extension to cube-free periods and sharp counts by exponent pattern, cube.md, outbox.jsonl, loops.md
**Priority:** highest

**FOUR-57 | Crossing exclusion at 8q**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, P=8q for odd prime q. Feasible sign flips form partition blocks. A crossing would force a low component strictly between zero and one half in magnitude while requiring it to be a multiple of one half. At most four blocks.
**Artifacts:** REPORT.md §Beyond cube-free clocks, eight.md, outbox.jsonl, cube.md, cube.py, cube.out, FOUR-61 correction in REPORT.md §Beyond cube-free clocks
**Priority:** highest

**FOUR-58 | Four bits for every 8q**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57 for binary marker loops at period 8q, q an odd prime. Disjoint opposite-pair construction first covers q≥11. The four time selections with respective orders {q,2q},{8q},{4,4q},{8} cover every odd prime q. Exactly 16 orientations and four extra probes in the worst case.
**Artifacts:** REPORT.md §Beyond cube-free clocks, eight.md, fourbits.md, outbox.jsonl, count24.py, count24.out, parts24.py, parts24.out, cube.py
**Priority:** highest

**FOUR-34 | No left delay**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11 for undelayed left track and real causal right filter of gain ≤1 with +i at every target node. Minimum order 1 for N=1, 3N for odd N≥3, 3N+1 for even N. Interleaved kernel upper bound and discrete derivative lower bound. Corrected single-bin exception in handoff.
**Artifacts:** REPORT.md §Can the left speaker play immediately, causal.md, outbox.jsonl, mixer.py, mixer.out, MIXER.json, MIXER.submitted.json, FOUR_MIXER MIXER.return, readmix.py, readmix.out
**Priority:** highest

**FOUR-03 | Global sign**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite signal processing. Real L,R supported on 0…N, N≥1, with complete left/right/sum powers determine C=conj(L)R up to conjugation since A²=PQ−S² and Laurent polynomials form a domain. Reversal realizes both.
**Artifacts:** REPORT.md §The two possible directions, HANDOFF.md, outbox.jsonl record 2, ../ONE/outbox.jsonl record 1, ../THREE/outbox.jsonl records 1–2
**Priority:** highest

**FOUR-04 | Adaptive versus fixed**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under FOUR-03 for N+1 real samples per channel, known static powers and recovery of complex C, one adaptive delayed power observation suffices versus N fixed ones in worst case over real buffers, since A/sin θ is degree ≤N−1 in cos θ and all such polynomials occur.
**Artifacts:** REPORT.md §One chosen observation or N fixed observations
**Priority:** highest

**FOUR-07 | Fixed frequency via SAM turns**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence and finite signal processing. Under FOUR-03 for integral samples of magnitude ≤B, one power with unit right delay at positive integer k times arccos(1/3), 3^k>2NB², determines C. Binary needs only 3^k>N. Nonzero J magnitude ≥3^(−k(N−1)).
**Artifacts:** REPORT.md §When one fixed SAM turn works, HANDOFF.md, outbox.jsonl records 3–4, ../THREE/outbox.jsonl records 3–4, ../../reading/text/05_SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf.txt pp. 2–3
**Priority:** highest

**FOUR-39 | First second-turn signed miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns under FOUR-38 for signed trit pairs at cosine −7/9. First miss at length 16, b=(4,1,−1,−4,9) then zeros. J=(9x+14)(x−1)(x²−x−1) also hides direction at periods 6,10. Turns one and three separate. Signed lengths 14…20 yielded 0,0,2,8,10,25,30 novel adjacent rows on this build.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, turn.cpp, turn.out, search.md, witness.py, witness.out, outbox.jsonl, ../../reading/02_samcalc_v3_0.py
**Priority:** highest

**FOUR-37 | Live three-bin meter**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc convolution of FOUR-08 and its reversal with real causal order 9, full tails retained. Powers 1 and 9 at quarter sampling rate, D=±(√2−3,2,√2+3). Native CERTIFIED_SOLVE encloses ±(2,−3,0) to width <10^−40.
**Artifacts:** REPORT.md §A live example you can reproduce, try.md, mixer.py, mixer.out, MIXER.json, MIXER.submitted.json, FOUR_MIXER MIXER.return, readmix.py, readmix.out, ../../reading/02_samcalc_v3_0.py
**Priority:** highest

**FOUR-31 | Equal support rigidity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. For saving ≥3 under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1 with d distinct odd prime factors, 4 divides m and d=8, the quarter and middle components have box differences proportional by a fixed sign since every normalized box sum has magnitude ≤1. The p=3 slice excludes a single factor of three.
**Artifacts:** REPORT.md §A rigidity argument for multiples of four, jump.md, boxes.md
**Priority:** highest

**FOUR-30 | Prime appearing once**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, minimizing relative radius of real FIR filters with gain ≤1 and phases ±i on the N bins jπ/m, m=N+1 with d distinct odd prime factors, saving ≥3 and p=3 or 5 dividing m exactly once. The zero slice A=(p−1)G/p+σ⁻¹G/p² forces 2^(d−1)≥225((p−1)/p−1/p²). The case d=8 requires 25 dividing m. Odd m with d=9 and single 5 excluded.
**Artifacts:** REPORT.md §§Slicing an odd prime that occurs only once, Odd parts and the case of nine primes, jump.md, boxes.md
**Priority:** highest

**FOUR-21 | Prime-square obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m, any positive radius saving s requires ∏_{odd prime p≤s+2} p² ≤2^d for d distinct odd primes dividing m. Frobenius gives divisibility of G=iS₁ and integral basis differences give the bound.
**Artifacts:** REPORT.md §A divisibility bound for short filters, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-22 | Odd and even exclusions**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. Odd m with ≤4 distinct primes never save radius by anchored parity and conjugation. For m twice odd u≥2, saving two implies a saving at u by even-index descent.
**Artifacts:** REPORT.md §§Why four odd primes still fail at odd m, Why the saving is exactly one here, boxes.md, outbox.jsonl
**Priority:** highest

**FOUR-14 | Sign-flexible filter criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, m=N+1≥2. Real finite filters of gain ≤1 reaching iε_j at jπ/m for ε_j=±1 fit radius 2m−3 iff S₂=0 and shorter iff also S₁=3S₃, S_k=Σ ε_j sin(kjπ/m).
**Artifacts:** REPORT.md §Allowing either direction of the quarter turn
**Priority:** highest

**FOUR-15 | Parity and conjugates**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. (iS₁)²+iS₂≡1 mod 2 implies S₁≠0 for S₂=0. Any odd k≥3 coprime to m below 2m forces radius ≥2m−k, sharp for k=3.
**Artifacts:** REPORT.md §Allowing either direction of the quarter turn
**Priority:** highest

**FOUR-52 | Complement bound**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-51 with squarefree period having w prime divisors. With static marker, binary right and sum powers, integral component sums have disjoint supports, forcing ≤2^(w−1) components by complementary lex maxima. Attained for each w using a sufficiently large prime to separate opposite marker pairs. Resolves earlier handoff gap between single orders and groups.
**Artifacts:** REPORT.md §Sharp bound for squarefree clocks, loops.md, outbox.jsonl
**Priority:** highest

**FOUR-59 | Twenty-four-tick census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57 for binary marker loops at period 8q, q an odd prime, P=24. Odd trit vectors modulo global negation with 1,2,4,8,16 possible orientations number (1,79771,8438,356,8). Explicit four-bit hit set and integral projections in report.
**Artifacts:** REPORT.md §Beyond cube-free clocks, fourbits.md, count24.py, count24.out, parts24.py, parts24.out, cube.py, search.md, outbox.jsonl, eight.md
**Priority:** high

**FOUR-49 | Harmonic lines split the sign**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, period P≥2, left unit marker, known static powers, extra observations one delayed power per bin. Worst-case real right loop needs floor((P−1)/2) readings, rational loop one per divisor >2 by cyclotomic conjugacy.
**Artifacts:** REPORT.md §Why the answer splits, loops.md, outbox.jsonl
**Priority:** high

**FOUR-50 | Prime-power binary construction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49, binary loops at P=p^a. Signed differences at exact digit depths give one independent bit per exponent for odd p and a−1 for p=2, attaining the rational bound. P=8 example uses opposite pairs on two depths (FOUR-62).
**Artifacts:** REPORT.md §Binary loops on prime-power clocks, loops.md, outbox.jsonl
**Priority:** high

**FOUR-36 | Joint filter cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for two real causal filters under combined squared gain 2 everywhere, optimal N-bin linear sensing at prescribed quarter-turn signs. Least common order equals least symmetric radius by factoring 1+p for the admissible sine response p.
**Artifacts:** REPORT.md §A two-filter implementation at the exact radius cost, causal.md, outbox.jsonl
**Priority:** high

**FOUR-53 | Ten-tick graph example**
**Status:** Unconditional
**Summary & key equation(s):** SAM native exact matrix products for binary right pattern {1,2,3,6} and marker at 0, P=10. Order 5 and 10 projectors give integral pieces for this pattern and half-integral pieces for {1}, hence two bits versus one.
**Artifacts:** REPORT.md §Try two ten-tick patterns, loopnote.md, loop.py, LOOP.json, LOOP.submitted.json, FOUR_LOOP LOOP.return, readloop.py, readloop.out
**Priority:** high

**FOUR-05 | Full contrast**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Under FOUR-03 with N+1 real samples per channel, N is the shortest positive integer delay giving unit absolute sine sensitivity at N distinct interior frequencies. Odd half-grid gives power separation 4|A|.
**Artifacts:** REPORT.md §A grid with full sensitivity
**Priority:** high

**FOUR-01 | Stereo lead and lag**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, signal processing. For the real finite clicks L=z², R=1+2z versus z⁴+2z³ every static real mix preserves Fourier magnitude under reversal. A one-sample right delay yields sum energies 10 and 6.
**Artifacts:** REPORT.md opening, HANDOFF.md, outbox.jsonl record 1, probes.py, CLICK.json, CLICK.submitted.json, FOUR_CLICK CLICK.return, ../ONE/outbox.jsonl record 1, ../THREE/outbox.jsonl records 1–2
**Priority:** high

**FOUR-38 | Centering and modular grouping**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns, nonzero trit words at cosine −7/9. Single-tone collinearity requires coincident support centers by the outer lag. Scaled response E in Z[√−2] has direction key E/conjugate(E) modulo 9^K depending only on K outer digits on each side.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, turn.cpp, binary.cpp, search.md
**Priority:** high

**FOUR-40 | Second-turn binary census**
**Status:** Unconditional
**Summary & key equation(s):** SAM turns, binary clicks under FOUR-38 at cosine −7/9. No nontrivial miss through length 32, from parity runs 31 and 32 covering 715,827,883 and 1,431,655,765 normalized words. Also no misses in runs 24,28,30.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, binary.cpp, binary.out, search.md
**Priority:** high

**FOUR-46 | Odd-cycle obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary buffers as FOUR-45 with odd q≥9 dividing the last nonzero lag difference require length >2q+1. A single defective step forces all circular lag differences nonzero. A triangular count excludes the terminal lags, giving 55 samples for SAM turns one and two.
**Artifacts:** REPORT.md §One further binary sample, energy.md, outbox.jsonl
**Priority:** high

**FOUR-45 | Binary circular cap**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, binary real buffers, odd q≥3 dividing last active b_j, require length >2q by recentering the cyclic sum and treating diameter pairs separately. SAM rational turns give q=3^(sum of distinct positive turn numbers).
**Artifacts:** REPORT.md §Longer guarantees from energy and orientation, energy.md
**Priority:** high

**FOUR-44 | Three-step orientation loss**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM for any n two-dimensional vectors with coordinates in [−1,1], final nonzero antisymmetric lag satisfies |b_j|≤4n/3 by quarter rotations and subadditive dot-product loss. SAM consequence for trits, turns one and two guarantee direction through n=20.
**Artifacts:** REPORT.md §Longer guarantees from energy and orientation, energy.md, outbox.jsonl
**Priority:** high

**FOUR-41 | Multiple-turn certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM, integral samples of magnitude ≤B in 0…N. A nonzero J missed by distinct positive turns T of arccos(1/3) at one-sample delay has final active j≥1+|T| and 3^(sum T)≤2B²(N+1−j), binary bound N+1−j. Turns 1,2 jointly suffice through trit length 16.
**Artifacts:** REPORT.md §Several SAM turns as one test, turns.md
**Priority:** high

**FOUR-08 | First signed miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, signed trits under FOUR-03 with full powers and delayed probe at arccos(1/3). Active final b_N ensures one turn suffices. Exhaustion through length 3 and length-4 pair (1,0,1,1) and (1,1,−1,1) show the first nontrivial miss J=2−3x at x=2/3.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, HANDOFF.md, outbox.jsonl records 3–4, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-09 | First binary miss**
**Status:** Unconditional
**Summary & key equation(s):** SAM phase, binary samples under FOUR-03 with full powers and delayed probe at arccos(1/3). Exhaustion through length 8 and 001011100 versus 100001011 at length 9 yield first miss J=3x²+x−2 at x=2/3. Both FOUR-08 and FOUR-09 separate at turn two.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, HANDOFF.md, outbox.jsonl record 4, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-13 | Delay limitation**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-11, N>1. Integer delays cannot attain equality. Nearest quadrature bins at delay d lose ≤π√(N Σ k²)/(2d) in minimum gain. Delay N half-grid attains squared gain N/2.
**Artifacts:** REPORT.md §Sharp stability bound and its only frequency grid, outbox.jsonl
**Priority:** high

**FOUR-16 | Sign census**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-14 for real filters bounded by one attaining ±i on jπ/m, 1≤j<m. No shorter filter for m=3,6,…,39 by exact cyclotomic half-sum matching, covering N≤38 with FOUR-15.
**Artifacts:** signs.py, signs.out, search.md, REPORT.md §Allowing either direction of the quarter turn
**Priority:** high

**FOUR-17 | Three-bin filter**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc and SLC for N=3 real buffers, radius 5 as FOUR-12. Corrected FOUR-18. Unit sensitivity enclosed to 15 decimals within 10^−15, real Gram entries within 10^−44 of 2I.
**Artifacts:** filter.py, filter.out, GRID.json, GRID.submitted.json, FOUR_GRID GRID.return, readgrid.py, readgrid.out, REPORT.md §Try the three-bin filter, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-19 | Delay blind bin**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** SAM SLC, N=3 optimal grid, delay 2 has zero middle row. INVERTIBILITY_UNRESOLVED, control_outcome COMPLETED_AS_DECLARED.
**Artifacts:** filter.py, filter.out, BLIND.json, BLIND.submitted.json, FOUR_BLIND BLIND.return, REPORT.md §Try the three-bin filter, ../../reading/02_samcalc_v3_0.py
**Priority:** high

**FOUR-33 | Native compressed certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM SLC product of flattened FOUR-32 tables with frequency 1,3,5 character columns returned exact rows (225,−75,45),(225,75,−45). Bin signs generated on demand without storing the full mask.
**Artifacts:** REPORT.md §Compressed check of the jump, jump.md, jump.py, jump.out, JUMP.json, JUMP.submitted.json, FOUR_JUMP JUMP.return
**Priority:** high

**FOUR-56 | General prime cubes**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes. Four local orders can cross, so the three-element closure argument does not decide whether every P has a component graph.
**Artifacts:** REPORT.md §First local obstruction to this argument, cube.md, cube.py, cube.out, eight.md
**Priority:** high

**FOUR-63 | Relative signs on a spanning tree**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-51 for a binary right loop at squarefree period with static powers known. Test p-integrality of the pair projection of (s+h)/2 for symmetric sum s and signed difference h, since a sign change adds ±h_{pd}. This corrects the draft's test on h alone, insufficient at p=2.
**Artifacts:** loops.md draft graph paragraph, REPORT.md §Squarefree clocks and an exact graph decoder, loopnote.md, loop.py, LOOP.json, LOOP.submitted.json, FOUR_LOOP LOOP.return, readloop.py, readloop.out
**Priority:** high

**FOUR-10 | Direction grouping**
**Status:** Unconditional
**Summary & key equation(s):** SAM recurrence, nonzero finite signed trit words at cosine 1/3. Polynomial values never vanish and equal directions modulo sign suffice to enumerate one representative per bin by multiplicativity of reversal-invariant quotients.
**Artifacts:** REPORT.md §Where one turn loses the answer, directions.py, directions.out, search.md, ../../reading/02_samcalc_v3_0.py
**Priority:** medium

**FOUR-47 | Coefficient screen**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc, necessary conditions for signed trit misses of turns 1 and 2. Lag caps leave 1,4,13 sine-polynomial multiples after sign normalization at n=17,18,19. Shifted energy grids exclude all. At n=20 the ninth candidate (3,−2,2,−3,27) survives grids but fails FOUR-44.
**Artifacts:** lattice.py, lattice.out, search.md, REPORT.md §What a coefficient screen missed, energy.md, ../../reading/02_samcalc_v3_0.py
**Priority:** medium

**FOUR-06 | Click Gram**
**Status:** Unconditional
**Summary & key equation(s):** SAM native matrix product for the delayed sums of FOUR-01 gives exact Gram [[10,3],[3,6]].
**Artifacts:** probes.py, CLICK.json, CLICK.submitted.json, FOUR_CLICK CLICK.return, REPORT.md opening
**Priority:** medium

**FOUR-55 | Crossing test at 24**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-49 with a unit reference click, binary right loop, full static powers and single-bin delayed probes, binary period 24. No nonintegral intersection of two integral sign flips among 88,574 odd trit vectors modulo global sign. Finite search of possible crossings on 3,6,12,24 with optional 4,8.
**Artifacts:** REPORT.md §First local obstruction to this argument, cube.md, cube.py, cube.out, search.md
**Priority:** medium

**FOUR-43 | Larger binary signals**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM, binary clicks longer than 32 samples at cosine −7/9. Existence of a nontrivial hidden direction remains open.
**Artifacts:** REPORT.md §The next turn changes the shortest hidden signal, turns.md, binary.cpp, binary.out
**Priority:** medium

**FOUR-60 | Phase doubling cross-check**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, TWO's four-factor rule on an odd generator class with normalized phase β implies β(4y)=β(2y)β(y)². Thus β(2y)/β(y)² inverts under doubling. Compatibility check on the exchanged phase argument.
**Artifacts:** outbox.jsonl record 19, HANDOFF.md, REPORT.md §Exchange and boundaries, ../TWO/phase_original.md, ../TWO/outbox.jsonl record 31
**Priority:** medium

**FOUR-61 | Corrected parity labels in the block count**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-57. In the case with low orders 4 and 8 both singleton blocks, the order-four odd function occupies odd ticks. Order eight must occupy 2,6 modulo 8. This corrects the swapped labels in the draft of FOUR-57 and retains its four-block bound.
**Artifacts:** eight.md draft count paragraph, REPORT.md §Beyond cube-free clocks corrected count paragraph, fourbits.md
**Priority:** medium

**FOUR-62 | Corrected eight-tick harmonic labels**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM under FOUR-50, binary right loop and marker at zero, period 8. The second harmonic distinguishes {1,5} from {3,7}, the fundamental 2 from 6. This corrects the draft's reversed assignments.
**Artifacts:** loops.md draft P=8 example, REPORT.md §Binary loops on prime-power clocks
**Priority:** medium

**FOUR-02 | Discovery admission fields**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM engine. Installed-scope discovery with automatic payload source binding failed with “Supply exactly the declared retained-result fields”. No control_outcome returned.
**Artifacts:** find.json, find.submitted.json, FOUR_FIND find.return, READING_NOTES.md, REPORT.md §Reproduction and evidence, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md
**Priority:** low

**FOUR-18 | Initial coefficient error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAMcalc local unsuccessful implementation, no control_outcome returned. Three-bin first weight mistakenly scaled by 3/4, giving 0.787,0.698,0.787. Corrected in FOUR-17 before submission.
**Artifacts:** filter_initial.py, filter_initial.out, REPORT.md §Try the three-bin filter, filter.py, filter.out, ../../reading/02_samcalc_v3_0.py
**Priority:** low

**FOUR-20 | Wrapper diagnostics**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM interface. Capability launcher missing target script, supplied full menu used. Initial direct JSON load failed on show footer, recovered by decoding JSON prefix. No control_outcome returned for these local observations.
**Artifacts:** REPORT.md §Reproduction and evidence, readgrid.py, readgrid.out, GRID.return, READING_NOTES.md, GRID.submitted.json, GRID.json, FOUR_GRID GRID.return
**Priority:** low

**FOUR-24 | Half angle error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM, initial 2309-bin active signs omitted parity, leaving 456 nonzero coefficients for the first identity. Local check, no control_outcome returned. Fixed by FOUR-23.
**Artifacts:** initial_sign.py, initial_sign.out, signs.py, REPORT.md §Verification of the first two savings, first.py, first.out, outbox.jsonl records 8–10
**Priority:** low

**FOUR-26 | Incomplete doubling**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at m=4620. Pairing left two central odd sites unassigned, caught by local assertion. No control_outcome returned. Replaced by FOUR-25.
**Artifacts:** second_initial.py, signs2309.txt, REPORT.md §Verification of the first two savings, second.py, second.out, signs.py
**Priority:** low

**FOUR-27 | Verification target error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Outside SAM at m=4620. Reusing first scalar target left 623 nonzero residual coefficients, unchanged on an attempted edit that missed the line. No control_outcome returned. FOUR-25 fixes the complex target.
**Artifacts:** second_target.py, second_target.out, signs.py, REPORT.md §Verification of the first two savings, second.py, second.out
**Priority:** low

**FOUR-42 | Counting assertion**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local C++ diagnostic, no control_outcome returned. Preliminary signed count formula would round down at odd lengths, corrected before odd runs to (3^n+(−1)^(n+1))/4. Enumeration and length-14 return unaffected.
**Artifacts:** search.md, turn.cpp, turn.out
**Priority:** low

**FOUR-48 | Shifted variance fault**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Initial binary constant-removal allowance n/4 invalid on shifted or longer grids. Interrupted after outputs through n=43 and discarded those binary exclusions. Unshifted m≥n grid permits m/4 after removing DC. No control_outcome returned. FOUR-45 and FOUR-46 give independent binary bounds.
**Artifacts:** lattice_initial.py, lattice_initial.out, lattice.py, REPORT.md §What a coefficient screen missed, energy.md, ../../reading/02_samcalc_v3_0.py
**Priority:** low
