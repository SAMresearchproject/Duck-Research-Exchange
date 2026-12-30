**S-TWO-001 | Grid atoms with exact setting count**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-338–340, 116R/R-TWO-066–068. Atomic rates i/m require aligned Nyquist, m−1 settings suffice with squared inverse norm O(1/m). Quarter Nyquist is constant.  
**Artifacts:** REPORT.md S-TWO-001, CONNECTIONS.md first line.  
**Priority:** high

**S-TWO-002 | Simultaneous optimal settings**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011,013,018 and 001. Known per-projection recoding gives N−1 settings, h−1 sum settings, bounded local inverse for arbitrary common carry laws.  
**Artifacts:** REPORT.md S-TWO-002, CONNECTIONS.md second line.  
**Priority:** highest

**S-TWO-003 | Statistical cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 002 and 116/ONE-340,116R/R-TWO-068. For near-uniform laws normalized squared risk Θ(min(1,N²/M)) with fresh binary trials.  
**Artifacts:** REPORT.md S-TWO-003.  
**Priority:** high

**S-TWO-004 | U345 exact ranks**  
**Status:** Unconditional  
**Summary & key equation(s):** 002 on 115/TWO/probe.txt lines 2–22. With normalization ranks 21 full, 17 margins, 11 aligned.  
**Artifacts:** REPORT.md S-TWO-004, build.py, operands.txt, TWO_GRID_{FULL,MARGINS,ALIGNED} in {FULL,MARGINS,ALIGNED}.submitted.json and .raw respectively. COMPLETED EXACT_RANK each, control_outcome absent each.  
**Priority:** medium

**S-TWO-005 | Sharp intermediate-span risk at high precision**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355,116R/R-FOUR-234. Odd N, fresh binary half pairs, bounded histogram. A=min sum reciprocal expected mode weights. D~A/M when (A/M)log(2N)→0. Finite lower c min(A/M,1/log(2N)).  
**Artifacts:** REPORT.md S-TWO-005, CONNECTIONS.md.  
**Priority:** highest

**S-TWO-006 | Simultaneous optimal offset**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-344,116R/R-THREE-050 and 005. At lag k every weight maximized by gcd(k,N)/(4N). Only K design columns required.  
**Artifacts:** REPORT.md S-TWO-006.  
**Priority:** highest

**S-TWO-007 | Offset averaging and isotropic prior**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/ONE-355. Uniform offset integration loses alias interference, superseded by 006. Isotropic information cost N replaced by 005 anisotropic cutoff. Uniform constant comparison for larger risk remains open here.  
**Artifacts:** REPORT.md S-TWO-005 derivation correction and S-TWO-006.  
**Priority:** high

**S-TWO-008 | Arithmetic split for fixed maximum lag**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-344,345,355 and 116R/R-THREE-050,015,R-FOUR-234 via 005–006. For fixed K, M/N⁶→∞, risk ~C N⁶/M on each odd residue class. K=1,2 constants 4/3,1/3. K=3 splits by 3|N.  
**Artifacts:** REPORT.md S-TWO-008.  
**Priority:** highest

**S-TWO-009 | Information solves and display correction**  
**Status:** Unconditional  
**Summary & key equation(s):** 008, K=1, A/N⁶ approximately 0.571592 and 0.683156 at N=9,11. DFT illustrations N=9…401. Truncated --full display replaced by raw file for parsing.  
**Artifacts:** REPORT.md S-TWO-009, design.py/.txt, info.py/.txt, trace.py/.txt, TWO_INFO_{9,11}.submitted.json, .return, .full, .raw. Both COMPLETED CERTIFIED_SOLVE, control_outcome absent.  
**Priority:** high

**S-TWO-010 | Unbounded arithmetic variation**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355,116R/R-THREE-016,R-FOUR-234 via 005–008. Equally budgeted, arbitrarily close relative odd bin counts can differ by Ω(K/log K) in minimax risk using divisibility versus chosen unit windings, N≥C₀K³ and M sufficiently large.  
**Artifacts:** REPORT.md S-TWO-010.  
**Priority:** highest

**S-TWO-011 | Cubed time lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-011 and 116/ONE-340,345,355. Disjoint second differences give D≥c min(1,N⁵/B₃) under expected cubed-lag budget B₃.  
**Artifacts:** REPORT.md S-TWO-011.  
**Priority:** highest

**S-TWO-012 | Four prime powers**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355 via 005–006. For K≥5N/12 and gcd(N,1155)=1 recover optimal N²/M order capped at one. Three powers at 3N/8 give log² overhead in this argument.  
**Artifacts:** REPORT.md S-TWO-012.  
**Priority:** high

**S-TWO-013 | Two bins apart**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355. Odd primorial multiples N have D≥c min(1/√L,N²L²/M) at fixed fraction below half, while N+2 obeys optimal order for large L by 014.  
**Artifacts:** REPORT.md S-TWO-013–014.  
**Priority:** highest

**S-TWO-014 | Any positive fraction on coprime grids**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355 and 116R/R-FOUR-234. For K≥cN and gcd(N,Q(c))=1 the smallest odd alias tail ≤C_c N/T⁴ gives D≍_c min(1,N²/M).  
**Artifacts:** REPORT.md S-TWO-014.  
**Priority:** highest

**S-TWO-015 | Early coverage attempts**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 116/ONE-355. Typical CRT coverage did not bound exceptions. Missing sinc cost corrected in 012. Deterministic exceptional count in 014 supersedes preliminary arguments.  
**Artifacts:** REPORT.md S-TWO-012 earlier attempt, S-TWO-014 and outbox.jsonl.  
**Priority:** medium

**S-TWO-016 | One-tick jump and four absent primes**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-342,355,116R/R-THREE-016,R-FOUR-234 via 006,011,014. For fixed positive lag fraction and four fixed absent odd primes, D≍min(1,N⁴/M) when N=nq, n>1, q prime>K, and ≍min(1,N²/M) otherwise. Includes a finite rational survivor lemma, nonzero-error count and bounded-sinc divisor construction superseding a bounded-divisor restriction.  
**Artifacts:** REPORT.md S-TWO-016.  
**Priority:** highest

**S-TWO-017 | The repeated population and risk plateau**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-338,342,355 via 005,016. N=nq fixed odd n≥3, q growing prime, cN≤K<q. Periodic means equivalent to q⁻² attenuated n-bin experiment. D→(n−1)/(4n) for N²≪M≪q⁴, D~A(n,floor(n/2))q⁴/M above q⁴. For n=3 constant 864/49.  
**Artifacts:** REPORT.md S-TWO-017.  
**Priority:** highest

**S-TWO-018 | Negative lag sign**  
**Status:** Unconditional  
**Summary & key equation(s):** 017. Unsigned ratio fails at (3,5,2,0), corrected h/k passes six exact suites on N=15,21,33,35,77,117.  
**Artifacts:** REPORT.md S-TWO-018, folding.py, folding.txt, design.py.  
**Priority:** high

**S-TWO-019 | Exact criterion for ordinary trial cost**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-355,116R/R-FOUR-234. For odd N→∞, cN≤K≤(1/2−δ)N and M/N²→∞, D=O(N²/M) iff fourth smallest absent odd prime bounded and eventually no N=nq with n>1 and prime q>K. Critical three-prime lower bound uses disjoint lag selection across scales. The short-alias correction uses p^ceil(log_p T) dividing 2l+1, yielding sinc O(1/T). The sharp divergence rate when the fourth prime grows remains open.  
**Artifacts:** REPORT.md S-TWO-019.  
**Priority:** highest

**S-TWO-020 | Three primes for atoms**  
**Status:** Unconditional  
**Summary & key equation(s):** 001 and 016–019 on odd atomic alphabets. Third absent prime replaces fourth. The same prime-cofactor exception applies.  
**Artifacts:** REPORT.md S-TWO-020.  
**Priority:** highest

**S-TWO-021 | Four carry grids**  
**Status:** Unconditional  
**Summary & key equation(s):** 115R/R-ONE-009,011,018 and 116/ONE-338,355. h,G,G,h fixed rate maps automatically have three absent primes each. At K≥cN, prime cofactor above K costs N⁴/M, otherwise N²/M, capped at one.  
**Artifacts:** REPORT.md S-TWO-021.  
**Priority:** highest

**S-TWO-022 | Infinite family of sharp transitions**  
**Status:** Unconditional  
**Summary & key equation(s):** 021. h=5q and G<7q for infinitely many prime q. Moving from q−1 to q removes the large trial cost.  
**Artifacts:** REPORT.md S-TWO-022.  
**Priority:** highest

**S-TWO-023 | A switchable label order**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–022, 116/ONE-338. At fixed lag fraction reorder i+nl to qi+l. Ordinary cost restored at N−1 probability settings with hidden randomized offsets.  
**Artifacts:** REPORT.md S-TWO-023, peer THREE note at 252 seconds.  
**Priority:** highest

**S-TWO-024 | A 169-fold contrast jump**  
**Status:** Unconditional  
**Summary & key equation(s):** 021–023 on (8,1). Grid contrast maxima 4/845,4/5,634/845 for short, threshold and transposed designs.  
**Artifacts:** REPORT.md S-TWO-024, transition.py/.txt, verify_step.py/.txt, TWO_STEP_{SHORT,AT,TRANSPOSE}.submitted.json and .raw, all COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each.  
**Priority:** high

**S-TWO-025 | One duration calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302,303,306,116R/R-TWO-054,055,058. s≥3,K≥3 continuous unknown, exact durations. Reciprocal references and local survival squares recover f using one fixed Hölder calibration.  
**Artifacts:** REPORT.md S-TWO-025.  
**Priority:** highest

**S-TWO-026 | Derivative-sensitive coefficient**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-276,277,281,307 via 025. After subtraction and 2K²n² scaling, exponent 2s with folded f(g′)² and explicit A_s,B_s.  
**Artifacts:** REPORT.md S-TWO-026.  
**Priority:** highest

**S-TWO-027 | Dense derivative jumps**  
**Status:** Unconditional  
**Summary & key equation(s):** 025–026. One Lipschitz reciprocal calibration gives f at dense irrational representatives by one-sided grid differences.  
**Artifacts:** REPORT.md S-TWO-027.  
**Priority:** high

**S-TWO-028 | Smooth one-setting inversion**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302,303,306 via 025–026. Distinct branch scales times a flat common profile. Subtract 2K−1 lower integrals successively, recover Vandermonde moments by prime-grid differences. Polynomial variant C^(2K−1).  
**Artifacts:** REPORT.md S-TWO-028.  
**Priority:** highest

**S-TWO-029 | Signed departure moment**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-276–281 and 026. For a positive-side coprime mixture E[(Y−Z)^(2l)(Y+Z−2X)]>0 at every l≥1. Reflecting reverses the sign, divisor contact cancels.  
**Artifacts:** REPORT.md S-TWO-029.  
**Priority:** highest

**S-TWO-030 | Odd K analytic cosine pair**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-302–306 via 025–029. One reciprocal cosine-log setting separates all continuous densities at odd K, recovering real and imaginary profiles at successive orders. Even K half-turn shift defeats that pair. Section 028 still applies.  
**Artifacts:** REPORT.md S-TWO-030.  
**Priority:** highest

**S-TWO-031 | Triangle mixtures and strip integration**  
**Status:** Unconditional  
**Summary & key equation(s):** 026,028–030. For s=3 first limiting moment pairs (61/81,14/135) and (29/27,0). Direct q=3 strip integration through lengths 30000 at s=3,4,7.  
**Artifacts:** REPORT.md S-TWO-031, contact.py/.txt, verify_contact.py/.txt, TWO_CONTACT_{SAME,OPPOSITE}.submitted.json and .raw, both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent each.  
**Priority:** high

**S-TWO-032 | Two nonuniform references are minimal**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306,116R/R-TWO-058 and 028. With one nonuniform g, T through 1/K, L(Tg−T⁻¹g,g)=0 or T² fixes g. Thus one setting requires at least two nonuniform continuous references, and two suffice.  
**Artifacts:** REPORT.md S-TWO-032.  
**Priority:** highest

**S-TWO-033 | Polynomial finite reconstruction with one calibration**  
**Status:** Unconditional  
**Summary & key equation(s):** 026–027 plus 116/ONE-304,305 and 116R/R-TWO-056,057. Bounded Lipschitz class. B-adic tags H=(2K+1)^t, P≍H³, b=2s, Q≍P^(3b+5). Uniform O(1/H) accuracy with O(Q^b) ticks and polynomial independent paths.  
**Artifacts:** REPORT.md S-TWO-033.  
**Priority:** highest

**S-TWO-034 | Two preparations of a single reference are optimal**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306 and 028,032,035. s≥2, K≥3. Use g₁=e^(dψ), g₂=(1+dψ)g₁. Alternating even powers recover all 2K moments. A piecewise polynomial option also works.  
**Artifacts:** REPORT.md S-TWO-034.  
**Priority:** highest

**S-TWO-035 | Averaged inversion at two clocks**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-278,302,304,116R/R-THREE-019,R-TWO-054,056. At r=2 divisor series is not uniformly bounded, but prime-class mean tail O(1/Q)+o(1) suffices.  
**Artifacts:** REPORT.md S-TWO-035.  
**Priority:** highest

**S-TWO-036 | Binary folded endpoint**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-271,277,278,281 and 026,028,035. K=2 individual reflection loses direction. Two preparations recover any continuous folded law. One reciprocal pair suffices for s≥3. One linear reference suffices for C¹ folded laws via derivative differences. Open for one continuous reference, s=2 and arbitrary continuous folded law.  
**Artifacts:** REPORT.md S-TWO-036.  
**Priority:** high

**S-TWO-037 | One regulated reference**  
**Status:** Unconditional  
**Summary & key equation(s):** 032–036. A bounded-variation density with jumps on distinct dense irrational orbits recovers continuous f with one setting at K≥3, or the folded law at K=2. Finite polynomial recovery for bounded Lipschitz f at K≥3 uses P≍H⁴ at s=2, H³ otherwise.  
**Artifacts:** REPORT.md S-TWO-037.  
**Priority:** highest

**S-TWO-038 | Retuned single reference**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306,116R/R-TWO-058. A smooth reference varying with H attains O(1/H) error on bounded Lipschitz classes with slope O(H). One leading-profile null section gives matching order.  
**Artifacts:** REPORT.md S-TWO-038.  
**Priority:** high

**S-TWO-039 | Finite piecewise polynomials**  
**Status:** Unconditional  
**Summary & key equation(s):** 116/ONE-306 and 035. One continuous piecewise exponential reference identifies arbitrary finite piecewise polynomial densities by leading profiles. Symmetric class means restore midpoint convention at rational jumps.  
**Artifacts:** REPORT.md S-TWO-039.  
**Priority:** high

**S-TWO-040 | Sharp conditioning by gcd**  
**Status:** Unconditional  
**Summary & key equation(s):** 039. Fixed K, equal N-bin histograms, d=gcd(N,K). Essential sup inverse gain Θ_K(N^(2d)) for d<K and Θ_K(N^(2K−1)) when d=K. Lower via jet matching and staggered quadrature.  
**Artifacts:** REPORT.md S-TWO-040.  
**Priority:** highest

**S-TWO-041 | Analytic and minimal bandwidth alternatives**  
**Status:** Unconditional  
**Summary & key equation(s):** 039–040. One analytic exponential-cosine reference works on piecewise polynomials, both parities of K. Degree K is optimal for arbitrary aligned histograms. Explicit positive trigonometric reference has uniformly nonsingular jets.  
**Artifacts:** REPORT.md S-TWO-041.  
**Priority:** high

**S-TWO-042 | Composite integer obstruction after hidden reset**  
**Status:** Unconditional  
**Summary & key equation(s):** S-FOUR-035,039,042 and 001. Binary digit box N=15q, q prime and K=q−1. Two feasible bit strings have ordinary squared Fourier responses within O(q^(−3/2)). Adaptive two-tick blocks need Ω(N³) for exact recovery. Signed CRT contrast, bounded cumulative rounding and Fourier cancellation. Superseded in exponent by 044.  
**Artifacts:** REPORT.md S-TWO-042.  
**Priority:** highest

**S-TWO-043 | Non-prime-power cofactors**  
**Status:** Unconditional  
**Summary & key equation(s):** 042 with n=uvt, u,v distinct odd primes. The CRT contrasts are supported on multiples of t and have disjoint spectra. This yields Ω_n(N³) for every such fixed n, strengthened by 044. Complementary to S-FOUR-043 prime powers.  
**Artifacts:** REPORT.md S-TWO-043 and ../FOUR/REPORT.md S-FOUR-043 for the complementary result.  
**Priority:** highest

**S-TWO-044 | Exact binary price for every cofactor**  
**Status:** Unconditional  
**Summary & key equation(s):** Supersedes 042–043 with Θ_n(N⁴ log(1/δ)) at every odd n with two distinct prime divisors, N=nq, q growing prime and K=q−1. Extends S-FOUR-045 by CRT cancellation and dilation. S-FOUR-043–044 give prime-power alternative and general upper.  
**Artifacts:** REPORT.md S-TWO-044, ../FOUR/REPORT.md S-FOUR-038,043–045.  
**Priority:** highest

**S-TWO-045 | Signed transition checks**  
**Status:** Unconditional  
**Summary & key equation(s):** 044. Constant indicator has wrong poles. Alternating-threshold correction gives periodic residual l¹=2(u−1) in 21 finite cases.  
**Artifacts:** REPORT.md S-TWO-045, seams.py, seams.txt.  
**Priority:** high

**S-TWO-046 | Exact sparse defect polynomial**  
**Status:** Unconditional  
**Summary & key equation(s):** 044–045. Telescoping the centered CRT correction gives two progressions of u−2 unit terms plus two middle terms, exactly 2(u−1) exceptions for large q. Parity-based impossibility attempt fails due to factor two.  
**Artifacts:** REPORT.md S-TWO-046, seams.py, seams.txt, outbox.jsonl.  
**Priority:** highest

**S-TWO-047 | Native sparse defect verification**  
**Status:** Unconditional  
**Summary & key equation(s):** 046. All 255 and 385 integer lag differences agree with the predicted periodic-plus-defect structure. Large-return pointer parser corrected.  
**Artifacts:** REPORT.md S-TWO-047, seam_native.py, seam_check.py/.txt, TWO_SEAM_3_5_17 and TWO_SEAM_5_7_11 .submitted.json, .raw, .output. Both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent.  
**Priority:** high

**S-TWO-048 | Short candidate list for fixed digit range**  
**Status:** Unconditional  
**Summary & key equation(s):** S-FOUR-043–044 and 044. Symmetric difference operator truncation gives exact n-periodic even candidate differences, c₀=2D₀, and O_(n,m)(N⁴ log(1/δ)) upper for fixed m.  
**Artifacts:** REPORT.md S-TWO-048.  
**Priority:** highest

**S-TWO-049 | Four levels suffice at every cofactor**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048 and S-FOUR-056. Construction for each prime p with c₀=−2 and only c_(±(p−1)/2)=1. Dilation yields Ω_n(min(N⁴m⁴,N⁸m²) log(1/δ)) for m≥3, matching S-FOUR-056.  
**Artifacts:** REPORT.md S-TWO-049 and ../FOUR/REPORT.md S-FOUR-056.  
**Priority:** highest

**S-TWO-050 | Prime transition checks and earlier thresholds**  
**Status:** Unconditional  
**Summary & key equation(s):** 049. All 24 prime pairs give periodic residual l¹=4 or 8. Earlier sufficient m≥(p+3)/2 superseded by 049.  
**Artifacts:** REPORT.md S-TWO-050 and prime_seam.py/.txt.  
**Priority:** high

**S-TWO-051 | Three-level cubic lower bound**  
**Status:** Unconditional  
**Summary & key equation(s):** 042,048 and S-FOUR-055. At K=q−1 and fixed odd n>1, m=2, a doubled baseline and δ_a=−B_a give Ω_n(N³ log(1/δ)). Sharp at primes, strengthened at composites in 055.  
**Artifacts:** REPORT.md S-TWO-051 and S-TWO-042 rounding lemma.  
**Priority:** high

**S-TWO-052 | Three-level prime rigidity**  
**Status:** Unconditional  
**Summary & key equation(s):** 016,023,048,051 and S-FOUR-039,055. A finite recurrence forces alternating amplitude two on long intervals. The proposed sparse defect would have algebraic norm 2^(p−1)/p for an algebraic integer. Thus the squared ℓ² defect is Ω_p(N), giving Θ_p(N³ log(1/δ)) at n=p.  
**Artifacts:** REPORT.md S-TWO-052, especially the primitive-root argument.  
**Priority:** highest

**S-TWO-053 | Two-period construction**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048,052. For n=p^a, M=n/p≥7, m=2 use period p(M−4) with mass M per active residue. Separate origin and midpoint divisibility gives a bounded ordinary gap. Simplified and extended in 054.  
**Artifacts:** REPORT.md S-TWO-053, square_repair.py/.txt and power_repair.py/.txt.  
**Priority:** high

**S-TWO-054 | Short construction at 25 and above**  
**Status:** Unconditional  
**Summary & key equation(s):** 053. F=(Y+Y^(p−1))(1−Y^p)(1−Y^(n−2p)), mass ℓ+2=M, works for M=n/p odd ≥5. M=3 has doubled forced coefficients, resolved in 055.  
**Artifacts:** REPORT.md S-TWO-054, simple_repair.py/.txt.  
**Priority:** highest

**S-TWO-055 | Complete alphabet classification**  
**Status:** Unconditional  
**Summary & key equation(s):** 044,048–054 and S-FOUR-043,044,056. At n=9 use Y(1−Y)(1−Y^6) and three corrections. For m=2 the exact cost is Θ_n(N³ log(1/δ)) for primes and Θ_n(N⁴ log(1/δ)) for composites. Joint table includes binary and growing m. For an assignment changed once at manufacture see the comparison to FOUR/REPORT.md §§062,069–071 in the opening. The §§067–068 claim there was corrected.  
**Artifacts:** REPORT.md S-TWO-055, nine_repair.py/.txt.  
**Priority:** highest

**S-TWO-056 | Least nonzero periodic departure**  
**Status:** Unconditional  
**Summary & key equation(s):** 046,048,055. At nine the doubled defect is X+X^(−1)−X^d−X^(d+1). Evenness and zero total force ℓ¹≥4. Sharp for composite n divisible by three, m≥2, and for m=1 when a second prime divides n.  
**Artifacts:** REPORT.md S-TWO-056, power_check.txt.  
**Priority:** highest

**S-TWO-057 | Ternary control record and remaining extremal question**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** 053–056. Exact finite checks at 76 inputs across the three constructions. Origin sign and missing p-root zero failures corrected by 053. Sharpness of four at m=2 for composite n coprime to three is resolved on twelve divisibility families by 058 and open here outside them.  
**Artifacts:** REPORT.md S-TWO-057. square_seam_wrong, square_seam, square_repair, power_repair, simple_repair, nine_repair, small_exact, listF, nine (each .py and .txt), small.py missing sympy. power_native.py and power_check.py/.txt. TWO_SEAM_3_3_17 and TWO_SEAM_5_5_19 (.submitted.json, .raw, .output), both COMPLETED CERTIFIED_ENCLOSURE, control_outcome absent.  
**Priority:** high

**S-TWO-058 | Propagating four defects**  
**Status:** Unconditional  
**Summary & key equation(s):** 052,056–057. A computer-assisted construction at 104 seed classes with repeat length T=2nL allows Q→Q+4L. For fixed m≥2 four is sharp on all multiples of 25,35,49,55,65,77,91,121,143,169,289,361. Cases outside 056 and this list remain open here.  
**Artifacts:** REPORT.md S-TWO-058. min4, min4cyc, widecert, min4cert, morecert, flexcert, check_insert (each .py and .txt). Fifteen failed fixed-r seeds superseded by flexcert. 121 at L=9 superseded by L=5.  
**Priority:** high

**S-TWO-059 | Native and local replay reconciliation**  
**Status:** Unconditional  
**Summary & key equation(s):** 004,009,018,024,031,045–047,050,053–058. All 14 native returns COMPLETED, control_outcome absent for each, submitted payloads match, all record pointers verified. 48/48 deterministic outputs matched. Temporary output omission before flexcert.py repaired in the harness.  
**Artifacts:** REPORT.md Reproduction map and S-TWO-059. audit_returns.py, native_ledger.tsv, reconcile.py, reconcile_first.txt, reconcile.txt, reconcile_final.txt, check_record.py, check_record.txt.  
**Priority:** high
