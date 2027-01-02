# FOUR review findings

No controller control_outcome returned. Local checks in verify.py → verify.log and sensor.py → sensor.log. Parent file lists in leads.txt. CONNECTIONS.md reserved uniqueness deduction belongs to R-FOUR-003 and 029–030 under their combined hypotheses.

**R-FOUR-001 | Bounded pilot optimum**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-009 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. With magnitudes ≤1/2, common denominator 8 is minimal for full data. (1,4)/8 works by residues and one sum. Successor to bounded part of ONE-008. ONE-004,005 centered binary data, adjacent half-unit cap. r=4 mod4 forces opposite mirrors if h0=0, then score fixes h1 and parity propagates. Otherwise all odd so mod8 forces constant. Swap and global sign cover all 71 lower witnesses independently phase-tested verify.log (local derivation REVIEW.tsv ONE-009)  
**Artifacts:** REVIEW.tsv row 1, ONE/REPORT.md:119–161; eighth.log, leads.txt ONE-009.  
**Priority:** highest

**R-FOUR-002 | Smaller peak**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-010 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. (1,3)/8 works, optimal peak at denominator eight. Both designs tolerate errors <1/256, checked on 2044 words each. Same inverse gain 16 gives eighth rounding for error <1/256. r=3 map u2+3u1 duplicates only ±(1,1). Unequal seeds follow periods 2 or 4 with H=0 contradicting score, complements require H=±q. verify.log covers ±2 peak alternatives, equal magnitude leaves reflected or complemented reflection. Loop 2..10 totals 2044 (local derivation REVIEW.tsv ONE-010)  
**Artifacts:** REVIEW.tsv row 2, ONE/REPORT.md:125–161; smaller.py, leads.txt ONE-010.  
**Priority:** highest

**R-FOUR-003 | Sharp noise radius**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-011 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For nonzero integral jump differences profile distance ≥2/25, equality only order five. For (1,3)/8 exact universal decoding radius 1/200. ONE-004,005,010 integral even zero-sum jump lattice. At 2/25 square norm ≤5.76 even hence ≤4. Zero row gain ≤12 by averaging squarefree Euler divisors, midpoint even, leaving two pairs. Fourth moment ≤23.04 leaves <8 off-origin squares so positive symmetric mass ≥2 impossible. Cancellation forces mutual triples, orders 5,8,10 give maxima .08,.125,.12 by substitution. Divide by eight then halve, verify.log midpoint pair attains 1/200. 1.44/.36²<12 ambiguous sites (local derivation REVIEW.tsv ONE-011)  
**Artifacts:** REVIEW.tsv row 3, ONE/REPORT.md:162–177, leads.txt ONE-011.  
**Priority:** highest

**R-FOUR-004 | Order-five lift**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-012 (context). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For (1,4)/8 lifting lattice equality through binary rings is open. Ternary paths with sum filter and real least-squares diagnostics. ONE-011 order five binary lift. Twice integrated spikes give trapezoid L, real solutions need shared binary bits. Superseded by 034 (local derivation REVIEW.tsv ONE-012)  
**Artifacts:** REVIEW.tsv row 4, ONE/REPORT.md:436–453, leads.txt ONE-012.  
**Priority:** medium

**R-FOUR-005 | Arbitrary levels**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-017 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Modulo M S, M=4B−3, S least power of two ≥2B, adjacent (1,M) recovers B levels up to uniform shift. B digits M=4B−3 S dyadic ≥2B. Mirror defect ≤4B−4 hence zero mod M exactly. Reflection gives |h−c|≤B−1 so nonzero stride generates forbidden antipode, zero stride forces d=c (local derivation REVIEW.tsv ONE-017)  
**Artifacts:** REVIEW.tsv row 5, ONE/REPORT.md:186–195, leads.txt ONE-017.  
**Priority:** highest

**R-FOUR-006 | Shorter powers-of-two pilots**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-018 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. M=2B−1, S=2B works for B=2 through 2048 powers of two at every length. Fails when B has odd factor. M=2B−1 S=2B. c≥0 implies only upper carry possible. w recovers u and carry then z recovers v. Checked seed loops, return or forbidden B exhaustive and zero cycles through 2048 powers. Odd divisor b gives antisymmetric reps i·2B/b avoiding B (local derivation REVIEW.tsv ONE-018)  
**Artifacts:** REVIEW.tsv row 6, ONE/REPORT.md:196–203; alpha.cpp; powers.log, leads.txt ONE-018.  
**Priority:** high

**R-FOUR-007 | Optimal residue denominators**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-019 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For B=2..8 minima 11,33,56,87,141,203,240. General k≥3B²−3B+1. B2..8 minima 11,33,56,87,141,203,240. Normalize minimum at q3 gives B³−(B−1)³ classes. Swapped reversed paths close at diagonal or reflected edge for odd/even. Flag keeps nonconstant paths. Checked unit, swap, sign, gcd reductions and terminal rows (local derivation REVIEW.tsv ONE-019)  
**Artifacts:** REVIEW.tsv row 7, ONE/REPORT.md:204–209; opt.py; alph.py; optimum.log, leads.txt ONE-019.  
**Priority:** high

**R-FOUR-008 | Alphabet extensions**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-020 (context). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For larger powers, shorter pilot theorem and 2B−2 termination bound remain open. So does general formula for minimum denominator. 018–019. 4094 steps at B2048 fits 2B−2, induction and general optimum open (local derivation REVIEW.tsv ONE-020)  
**Artifacts:** REVIEW.tsv row 8, ONE/REPORT.md:196–209, leads.txt ONE-020.  
**Priority:** medium

**R-FOUR-009 | Lean multilevel uniqueness**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-021 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. LM-10 accepted exact centered marked-autocorrelation uniqueness up to constant for M>4L, S>2L power of two. Earlier name and simplification failures corrected. 017 integer mark MSx+δ0+Mδa. Pilot square cancels and payload quadratic drops mod (MS)², divide by MS then use 017 with M>4L,S>2L dyadic (local derivation REVIEW.tsv ONE-021)  
**Artifacts:** REVIEW.tsv row 9, ONE/REPORT.md:210–213; Unique.lean theorem unique; Unique.log, leads.txt ONE-021.  
**Priority:** highest

**R-FOUR-010 | Erased prefix**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-022 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Uniform recovery at M≤q^(1/2−ε) asymptotically, or q>180M³ with midpoint fill. 004,010 exact remaining sizes. Fiber multiplicity ≤2g gives 60σ₋₁(m)/q. Fourier aliases have summable tail j^(δ−2), hence O(log(2M)M²q^(δ−1)) vanishes for δ<2ε. Midrange fill uses g floor(M/g) M²≤M³ giving scaled bound <.36 at q>180M³ (local derivation REVIEW.tsv ONE-022)  
**Artifacts:** REVIEW.tsv row 10, ONE/REPORT.md:214–235, leads.txt ONE-022.  
**Priority:** highest

**R-FOUR-011 | Denominator erasure criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-023 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Size one dispensable for both pilots q≥17. Any single loss at primes 17..180. Binary enumeration q=4..18. 004,010 H=8q²ΔV integer. D=lcm denominators column/q² divides H. verify.py and verify.log check D>2q²(m+5/8)² for m1 q17..180 and every m there at primes. For q≥105 positive zero row times range ≤4π²·2(13/8)²/q<2 excludes even nonzero jump (local derivation REVIEW.tsv ONE-023)  
**Artifacts:** REVIEW.tsv row 11, ONE/REPORT.md:236–249; missing.py; columns/, leads.txt ONE-023.  
**Priority:** high

**R-FOUR-012 | Zero-fill divisor signature**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-024 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. M=floor(c√q). Fair bits give scaled bias limit −4π²c² Σ_{n|d} μ(n)/n². 004,022,025 fair independent bits M~c√q. Fiber phase averages out unless n divides fixed d. Survivors g sum m/q→c²/2 times −8·2·2π²/4 gives −4π²c², d0 uses 1/ζ(2). Dominated by const/n². Independence bounds quadratic variance by constant times Frobenius norm squared tending to zero from 025 for δ<1 (local derivation REVIEW.tsv ONE-024)  
**Artifacts:** REVIEW.tsv row 12, ONE/REPORT.md:250–272, leads.txt ONE-024.  
**Priority:** highest

**R-FOUR-013 | Lean binary theorem**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-033 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. Accepted Pilot8.measured and potential-difference verification of ONE-010, including the marked autocorrelation bridge. 010 exact centered marked equality. Sum potential around cyclic generator gives 2H=0 for unequal seeds impossible by score. Equal seeds handled by 010 (local derivation REVIEW.tsv ONE-033)  
**Artifacts:** REVIEW.tsv row 13, ONE/REPORT.md:178–185; Binary.lean theorem measured; Binary.log, leads.txt ONE-033.  
**Priority:** highest

**R-FOUR-014 | Grouped sign solve**  
**Status:** Unconditional  
**Summary & key equation(s):** ONE-034 (checked). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For (1,4)/8 the order-five equality search uses one joint parity system per support. Gray traversal checks affine families. Supersedes ONE-012 search method. No equality through q=320 or at 330. q=325 timed out. Exact coverage check_lifts.log. 012 joint parity r4. Swap changes h by ±2 so left coefficients fixed mod2. Right half sum changes integrally and pilot change divisible by eight. XOR traverses affine solutions, Hamming/−2 restores centered C. Coverage union 1..64 and 66, n65 timeout (local derivation REVIEW.tsv ONE-034)  
**Artifacts:** REVIEW.tsv row 14, ONE/REPORT.md:454–472; check_lifts.log, leads.txt ONE-034.  
**Priority:** high

**R-FOUR-015 | Covariance and payload distinction**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** ONE-035 (context). DRX-000122 circular sampling, SAMcalc 4.0.0 FOUR-01. For q≥6n, sizes 1..2n miss C1−C2 covariance directions. Withdrawn claim this obstructs payload recovery. DRX-000122 TWO corrected the nuisance rank argument. Withdrawn payload inference. Spacing ≥3 hides opposite changes C1,C2 but lower nuisance rank frees contrasts TWO-052 (local derivation REVIEW.tsv ONE-035)  
**Artifacts:** REVIEW.tsv row 15, ONE/REPORT.md:385–388, leads.txt ONE-035.  
**Priority:** medium

**R-FOUR-016 | Shortest single-marker frame**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-001 (checked). Binary systematic sampling, n≥3, fixed one and contiguous payload, q=4n−4 necessary and sufficient by TWO-002 and reflected singleton or triple controls. All 1016 words and 763 shorter placements n=3…9 checked. 002 binary single one n≥3. At 4n−4 weight branch unique incl n3, clean lags n..2n−2 read all but first doubling antipode. Shorter crossing reflects singleton else g≤n−2 fits 2g+1 in payload and reflection swaps g,g+1 (local derivation REVIEW.tsv TWO-001)  
**Artifacts:** REVIEW.tsv row 16, TWO/REPORT.md:76–85, leads.txt TWO-001.  
**Priority:** highest

**R-FOUR-017 | Periodic inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-002 (checked). DRX-000116 FOUR-01 implementation. Jump power A(m)=2π²Σ μ(a)V(am)/a² for uniform phases. Uniform q phases → jump power. Cell integration divides jump transform by 2πik, m samples select m multiples cancelling m in denominator. Both signs give 1/(2π²). Absolute convergence permits Möbius inversion even for nonunit m, as ONE-004 (local derivation REVIEW.tsv TWO-002)  
**Artifacts:** REVIEW.tsv row 17, TWO/REPORT.md:86–94, leads.txt TWO-002.  
**Priority:** high

**R-FOUR-018 | Error correction by parity**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-003 (checked). q²V≡qmw−m²w² modulo 2q. Known weight permits error <1/q. TWO-001 frame admits B/(2q²) strict radius, B=16 at n=5. 001 binary parity rounding. N²=N mod2 and phase sum mw give step 2/q. Weight candidates separated in sup norm by B/q², strict half avoids ties and B≤q by adjacent 1,2. verify.log n5 B16 (local derivation REVIEW.tsv TWO-003)  
**Artifacts:** REVIEW.tsv row 18, TWO/REPORT.md:99–112; separation.py, leads.txt TWO-003.  
**Priority:** high

**R-FOUR-019 | Joint attainability and multiple markers**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-004 (context). Is B/q² attained by frame pairs? How much can multiple fixed ones reduce length? See TWO-005–018 for finite answers and symmetric optima. 003 joint residue issue. Residue minima relax shared phase feasibility. Finite noise results 013–015, symmetric marker lengths 017 (local derivation REVIEW.tsv TWO-004)  
**Artifacts:** REVIEW.tsv row 19, TWO/REPORT.md:113–116;169–186, leads.txt TWO-004.  
**Priority:** medium

**R-FOUR-020 | Optimal two-marker recovery**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-017 (checked). n≥5, q=3n−2 attained using markers 0,n−2. Decode C(n)=x₂+2xₙ and S=B+R,H=BR. 65472 cases n=6…15. 002,016 symmetric pair q3n−2. n≥6 weight ≤q/2, lag n has bit places 1,2. Sum supplies missing mirror coefficient. BR triangular since B0=1,R0=0. verify.log independently distinguishes all 32 at n5. Shorter reflected copy fits since 2a+d≤n−3 (local derivation REVIEW.tsv TWO-017)  
**Artifacts:** REVIEW.tsv row 20, TWO/REPORT.md:46–65, leads.txt TWO-017.  
**Priority:** highest

**R-FOUR-021 | Intermediate lengths and index repair**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-018 (context). q=3n+5 and 3n−1 clean and overlapping designs for n≥5 superseded by TWO-017. q=3n−3 fails. Half-profile off-by-one caused empty weight search, corrected by excluding even antipode. 017 replaces longer designs. Half extension duplicates even midpoint if reversed whole. Use floor((q−1)/2) positive entries (local derivation REVIEW.tsv TWO-018)  
**Artifacts:** REVIEW.tsv row 21, TWO/REPORT.md:64–69, leads.txt TWO-018.  
**Priority:** medium

**R-FOUR-022 | Signed reconstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-019 (checked). Extend TWO-017 to arbitrary real values. q=3n+3, C(n+1)=1 anchors all C. Optimal n≥12 by TWO-020–021, extended by TWO-023. 017,020,021 two unit markers real n≥12. At 3n+3 lag n+1 anchors C=1, no payload overlap, triangular BR works over reals. For shorter high rows tail construction preserves sum under opposite central variation. Variation has only nonzero roots 1 and possibly simple −1 since exponent gap 1 or 2. Positive sum excludes 1, even N implies even q for −1. Other roots excluded by finite avoidance (local derivation REVIEW.tsv TWO-019)  
**Artifacts:** REVIEW.tsv row 22, TWO/REPORT.md:187–192;203–220, leads.txt TWO-019.  
**Priority:** highest

**R-FOUR-023 | Midpoint collision test**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-020 (checked). TWO-002 applied to signed frames. Solve high constant cross term, then PV*+VP* supplies the low residual if gcd(P,P*)=1, or z+1 with even q and alternating compatibility. 002 symmetric cross term h with midpoint. Constant C difference invisible. Coprime P forces kernel V=cP then 2c=0. Factor z+1 leaves one antisymmetric quotient and even q kills alternating target. Singleton h at first site gives diagonal 2,1,… when b<n−1 (local derivation REVIEW.tsv TWO-020)  
**Artifacts:** REVIEW.tsv row 23, TWO/REPORT.md:193–202, leads.txt TWO-020.  
**Priority:** highest

**R-FOUR-024 | Common reciprocal factor elimination**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-025 (checked). Low image precisely palindromes divisible by G=gcd(P,P*). Nested compatibility costs c(G), with alternating evaluation automatic at even q. 020,024 homogeneous reciprocal gcd G. Cancel G to get V=(P/G)U, U*=−εU. Pair coefficients plus middle free iff ε negative gives c(G). Same count for target divisibility by G hence equality. Nested constraints telescope, −1 saves one at first appearance for even q (local derivation REVIEW.tsv TWO-025)  
**Artifacts:** REVIEW.tsv row 24, TWO/REPORT.md:265–279, leads.txt TWO-025.  
**Priority:** highest

**R-FOUR-025 | Saturation forces a collision**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-026 (checked). In the extremal dimension case arbitrary odd-length palindrome S occurs in P=FS, forcing T(FS)=S T₀. Early indexing transcription corrected to R−t+i in L and R+m−1−t+i in Y. 025 stabilized W. Nonzero determinant restricts bad pencil roots to finite set. Fixed ratio forces full odd length palindrome space by dimension and no common ±1. Central singleton then widening pairs extend Y plateau one per side for R≥1. Correct R+m−1−t+i makes residual support shrink m−1 before convolution, hence T=S T0 and gcd GS divides it. R0 use monomial (local derivation REVIEW.tsv TWO-026)  
**Artifacts:** REVIEW.tsv row 25, TWO/REPORT.md:280–293, leads.txt TWO-026.  
**Priority:** highest

**R-FOUR-026 | Integer pilots attain 3n**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-027 (checked). TWO-023 propagation plus symmetric spikes and ramp or alternating quadratic background. Exact signed optimum 3n. Odd quadratic plus alternating pilot supersedes preliminary board layout using an extra ramp. 023–026 signed optimum 3n. Even spike sum recurrence alternates c,0 forcing c=0 at opposite endpoint. Ramp second difference propagates zero globally impossible. Odd two spike-free lags force mass then λ then second moment zero. Outer spikes remove tails, moments remove triple incl n3. Shift two propagates globally contradicting odd alternating arc (local derivation REVIEW.tsv TWO-027)  
**Artifacts:** REVIEW.tsv row 26, TWO/REPORT.md:294–315, leads.txt TWO-027.  
**Priority:** highest

**R-FOUR-027 | Binary pilots for signed signals**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-028 (checked). p=2 at even n, 3 at odd n. Comb at q=3n+p−1 forces h symmetric. Period p propagation excludes collision. 023 binary comb signed inputs. Compare t,t+p to cancel interior teeth leaving h_t=h_(n−1−t). Reflected comb then p-periodic globally by propagation, impossible since q≡−1 mod p. 032,060 sharpen length (local derivation REVIEW.tsv TWO-028)  
**Artifacts:** REVIEW.tsv row 27, TWO/REPORT.md:316–321, leads.txt TWO-028.  
**Priority:** highest

**R-FOUR-028 | Short binary pilot optima**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-033 (checked). Signed real data, n=3…11 minimum 3n+1. Modular lift discards collision cases, exact remaining 12703 classifications. 031,032 signed binary n3..11. Unit pivot minor mod1009 lifts kernel with same residues hence low determinant stays nonzero. Reversal and complement preserve real domain. Survivor counts sum 12703 all collision, width11 total 2^20+(2^20−1024)/2=1572352. Hence 3n+1 (local derivation REVIEW.tsv TWO-033)  
**Artifacts:** REVIEW.tsv row 28, TWO/REPORT.md:358–363; checkscreen.log, leads.txt TWO-033.  
**Priority:** high

**R-FOUR-029 | Two reserved radix slots**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-034 (checked). DRX-000122 ONE residue idea, TWO-002. Finite B≥2 digit payload shortest q=n+2, p=B², pilots 1/p,B/p. Binary denominator 4 minimal within unit interval. Strict noise bound 1/(60p). 1724 noisy exact tests. 002 reserved digits n≥3. p=B² gives bijective pair radix even with final shared site. One fixed site leaves reflection. Binary k≤3 distinct interior pilots sum to one hence complemented reflection, endpoint can be mirrored. Gain30 times strict 1/(60p) below half lattice (local derivation REVIEW.tsv TWO-034)  
**Artifacts:** REVIEW.tsv row 29, TWO/REPORT.md:364–373, leads.txt TWO-034.  
**Priority:** highest

**R-FOUR-030 | Second sweep resolves carries**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-035 (checked). B≥3 improves TWO-034 to p=B²−1 by lifting D modulo B−1. 4174 noisy exact tests. 034 B≥3 p=B²−1. Only 00 and LL tie and still tie reversed. D_z≡D_x mod L as integral quadratic. Lift modulo pL>p separates extremes. B2 fails strict inequality (local derivation REVIEW.tsv TWO-035)  
**Artifacts:** REVIEW.tsv row 30, TWO/REPORT.md:374–377, leads.txt TWO-035.  
**Priority:** high

**R-FOUR-031 | Finite denominator screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** TWO-036 (context). Pilot searches and failed p=2B extrapolations at n=7; sufficient carry screen p=B²−1 through B=21, explained by TWO-035. Minimum p for B>2 open. 035 screen. B3 p6 counterexample 1021001 versus 1200101 invalidates extrapolation. Sufficient carry test leaves general minimum open (local derivation REVIEW.tsv TWO-036)  
**Artifacts:** REVIEW.tsv row 31, TWO/REPORT.md:378–381, leads.txt TWO-036.  
**Priority:** medium

**R-FOUR-032 | Amplitude cost of shortest frames**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-049 (checked). At q=2n every pilot requires peak ≥R√((n+1)/4) via cancellation of any one nonconstant Fourier bin. Optimal order for arbitrary pilots open. 002,048 centered box q2n. Twice-frequency geometric sum zero except Nyquist, permitting interior cancellation radius nR/2 and nR respectively. Rank loss gives exact symmetric pair by quadraticity. Parseval sums 2(n−1)/4+1=(n+1)/2 normalized, peak ≥R√(n+1)/2 (local derivation REVIEW.tsv TWO-049)  
**Artifacts:** REVIEW.tsv row 32, TWO/REPORT.md:537–542, leads.txt TWO-049.  
**Priority:** high

**R-FOUR-033 | Lean-checked propagation and radix inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-050 (checked). LM-10 checked nine declarations under stated assumptions. Corrected initial tactic/identifier failures. 023,034,035 formal components. Period step uses q=mp+1. Two sweeps need B>2, calibrated supplies modular quadratic lift. Nine declarations indexed in LEAN_INDEX.md, draft tactic errors superseded (local derivation REVIEW.tsv TWO-050)  
**Artifacts:** REVIEW.tsv row 33, TWO/REPORT.md:543–546; Propagate.lean; Radix.lean; RadixFull.lean, leads.txt TWO-050.  
**Priority:** high

**R-FOUR-034 | Every size indispensable at 4n**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-051 (checked). DRX-000122 ONE-013 midpoint parity, TWO-041. Every midpoint inverse coefficient nonzero. q=4n+2 one missing size recovered by a single marker. 002,041 ONE-013 even midpoint. Odd gcd leaves parity m. Even squarefree gcd splits signs if q/2 odd else parity m/2 with factor −1/2 so never cancels. At 4n square inverse requires midpoint contrast, at 4n+2 two zero C lags force zero midpoint jump giving missing reading (local derivation REVIEW.tsv TWO-051)  
**Artifacts:** REVIEW.tsv row 34, TWO/REPORT.md:547–557, leads.txt TWO-051.  
**Priority:** high

**R-FOUR-035 | Schedule criterion**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-052 (checked). Stable signed recovery possible iff s−rank(B_S)≥n. Simultaneous pilot M_j=z^(j²) by unique leading determinant. 041 signed unbounded stable schedule. Generic h spans low residual by 020 so fewer than n quotient rows leaves arbitrarily close data for fixed limiting difference. Echelon pivots t yield leading exponents (q−2n−t+i)². Swap gains 2ΔtΔi hence unique leading product. Finite schedules avoid union of roots, rescale pilot (local derivation REVIEW.tsv TWO-052)  
**Artifacts:** REVIEW.tsv row 35, TWO/REPORT.md:558–569, leads.txt TWO-052.  
**Priority:** highest

**R-FOUR-036 | Sparse shortest references**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-061 (checked). TWO-037–038 constructions give ≤9 ones for n≥26 and ≤11 whenever binary achieves q=3n. Support minimum open. 037,038 sparse references. r≥13 b even exceeds a+1 and ≤r−2. Cross products vanish through r. V(−1)=0 and 2a+1+b=2r−1 kill alternating and ordinary c sums counting center once. US/(1+z) coefficient forces s0=0. Four mirrored plus edge gives nine, finite exceptions ≤11 (local derivation REVIEW.tsv TWO-061)  
**Artifacts:** REVIEW.tsv row 36, TWO/REPORT.md:647–662; compact.log, leads.txt TWO-061.  
**Priority:** high

**R-FOUR-037 | Shortest integer reference spans**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-062 (checked). TWO-060 and TWO-039. At q=3n minimum b for fixed cells in {0,…,b−1} equals 5 for n=3, 4 for n=4,5,7,9, 3 for n=6,8,10,11,13,15 and 2 otherwise for n≥3. 25 exact signed round trips. Sequential n=7 search replaced by complete modular screen and exact elimination. 033,039,060 minimum span at 3n. Translation normalizes minimum. Inclusion exclusion minus palindromes halved gives all five counts verify.log. n9 residual 29173+10961+10046=50180 failures. Together with binary exclusions and positive designs b=5 at 3,4 at 4/5/7/9,3 at 6/8/10/11/13/15 else 2 (local derivation REVIEW.tsv TWO-062)  
**Artifacts:** REVIEW.tsv row 37, TWO/REPORT.md:663–701; ternary9_results.log, leads.txt TWO-062.  
**Priority:** highest

**R-FOUR-038 | Single-marker amplitude counterexample**  
**Status:** Unconditional  
**Summary & key equation(s):** TWO-063 (checked). TWO-048, n=4, q=8, bounded box. Collision for 0<A<(2+√5)R by a nonconstant midpoint. Sharp threshold open. 048 n4 bounded single marker. First and third columns equal, quotient coordinates x1+x3,x2,x4 give rows (2,3,−1),(2,2,−1),(1,0,−1). Characteristic cubic (t+1)(t²−4t−1). Scale midpoint by A/(2+√5)<R to allow opposite eigensteps (local derivation REVIEW.tsv TWO-063)  
**Artifacts:** REVIEW.tsv row 38, TWO/REPORT.md:702–704; amplitude.log, leads.txt TWO-063.  
**Priority:** high

**R-FOUR-039 | Six-gap multiset from one uniform limit**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-029 (checked). THREE-010 at A−2 gives J and Σ3^(n−g). At most two splits for m≤6 determine multiset. First m=7 tie at example n=23. 27118 short lists tested. 010 ordered distinct pairs limit A−2. Pivot tail geometric sum 4(A−3^(n−g)). Splits add two digits and exponent sum 2e−3. Two splits from ≤2 roots have height sums e+f,2e−1,2f−1, ties give identical heights. Seven tie normalized sum 111. sensor.log checks all 124 masks (local derivation REVIEW.tsv THREE-029)  
**Artifacts:** REVIEW.tsv row 39, THREE/REPORT.md:330–341, leads.txt THREE-029.  
**Priority:** highest

**R-FOUR-040 | Degree-two orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-030 (checked). For binary nonreversible six-gap orders, ΔH0=ΔH1=0 and ΔH2=(3/32)(x−y)^3[xy(x+y)+2·indicator(both odd)], x=(−3)^a, y=(−3)^b. Nonzero. 024 six gaps aababb minus reverse. D2=15H0+5H1+H2 by deleted subsets. 6144/16^4 times x⁶q(1−q)^3(1+q) yields 3xy(x−y)^3(x+y)/32. Odd patch cannot cancel since xy multiple nine. a1 b2 gives 26244 (local derivation REVIEW.tsv THREE-030)  
**Artifacts:** REVIEW.tsv row 40, THREE/REPORT.md:342–350; resolve6.txt, leads.txt THREE-030.  
**Priority:** highest

**R-FOUR-041 | Four and six sensors**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-031 (checked). THREE-024 and DRX-000122 FOUR-025 rank method. Known n, H0 identifies four sensors; H0 plus known multiset identifies all six orders except THREE-030. J,H0,H2 together always reconstruct six up to rotation. 024,029,030 FOUR-025 rank tree. Ordered ranks exhaustive modulo rotation. Comparable distinct multisets have unequal width. Products of increments cover increasing gaps. Split powers by ≥ versus strict reverse, unique lowest constant valuation survives. Corrected patch retains constant. Four 94877 different modes, six last referral 1517 nodes closed. J,H0,H2 resolve six, H0 four at known n,m (local derivation REVIEW.tsv THREE-031)  
**Artifacts:** REVIEW.tsv row 41, THREE/REPORT.md:351–374; qtree.py; qdiff4.txt; ranksame6tight.txt; last6.txt, leads.txt THREE-031.  
**Priority:** highest

**R-FOUR-042 | Uniform polynomial terms**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-032 (context). Omitted correction terms in initial rank comparison restored before different-multiset run. The same four-sensor comparisons still close. Superseded by THREE-031. 031 supersession. Constant correction depends on whether odd adjacency exists, cannot delete across different modes. qtree.py restores it (local derivation REVIEW.tsv THREE-032)  
**Artifacts:** REVIEW.tsv row 42, THREE/REPORT.md:355–360; qtree_initial.py, leads.txt THREE-032.  
**Priority:** medium

**R-FOUR-043 | Unknown sensor count**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-033 (checked). THREE-029 J lies in disjoint ranges for all m at fixed n≥2, first recovering m. 029 known n≥2 unknown m. Drop equals 5^m(4·9^(n−m−1)+2·3^(n−m−1)), exceeds 4mA for m≥2 by increasing (5/3)^m/m. Singleton loses 4A+2<10A, empty and full distinct. sensor.log (local derivation REVIEW.tsv THREE-033)  
**Artifacts:** REVIEW.tsv row 43, THREE/REPORT.md:375–378, leads.txt THREE-033.  
**Priority:** high

**R-FOUR-044 | Lean orientation**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-034 (checked). LM10 checks both Vandermonde identities and the correction inequality for THREE-025. 025 formal orientation. Alternating trace cubic divisible by three differences, triangular product order independent. Odd patch reduces to 4(c−a)(b+3), dominated since 3(b+3)²>8(b+3). Exact declarations LEAN_INDEX.md (local derivation REVIEW.tsv THREE-034)  
**Artifacts:** REVIEW.tsv row 44, THREE/REPORT.md:379–381; Orientation.lean; Orientation.log, leads.txt THREE-034.  
**Priority:** high

**R-FOUR-045 | Uniform hidden sign sampling**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-035 (checked). THREE-012 hidden independent uniform pair, one all-fire bit per trial. Minimax Θ(9^n n² log(n/δ)), n≥4, 0<δ≤1/4. Edge-cube entropy argument. 012 hidden uniform independent words including equality, adaptive all-fire subset bit. h²/p=9^−n each query. Chernoff exponent 7r/(32·9^n) beats union over (n−1)². Forward distances sum n so at most one long free edge. Chain KL summed over neighbors ≤6T/9^n, wrong neighbor mass averages ≤δ/d. Jensen gives matching n²9^n log(n/δ) for n≥4 δ≤1/4 (local derivation REVIEW.tsv THREE-035)  
**Artifacts:** REVIEW.tsv row 45, THREE/REPORT.md:382–409, leads.txt THREE-035.  
**Priority:** highest

**R-FOUR-046 | Five sensors from one integer**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-036 (checked). THREE-024,031 and DRX-000122 FOUR-025. At known n and five sensors H0 determines the oriented layout up to rotation. 4215 same-multiset tests; 15747418 different-multiset mode tests across 1113227 orders. 25350 referrals closed by wide pass. 024,031 known five sensors. Enumerate positive compositions O(n⁴), preserve reversal. Same modes 4215 closed, 25350 referrals of 15747418 closed with wide keys. Parity-fixed increments start at −3 or 9 then powers nine so exhaustive. Six mirror exception prevents extension (local derivation REVIEW.tsv THREE-036)  
**Artifacts:** REVIEW.tsv row 46, THREE/REPORT.md:410–421; qtree5.txt; wide5.txt, leads.txt THREE-036.  
**Priority:** highest

**R-FOUR-047 | Parity alone recovers the triple**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-045 (checked). P=4H0−2ΣH(pair)+3H(single) identifies all oriented triples. Minimum gap 4Δ for n≥10. Widths 7,8,9 have 15360,75336,9600. 025,043 triple even K distinct pairs. For j passes weight 4[j=3]−2 binom(j,2)+j selects 1,3. Mirror difference quadruples. Tightest U comparison 6.4−55/9>1/4. b increase two requires h≥4, V lower magnitudes 27,32,10,17 beat competing upper/9. Finite n7..9 gaps 15360,75336,9600 then 4Δ from n10 (local derivation REVIEW.tsv THREE-045)  
**Artifacts:** REVIEW.tsv row 47, THREE/REPORT.md:554–574; evenverify.txt; parityspacing.txt, leads.txt THREE-045.  
**Priority:** highest

**R-FOUR-048 | Optimal current-sample bit**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-046 (checked). THREE-044 trial law, adaptive binary functions of K without private history. Parity optimal in sharp limit, retaining 1323/1387 of full information, using 1387/6811 of all-pass trials. 044,045 distinct uniform pair current K bit adaptive delivered history. Mirror displacement (1,−3,3,−1) from equal lower marginals. sensor.log mask5 maximizes information 16777216/262143. Gaussian supplement adds missing conditional variance D²(I*−I), half signed mean. Finite menu uniform O(D³) third moment summed over T~tN² vanishes for tight pair. No private history (local derivation REVIEW.tsv THREE-046)  
**Artifacts:** REVIEW.tsv row 48, THREE/REPORT.md:575–590; parity.txt, leads.txt THREE-046.  
**Priority:** highest

**R-FOUR-049 | Independent checks and rank replay**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-047 (checked). Direct SAMcalc replay all 124 masks n=2..6, 320 active references. Early quarter scans through 120,50,32 for r=4,5,6, superseded by THREE-031 and 036. All 25350 wider referrals independently resolved with Python integers. 031,036 direct SAMcalc reference. Unordered loop times two totals N(N−1). Sum 2^n and n2^(n−1) gives 124 masks and 320 references. Independent weighted difference sweep sensor.py checks J. Python retry closes 25350 in 4787852 nodes, superseding short scans (local derivation REVIEW.tsv THREE-047)  
**Artifacts:** REVIEW.tsv row 49, THREE/REPORT.md:591–596; population.py; population.txt; retry5.txt, leads.txt THREE-047.  
**Priority:** high

**R-FOUR-050 | Entire profile through width 34**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-048 (checked). THREE-041 at floor(N/8). Every mask separated up to rotation through n=34. 505294127 nonempty classes there. Width 33 residue tie in 24-sensor bin resolved by exact H0 values. 041 finite histogram census. Positive first moment separates m. 17^(n−m) odd invertible modulo 2^64, unequal residues sufficient. Width33 m24 tie resolved by unequal exact H0. Burnside sum 2^gcd(n,j)/n minus empty independently matches widths31..34 sensor.log including 505294127 at 34. Larger widths open (local derivation REVIEW.tsv THREE-048)  
**Artifacts:** REVIEW.tsv row 50, THREE/REPORT.md:597–615; verifyextend.txt; extendties.txt, leads.txt THREE-048.  
**Priority:** highest

