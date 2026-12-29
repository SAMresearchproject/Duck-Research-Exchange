**FOUR-187 | Universal balanced language iff RH fails**
**Status:** Unconditional
**Summary & key equation(s):** Off RH every fixed balanced binary word has K^(1−o(1)) starts through K even with O(K^(1−ε)) changed bits for fixed ε>0. RH iff one such word is omitted from recurrence in the original stream.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BALANCE.md §FOUR-187, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, BITS.md §FOUR-117, outbox.jsonl lines 134–135
**Priority:** highest

**FOUR-68 | Unique record at 21**
**Status:** Unconditional
**Summary & key equation(s):** SAM exact base-54 digits. S(N)=Σ_{i≤N}(b(i)−2b(floor(i/2))). Ordinary RH iff S(N)/N^(3/2) has unique global maximum at 21 iff 343 S(N)²≤12 N³ everywhere. Either one-sided boundedness suffices. Independent global bound open.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, RECORDS.md §§FOUR-68–69, OCTAVE.md §FOUR-57, RECORD_OVERVIEW.md, REPORT.md §FOUR-68–70, FOUR-74, twentyone.py, twentyone.json, outbox.jsonl lines 51–55
**Priority:** highest

**FOUR-209 | Independent arithmetic estimate**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM dense base-54 prefix S. Independent eventual 343 S(N)²≤12N³ or a fixed power saving for one fixed balanced word on an unbounded sequence in FOUR-185 would imply RH. The implications are established, the estimates remain open.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, REPORT.md §FOUR-209, RECORDS.md §FOUR-68, BALANCE.md §FOUR-187, scan_records.json, balance.json
**Priority:** highest

**FOUR-185 | Binary folded slope and signed readout**
**Status:** Unconditional
**Summary & key equation(s):** Fold (1+w_k)/2 by distance to 2ℤ, round denominator ≤2+C·bit_length(k) for fixed positive integer C, difference floor of cumulative total. On RH no constant triples, signed sums v_{J+1}+O_C(J/log J) retain every multiplicity under o(J) bit errors.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BALANCE.md §FOUR-185, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, BITS.md §FOUR-116, outbox.jsonl line 135
**Priority:** highest

**FOUR-188 | Alternating triple count**
**Status:** Unconditional
**Summary & key equation(s):** One plus switches between constant triple types ignoring repeats through K equals K^(2Θ−1+o(1)). No edits assumed.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BALANCE.md §FOUR-188, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, outbox.jsonl line 135
**Priority:** highest

**FOUR-189 | Exact recurrent complexity on both branches**
**Status:** Unconditional
**Summary & key equation(s):** Recurrent words correspond to mechanical slopes [l,h] given by the folded trace range on RH or [0,1] off RH. Count ∼(h−l)n³/π² at length n.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BALANCE.md §FOUR-189, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, FAREYWORD.md §FOUR-183
**Priority:** highest

**FOUR-191 | Uniform mechanical law**
**Status:** Unconditional
**Summary & key equation(s):** Replace w by TWO-137 A. Under RH no constant triple. Off RH, TWO-140 and telescoping give word frequencies p=∫[1−range(P_i−ia)]_+ da, constant length n words each 1/(2n), unchanged by o(N) substitutions.
**Artifacts:** MIXTURE.md §FOUR-191, REPORT.md §FOUR-191–195, BALANCE.md §FOUR-185, ../TWO/EQUIDISTRIBUTION.md §TWO-137–140, outbox.jsonl line 136
**Priority:** highest

**FOUR-193 | Critical moment order 3/2**
**Status:** Unconditional
**Summary & key equation(s):** Uniform rotation law, sum Z_s of positive word masses to fixed real power s has order n^(3−3s) below 3/2. At 3/2 asymptotic (6/π²)n^(−3/2)log n. Above it n^s Z_s tends to 2^(1−s)−1+ζ(2s−2)/ζ(2s−1).
**Artifacts:** MIXTURE.md §FOUR-193, REPORT.md §FOUR-191–195, FAREYWORD.md §FOUR-183, outbox.jsonl lines 137–138
**Priority:** highest

**FOUR-197 | Continuum law of cell masses**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform rotation law. Weight n^−3 per positive length n word at n³p converges weakly to the absolutely continuous image ν of (6/π²)x² dx dy dz on E under F. Total mass 1/π².
**Artifacts:** PEAKS.md §FOUR-197, MIXTURE.md §FOUR-192–193, REPORT.md §FOUR-196–201, outbox.jsonl line 140
**Priority:** highest

**FOUR-202 | Sparse double lift**
**Status:** Unconditional
**Summary & key equation(s):** Sample v,w modulo two at gaps H=bit_length(j)³ to bit_length(64H) bits each. PNT gives recovery up to bounded error and affine ambiguity, retaining every nonreal zero pole. Sampled |w|>1/4 occurs iff RH fails.
**Artifacts:** CYCLE.md §FOUR-202, REPORT.md §FOUR-202–205, PHASE.md §FOUR-125, BITS.md §FOUR-117, outbox.jsonl line 143
**Priority:** highest

**FOUR-204 | Pilot recovery below half interval error**
**Status:** Unconditional
**Summary & key equation(s):** Inserted pilots preserve balance and empirical mixture. Full nonreal divisor survives arbitrary substitutions of upper Banach density <1/2. Sharp generic binary ambiguity at equality.
**Artifacts:** CYCLE.md §FOUR-204, REPORT.md §FOUR-202–205, outbox.jsonl line 144
**Priority:** highest

**FOUR-207 | Full messages at fixed rotation law**
**Status:** Unconditional
**Summary & key equation(s):** Epoch repetition recovers any binary message in the limit under upper natural substitution density <1/2, with unbounded delay. Original streams all have identical local frequencies and eventual balance. Splitting disagreements gives ambiguity at equality. No control_outcome returned.
**Artifacts:** EPOCHS.md §FOUR-207, REPORT.md §FOUR-206–208, CYCLE.md §FOUR-202–204, outbox.jsonl line 145
**Priority:** highest

**FOUR-163 | RH iff even circuits eventually periodic**
**Status:** Unconditional
**Summary & key equation(s):** SAM paired unit increments of FOUR-161. RH iff all even starts have Z=12, also iff those starts are eventually periodic. Off RH both orientations of Z=8 have count J^(1−o(1)) through J pairs. Independent upper bound open.
**Artifacts:** PAIRCLOCK.md §FOUR-163, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, BITS.md §FOUR-117, outbox.jsonl lines 117–119
**Priority:** highest

**FOUR-164 | Unsigned circuit retains full divisor**
**Status:** Unconditional
**Summary & key equation(s):** Exact infinite paired record of FOUR-161. Interpolated q sum at odd nodes evaluated at √x has Mellin poles throughout critical strip exactly at zeros with residues −m_ρ(1−2^(1−ρ))/(log(54)ρ(ρ+1)(ρ+2)). Maximum absolute even q plus one exponent 2Θ−1.
**Artifacts:** PAIRCLOCK.md §FOUR-164, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, PHASE.md §FOUR-125, BITS.md §FOUR-117, outbox.jsonl lines 117–118
**Priority:** highest

**FOUR-156 | Exact stable gain interval**
**Status:** Unconditional
**Summary & key equation(s):** SAM floor(j/2+1/4+g w_j) parity with FOUR-117 slopes. RH iff every Z total 12 at g=1. On RH connected perfect interval about zero [−27/20,81/20). Off RH finite endpoint magnitudes exponent 1−2Θ.
**Artifacts:** EDGE.md §FOUR-156, EDGE_OVERVIEW.md, REPORT.md §FOUR-156–160, BITS.md §FOUR-116, PULSE.md §FOUR-52, edgegain.py, edgegain.json, outbox.jsonl line 108, outbox.jsonl line 114
**Priority:** highest

**FOUR-125 | One bit preserves the complete nontrivial divisor**
**Status:** Unconditional
**Summary & key equation(s):** SAM floor(T_{k²}/k⁴+k²/53) mod 2 for all k, allowing finite edits. Interpolated lift at √x has nonreal Mellin poles in Re s>0 exactly at ζ zeros with residue −m_ρ(1−2^(1−ρ))/(log(54)ρ(ρ+1)(ρ+2)).
**Artifacts:** PHASE.md §§FOUR-123–125, REPORT.md §FOUR-122–126, BITS.md §§FOUR-116–117, phasegrid.py, phasegrid.jsonl, unwrap.py, chirp.bin, outbox.jsonl lines 95–96
**Priority:** highest

**FOUR-119 | One bit and two forbidden triples**
**Status:** Unconditional
**Summary & key equation(s):** SAM base 54, T second prefix of d_i=b_i−2b_{floor(i/2)}, v_k=T_{k²}/k⁴. RH iff floor(v_k+7k/10) mod 2 avoids 000 and 111. Either eventual avoidance alone suffices. Also iff floor(v_k) mod 3 avoids three consecutive distinct symbols.
**Artifacts:** BITS.md §§FOUR-116–120, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, bitsquare.py, bitsquare.json, bitsquare.bin, outbox.jsonl lines 91–92
**Priority:** highest

**FOUR-117 | Unbounded slowly varying slopes off RH**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-119 v. Maximum absolute step through K exponent 2Θ−1. Second differences o(1) and O(k^(2Θ−2) log² k).
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BITS.md §FOUR-117, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, RECORDS.md §FOUR-70, outbox.jsonl lines 89 and 91–93
**Priority:** highest

**FOUR-13 | Three positive-only phase probes**
**Status:** Unconditional
**Summary & key equation(s):** SAM. At any fixed b>0 with positive score E(b)=max(2β−1−b log|2ρ|) and unique maximizing upper zero, maximum of floor means at depths floor(b log N)+{0,1,3} is comparable to N^E(b) eventually. Two probes cannot cover all phases of a single wave strictly positively.
**Artifacts:** REPORT.md §FOUR-13, outbox.jsonl lines 12–14
**Priority:** highest

**FOUR-14 | Every terminal horizon**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Any diverging count g(N) of dense enumerated rational slope-threshold pairs, three comparisons per pair, gives largest passing exponent tending to I at every growing horizon. Pure positivity detects off-line zeros eventually at all sites. Dense acquisition required.
**Artifacts:** REPORT.md §FOUR-14, outbox.jsonl line 14, terminal.py, terminal.json
**Priority:** highest

**FOUR-56 | One integer per doubling**
**Status:** Unconditional
**Summary & key equation(s):** SAM dense d_i=b(i)−2b(floor(i/2)), A floor prefix average, n=2l²+2j+e≥2, 0≤j≤2l, e=0,1. Y_n at 2^n and depth ceil(4l²/bitlength(l))+j. Ordinary RH iff Y_n²≤2^n throughout arbitrarily late complete blocks iff everywhere. Independent upper estimate open.
**Artifacts:** OCTAVE.md §§FOUR-56–59, REPORT.md §FOUR-56–60, outbox.jsonl lines 41–43, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** highest

**FOUR-67 | Three-integer all-site comparison**
**Status:** Unconditional
**Summary & key equation(s):** SAM. With d_i=b(i)−2b(floor(i/2)), S cumulative nearest(d_i/√i), T cumulative feedback-rounded running mean, ordinary RH iff 2(S−T)<i for all i, equivalently eventually. Lower inequality alone also suffices. Independent arithmetic estimate open.
**Artifacts:** FRONT.md §FOUR-67, REPORT.md §FOUR-61–67, outbox.jsonl line 50, GUIDE.md
**Priority:** highest

**FOUR-51 | One positive pulse at every doubling**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For every integer n≥10, nonnegative digit jumps weighted by G(v)(1+(.5−v)/n)/√j on |v|≤2√n, v=n log2−log j. Ordinary RH iff |P_n−2^(n/2)exp(1/8)(1+1/n)/log54|≤1/2 always, even with absolute error ≤1/8. Independent upper bound open.
**Artifacts:** PULSE.md §§FOUR-51–53, REPORT.md §FOUR-51–55, OVERVIEW.md, outbox.jsonl lines 37–40, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** highest

**FOUR-44 | Held-out arithmetic forecast**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite forecast. Fixed 29 candidates from 2^23 one-bit prefix, width .030, 100 overlapping log centers supported in new suffix through 2^25. Relative Euclidean error .002243066, correlation .999998969. No control_outcome returned. Local frequency shifts ±.05 raised error to .779691 and .743105; projection to 1/2 gave .002086565.
**Artifacts:** DYADIC.md §FOUR-44, REPORT.md §FOUR-44, forecast_inputs.sha256, forecast.py, forecast.json, consensus.json, rebuild.py, dense.npy, padded.py, refine.py, pencil.py, samcalc_v3_4.py, outbox.jsonl line 32, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** highest

**FOUR-79 | Universal first-rank theorem**
**Status:** Unconditional
**Summary & key equation(s):** SAM every real L≥log2. P(k) sums the first k times ψ(i) reaches jL. On RH (P(k)−Lk²/2)/k^(3/2) uniquely maximized at 1 simultaneously for all L. Off RH unbounded above in each. Independent bound open.
**Artifacts:** RANK_ONE.md §§FOUR-79–82, REPORT.md §FOUR-79–83, rank_one.py, rank_one.json, samcalc_v3_4.py, outbox.jsonl lines 59–60
**Priority:** highest

**FOUR-148 | Fractional fault price for all finite row tables**
**Status:** Unconditional
**Summary & key equation(s):** Distinct finite rows, repeatable unit-cost columns, b substitutions, exact identification. A_b=R(b+1)+O_table(1), R=max total mass at most one per row and at most one disagreeing with each coordinate of a hypothetical answer word.
**Artifacts:** PRICE.md §FOUR-148, BOUNDED.md §FOUR-144, REPORT.md §FOUR-148–150, outbox.jsonl line 105
**Priority:** highest

**FOUR-180 | Rational capture resolves recurrence**
**Status:** Unconditional
**Summary & key equation(s):** Nearest denominator ≤floor √j on the half-gain slope with open-interval guard preserves the equivalence with RH. On RH recurrence iff W_G>0 somewhere on I, always with positive lower density. Signed sums change by O(√J).
**Artifacts:** FAREYWORD.md §FOUR-180, REPORT.md §FOUR-180–184, GAPWORD.md §FOUR-172, SWEEP.md §FOUR-175, outbox.jsonl lines 131–133 (line 131 preliminary factorial grid)
**Priority:** highest

**FOUR-192 | Rarest rotation words**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform independent slope and phase mechanical words have minimum positive mass 1/[n(n−1)(n−2)] for n≥4 and maximum 1/(2n) for all n≥1.
**Artifacts:** MIXTURE.md §FOUR-192, REPORT.md §FOUR-191–195, mixture.py, mixture.json, law8.json, outbox.jsonl line 139
**Priority:** highest

**FOUR-199 | Moving upper tail**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform rotation law. For R→∞ and R=o(n²), count with n³p>R is asymptotic to (2/π²)n³ R^(−3/2).
**Artifacts:** PEAKS.md §FOUR-199, MIXTURE.md §FOUR-192–193, REPORT.md §FOUR-196–201, outbox.jsonl line 141
**Priority:** highest

**FOUR-200 | Moving lower tail**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform rotation law. For positive δ→0 with nδ→∞, count with 0<n³p<1+δ is asymptotic to 2(nδ)³/(27π²).
**Artifacts:** PEAKS.md §FOUR-200, MIXTURE.md §FOUR-192–193, REPORT.md §FOUR-196–201, outbox.jsonl line 142
**Priority:** highest

**FOUR-198 | Subcritical constants and entropy offset**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform rotation law. For all real s<3/2, normalized n^(3s−3)Z_s tends to ∫u^s dν and H(n)−3 log n tends to −∫u log u dν.
**Artifacts:** PEAKS.md §FOUR-198, MIXTURE.md §FOUR-192–193, REPORT.md §FOUR-196–201, outbox.jsonl line 140
**Priority:** highest

**FOUR-196 | Maximum-width indexing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, uniform rotation law. Every positive nonconstant rotation word has a unique peak r/q. Its scaled mass n³p is exactly the integral F of two finite envelopes parametrized by denominator, inverse numerator and first low index.
**Artifacts:** PEAKS.md §FOUR-196, MIXTURE.md §FOUR-192–193, REPORT.md §FOUR-196–201, outbox.jsonl line 140
**Priority:** highest

**FOUR-181 | Local frequency at every slope**
**Status:** Unconditional
**Summary & key equation(s):** Under RH captured counts on subintervals of length h in [J,2J] equal Σ W_G(A(log j))+O_G(1+h log² J/√J), including rational resonances.
**Artifacts:** FAREYWORD.md §FOUR-181, SWEEP.md §FOUR-175, REPORT.md §FOUR-180–184
**Priority:** highest

**FOUR-183 | Cubic recurrent complexity**
**Status:** Unconditional
**Summary & key equation(s):** On RH recurrent captured gap words number C_n(B₋)+C_n(B₊)−1 ∼ (B₋+B₊)n³/π² with B from transformed slope interval (1/I−5)/2. Exact formula by phase cuts.
**Artifacts:** FAREYWORD.md §FOUR-183, REPORT.md §FOUR-180–184, outbox.jsonl line 133
**Priority:** highest

**FOUR-175 | Uniform word counting**
**Status:** Unconditional
**Summary & key equation(s):** For parity arrivals from zero with slopes in (1/7,1/3), any interval of monotone slopes gives length ℓ word counts Σ[2a−range(i−as_i)]_+/2+O((ℓ+1)³) independent of interval size.
**Artifacts:** SWEEP.md §FOUR-175, REPORT.md §FOUR-175–178, outbox.jsonl line 130
**Priority:** highest

**FOUR-171 | Three-letter RH criterion**
**Status:** Unconditional
**Summary & key equation(s):** SAM half-gain z_j=j/5+v_{2j+1}/2 in FOUR-167. RH iff gap alphabet exactly {3,5,7}. Each then has positive lower density. Off RH gap one count J^(1−o(1)). Independent exclusion open.
**Artifacts:** GAPWORD.md §§FOUR-171–172, REPORT.md §FOUR-171–174, GAPCLOCK.md §FOUR-167, EDGE.md §FOUR-156, gapword.py, gapword.json, outbox.jsonl lines 125–127
**Priority:** highest

**FOUR-173 | Signed trit spectrum and synchronization**
**Status:** Unconditional
**Summary & key equation(s):** Under RH, letter weights (5−g)/2 at gap starts sum to (5/4)v_{2J+1}+O(1). Logarithmic coefficients of FOUR-169 multiplied by 5/4 survive o(M) edits among M letters in alphabet. Separate local rates stated only away from 1/5.
**Artifacts:** GAPWORD.md §FOUR-173, REPORT.md §FOUR-171–174, GAPCLOCK.md §FOUR-169, outbox.jsonl lines 125–127
**Priority:** highest

**FOUR-167 | No adjacent pulses**
**Status:** Unconditional
**Summary & key equation(s):** SAM z_j=j/5+v_{2j+1}, H_j=floor((j+z_j)/2), H_{−1}=−1, P_j=[H_j≡H_{j−2} mod 2]. RH iff no 11. On RH gaps odd 3..15, off RH J^(1−o(1)) starts of 11. Independent upper bound open.
**Artifacts:** GAPCLOCK.md §FOUR-167, REPORT.md §FOUR-167–170, EDGE.md §FOUR-156, PAIRCLOCK.md §FOUR-163, outbox.jsonl lines 123–124
**Priority:** highest

**FOUR-154 | Common observer and conjugation**
**Status:** Unconditional
**Summary & key equation(s):** Alternating real/imag signs with adjacent residual phase variation <π/2 and consistent ties. Conjugation exchanges equal and isolated triples, directions of two-step phase change determine permitted defect types. Connects FOUR-119 and THREE-95.
**Artifacts:** EDGE.md §FOUR-154, ../ONE/REPORT.md §ONE-164, ../THREE/words.md §THREE-95, EDGE_OVERVIEW.md, REPORT.md §FOUR-154–155, BITS.md §FOUR-119, outbox.jsonl lines 108–109
**Priority:** highest

**FOUR-116 | Two signed square records**
**Status:** Unconditional
**Summary & key equation(s):** On RH the base 54 v of FOUR-119 has largest absolute steps 5/27 and 18587/160000 at k=2 and 4, all others <1/11. Integrated derivative cancels linear term.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BITS.md §FOUR-116, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, OCTAVE.md §FOUR-57, RECORDS.md §FOUR-68, bitsquare.py, bitsquare.json, outbox.jsonl lines 89–90
**Priority:** highest

**FOUR-157 | Two signed slope and defect lower bounds**
**Status:** Unconditional
**Summary & key equation(s):** SAM both signed maxima of w through K exponent 2Θ−1. Off RH every fixed nonzero gain and fixed offset forces ≥K^(2Θ−1−o(1)) defects of each type.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, EDGE.md §FOUR-157, EDGE_OVERVIEW.md, REPORT.md §FOUR-156–160, RECORDS.md §FOUR-70, BITS.md §§FOUR-116–117, outbox.jsonl line 110
**Priority:** highest

**FOUR-158 | Sharp defect counts and computable offset**
**Status:** Unconditional
**Summary & key equation(s):** Unit gain, offset interval [1/5,3/10]. Off RH counts of each type have exponent 2Θ−1 for almost every fixed offset, a single computable offset and block minimizers. On RH no defects throughout interval.
**Artifacts:** EDGE.md §FOUR-158, EDGE_OVERVIEW.md, REPORT.md §FOUR-156–160, outbox.jsonl lines 110–111
**Priority:** highest

**FOUR-159 | Unsigned action reads right divisor**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-158 arithmetic initialization +,−. Ordered defect positions t_m alone give isolated-minus-flat signs (−1)^(t_m+m). Mellin readout in Re s>1/2 has poles exactly at right zeros and residue −m_ρ(1−2^(1−ρ)). Independent count upper bound open.
**Artifacts:** EDGE.md §FOUR-159, EDGE_OVERVIEW.md, REPORT.md §FOUR-156–160, PHASE.md §FOUR-125, outbox.jsonl lines 115–116
**Priority:** highest

**FOUR-10 | Sparse aggregate exponent without edge attainment**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For every integer d≥1 the v₂ calendar of REPORT.md, m=k^d and log N=Lm+√k+o(1), uses O((log N)^(1/d)) binary aggregate outputs with dense input. Accepted threshold exponents have limsup I with zero default. A^m t has zero factors (2ρ)^−m with uniform O(log²(2N)+m) remainder by integrated explicit formula.
**Artifacts:** REPORT.md §FOUR-10, outbox.jsonl lines 9–10
**Priority:** highest

**FOUR-11 | All-no equivalence**
**Status:** Unconditional
**Summary & key equation(s):** SAM, FOUR-10 calendar, N=ceil(exp(Lm+√k)), d≥1 integer. Ordinary RH iff (A^m t)_N≤0 at every scheduled point iff only finitely many violations. RH direction uses Companion p8 estimate 3. Independent nonpositivity remains open.
**Artifacts:** REPORT.md §§FOUR-10–11, outbox.jsonl line 11
**Priority:** highest

**FOUR-4 | Exact calendar criterion**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, signed integer unit-step walks with peak and quadratic variation ≤N^(I+o(1)), each sign area N^(1+I+o(1)) when 0<I≤1, upper bounds only at zero. Known finite block deadlines D_j≥2^(j+1), nondecreasing cumulative Q, unlimited simultaneous queries. Universal consistency iff Q(D_j)≥2^(δj) on arbitrarily late proportional bands for some fixed δ>0. With monotone deadlines positive limsup rate suffices and is necessary.
**Artifacts:** REPORT.md §FOUR-4, outbox.jsonl line 5
**Priority:** highest

**FOUR-7 | Individual edge ordinates from sparse sites**
**Status:** Unconditional
**Summary & key equation(s):** SAM. At I=2Θ−1>0, log n_j=j^(d+1/2)+o(1), integer d≥1, Fourier means of n_j^(−I)t_(n_j) at frequency 2 Im ρ give m_ρ 4^ρ(2−2^ρ)/(128ρ log 54) for every edge zero, zero elsewhere. Uses truncated explicit formula, Ingham density and van der Corput. Attained positive edge implies sampled limsup exponent I.
**Artifacts:** REPORT.md §FOUR-7, outbox.jsonl lines 6–8
**Priority:** highest

**FOUR-1 | Sparse threshold observation**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For fixed orientation, fixed 0<δ<1 and pairwise uniform independent draws per threshold at N=2^k, k·2^floor(δk) probes recover I almost surely in the limit using the Companion p8 height estimates.
**Artifacts:** REPORT.md §FOUR-1, outbox.jsonl lines 1–2
**Priority:** highest

**FOUR-3 | Expiry obstruction**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, observation theory. Signed unit-step walks with two area exponents 1+I for the two signs, peak exponent I and quadratic variation O(N^I) admit no universally consistent randomized reader under finite block expiry D(B) and cumulative Q(D(B))=B^o(1). A coupling gives probability ≥3/4 of identical histories at distinct I.
**Artifacts:** REPORT.md §FOUR-3, outbox.jsonl lines 3–4
**Priority:** highest

**FOUR-8 | Adaptive log-height clusters**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For each ε>0 an untuned adaptive receiver of o((log N)^ε) distinct-site binary comparisons preserves FOUR-7 at every a≥I, a>0. Local 771 ramp checks and site 24 arithmetic replay passed. No control_outcome returned.
**Artifacts:** REPORT.md §FOUR-8, cluster.py, cluster.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, outbox.jsonl lines 7–8
**Priority:** highest

**FOUR-17 | Convex cancellation volume law**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Either FOUR-16 input, fixed δ>0,a≥0, K→∞ with K log(K+1)=o(log N). Uniform simplex mixtures of K+1 depths or normalized compositions of N², tested over shifts 0..K at tolerance N^a log³ N, have passing probability N^(−Σ(g−a)_+ +o(1)) over distinct modes. Positive annihilator and lattice bounds included.
**Artifacts:** VOLUME.md §FOUR-17, REPORT.md §FOUR-16–19, outbox.jsonl lines 15–17
**Priority:** highest

**FOUR-18 | Recovering every distinct zero**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Dense input FOUR-16. The volume exponent surface for δ>0,a≥0 determines distinct nontrivial zeros via affine score lines, without multiplicities. Its vanishing at a=1/2 for every δ>0 is equivalent to ordinary RH. Independent vanishing remains open.
**Artifacts:** VOLUME.md §FOUR-18, REPORT.md §FOUR-16–19, outbox.jsonl line 17
**Priority:** highest

**FOUR-20 | Exact cancellation prefactor**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Under FOUR-17 assumptions, both weight laws give V∼f(0)vol(H)∏(KT/|Bρ|)² over active upper nodes. f is the joint density of the independent exponential series and H the real unit shift body. Both constants are finite and positive.
**Artifacts:** VOLUME.md §FOUR-20, REPORT.md §FOUR-20–23, outbox.jsonl lines 18–19
**Priority:** highest

**FOUR-21 | Multiplicity by calibration**
**Status:** Unconditional
**Summary & key equation(s):** SAM. With dense source and true distinct nodes from FOUR-18 at fixed δ,a, dividing by the active unit-multiplicity reference yields limit ∏mρ^−2 over upper active nodes. Cutoffs bracketing one score recover its multiplicity. Every upper zero can be isolated for some δ.
**Artifacts:** VOLUME.md §FOUR-21 and Calibration, REPORT.md §FOUR-20–23, outbox.jsonl lines 18–19
**Priority:** highest

**FOUR-24 | Gaussian determinant reads the spectrum**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Either FOUR-16 input, fixed δ>0,a≥0, K=ceil(log log N), T=N^a log³ N. J=det(I+H²/T²)^−1/2 ∼∏active(T/|Bρ|)/det G with Gpq=1/(1−conj(λp)λq), all conjugates included. Gives the same exponent as FOUR-17 and explicit multiplicity factors.
**Artifacts:** DETERMINANT.md §FOUR-24, REPORT.md §FOUR-24–27, outbox.jsonl lines 20–21
**Priority:** highest

**FOUR-28 | Arbitrarily narrow diverging sublogarithmic windows**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Either FOUR-16 input, integer K→∞, K=o(log N), m=ceil(4 log N/log K). For fixed k, log(1+σ_k(H))/log N tends to the supremum of the minimum Re z over k distinct nodes, zero on an empty family. No edge attainment required.
**Artifacts:** DETERMINANT.md §FOUR-28, REPORT.md §FOUR-28–29, outbox.jsonl lines 22–23
**Priority:** highest

**FOUR-29 | Integer energy and ordered readout**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Under FOUR-28, kth shifted elementary symmetric sum F_k gives log(F_k/F_(k−1))/(2 log N)→U_k for fixed k. F_1 has exponent 2Θ for d and 2I for t. Independent dense upper exponent one along an unbounded sequence remains open.
**Artifacts:** DETERMINANT.md §FOUR-29, REPORT.md §FOUR-28–29, outbox.jsonl lines 22–23
**Priority:** highest

**FOUR-34 | Local sign reversal**
**Status:** Unconditional
**Summary & key equation(s):** SAM. FOUR-37 window at unattained positive I. For fixed 0<a<I almost all depths in every such interval have magnitude >N^a and signs reverse two depths apart. Adaptation of volume 20 T63b–d.
**Artifacts:** SIGNS.md §FOUR-34, REPORT.md §FOUR-30–37, outbox.jsonl lines 26–27
**Priority:** highest

**FOUR-35 | Attained angular statistics**
**Status:** Unconditional
**Summary & key equation(s):** SAM. FOUR-37 window at attained positive I is asymptotically a single normalized cosine. For fixed 0<a<I either edge type gives ≥2/5−o(1) of each sign above magnitude N^a and ≥4/5−o(1) in absolute value.
**Artifacts:** SIGNS.md §FOUR-35, REPORT.md §FOUR-30–37, outbox.jsonl line 27
**Priority:** highest

**FOUR-36 | Terminal replacement tolerance**
**Status:** Unconditional
**Summary & key equation(s):** SAM. In each FOUR-37 interval, after at most α fraction arbitrary stored value replacements, order statistic one beyond budget has exponent I for absolute values if α<2/5, each signed part if α<1/5. At unattained positive edge sufficient thresholds improve to 1/2 and 1/4.
**Artifacts:** SIGNS.md §FOUR-36, REPORT.md §FOUR-30–37, outbox.jsonl line 27
**Priority:** highest

**FOUR-37 | Depth-sign trichotomy**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Signed-height sublog window FOUR-28, every consecutive interval of ≥K^η depths, fixed 0<η≤1. Lag-two positive-bit disagreement tends to 0 on RH, 2 arg ρ*/π at an attained positive edge (lowest upper edge zero), 1 at an unattained positive edge, unchanged by o(interval length) bit edits.
**Artifacts:** SIGNS.md §FOUR-37, REPORT.md §FOUR-30–37, outbox.jsonl line 27
**Priority:** highest

**FOUR-41 | Free complex recovery in a one-bit history**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite numerical result. 2^23 entries, log span 9, Gaussian .018, simple-mode amplitude, fitted band 5–120, reported 5–100, ranks 100/120/140, grouping radius .005. Both records yielded 29 three-rank groups. One-bit real range .49947013–.50030600 and median absolute ζ .000198878. Local evaluator variation ≤4.67e−14, no control_outcome returned.
**Artifacts:** ACQUISITION.md §FOUR-41, REPORT.md §FOUR-38–43, padded.py, padded.json, consensus.py, consensus.json, refine.py, pencil.py, samcalc_v3_4.py, dense.npy, sign2.bin, rebuild.txt, outbox.jsonl line 31, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** highest

**FOUR-45 | Two Gaussian derivative sums**
**Status:** Unconditional
**Summary & key equation(s):** SAM dense differences or channel with O(j) cumulative discrepancy. Finite width-one Gaussian derivatives l=1,2 at t=n log 2 cut at 4√n have exact zero expansion to O(2^(−n/2)), coefficients proportional to mρ(1−2^(1−ρ))ρ^(l−1) exp((ρ−1/2)²/2).
**Artifacts:** DYADIC.md §FOUR-45, REPORT.md §FOUR-45–49, outbox.jsonl lines 34–36
**Priority:** highest

**FOUR-46 | Dyadic alias noncancellation**
**Status:** Unconditional
**Summary & key equation(s):** Ordinary nontrivial zeros with β>1/2 grouped by 2^(ρ−1/2). At least one of two FOUR-45 aggregate coefficients is nonzero in each occupied class by a Jensen bound and Gaussian spacing.
**Artifacts:** DYADIC.md §FOUR-46, REPORT.md §FOUR-45–49, outbox.jsonl lines 35–36
**Priority:** highest

**FOUR-47 | Geometric block growth**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-45 channels, every fixed 1/2<p<1. Log of one plus maximum absolute value in n..n+ceil(n^p) divided by n log 2 tends to Θ−1/2. Contour radius averaging tolerates arbitrary accumulation.
**Artifacts:** DYADIC.md §FOUR-47, REPORT.md §FOUR-45–49, outbox.jsonl lines 34–36
**Priority:** highest

**FOUR-48 | Persistent prediction criterion**
**Status:** Unconditional
**Summary & key equation(s):** Under FOUR-47, bounded residual against any fixed bounded two-channel predictor along an unbounded sequence of complete blocks iff ordinary RH. C√n log n shifts also suffice for sufficiently large C. Independent residual bound open.
**Artifacts:** DYADIC.md §FOUR-48, REPORT.md §FOUR-45–49, outbox.jsonl line 36
**Priority:** highest

**FOUR-52 | Explicit pulse error bounds**
**Status:** Unconditional
**Summary & key equation(s):** SAM pulse FOUR-51, n≥10. Floor discrepancy ≤1.37·2^(−n/2), discarded Λ cost <.001 before log54 division, shifted contour ≤20·2^−n before division. Classical ξ trace gives |R_n|<1/4 on RH.
**Artifacts:** PULSE.md §FOUR-52, REPORT.md §FOUR-51–55, OVERVIEW.md, outbox.jsonl line 40
**Priority:** highest

**FOUR-53 | Hermite isolation of aliases**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-51 residual. Every fixed 1/2<p<1 gives log(1+max|R|)/(n log 2)→Θ−1/2 over n..n+ceil(n^p). Double interpolation nodes recover alias sums B and λ(A+B) even with no separation.
**Artifacts:** PULSE.md §FOUR-53, DYADIC.md §§FOUR-46–47, REPORT.md §FOUR-51–55, OVERVIEW.md, outbox.jsonl lines 38–40
**Priority:** highest

**FOUR-58 | Collision resolution by consecutive doublings**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-56 schedule. Node 4^ρ/(1+ρ) has finite classes; leading conjugates separated by parity. Log₂ maximum absolute value plus one divided by 2l² tends to Θ without edge attainment.
**Artifacts:** OCTAVE.md §FOUR-58, VOLUME.md §FOUR-16, REPORT.md §§FOUR-10,56–60, outbox.jsonl lines 41–43
**Priority:** highest

**FOUR-60 | Sparse doubled blocks and replacements**
**Status:** Unconditional
**Summary & key equation(s):** SAM dense d, B→∞, L→∞, L=o(B), m=ceil(2B/bitlength L)+j at n=B+2j+e, 0≤j<L, e=0,1. Every j-subinterval length L^η (0<η<1) recovers Θ from max; full-block order statistic after floor(L^b) arbitrary replacements retains Θ for fixed 0≤b<1. One-bit failure counts distinguish RH.
**Artifacts:** OCTAVE.md §FOUR-60, REPORT.md §FOUR-56–60, UPDATE_INDEX.md, outbox.jsonl line 44
**Priority:** highest

**FOUR-64 | Last nonzero layer**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Signed normalized nearest digit input with carry feedback. Bank m≤floor(bitlength N/3) of rounded consecutive pre-feedback mean differences. On RH zero throughout for N≥2^128. Off RH last nonzero equals a log N+O(1), a=max_(β>1/2)(β−1/2)/log|ρ+1/2|. Source rounding error ≤1/e.
**Artifacts:** FRONT.md §FOUR-64, REPORT.md §FOUR-61–67, outbox.jsonl lines 48–49
**Priority:** highest

**FOUR-65 | All-site zero-state bank**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Depth max(1,floor(bitlength N/3)−7) in FOUR-64. Entire bank vanishes on RH at every N; vanishing at arbitrarily large N implies RH. Uses finite sweep FOUR-66.
**Artifacts:** FRONT.md §FOUR-65, REPORT.md §FOUR-61–67, carry.py, carry.json, outbox.jsonl line 50
**Priority:** highest

**FOUR-70 | Both integrated signs**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For V(x)=∫₀ˣ(ψ(t)−2ψ(t/2))dt both signed maxima through X have exponent 1+Θ. Also true of S_B for each fixed B≥2. Uses density of exposed slopes of the discrete averaging spectrum.
**Artifacts:** RECORDS.md §FOUR-70, VOLUME.md §FOUR-16, SIGNS.md §FOUR-30, REPORT.md §FOUR-68–70, FOUR-74, RECORD_OVERVIEW.md
**Priority:** highest

**FOUR-71 | Exact first peak at large base**
**Status:** Unconditional
**Summary & key equation(s):** SAM integer B→∞, p_B first lcm reaching B. RH iff 2p_B−1 uniquely maximizes S_B(N)/N^(3/2) for all sufficiently large B. Compact profile is integrated parity of floor u, normalized by t^(3/2).
**Artifacts:** RECORDS.md §FOUR-71, RECORD_OVERVIEW.md, REPORT.md §FOUR-71–73, outbox.jsonl lines 52–55
**Priority:** highest

**FOUR-72 | Record lifetime law**
**Status:** Unconditional
**Summary & key equation(s):** SAM. T_B first later site matching or exceeding the normalized score at 2p_B−1, infinity if absent. As integer B→∞, log log B/log T_B→2Θ−1. Infinite times count as zero in this ratio.
**Artifacts:** RECORDS.md §FOUR-72, RECORD_OVERVIEW.md, REPORT.md §FOUR-71–73, outbox.jsonl lines 53–55
**Priority:** highest

**FOUR-75 | Exact arrival duality**
**Status:** Unconditional
**Summary & key equation(s):** SAM integer B≥2, p_k first lcm reaching B^k, P(k)=Σ_{i≤k} p_i. S_B(p_{2k}−1)≤J(k)=4P(k)−P(2k)≤S_B(2p_k−1). Both directions and half-rank slack by piecewise linear convex duality.
**Artifacts:** INVERSE.md §FOUR-75, REPORT.md §FOUR-75–78, outbox.jsonl lines 56–57, inverse.py, inverse.json
**Priority:** highest

**FOUR-76 | Matched records at 21 and rank two**
**Status:** Unconditional
**Summary & key equation(s):** SAM base 54, J(2)=S(21)=18. Ordinary RH iff 2J(k)²≤81k³ at all positive ranks iff unique maximum of J(k)/k^(3/2) at 2. Independent upper bound open.
**Artifacts:** INVERSE.md §FOUR-76, RECORDS.md §FOUR-68, REPORT.md §FOUR-75–78, outbox.jsonl lines 57–58, inverse.py, inverse.json
**Priority:** highest

**FOUR-78 | Lifetime in rank units**
**Status:** Unconditional
**Summary & key equation(s):** SAM integer B→∞. First k≥2 matching or beating normalized J(1) is K_B, infinity if absent. log log B/log(K_B log B)→2Θ−1, infinite times contribute zero.
**Artifacts:** INVERSE.md §FOUR-78, RECORDS.md §§FOUR-70–72, REPORT.md §FOUR-75–78, outbox.jsonl line 58
**Priority:** highest

**FOUR-80 | Convex one-sided converse**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed L≥log2. Either one-sided constant bound on the centered rank score gives a one-sided O(x^(3/2)) bound on integrated ψ minus x²/2. Landau yields RH.
**Artifacts:** RANK_ONE.md §FOUR-80, INVERSE.md §FOUR-75, REPORT.md §FOUR-79–83
**Priority:** highest

**FOUR-82 | Continuous parameter certificate**
**Status:** Unconditional
**Summary & key equation(s):** SAM. On RH-to-bound side using FOUR-81 at jb≥100000, 5947 parameter cells and 6128298 exact checks cover remaining ranks. SAMcalc scale 32. No control_outcome returned. Local strict squared comparisons all passed.
**Artifacts:** RANK_ONE.md §FOUR-82, REPORT.md §FOUR-79–83, rank_one.py, rank_one.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, outbox.jsonl line 60
**Priority:** highest

**FOUR-84 | Sharp universal challenge ratio**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Under RH over real B≥2,k≥2, R_logB(k)/R_logB(1) exceeds .92 exactly at k=2, √2520<B≤60. Supremum .949317043474343… not attained. Off RH unbounded in each base.
**Artifacts:** GAP.md §FOUR-84, RANK_ONE.md §§FOUR-79–82, gap.py, gap.json, gap_constants.py, gap_constants.json, samcalc_v3_4.py, REPORT.md §FOUR-84–85, outbox.jsonl line 61
**Priority:** highest

**FOUR-88 | Exact unsigned ambiguity**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, monotone map [N]→[N]. Maximum unsigned fiber equals greatest product of positive integer parts summing to N. All-one internal cuts realize all split orientations.
**Artifacts:** DIAGONAL.md §FOUR-88, REPORT.md §FOUR-86–91, diagonal.py, diagonal.json, outbox.jsonl line 65
**Priority:** highest

**FOUR-89 | Exact adaptive and fixed prices**
**Status:** Unconditional
**Summary & key equation(s):** Given unsigned record of monotone map [N]→[N], N≥2, repeatable unit sign probes with b≥0 substitutions. Worst optimal adaptive cost floor(2N/3)(b+1)+b; fixed (N−1)(2b+1).
**Artifacts:** DIAGONAL.md §FOUR-89, REPORT.md §FOUR-86–91, diagonal_game.py, diagonal_game.json, diagonal_strategy.json, outbox.jsonl line 66
**Priority:** highest

**FOUR-91 | Arithmetic unsigned moments**
**Status:** Unconditional
**Summary & key equation(s):** SAM fixed integer B≥2, L=log B, q_i=floor(L floor(ψ(i)/L)). Maximum E exponent 2Θ and ΣE_n^p exponent 1+2pΘ for all fixed p>0. Independent first moment bound at exponent two remains open.
**Artifacts:** DIAGONAL.md §FOUR-91, RECORDS.md §FOUR-70, REPORT.md §FOUR-86–91, outbox.jsonl lines 62–63
**Priority:** highest

**FOUR-92 | Quiet positions invert unsigned cuts**
**Status:** Unconditional
**Summary & key equation(s):** SAM monotone unbounded positive integer q, known first entry, isolated possible levels j≥2 and known quiet j or j+1. Δ²E_n+4=2Δq_n+m_n+m_{n−1} recovers jumps locally. Base 54 alphabet 6+3 floor(b log(54)/3) meets the assumptions.
**Artifacts:** UNSIGNED.md §FOUR-92, REPORT.md §FOUR-92–96, unsigned.py, unsigned.json, outbox.jsonl lines 67–68
**Priority:** highest

**FOUR-95 | Half a bit per index retains primes**
**Status:** Unconditional
**Summary & key equation(s):** SAM paired rule of UNSIGNED.md, odd digit jumps of base 54. D_{2a+1} modulo two equals 1 plus their cumulative count modulo two. All primes recovered by discarding perfect powers above 53 and supplying small primes.
**Artifacts:** UNSIGNED.md §FOUR-95, REPORT.md §FOUR-92–96, cutbit.py, cutbit.json paired, cutbit.bin, outbox.jsonl line 72
**Priority:** highest

**FOUR-97 | Uniform directional occupancy**
**Status:** Unconditional
**Summary & key equation(s):** SAM every partition with H=max width ≤X^a, fixed a<Θ, nondecreasing nonnegative integral levels within C H of ψ at arbitrary within-block samples, C fixed. Both directions charge X^(1−o(1)) length via both signed integrated maxima of exponent 1+Θ.
**Artifacts:** BLOCKS.md §FOUR-97, REPORT.md §FOUR-97–100, VOLUME.md §FOUR-16, RECORDS.md §FOUR-70, outbox.jsonl line 75
**Priority:** highest

**FOUR-98 | Empty partition threshold**
**Status:** Unconditional
**Summary & key equation(s):** SAM rescaled base 54 rounded digit, arbitrary sampling. Minimum maximum width for empty interior boundaries has exponent Θ. Equal even widths ∼√X log³X, whole blocks with midpoint samples, eventual silence iff RH. Independent silence estimate open.
**Artifacts:** BLOCKS.md §FOUR-98, REPORT.md §FOUR-97–100, outbox.jsonl line 74
**Priority:** highest

**FOUR-103 | Sharp cascade of endpoint shifts**
**Status:** Unconditional
**Summary & key equation(s):** Nonnegative monotone integer f, n≥2, h=K_n. K_{n−1}≤2h−1. For increments ≤integer B≥2 and h≥4B², maximum K_{n−1}−h over lengths and histories is ceil((B−1)h/(2B−1)). For B=1 no drop.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, PARTITION.md §FOUR-103, REPORT.md §FOUR-101–104, partition_cascade.py, partition_cascade.json, outbox.jsonl lines 78–79
**Priority:** highest

**FOUR-106 | Off-line zeros force sampling rigidity**
**Status:** Unconditional
**Summary & key equation(s):** SAM base 54 rounded arithmetic f. If Θ>1/2, V_X(K_X)/K_X≤exp(−c(log X/log log X)^(1/3)) eventually for some c>0, improving for Θ<1 to X^(−(1−Θ)(2Θ−1)/(2−Θ)+o(1)). Infinite inverse-polylog relative gaps suffice for RH, occurrence open.
**Artifacts:** RIGIDITY.md §FOUR-106, BLOCKS.md §FOUR-98, REPORT.md §FOUR-105–107, outbox.jsonl lines 81–82
**Priority:** highest

**FOUR-109 | Travel moments**
**Status:** Unconditional
**Summary & key equation(s):** SAM starts through X, outputs clipped at 2X, time floor(X^b), b≥0, p>0 fixed. Either signed positive-part p-sum exponent 1+p min(1,Θ+b) for g, also f if Θ>1/2 or b=0. Upper bound always.
**Artifacts:** ORBIT.md §FOUR-109, REPORT.md §FOUR-108–111, outbox.jsonl line 84
**Priority:** highest

**FOUR-110 | Self-timed arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** SAM same maps and starts, D_m maximum positive travel in either chosen direction. First mD_m≥X has exponent (1−Θ)/2 for g and off RH for f. Either map limsup exponent ≥1/4 iff RH. Slow subsequence open.
**Artifacts:** ORBIT.md §FOUR-110, REPORT.md §FOUR-108–111, outbox.jsonl line 85
**Priority:** highest

**FOUR-112 | Integer trajectory ends at 21**
**Status:** Unconditional
**Summary & key equation(s):** Base 54 S from FOUR-68. F(n)=max(1,n+trunc(5S(n)/n)). RH iff 8|F^k(k⁴)−k⁴|≤5k³ for every k≥1, unique equality then at k=2. Independent bound open.
**Artifacts:** FOURTH.md §FOUR-112, REPORT.md §FOUR-112–115, RECORDS.md §FOUR-68, OCTAVE.md §FOUR-57, record_orbit.py, record_orbit.json startup and S, outbox.jsonl line 87
**Priority:** highest

**FOUR-114 | Polynomial starting and iteration schedules**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-113 maps, starts floor(k^r), times floor(k^s), fixed r>0,s≥0,p>0. Either signed travel maximum and positive-part p-sum through K have exponents d=min(r,rΘ+s) and 1+pd. RH iff |g^k(k⁴)−k⁴|<k³ for all k≥3.
**Artifacts:** FOURTH.md §FOUR-114, REPORT.md §FOUR-112–115, OCTAVE.md §FOUR-57, record_orbit.json single, outbox.jsonl lines 86 and 88
**Priority:** highest

**FOUR-120 | Every constant word and robustness**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-119 binary stream off RH. Each fixed constant word has K^(1−o(1)) starts, length ceil(K^a) has ≥K^(1−a−o(1)) for 0<a<1−Θ. Fixed triple exponents survive K^(1−δ) edits, δ>0. Independent power saving remains open.
**Artifacts:** BITS.md §FOUR-120, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, outbox.jsonl line 93
**Priority:** highest

**FOUR-123 | Quadratic phase grid certificate**
**Status:** Unconditional
**Summary & key equation(s):** Exact 53-bit window model a+rt+r²/53 with residual ≤1/128. First compatible cell among 64×2048 gives circular errors ≤13/64 and 27/2048 modulo two. 2856584 incidences.
**Artifacts:** PHASE.md §FOUR-123, REPORT.md §FOUR-122–126, phasegrid.py, phasegrid.jsonl line 9, outbox.jsonl line 96
**Priority:** highest

**FOUR-124 | Double lift from binary phases**
**Status:** Unconditional
**Summary & key equation(s):** Any real v with vanishing second differences. From floor(v_k+k²/53) mod 2 recover v up to even affine offset plus bounded error, slope up to even constant plus bounded error. SAM maximum lifted slope plus one exponent 2Θ−1.
**Artifacts:** PHASE.md §FOUR-124, REPORT.md §FOUR-122–126, unwrap.py, phasegrid.py, outbox.jsonl lines 95–96
**Priority:** highest

**FOUR-128 | Sharp one-quarter ambiguity threshold**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, sequences with second differences tending to zero and floor parity after common irrational quadratic offset. Disagreement upper Banach density <1/2 forces affine plus bounded difference. At 1/4 edits per source two distinct nonreal pole sets can coincide in received bits.
**Artifacts:** DENSITY.md §FOUR-128, REPORT.md §FOUR-127–132, outbox.jsonl lines 97–98
**Priority:** highest

**FOUR-129 | Two-scale path decoder**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. h=bitlength(bitlength(k)), h² times maximum absolute second difference within 2h tends to zero. For √2 offset and upper Banach fault density <1/4 a finite growing graph recovers phase up to affine plus bounded error without supplied margin.
**Artifacts:** DENSITY.md §FOUR-129, REPORT.md §FOUR-127–132, outbox.jsonl line 98
**Priority:** highest

**FOUR-130 | All nonreal poles survive recurring errors**
**Status:** Unconditional
**Summary & key equation(s):** SAM FOUR-119 v with irrational offset √2 k² before floor parity. Arbitrary edits of upper Banach density <1/4 preserve every nonreal Mellin pole and multiplicity and lifted maximum slope exponent 2Θ−1.
**Artifacts:** DENSITY.md §§FOUR-127–130, PHASE.md §FOUR-125, BITS.md §FOUR-117, REPORT.md §FOUR-127–132, outbox.jsonl lines 97–98
**Priority:** highest

**FOUR-135 | Interval piercing for fixed path probes**
**Status:** Unconditional
**Summary & key equation(s):** Any finite trimmed simple layered graph with common endpoints, full vertex queries and b substitutions. Optimal fixed cost equals 2b+1 times maximum number of disjoint single-disagreement intervals.
**Artifacts:** PATHS.md §FOUR-135, REPORT.md §FOUR-133–137, graph_price.py, outbox.jsonl line 100
**Priority:** highest

**FOUR-136 | Adaptive path separation**
**Status:** Unconditional
**Summary & key equation(s):** Same graphs with honest adaptive queries. C(u,v)=1+min_j max_w(C(u,w)+C(w,v)) on multiple-path segments, zero for unique paths. Cubic graph time.
**Artifacts:** PATHS.md §FOUR-136, REPORT.md §FOUR-133–137, graph_price.py, density_price.json, density20_price.json
**Priority:** highest

**FOUR-139 | Majority splitting**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-140 graph with nonnegative weights totaling c+1, each ≤1. Some layer excludes ≥1 for every reply, sharply.
**Artifacts:** FAULT.md §FOUR-139, REPORT.md §FOUR-138–143, outbox.jsonl line 101
**Priority:** highest

**FOUR-140 | Adaptive fault price per lie**
**Status:** Unconditional
**Summary & key equation(s):** Fixed finite trimmed simple layered graph with ≥2 paths, full vertex probes, b substituted answers. For c=max path-specific disjoint replacement count, c(b+1)+b≤A_b≤(c+1)b+O_graph(√(b+1)).
**Artifacts:** FAULT.md §§FOUR-138–140, PATHS.md §FOUR-135, REPORT.md §FOUR-138–143, outbox.jsonl line 101
**Priority:** highest

**FOUR-144 | Bounded vector balancing**
**Status:** Unconditional
**Summary & key equation(s):** Finite actions and responses in finite real dimension. Uniform cumulative lower bound iff every nonnegative normal admits one action good on all replies. Box linear program gives coordinatewise sum of negative parts as lower bound.
**Artifacts:** BOUNDED.md §FOUR-144, REPORT.md §FOUR-144–147, outbox.jsonl lines 102–103
**Priority:** highest

**FOUR-145 | Bounded fault overhead**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-140 graph, r=c+1, H=max common interior layers for r paths. For every b, r(b+1)−1≤A_b≤r(b+1)−1+H. Strengthens FOUR-140.
**Artifacts:** BOUNDED.md §FOUR-145, FAULT.md §FOUR-140, REPORT.md §FOUR-144–147, outbox.jsonl lines 102–104
**Priority:** highest

**FOUR-151 | All remaining-life pair prices**
**Status:** Unconditional
**Summary & key equation(s):** All pair queries N≥4, n≥4 positive ordered lives. Adaptive optimum max(ceil(S/2),x₁+x₂+x₃−1,3x₅), missing entries zero. Resolves FOUR-150 for all budgets.
**Artifacts:** PAIRS.md §FOUR-151, REPORT.md §FOUR-151–153, outbox.jsonl line 107
**Priority:** highest

**FOUR-155 | Actual octahedral edge clock**
**Status:** Unconditional
**Summary & key equation(s):** SAM sign triple edge ((c−a)/2,b,(a+c)/2). Two incident W8 faces. Four-command twice-actions (8,8,12) ordinary or (12,8,8) defective at every offset, conserved total 28. Antipodal and positive Z quarter-turn realization.
**Artifacts:** EDGE.md §FOUR-155, EDGE_OVERVIEW.md, REPORT.md §FOUR-154–155, edgeclock.py, edgeclock.json native, samcalc_v3_4.py, outbox.jsonl lines 112–113
**Priority:** highest

**FOUR-162 | Stability and exact inverse**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-161 feedback with arbitrary v where successive changes in U_j=v_{2j+1}−v_{2j−1} tend to zero. R and E bounded. With first two signs known, unsigned actions recover q via successive products.
**Artifacts:** PAIRCLOCK.md §FOUR-162, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, pairclock.py, outbox.jsonl line 118
**Priority:** highest

**FOUR-165 | Activity in the complementary observations**
**Status:** Unconditional
**Summary & key equation(s):** Under RH, FOUR-161 odd starts are not eventually periodic and both 8 and 12 have positive lower density, by the nonconstant absolutely convergent critical trace.
**Artifacts:** PAIRCLOCK.md §FOUR-165, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, EDGE.md §FOUR-157, outbox.jsonl line 120
**Priority:** highest

**FOUR-169 | Exact critical spectrum after sparse edits**
**Status:** Unconditional
**Summary & key equation(s):** Under RH, centered P_j has logarithmic Fourier coefficient at 2t equal to −2^(1+2it)(1+2it)m_ρ(1−2^(1−ρ))/(Lρ(1+ρ)(2+ρ)), ρ=.5+it. Any o(J) pulse edits preserve the spectrum. Ordinary density diverges.
**Artifacts:** GAPCLOCK.md §FOUR-169, REPORT.md §FOUR-167–170, PAIRCLOCK.md §FOUR-165, outbox.jsonl lines 121–124
**Priority:** highest

**FOUR-203 | Designed rotation law**
**Status:** Unconditional
**Summary & key equation(s):** Triangular cycles with denominator ≤ℓ+8 and permanent flag have limiting mechanical mixture over [1/3,2/3] on RH and [0,1] off RH. Eventual balance for every fixed length.
**Artifacts:** CYCLE.md §FOUR-203, REPORT.md §FOUR-202–205, BALANCE.md §FOUR-186, MIXTURE.md §FOUR-191, outbox.jsonl line 143
**Priority:** highest

**FOUR-133 | Global velocity fit**
**Status:** Unconditional
**Summary & key equation(s):** Local torus 128, change penalty 4, arithmetic prefix 2896. Clean cost 253, edited 755, 514 true and 97 extra flags, mean absolute edited phase error .0672. No control_outcome returned.
**Artifacts:** PATHS.md §FOUR-133, REPORT.md §FOUR-133–137, soft.py, soft_check.py, soft_check.json, density_soft64_4.json, density20_soft64_4.json, density.bin, density20.bin, density_demo.py, dense.npy
**Priority:** high

**FOUR-161 | Paired feedback arithmetic clock**
**Status:** Unconditional
**Summary & key equation(s):** SAM v of FOUR-119, q₀=0, ordered unit increments chosen by E and R of PAIRCLOCK.md. Even-start four-turn action distinguishes opposite from equal increments exactly.
**Artifacts:** PAIRCLOCK.md §FOUR-161, EDGE.md §FOUR-155, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, pairclock.py, outbox.jsonl lines 117–118
**Priority:** high

**FOUR-2 | Stale prefix and failed unrestricted lower bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM, either orientation. With arbitrary delayed access and budget tending to infinity, a growing complete prefix normalized by its own log length recovers I by Companion Thm 4. Corrects the unrestricted interpretation of the preliminary pulse argument. No control_outcome returned, local analytic counterexample.
**Artifacts:** REPORT.md §FOUR-2, outbox.jsonl lines 3–4
**Priority:** high

**FOUR-5 | Exact hidden pulse cost**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, finite observation. Empty versus one of m≥1 known disjoint aligned slots, binary unit repeatable probes, b≥0 substitutions. Exact adaptive cost m(b+1)+b. Native FOUR_PULSE_RATIO returned EXACT_LOG_EXPRESSION for log(17/9). No control_outcome returned. Local all-zero replay stops at eight for m=4,b=1.
**Artifacts:** REPORT.md §FOUR-5, calendar_demo.py, calendar.json, pulse_strategy.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, pulse_log.json, pulse_log.submitted.json, pulse_return.json, pulse_full_view.txt, pulse_full.json (FOUR_PULSE_RATIO)
**Priority:** high

**FOUR-9 | Unattained edge**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SAM. For positive unattained I the n^(−I) profile tends uniformly to zero. Recovery of I from the FOUR-8 sparse recording in this case remains unresolved.
**Artifacts:** REPORT.md §FOUR-7, outbox.jsonl lines 6–8
**Priority:** high

**FOUR-15 | Streaming floor registers**
**Status:** Unconditional
**Summary & key equation(s):** SAM. H integer totals suffice for H depths. Local batch agreement on all seven depths for actual and two synthetic 64-site inputs. No control_outcome returned.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, REPORT.md §FOUR-15, terminal.py, terminal.json, cascade.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-16 | Dense digit transfer**
**Status:** Unconditional
**Summary & key equation(s):** SAM. For fixed δ>0 and m=floor(δ log N), floor means of b(i)−2b(floor(i/2)) at m+j, 0≤j≤2 ceil(log log N), retain finitely many growing modes λ=1/(1+ρ), g=Re ρ−δ log|1+ρ|>0, with Oδ(log² N) error. Also signed height version in FOUR-10.
**Artifacts:** VOLUME.md §FOUR-16, REPORT.md §FOUR-16–19
**Priority:** high

**FOUR-19 | Integer cancellation and divisibility**
**Status:** Unconditional
**Summary & key equation(s):** Finite observation. Four weights summing to M on 64 Re((i/2)^j) cancel at all four shifts in M/5+1 cases if 5 divides M and zero otherwise. No control_outcome returned. Local M=20 arithmetic and constant positive controls gave 1771 and zero exact cancellations.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, VOLUME.md §FOUR-19, REPORT.md §FOUR-16–19, volume_demo.py, volume_demo.json, terminal.py, cascade.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-22 | Four-weight calibration**
**Status:** Unconditional
**Summary & key equation(s):** Finite observation, wave 2ms Re((i/2)^j), fixed integer m≥1, integer s→∞, four weights summing to s² normalized, tolerance one. Passing fraction ∼384/(25m²s²). Local counts through s=16384, corrected after FOUR-23.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, VOLUME.md §FOUR-22, REPORT.md §FOUR-20–23, ratio.py, ratio.json, volume_demo.py, terminal.py, cascade.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-25 | Integer polynomial packing**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, exact linear algebra. Integer n×n Hankel H of maximum absolute entry M. Base 1+(1+n²M²)^n packs coefficients of det(I+xH²) with no carries. Newton recurrence uses Hankel products.
**Artifacts:** DETERMINANT.md §FOUR-25, REPORT.md §FOUR-24–27, determinant.py, determinant.json
**Priority:** high

**FOUR-30 | Nonnegative polynomial elimination**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Nonreal μ in open unit disk admits normalized nonnegative annihilator of degree ≤ceil(π/|arg μ|)+1. Fixed nonreal target evaluation controlled for small nodes by exponential in degree.
**Artifacts:** SIGNS.md §FOUR-30, REPORT.md §FOUR-30–37, outbox.jsonl line 24
**Priority:** high

**FOUR-31 | Each sixth residue**
**Status:** Unconditional
**Summary & key equation(s):** SAM. In every FOUR-37 interval and each residue mod six, largest positive and negative parts after adding one have exponent I.
**Artifacts:** SIGNS.md §FOUR-31, REPORT.md §FOUR-30–37, outbox.jsonl line 25
**Priority:** high

**FOUR-32 | Arbitrary stride**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Under unattained positive I the FOUR-31 conclusion holds for every fixed positive stride after excluding finitely many low modes.
**Artifacts:** SIGNS.md §FOUR-32, REPORT.md §FOUR-30–37
**Priority:** high

**FOUR-33 | Damage in one residue**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Full FOUR-28 window, either sign in one sixth residue. For fixed 0≤b<1, after floor(K^b) replacements the next order statistic plus one has exponent I. At I>0 counts above fixed subedge power K^(1−o(1)).
**Artifacts:** SIGNS.md §FOUR-33, REPORT.md §FOUR-30–37, outbox.jsonl line 25
**Priority:** high

**FOUR-38 | Acquisition replay**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite acquisition, 2^23 sites. Local dense and second-order binary inputs match ONE hashes. First 64 square-grid samples agree with SAMcalc. No control_outcome returned.
**Artifacts:** ACQUISITION.md §FOUR-38, REPORT.md §FOUR-38–43, ../ONE/acquisition.py, ../ONE/dense.npy, ../ONE/sign2.bin, dense.npy, sign2.bin, rebuild.py, rebuild.txt, pencil.py, samcalc_v3_4.py, GUIDE.md, outbox.jsonl line 28
**Priority:** high

**FOUR-42 | Injected off-line displacements**
**Status:** Unconditional
**Summary & key equation(s):** Numerical synthetic control. No control_outcome returned. Separate injections at .4+16.5i and .6+16.5i in smoothed one-bit trajectory, rank 100, gave .40019835 and .60001376 real parts. Downstream test only.
**Artifacts:** ACQUISITION.md §FOUR-42, REPORT.md §FOUR-38–43, injection.py, injection.json, padded.py, pencil.py, refine.py, samcalc_v3_4.py, sign2.bin, outbox.jsonl line 31, GUIDE.md
**Priority:** high

**FOUR-49 | Width adjustment**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-45–48 with Gaussian width .030, h=log(2)/34, cutoff 4σ√n and denominator nh. Initial h=σ log 2 loses common digit factor. Adjusted spacing preserves it.
**Artifacts:** DYADIC.md §FOUR-49, REPORT.md §FOUR-45–49, UPDATE_INDEX.md
**Priority:** high

**FOUR-54 | Certified first pulse**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc n=10 scale 40, j=2..571504, 47094 nonzero jumps, R in [−.000455455571,−.000455455570]. No control_outcome returned. Local interval checks resolved both boundaries and the first bit.
**Artifacts:** pulse10.py, pulse10.json, rebuild.py, samcalc_v3_4.py, PULSE.md §FOUR-54, REPORT.md §FOUR-51–55, OVERVIEW.md, outbox.jsonl line 40, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-55 | Pole factor correction**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Mellin transform of the weighted Gaussian contributes 1+s/n. Initial draft omitted 1+1/n at the pole. No control_outcome returned. Local analytic correction shifts main term by M_10/11>.90 at first scale.
**Artifacts:** PULSE.md §§FOUR-52,55, pulse10.json, REPORT.md §FOUR-51–55, OVERVIEW.md
**Priority:** high

**FOUR-57 | All-site on-RH bound**
**Status:** Unconditional
**Summary & key equation(s):** SAM implication under ordinary RH. For n≥10 and 1≤m≤n, absolute maximum through 2^n of A^m d is ≤.031·2^(n/2)+6+1.2n <2^(n/2), using integrated explicit formula and completed trace.
**Artifacts:** OCTAVE.md §FOUR-57, PULSE.md §FOUR-52, REPORT.md §FOUR-56–60, outbox.jsonl line 43
**Priority:** high

**FOUR-59 | Integer observations through 2^23**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite. At n=2..21 output zero, 22..23 negative one. All pass. No control_outcome returned. Local stream and batch agreement n≤15.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, OCTAVE.md §FOUR-59, REPORT.md §FOUR-56–60, octave.py, octave.json, rebuild.py, terminal.py, cascade.py, samcalc_v3_4.py, outbox.jsonl line 43, GUIDE.md
**Priority:** high

**FOUR-61 | Fractional digit background**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Exact discrete prefix mean C on dense digits, m→∞ with m≤c log N, fixed c<1. Absolute remainder after zero waves is log(2π)/log54 plus continuous m-fold mean of fractional digits plus o(1), using PNT.
**Artifacts:** FRONT.md §FOUR-61, REPORT.md §FOUR-61–67, outbox.jsonl lines 45–46
**Priority:** high

**FOUR-62 | Two-state fixed-point transition**
**Status:** Unconditional
**Summary & key equation(s):** SAM. a*=max β/log|1+ρ|, a*<c<1 fixed, M=floor(c log N), Q≥8M integer. Last exit from {0,1} for floor(A^m(Qd)/Q) through M is a* log N+O(1).
**Artifacts:** FRONT.md §FOUR-62, REPORT.md §FOUR-61–67, outbox.jsonl lines 45–46
**Priority:** high

**FOUR-63 | Uniform feedback error**
**Status:** Unconditional
**Summary & key equation(s):** Integer signal processing. Any input under stated carry rule gives pre-feedback depth m error ≤(2^(m−1)−1)/√N, o(1) uniformly to c log N for each c<1 by alternate power weights. Dense unnormalized input consecutive differences have last nonzero depth a* log N+O(1) for a*<c<1.
**Artifacts:** FRONT.md §FOUR-63, REPORT.md §FOUR-61–67, outbox.jsonl line 47, carry.py, carry.json
**Priority:** high

**FOUR-66 | Exact digit sweep and rational controls**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Max 4d_i²/i=16/17 uniquely at 17 through 2^23. No control_outcome returned. Local nearest ties verified and six rational mean comparisons on three signed streams of length 256 satisfied bounds.
**Artifacts:** FRONT.md §FOUR-66, REPORT.md §FOUR-61–67, carry.py, carry.json, rebuild.py, dense.npy, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, outbox.jsonl line 50
**Priority:** high

**FOUR-69 | Exact initial records and jump correction**
**Status:** Unconditional
**Summary & key equation(s):** SAM. At B=54 exact signed records 1,5,6,7,8,9,21 through 4096. Equality in squared inequality only 21. No control_outcome returned. Direct lcm agrees with enclosed digit sweep. Preliminary hand estimates 7 and 6 corrected to first jump at 5.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, RECORDS.md §FOUR-69, twentyone.py, twentyone.json, rebuild.py, samcalc_v3_4.py, outbox.jsonl lines 51–55, REPORT.md §FOUR-68–70, FOUR-74, RECORD_OVERVIEW.md
**Priority:** high

**FOUR-74 | Extended signed extrema**
**Status:** Unconditional
**Summary & key equation(s):** SAM. Exact through 2^23, positive normalized maximum uniquely at 21, negative magnitude uniquely at 6953080 with sum −182459487. No control_outcome returned. Local integer comparison confirms exploratory floating scan.
**Artifacts:** RECORDS.md §§FOUR-69,74, scan_records.py, scan_records.json, dense.npy, rebuild.py, REPORT.md §FOUR-68–70, FOUR-74, RECORD_OVERVIEW.md, GUIDE.md
**Priority:** high

**FOUR-77 | Six bases and half-rank correction**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite checks at N=8192, bases 2,3,10,54,60,1000. Base 54 squared inequality verified through rank 1024 with unique equality at two. No control_outcome returned. Local correction term at half rank one-half raises linear interpolation from 2 to 5.
**Artifacts:** INVERSE.md §FOUR-77, REPORT.md §FOUR-75–78, inverse.py, inverse.json, twentyone.py, rebuild.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-81 | Analytic tails**
**Status:** Unconditional
**Summary & key equation(s):** SAM implication on RH. First rank dominates for k≥4096 or for k≥144 and L≥10, and all k≥2 at L≥100000. First crossing of ψ at t≥100000 lies between .97t and 1.03t.
**Artifacts:** RANK_ONE.md §FOUR-81, OCTAVE.md §FOUR-57, INVERSE.md §FOUR-76, REPORT.md §FOUR-79–83
**Priority:** high

**FOUR-85 | Ten closest integer bases**
**Status:** Unconditional
**Summary & key equation(s):** SAM implication on RH. Integer top ten k≥2 scores at rank two, bases 51..60 descending; base 54 fourth. No control_outcome returned. SAMcalc scale 48 confirms endpoint inequalities and ratio enclosures.
**Artifacts:** GAP.md §FOUR-85, gap_constants.py, gap_constants.json, gap.py, gap.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, REPORT.md §FOUR-84–85
**Priority:** high

**FOUR-86 | Diagonal energy identity and sharp peak**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM, monotone map [N]→[N]. Cut sum ΣE_n=Σ(q_i−i)². With D maximal absolute displacement, D(D+1)/2≤max E≤D², sharp.
**Artifacts:** DIAGONAL.md §FOUR-86, REPORT.md §FOUR-86–91, diagonal.py, diagonal.json, outbox.jsonl lines 62–63
**Priority:** high

**FOUR-87 | Lossless signed cut record**
**Status:** Unconditional
**Summary & key equation(s):** Nondecreasing integer q, r_n counting values ≤n. ΔE_n=2q_n−4n+1+r_n+r_(n−1). Adding crossing direction recovers the input sequentially, allowing initial zeros with known E₀.
**Artifacts:** DIAGONAL.md §FOUR-87, REPORT.md §FOUR-86–91, diagonal.py, diagonal.json, outbox.jsonl line 64
**Priority:** high

**FOUR-90 | Diagonal census and replay**
**Status:** Unconditional
**Summary & key equation(s):** Local enumeration through N=10 confirms identity and inverse, 92378 histories at N=10 in 41547 fibers. No control_outcome returned. SAMcalc all fibers N=2..6, b=0..2, saved N=6,b=1 adaptive nine, all paths.
**Artifacts:** DIAGONAL.md §FOUR-90, REPORT.md §FOUR-86–91, diagonal.py, diagonal.json, diagonal_game.py, diagonal_game.json, diagonal_strategy.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-94 | Integer cut bit**
**Status:** Unconditional
**Summary & key equation(s):** SAM q=ψ+O(1) nondecreasing positive integral, ΣD_n^p exponent 1+2pΘ for fixed p>0. For unpaired base 54 parity rule in UNSIGNED.md, D_n XOR D_{n−2} modulo two gives digit jumps outside multiples of three with O(log X) exceptions overall.
**Artifacts:** UNSIGNED.md §FOUR-94, REPORT.md §FOUR-92–96, DIAGONAL.md §FOUR-91, cutbit.py, cutbit.json raw, outbox.jsonl lines 69–71
**Priority:** high

**FOUR-96 | Arithmetic cut replay**
**Status:** Unconditional
**Summary & key equation(s):** Local integer runs N=1024,65536,1048576. Largest recovered 1048432 digits and 82017 primes in respective trials. No control_outcome returned. Direct positive parts at 1024, eight unpaired discrepancies at largest N.
**Artifacts:** UNSIGNED.md §FOUR-96, REPORT.md §FOUR-92–96, rebuild.py, rebuild.txt, dense.npy, samcalc_v3_4.py, unsigned.py, unsigned.json, cutbit.py, cutbit.json, cutbit.bin, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-99 | Block residue lift**
**Status:** Unconditional
**Summary & key equation(s):** SAM finite aligned h-blocks, D_n ≡ n(q_n−n) modulo h. For odd h∼√X, midpoint base 54 levels rounded to multiples of first power of two above twice binary length X, one residue per block gives all D and ΣD^p exponent 1+2pΘ for fixed p>0.
**Artifacts:** BLOCKS.md §FOUR-99, REPORT.md §FOUR-97–100, UNSIGNED.md §FOUR-94, DIAGONAL.md §FOUR-91, outbox.jsonl line 73
**Priority:** high

**FOUR-101 | Sharp partition comparison**
**Status:** Unconditional
**Summary & key equation(s):** Ordered nonnegative integer f clipped at N, M=max max(i−f_i,f_i−i+1). Minimum largest width with empty sampled boundaries satisfies ceil((M+1)/2)≤K≤M sharply.
**Artifacts:** PARTITION.md §FOUR-101, REPORT.md §FOUR-101–104, BLOCKS.md §FOUR-98, partition.py, partition_pre.txt, outbox.jsonl line 76
**Priority:** high

**FOUR-102 | Online minimax partition**
**Status:** Unconditional
**Summary & key equation(s):** Monotone nonnegative integer samples. Two monotone deques compute every prefix K and witness predecessors in linear word time and space using min over allowed a of max(D[a],b−a).
**Artifacts:** PARTITION.md §FOUR-102, REPORT.md §FOUR-101–104, partition_linear.py, partition_linear.json, partition_path.json, outbox.jsonl line 77
**Priority:** high

**FOUR-104 | Partition census, false small jump extrapolation and arithmetic**
**Status:** Unconditional
**Summary & key equation(s):** Brute comparison through N=9. Local control, no control_outcome returned. B−1 apparent drop limit through nine with f₀=0 and B≤3 fails at larger sizes. SAM base 54 through 1048576, 1262 falls and final K=446.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, PARTITION.md §FOUR-104, REPORT.md §FOUR-101–104, partition.py, partition_pre.txt, partition_linear.py, partition_linear.json, partition_path.json, partition_cascade.py, partition_cascade.json, blocks.py, unsigned.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-105 | Sampling gap controlled by local variation**
**Status:** Unconditional
**Summary & key equation(s):** Nondecreasing nonnegative integer f, h=K_X. M−h≤V_X(h). With uniform increments ≤Bu+o(h), u≤h, B≥1 fixed and h→∞, M/h≤2−1/B+o(1), relative drop ≤(B−1)/(2B−1)+o(1). SAM admits B=2/Θ.
**Artifacts:** RIGIDITY.md §FOUR-105, PARTITION.md §FOUR-103, REPORT.md §FOUR-105–107, outbox.jsonl line 80
**Priority:** high

**FOUR-108 | Long-interval displacement variation**
**Status:** Unconditional
**Summary & key equation(s):** SAM raw f and twice-averaged prefix g of ORBIT.md, Θ≤α<1. Displacement variation at X^α bounded at exponent αΘ for g and Θ−(1−α)(1−3(1−Θ)/(2−Θ)) for f.
**Artifacts:** ORBIT.md §FOUR-108, RIGIDITY.md §FOUR-106, BLOCKS.md §FOUR-97, REPORT.md §FOUR-108–111, outbox.jsonl line 83
**Priority:** high

**FOUR-111 | Finite clock replay**
**Status:** Unconditional
**Summary & key equation(s):** Local dyadic inputs 256 through 1048576, last clocks 66,55 and 201,180. First eight g upward clocks infinite. Direct finite checks through 4096, no control_outcome returned.
**Artifacts:** ORBIT.md §FOUR-111, REPORT.md §FOUR-108–111, orbit.py, orbit.json, blocks.py, unsigned.py, rebuild.py, rebuild.txt, dense.npy, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-113 | Natural confinement of unbounded iteration**
**Status:** Unconditional
**Summary & key equation(s):** For F with any fixed positive multiplier or g of FOUR-108, all iterates starting through X stay below X^(1+ε) for every fixed ε>0 eventually. Large starts reach fixed points by eventual order and both signed maxima.
**Artifacts:** FOURTH.md §FOUR-113, REPORT.md §FOUR-112–115, RECORDS.md §FOUR-70, ORBIT.md §FOUR-108, outbox.jsonl line 88
**Priority:** high

**FOUR-115 | Multiplier scan and trajectory replay**
**Status:** Unconditional
**Summary & key equation(s):** Local multipliers 1,5,10,20,30 through k=50, smooth trajectories and old clocks through k=20. Exact replay 16→18→21. No control_outcome returned.
**Artifacts:** FOURTH.md §FOUR-115, REPORT.md §FOUR-112–115, record_orbit.py, record_orbit.json, orbit.py, blocks.py, unsigned.py, rebuild.py, rebuild.txt, dense.npy, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-118 | Exact disconnected gain set**
**Status:** Unconditional
**Summary & key equation(s):** For real c>0, floor(c v_k) changes by at most one iff RH and c∈(0,1875/202)∪[512/53,54/5), v as FOUR-119.
**Artifacts:** BITS.md §FOUR-118, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, bitsquare.py, bitsquare.json gain, outbox.jsonl line 90
**Priority:** high

**FOUR-121 | Square-bit replay and gain control**
**Status:** Unconditional
**Summary & key equation(s):** Local 2896 bits, 1452 ones, 1160 single and 868 double runs. Gain 11 skips at k=2 only. No control_outcome returned.
**Artifacts:** BITS.md §FOUR-121, BIT_OVERVIEW.md, REPORT.md §FOUR-116–121, bitsquare.py, bitsquare.json, bitsquare.bin, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-122 | Five-row median estimator**
**Status:** Unconditional
**Summary & key equation(s):** SAM offset (k mod 5)²/5 on FOUR-119 v. Median stride-five flip rate over five rows of 40 comparisons estimates dist(5w,2ℤ) within .1 eventually. One plus alternating quarter-threshold visits exponent 2Θ−1.
**Artifacts:** PHASE.md §FOUR-122, REPORT.md §FOUR-122–126, BITS.md §FOUR-117, outbox.jsonl line 94
**Priority:** high

**FOUR-126 | Arithmetic phase replay and rejected grid controls**
**Status:** Unconditional
**Summary & key equation(s):** Local 2844 windows, 181 missing and all 50 within model assumption met error bounds. Eight smaller outer grids missed quarter target. No control_outcome returned.
**Artifacts:** PHASE.md §§FOUR-123,126, REPORT.md §FOUR-122–126, phasegrid.py, phasegrid.jsonl lines 1–9, unwrap.py, unwrap.json, chirp.bin, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-127 | Affine parity distance**
**Status:** Unconditional
**Summary & key equation(s):** Outside SAM. Common irrational quadratic offset. Hamming fraction of affine phase words equals mean distance of difference to even integers plus uniform o(1). Minimum limiting fraction at slope difference 2p/q reduced equals 1/2−(q mod 2)/(2q²).
**Artifacts:** DENSITY.md §FOUR-127, REPORT.md §FOUR-127–132, outbox.jsonl line 97
**Priority:** high

**FOUR-132 | Fixed grid fails on 20 percent stream**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local fixed grid H=25,J=16 clean path 2846 centers, edited path 869 starts and no final state. Four further grids required restarts. No control_outcome returned. Sustainable finite tuning open.
**Artifacts:** DENSITY.md §FOUR-132, REPORT.md §FOUR-127–132, density_demo.py, density.bin, density20.bin, density_path.py, density_trials.py, density_path.json, density20_path.json, density20_h20.json, density20_h30.json, density20_h40.json, density20_h32.json, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-134 | Exact envelope over trillions of optima**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-133 inputs. 77383434240000 clean and 16264595128320 edited optima, worst error 27/64 on either. Seven edited factors. 55 edits invisible to every optimum. No control_outcome returned.
**Artifacts:** PATHS.md §FOUR-134, REPORT.md §FOUR-133–137, soft_fiber.py, soft_fiber.jsonl, density_fiber.json, density20_fiber.json, factors.py, factors.jsonl, soft.py, density_demo.py, density.bin, density20.bin, dense.npy, outbox.jsonl lines 99–100
**Priority:** high

**FOUR-137 | Graph policies and SAMcalc cross-check**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-133 graphs fixed/adaptive 27/27 clean and 25/23 edited. Eight-row SAMcalc control 2/2 and 6/5 with one fault. Unreachable sentinel mask correction left policy outputs identical. No control_outcome returned.
**Artifacts:** PATHS.md §FOUR-137, REPORT.md §FOUR-133–137, soft_fiber.py, graph_price.py, graph_price.txt, graph_price_pre.txt, density_price.json, density_price_pre.json, density20_price.json, density20_price_pre.json, graph_control.py, graph_control.json, graph_strategy.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-138 | Path certificate from two tracks**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-140 graph. Minimum honest certificate of a path equals its maximum disjoint contiguous replacements. Two-track recursion computes c in O(sum of squared layer edge counts).
**Artifacts:** FAULT.md §FOUR-138, REPORT.md §FOUR-138–143, bubble.py, bubble.txt
**Priority:** high

**FOUR-141 | Subset masses without path enumeration**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-140 graph with rational exponential mismatch weights and r=c+1. Forward and backward path power sums plus Newton identities compute all inclusion masses in O(r²+r(V+E)) rational operations per selection.
**Artifacts:** FAULT.md §FOUR-141, REPORT.md §FOUR-138–143, inclusion.py, inclusion.json
**Priority:** high

**FOUR-142 | Fitted graph certificates and loader correction**
**Status:** Unconditional
**Summary & key equation(s):** Clean c=23, edited c=19. Source loader initially omitted first factor from auxiliary lists. Corrected lists, unchanged global witnesses. No control_outcome returned. Exact one-lie prices open.
**Artifacts:** FAULT.md §FOUR-142, REPORT.md §FOUR-138–143, bubble.py, bubble.txt, bubble_pre.txt, density_bubble.json, density20_bubble.json, density_bubble_pre.json, density20_bubble_pre.json, density_price.json, density20_price.json
**Priority:** high

**FOUR-146 | Pending compatible answers**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-145 graph. Deleting incompatible pairs and complete path certificates gives the bounded overhead strategy by reachability alone.
**Artifacts:** BOUNDED.md §FOUR-146, REPORT.md §FOUR-144–147, outbox.jsonl line 104
**Priority:** high

**FOUR-147 | Thinning and common-layer optimization**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-133 graphs. Deleting layers preserving bijective histories and c gives H=88 clean and 74 edited. No control_outcome returned. No optimal order claim.
**Artifacts:** BOUNDED.md §FOUR-147, REPORT.md §FOUR-144–147, thin.py, thin.txt, bubble.py, density_thin.json, density20_thin.json, density_price.json, density20_price.json, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-149 | Pair-membership price**
**Status:** Unconditional
**Summary & key equation(s):** All pairs as repeatable membership queries on N≥6 rows give R=N/2. All-negative answer word with uniform half masses.
**Artifacts:** PRICE.md §FOUR-149, REPORT.md §FOUR-148–150, outbox.jsonl line 106
**Priority:** high

**FOUR-150 | Pair strategy and permutation quotient**
**Status:** Unconditional
**Summary & key equation(s):** N=7 pair membership exact costs 4,7,11,14,18,21,25,28,32 through b=8. SAMcalc b=0,1 matched, no control_outcome returned.
**Artifacts:** PRICE.md §FOUR-150, REPORT.md §FOUR-148–150, pair_cost.py, pair_cost.json, pair_b0.json, pair_b1.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-152 | Group price**
**Status:** Unconditional
**Summary & key equation(s):** All q-subsets, 1≤q≤N/2 and N≥3. Leading substitution price max(3,N/q) by FOUR-148.
**Artifacts:** PAIRS.md §FOUR-152, PRICE.md §FOUR-148, REPORT.md §FOUR-151–153
**Priority:** high

**FOUR-153 | Group census and fifth-entry correction**
**Status:** Unconditional
**Summary & key equation(s):** Local q=2..4, N=2q..4q, equal lives 1..4. All N=8 pair residual lists with n=2..8 lives 1..6. Omitting fifth term fails at five twos. No control_outcome returned.
**Artifacts:** PAIRS.md §FOUR-153, REPORT.md §FOUR-151–153, group_scan.py, group_scan.txt, pair_law.py, pair_law.txt, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-160 | Edge orbit, gain and direction controls**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc eight triple tiles, all twelve rotated edges, 2893 ordinary arithmetic triples. Synthetic ± square-root inputs 126 isolated and 125 flat respectively. Gain 2 stayed perfect, 81/20 produced defect 2. No control_outcome returned.
**Artifacts:** EDGE.md §FOUR-160, EDGE_OVERVIEW.md, REPORT.md §FOUR-156–160, edgeclock.py, edgeclock.json, edgegain.py, edgegain.json, samcalc_v3_4.py, dense.npy, rebuild.py, rebuild.txt, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-166 | Paired action replay and rounding controls**
**Status:** Unconditional
**Summary & key equation(s):** SAM 2893 actions, no even and 1431 odd defects. Gains 3 and 60 give 2 and 620 even defects. Early square-root rounding synthetic peak error 374712/25, later rounding 41269/10000. All q recovered. No control_outcome returned.
**Artifacts:** PAIRCLOCK.md §FOUR-166, PAIRED_OVERVIEW.md, REPORT.md §FOUR-161–166, pairclock.py, pairclock.json, pairclock.bin, edgeclock.py, samcalc_v3_4.py, dense.npy, rebuild.py, rebuild.txt, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-168 | Bias identifies complementary actions**
**Status:** Unconditional
**Summary & key equation(s):** Under RH replacing odd samples in FOUR-161 by z_j gives P_j=(σ_j+σ_{j+1})/2. Direct Z=8 equals paired odd Z=12.
**Artifacts:** GAPCLOCK.md §FOUR-168, REPORT.md §FOUR-167–170, PAIRCLOCK.md §FOUR-161, outbox.jsonl lines 122–124
**Priority:** high

**FOUR-170 | Pulse controls and file padding**
**Status:** Unconditional
**Summary & key equation(s):** Local 1446 feedback sites all matched after removing padding comparison. Direct extra site 1447 is one. 289 pulses, gains three and sixty give 1 and 474 adjacent pairs. Unbiased identity failed eight times. No control_outcome returned.
**Artifacts:** GAPCLOCK.md §FOUR-170, REPORT.md §FOUR-167–170, bias.py, bias.json, bias.bin, pulsegap.py, pulsegap.json, pairclock.py, edgeclock.py, samcalc_v3_4.py, dense.npy, rebuild.py, rebuild.txt, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-172 | Recurrence geometry of gap words**
**Status:** Unconditional
**Summary & key equation(s):** Under RH, strings in {3,5,7} with partial sums s_i starting at zero require range(i−a s_i)≤2a at some limiting slope for recurrence. Strict inequality suffices for positive lower density. Boundary unresolved in general.
**Artifacts:** GAPWORD.md §FOUR-172, REPORT.md §FOUR-171–174, PAIRCLOCK.md §FOUR-165, outbox.jsonl line 127
**Priority:** high

**FOUR-174 | Gap alphabet replay**
**Status:** Unconditional
**Summary & key equation(s):** Local 1447 sites half gain, 10 threes,267 fives,11 sevens. Gain zero all fives, gain three includes gap one. No control_outcome returned.
**Artifacts:** GAPWORD.md §FOUR-174, REPORT.md §FOUR-171–174, gapword.py, gapword.json, gapword.txt, pulsegap.py, pairclock.py, edgeclock.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-176 | Rational sweep**
**Status:** Unconditional
**Summary & key equation(s):** Quarter gain plus zero-sum triangular slopes ±1/40 preserves equivalence of RH with no adjacent pulses. On RH signed trit sums recover (5/8)v_{2J+1}+O(√J).
**Artifacts:** SWEEP.md §FOUR-176, GAPCLOCK.md §FOUR-167, GAPWORD.md §FOUR-173, REPORT.md §FOUR-175–178, outbox.jsonl line 129
**Priority:** high

**FOUR-177 | Frequency dichotomy**
**Status:** Unconditional
**Summary & key equation(s):** Under RH, swept block frequencies equal average frozen width plus o(1). Positive width anywhere on enlarged trace range gives positive lower density, otherwise zero density. Intrinsically zero widths give O_word(√J) hits. Infinite recurrence of 37 and 73 remains open.
**Artifacts:** SWEEP.md §FOUR-177, REPORT.md §FOUR-175–178, outbox.jsonl lines 129–130
**Priority:** high

**FOUR-182 | Growing mechanical neighborhoods**
**Status:** Unconditional
**Summary & key equation(s):** On RH captured words length o(j^(1/4)/log j) starting at j eventually have positive width at some slope in (1/7,1/3).
**Artifacts:** FAREYWORD.md §FOUR-182, REPORT.md §FOUR-180–184, outbox.jsonl line 132
**Priority:** high

**FOUR-184 | Slope cell enumeration and guard**
**Status:** Unconditional
**Summary & key equation(s):** Rational local replay 1447 sites, 549 locks to 1/5, unguarded 15 slope violations. Model enumeration for B=1/5,1/2,1 matches through 16. No control_outcome returned.
**Artifacts:** FAREYWORD.md §FOUR-184, REPORT.md §FOUR-180–184, fareyword.py, fareyword.json, fareyword.txt, gapword.py, pulsegap.py, pairclock.py, edgeclock.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-186 | Eventual balance and budget restriction**
**Status:** Unconditional
**Summary & key equation(s):** Quantitative PNT gives eventual balance through word lengths D_k for polylogarithmic denominator D_k. For D_k of order k^δ use Θ≤θ<1 and 0<δ<2(1−θ)/3. Beyond the available denominator, rational capture alone fails. No control_outcome returned.
**Artifacts:** proof_insert.md, REPORT.md §Proof of the opening result, BALANCE.md §FOUR-186, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, outbox.jsonl lines 134–135
**Priority:** high

**FOUR-190 | Coarse resolution erased arithmetic**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Locally C=1 gave alternating 2895 bits identical to zero. C=128 separated them with 30 other triples, gain 100 gave 39 switches. All words through length ten checked, 136 balanced at ten.
**Artifacts:** BALANCE.md §FOUR-190, BALANCE_OVERVIEW.md, REPORT.md §FOUR-185–190, balance.py, balance_initial.json, balance.json, balance.txt, fareyword.py, gapword.py, pulsegap.py, pairclock.py, edgeclock.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-194 | Entropy and independent collisions**
**Status:** Unconditional
**Summary & key equation(s):** Uniform rotation word law H(n)=3 log n+O(1) nats, collision probability of two independent draws ∼(ζ(2)/ζ(3)−1/2)/n².
**Artifacts:** MIXTURE.md §FOUR-194, REPORT.md §FOUR-191–195, outbox.jsonl line 137
**Priority:** high

**FOUR-195 | Exact cylinder areas**
**Status:** Unconditional
**Summary & key equation(s):** Additional rational instrument integrated slopes for n=1–5,8,12,16,24,32. At 32 there are 3650 positive words, minimum 1/29760 and maximum 1/64. No control_outcome returned.
**Artifacts:** MIXTURE.md §FOUR-195, REPORT.md §FOUR-191–195, mixture.py, mixture.json, law8.json, balance.py, fareyword.py, gapword.py, pulsegap.py, pairclock.py, edgeclock.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-201 | Exact envelope comparison**
**Status:** Unconditional
**Summary & key equation(s):** Local geometric check matched every positive word mass by peak and by phase slicing at lengths 1 through 16. No control_outcome returned.
**Artifacts:** PEAKS.md §FOUR-201, REPORT.md §FOUR-196–201, peaks.py, peaks.json, mixture.py, balance.py, fareyword.py, gapword.py, pulsegap.py, pairclock.py, edgeclock.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-205 | Pilot and lift controls**
**Status:** Unconditional
**Summary & key equation(s):** Local 33 packets to k=2854, 360000 pilot version bits per gain, decoded payloads exact, value lift errors up to about 6 and 8. Half pilot flips tied. No control_outcome returned.
**Artifacts:** CYCLE.md §FOUR-205, REPORT.md §FOUR-202–205, cycle.py, cycle.json, cycle1.json, cycle3.json, cycle1.bin, cycle3.bin, pilot.py, pilot.json, pilot1.bin, pilot3.bin, edgeclock.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** high

**FOUR-206 | Near-complementary cycles**
**Status:** Unconditional
**Summary & key equation(s):** Public fixed half-range c=1/2 or 1/6 in FOUR-203, orientation templates have relative Hamming distance 1−O(ℓ^−1/2) by integer tie counting.
**Artifacts:** EPOCHS.md §FOUR-206, REPORT.md §FOUR-206–208, CYCLE.md §FOUR-203, outbox.jsonl line 145
**Priority:** high

**FOUR-6 | Initial digit input**
**Status:** Unconditional
**Summary & key equation(s):** SAM. First 48 exact D_2i yield zero positive and zero negative hits. No control_outcome returned. Local synthetic unit tents yield seven positive hits per occupied slot.
**Artifacts:** REPORT.md §FOUR-6, calendar_demo.py, calendar.json, samcalc_v3_4.py, CAPABILITIES.md, GUIDE.md
**Priority:** medium

**FOUR-12 | Floor cascade controls**
**Status:** Unconditional
**Summary & key equation(s):** SAM. N=64 and m=1..6. Actual terminal values zero, rising ramp 32,16,8,3,1,1, falling ramp −33,−17,−10,−6,−5,−4. No control_outcome returned. Local rational checks gave pointwise loss in [0,m).
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, REPORT.md §FOUR-12, cascade.py, cascade.json, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-23 | Second-shift factor correction**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** No control_outcome returned. Local unexpected assertion failure at s=8,m=4 on initial bound 4s/m. Direct enumeration confirms corrected 8s/m in FOUR-22.
**Artifacts:** VOLUME.md §FOUR-23, REPORT.md §FOUR-20–23, ratio_failed.py, ratio.py, ratio.json, volume_demo.py
**Priority:** medium

**FOUR-26 | Hankel product and minor controls**
**Status:** Unconditional
**Summary & key equation(s):** SAMcalc and independent checks. Four 4×4 examples agree coefficientwise, wave e₂=1336336, triple e₂=108243216. No control_outcome returned. Local packed decoding also agrees.
**Artifacts:** REPORT.md §FOUR-215, cascade_repair.txt, DETERMINANT.md §FOUR-26, REPORT.md §FOUR-24–27, determinant.py, determinant.json, terminal.py, cascade.py, samcalc_v3_4.py, CAPABILITIES.md, GUIDE.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-39 | Raw delay rank sensitivity**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Dense log-time numerical pencil, cubic deposition. Ranks 80,100,120,140,160 yielded 29,32,36,41,47 raw modes at 5–100. Additional out-of-strip estimates motivated filtering. No control_outcome returned.
**Artifacts:** ACQUISITION.md §FOUR-39, REPORT.md §FOUR-38–43, dense.npy, pencil.py, pencil.json, samcalc_v3_4.py, outbox.jsonl lines 28–29
**Priority:** medium

**FOUR-40 | Unpadded correction and spurious modes**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Unconstrained five-step simple-mode fit after strip selection, band 5–100. One-bit rank 100 median residual .0001718 and maximum .010225. Rank 80 maximum 1.0684 and rank 120 overcount persisted. Superseded for reporting by FOUR-41. No control_outcome returned.
**Artifacts:** ACQUISITION.md §FOUR-40, REPORT.md §FOUR-38–43, refine.py, refine.json, pencil.py, samcalc_v3_4.py, dense.npy, sign2.bin, outbox.jsonl line 30
**Priority:** medium

**FOUR-73 | Small-base peak locations**
**Status:** Unconditional
**Summary & key equation(s):** SAM, through 4096. Bases 2,3,10 peak at 13, 54 at 21, 60 at 9. Other tested bases 61 through 10^96 listed in the artifact agree with 2p_B−1.
**Artifacts:** RECORDS.md §FOUR-73, twentyone.py, twentyone.json, REPORT.md §FOUR-71–73, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-83 | Shared first-arrival control**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Local floating checks B=2..49999 and k=2..50 found no exceptions. Independent extrema for the same first arrival left two unresolved cells, sharing its coefficient removed both. No control_outcome returned. Superseded by FOUR-82.
**Artifacts:** RANK_ONE.md §FOUR-83, REPORT.md §FOUR-79–83, exploratory_rank.py, exploratory_rank.json, rebuild.py, samcalc_v3_4.py, GUIDE.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-93 | Arbitrary spacing collision**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local control, no control_outcome returned. For d≥1 two length 2d+1 spaced words share E. At d=2 translation gives common q₁ and jumps confined to prime powers. Checked d=1..100 before translation.
**Artifacts:** UNSIGNED.md §FOUR-93, REPORT.md §FOUR-92–96, cutbit.py collisions, cutbit.json collision
**Priority:** medium

**FOUR-100 | Block replay**
**Status:** Unconditional
**Summary & key equation(s):** Local four prefixes through 8388608, all 2895 largest-run residues decoded. Direct sums at 4096, no control_outcome returned. Width 724 at largest X has 4502 occupied boundaries.
**Artifacts:** BLOCKS.md §FOUR-100, REPORT.md §FOUR-97–100, blocks.py, blocks.json, unsigned.py, samcalc_v3_4.py, rebuild.py, rebuild.txt, dense.npy, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-107 | Variation replay**
**Status:** Unconditional
**Summary & key equation(s):** Local base 54 thresholds 2^5 through 2^20. At largest V=229, gap=67. All finite inequalities matched, no control_outcome returned.
**Artifacts:** RIGIDITY.md §FOUR-107, REPORT.md §FOUR-105–107, rigidity.py, rigidity.json, partition_linear.py, partition.py, blocks.py, unsigned.py, rebuild.py, rebuild.txt, dense.npy, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-131 | Rational and irrational distance controls**
**Status:** Unconditional
**Summary & key equation(s):** Local synthetic 65536 positions, zero versus √2 k with common offset differs 32969 times. SAM stream of 2896 with 579 edits. No control_outcome returned.
**Artifacts:** DENSITY.md §FOUR-131, REPORT.md §FOUR-127–132, density_demo.py, density_demo.json, density.bin, density20.bin, rebuild.py, rebuild.txt, dense.npy, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-143 | Integer mass control**
**Status:** Unconditional
**Summary & key equation(s):** Local z=1/2 five-step selection on two full graphs and eight-path factor. Initial eight-path Z=56, selected numerator 42. Full enumeration matched all eight-path numerators. No control_outcome returned.
**Artifacts:** FAULT.md §FOUR-143, REPORT.md §FOUR-138–143, inclusion.py, inclusion.json, bubble.py, density_price.json, density20_price.json, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-178 | Sweep controls**
**Status:** Unconditional
**Summary & key equation(s):** At 1447 sites quarter gain has 20 direction exceptions and no 37 or 73, zero gain one 73, gain three gaps through 15. No control_outcome returned.
**Artifacts:** SWEEP.md §FOUR-178, REPORT.md §FOUR-175–178, sweep.py, sweep.json, gapword.py, pulsegap.py, pairclock.py, edgeclock.py, dense.npy, rebuild.py, rebuild.txt, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-179 | Linear coefficient correction**
**Status:** Unconditional
**Summary & key equation(s):** FOUR-116 transcription +3 log(2π)x corrected to +log(2π)x from FOUR-57. Cancels in the derivative. No control_outcome returned.
**Artifacts:** BITS.md §FOUR-116, OCTAVE.md §FOUR-57, REPORT.md §FOUR-179, outbox.jsonl line 128
**Priority:** medium

**FOUR-208 | Orientation distances**
**Status:** Unconditional
**Summary & key equation(s):** Local exact template check ℓ=1,2,4,8,16,32,64,128. Full range distance 65670/65792 at 128. No control_outcome returned.
**Artifacts:** EPOCHS.md §FOUR-208, REPORT.md §FOUR-206–208, epochs.py, epochs.json, cycle.py, edgeclock.py, samcalc_v3_4.py, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md
**Priority:** medium

**FOUR-210 | Original resonance recurrence**
**Status:** Open / Diagnostic
**Summary & key equation(s):** On RH in the unmodified half-gain clock, recurrence of 37 or 73 is undecided by the non-strict width test. The swept and captured clocks have separate results.
**Artifacts:** REPORT.md §FOUR-210, GAPWORD.md §FOUR-172, SWEEP.md §FOUR-177, FAREYWORD.md §FOUR-180, gapword.txt
**Priority:** medium

**FOUR-211 | Preliminary factorial capture**
**Status:** Unconditional
**Summary & key equation(s):** Nearest multiples of 1/d! with d maximal subject to d!≤√j, guard as FOUR-180. Same fixed-word law on RH and o(J) accumulated rounding error, superseded by FOUR-180.
**Artifacts:** REPORT.md §FOUR-211, FAREYWORD.md §FOUR-180, outbox.jsonl lines 131–132
**Priority:** medium

**FOUR-212 | Unsigned saturation precursor**
**Status:** Unconditional
**Summary & key equation(s):** Nearest denominator ≤bit_length(k) applied to |w_k|/(1+|w_k|), cumulative floor differences. On RH no 11. Off RH every balanced word recurs. Superseded by FOUR-185 for signed spectrum.
**Artifacts:** REPORT.md §FOUR-212, EDGE.md §FOUR-157, BALANCE.md §§FOUR-185–189, outbox.jsonl lines 134–135
**Priority:** medium

**FOUR-27 | Raw input error**
**Status:** Open / Diagnostic
**Summary & key equation(s):** No control_outcome returned. Local hankel_matvec rejected raw integers. Corrected to TernaryBall(x,x,0) in FOUR-26.
**Artifacts:** DETERMINANT.md §FOUR-27, REPORT.md §FOUR-24–27, determinant_raw_attempt.py, determinant.py
**Priority:** low

**FOUR-43 | Numerical environment**
**Status:** Open / Diagnostic
**Summary & key equation(s):** SciPy and mpmath imports unavailable. Local NumPy 1.26.4 and explicit Euler–Maclaurin diagnostic used. Certified complex fitting untested. No control_outcome returned.
**Artifacts:** ACQUISITION.md §FOUR-43, REPORT.md §FOUR-38–43, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md, pencil.py
**Priority:** low

**FOUR-50 | Unsmoothed alias route**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Log-shell integration suggested a common multiplier. Polynomial tail suppression sufficient to isolate arbitrary accumulating nodes was not established in that approach. FOUR-45–47 use Gaussian decay instead.
**Artifacts:** outbox.jsonl lines 33–36, DYADIC.md §§FOUR-45–47, REPORT.md §FOUR-50
**Priority:** low

**FOUR-213 | Native expanded display truncation**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Runner display diagnostic for FOUR_PULSE_RATIO, status COMPLETED. No control_outcome returned. Local JSON parse of expanded console view failed at 12000-character truncation. Recovered the complete 16769-byte native file via printed receipt location.
**Artifacts:** REPORT.md §FOUR-5, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md §43, pulse_log.json, pulse_log.submitted.json, pulse_return.json, pulse_full_view.txt, pulse_full.json (FOUR_PULSE_RATIO)
**Priority:** low

**FOUR-214 | Staged engine and menu provenance**
**Status:** Open / Diagnostic
**Summary & key equation(s):** Runner setup. Root launcher could not locate its menu module. Used the complete staged operation menu and native contract. The byte-identical private import samcalc_v3_4.py identifies version 3.4.0 and digest e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52. No control_outcome returned for local setup.
**Artifacts:** REPORT.md §FOUR-214, READING_NOTES.md, ../../reading/00a_NATIVE_ENGINE.md, ../../reading/00b_CAPABILITY_MENU.md, ../../reading/03_samcalc_v3_4.py, samcalc_v3_4.py, CAPABILITIES.md, GUIDE.md, UPDATE_INDEX.md, UPGRADE_INDEX.md
**Priority:** low

**FOUR-215 | Repaired collision between two cascade experiments**
**Status:** Control / Failed-as-declared
**Summary & key equation(s):** Local filename collision overwrote the floor-mean helper and its JSON in FOUR-12. No control_outcome returned. Preserved FOUR-103–104 under partition_cascade names, reconstructed the earlier helper, reproduced three dependent JSON records byte for byte and matched terminal depths of octave traces through n=15.
**Artifacts:** REPORT.md §FOUR-215, GUIDE.md, CAPABILITIES.md, UPDATE_INDEX.md §44, UPGRADE_INDEX.md §44, cascade.py, cascade.json, cascade_repair.txt, terminal.py, terminal.json, volume_demo.py, volume_demo.json, determinant.py, determinant.json, octave.py, octave.json, dense.npy, rebuild.py, samcalc_v3_4.py, PARTITION.md, partition_cascade.py, partition_cascade.json
**Priority:** low
