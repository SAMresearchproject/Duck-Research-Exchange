# THREE · A sign at each square and an integer test starting at 41

A counter advances whenever the least common multiple of the integers seen so far gains a base-54 digit. Keep just the yes or no answer. A second device reads those answers in order and writes **one plus or minus sign per square**. A weighted total of these signs has a simple test for the ordinary Riemann hypothesis. After subtracting twice the scale, the total must lie between zero and one at **every integer scale starting at 41**.

**Keywords** SAM arithmetic, base-54 digit jumps, Riemann hypothesis, integer floor, causal quantization, Dirichlet series, analytic continuation, branch multiplicity, sign coding, error correction, stationary laws, Hausdorff dimension, harmonic sampling, Phase9, SAMcalc 3.4.

For a small example, the least common multiple changes from 12 to 60 at 5, triggering the counter. It changes from 60 to 420 at 7 without triggering it. At the other end of the computation the residual is about **1.004881021 at scale 40** and **0.967375395 at scale 41**. The excess at 40 is larger than the permitted numerical error. Every scale from 41 to 10000 passes, with directed bounds.

**What is established.** THREE-109 gives both implications of the equivalence, including the sharper target interval (.01,.99) and a tolerance of .001. THREE-110 establishes the finite portion independently. THREE-148 is the remaining arithmetic question. The estimate used here for all larger scales assumes RH. **An independent unconditional proof of ordinary RH remains open.** The equivalence uses standard zeta theory and elementary arithmetic of the supplied digit source. No decisive tensor inequality or unproved transcendence hypothesis enters.

For the exact test, let q_l be the causal sign specified by the rational recursion in THREE-109, and form

    R_N = 24 Σ_{l=2}^{N²} q_l log l (l/N)² exp(−l/N) − 2N.

The sign at l needs only jumps before l². The finite sum is essential to the definition. The reverse direction in THREE-108 goes from bounded smoothed arithmetic to exclusion of right-hand zeros. The forward direction in THREE-109 uses the effect of square-root scaling on prime squares and the decay of a smooth weight. Its final estimates join the finite calculation without a gap. The source sweep through 2³⁶ integer sites recorded 2,874,422,303 prime-power events and 87 missed jumps, yielding 262,143 transmitted signs. THREE-110 explains how the dense prefix and the larger segmented sweep overlap.

**A precise arithmetic target.** The same estimates isolate a simpler sufficient inequality (THREE-162). Sum once over every prime power m=p^a, a≥1, including all small primes. For every integer N>10000 seek

    .35 ≤ (1/(2N²)) Σ_{m=p^a} √m log m exp(−√m/N) − 2N ≤ .70.

The sum here is U* in THREE-109 before subtracting 2N. The constants absorb the losses from missed events, square interpolation, sign rounding and truncation. An arithmetic derivation of this interval without assuming RH would complete the floor argument.

## What changed the direction of the investigation

The initial question was how much a limited observer can learn about arithmetic. A single phase can merge distinct long runs. SAMcalc's exact phase arithmetic and saved decision policies made the ambiguity explicit. With truthful replies and derivative costs j+1, an adaptive observer in the complete-run model cannot beat the best fixed pair at any budget B≥4 (THREE-24). This led to a different question. Which part of an observation survives every allowed collision?

For the digit jumps, taking a function around a closed path can change its value. When that change is measured in turns, a prime dividing its reduced denominator can survive all coincidences (THREE-32–34). Counting the possible returns then gives the rightmost extent of the ordinary zeros. Local phases, integer floors and the sparser sign streams below are different ways to read this same arithmetic. The order of the detailed sections follows the development from observations through reconstruction to compression.

## A second main result · How few signs retain all singularities?

For **any** binary input y, the following difference extends to an entire function of w, with suitable signs q_i at known integer positions n_i.

    Σ_i q_i n_i^(−w) − Σ_{m≥2} y_m m^(−1−w)

Only O((log X)² h(X)) signs are needed through X, where h may diverge arbitrarily slowly. The positions can instead use just three fixed multiplicative generators. Inputs reach future sites by polynomial interpolation in logarithmic position. The error in each sign is sent forward by the same rule. The near cancellation of these errors on each fixed complex disk is strong enough to preserve every singularity, with the displayed shift. This preserves analytic information. Individual bits need not be recoverable since changing a finite prefix already adds an entire function.

Three consequences help specify what this observation costs.

* **Reading.** For the actual jump input, THREE-122–125 recover the rightmost extent and even all ordinary zero multiplicities from these signs in limiting tests. Their finite onset is unknown. The construction controls transmitted signs separately from the cost of acquiring the dense input.
* **Freedom.** Within one such representation class there are sign sequences with every stationary limiting law of mean zero. For example, both a normal sequence and one with vanishing frequency of adjacent changes can carry the same analytic data. THREE-134 gives the exact dimension at each law. THREE-128–132 describe how the freedom can also support a protected second message. THREE-137–138 give an executable example.
* **Necessity.** For universal causal coding the factor above log squared must diverge. Even with access to the future this holds almost surely for independent fair inputs, for a fixed dictionary of descriptions and continuation beyond the critical line. THREE-139–147 determine how the cost changes when the observation device samples the actual jump events independently at different rates. The sampling law is part of these experiments. No stochastic model for the primes is assumed.

## Reading and reproduction map

The sections below contain the derivations. Search by result ID within this report. Equation numbers and local notation belong to their individual sections. For example, (B1) in THREE-32 counts branches, while (B1) in THREE-88 is the charge of a square. The companion files next to REPORT.md permit shorter individual readings.

| Question | Result IDs | Main files |
|---|---|---|
| How do the jump bits retain branches and multiplicities? | THREE-31–46 | BRANCH.md, loop.md, analytic.md |
| What do legal threshold words and exact phases reveal? | THREE-1–30 | Inline in this report, phase.py, adaptive.py |
| How can high derivatives give a constant target? | THREE-47–53 | half.md, gate.md, integer.md |
| How do local rotations detect poles and cancellations? | THREE-54–66 | local.md, pulse.md, waves.md |
| What is the one-bit bound and return law? | THREE-67–75 | pressure.md, returns.md, resolution.md |
| What do forward and reverse Fourier modes measure? | THREE-76–87, THREE-119–121 | chirp.md, signed.md, motion.md, lagwave.md, vortex.md |
| How few spatial signs retain a winding number? | THREE-88–98 | spin.md, votes.md, words.md |
| How do actual jumps and altered positions feed a finite test? | THREE-99–104 | jumpwords.md, tilt.md |
| What exactly is the floor test and its finite range? | THREE-105–112, THREE-148, THREE-162 | powercode.md, floor.md, fortyone.md, bridge.md, closeout.md |
| How does one send and read an entire singularity record? | THREE-113–118, THREE-122–126 | rankthree.md, readingcode.md, sparse.md |
| How many different messages can occupy the same signs? | THREE-127–138 | protected.md, delay.md, fibers.md, slow.md, side.md |
| What is the price of random observations? | THREE-139–147 | typical.md, randomjump.md, endpoint.md, logarithmic.md |

For a short offline demonstration use `python3 -B side.py` in a copy of the peer directory with the unchanged SAMcalc module and sparse.py. Read side.log alongside THREE-138. A biased stream preserves three finite moments with the boundary balances included, even as its largest stored error grows more than 800-fold. The saved strategy side.json reads one of four labels in at most five replies despite one false reply. To inspect the arithmetic test directly, read the rows starting 40 and 41 in longfloor.dat in units of 10⁻⁹, then the larger sweep.dat in units of 10⁻⁶. THREE-110 gives construction commands.

GUIDE.md separates offline demonstrations from the live engine requests. CAPABILITIES.md identifies built-ins, compositions and additional instruments. RESULTS_INDEX.md includes the negative controls, changes of approach and exact evidence keys. UPDATE_INDEX.md and its compatibility copy UPGRADE_INDEX.md rank proposed additions. All references to earlier work are technical dependencies or comparison points. The results describe this run without a claim of historical priority.

---

# THREE · How many values can a single arithmetic bit generate?

Keep one bit at each integer. It says whether the least common multiple gained at least one base-54 digit. At 5 the least common multiple goes from 12 to 60, so the bit is one. At 7 the change from 60 to 420 stays within two digits, so the bit is zero. The question is what survives this loss of information.

The analytic function built from these bits has a precisely countable set of values when continued around its singularities. **The logarithm of that count, divided by the depth explored, converges to the rightmost real part of the ordinary zeta zeros.** This gives an exact RH criterion and a way to read multiplicities even where several scaled zeros coincide. The main proof is THREE-31–34 below. Establishing the required upper bound independently remains open.

**Keywords** ordinary Riemann hypothesis, SAM arithmetic, digit jump, prime powers, monodromy, primorial, branch degree, multiplicity, natural boundary, persistence, Phase9, adaptive observation

This route grew out of the phase experiment in THREE-17–30. There, several different causes can produce precisely the same phase. The new question is whether one component of a measured phase can be immune to such collisions. Here a prime denominator provides that component.

## THREE-31 · The binary source and its continuation

Use b(n)=floor(log₅₄ lcm(1,…,n)) from ../../reading/11_paper.tex lines 236–240. Set y_n=[b(n)>b(n−1)] for n≥2. This is a new receiver on the supplied source. For Re s>1 define

    Y(s)=Σ_{n≥2} y_n n^(−s),                F(s)=exp Y(s).

The least common multiple changes exactly at a prime power p^a and then multiplies by p. Thus every p≥54 is heard on every rung. Whatever happens at the finitely many smaller primes changes the series by a function E holomorphic in Re s>0, since each such ladder has absolutely summable geometric tail locally there, including derivatives. Specifically E=Σ_{missed p^a} p^(−as). With φ Euler's totient,

    Y(s)=Σ_{m≥1} (φ(m)/m) log ζ(ms) − E(s).

For Re s>1 expand Euler products on the branch real at real s>1. At p^(−ks) the coefficient is Σ_{m|k} φ(m)/k=1 by grouping residues modulo k according to order. Absolute convergence permits rearrangement. On Re s≥δ>0 the tail with mδ≥2 is normally convergent since the Euler log is O(2^(−mδ)). Thus local continuation in the right half-plane requires only finitely many ordinary logarithms near each compact set. Standard inputs here are unique factorization, the Euler product and meromorphic continuation of ordinary ζ.

For any nonreal w with Re w>0 define ν(w) to be the multiplicity as a zeta zero, zero elsewhere. Near w,

    F(s)=(s−w)^r(w) · (holomorphic nonvanishing factor),
    r(w)=Σ_{m≥1} φ(m)ν(mw)/m.

This finite expression is the coefficient of log(s−w) in Y. The single-valued derivative Y′ has residue r(w). A positive circuit multiplies F by exp(2πi r(w)). All terms in the sum are nonnegative. At a real point 1/m the exponent is −φ(m)/m by the simple pole at one and absence of positive real zeros (on 0<s<1 the alternating eta series is positive).

**Natural boundary.** Y′ cannot continue meromorphically through any point of the imaginary axis. Indeed take upper zeros β+iγ with γ→∞ by the classical zero counting theorem. For any fixed v>0 take m nearest γ/v. Then (β+iγ)/m→iv through genuine poles, since residues cannot cancel. Use conjugation for v<0 and the real pole ladder for v=0. This also obstructs analytic continuation of F through the axis, since F′/F=Y′. This statement does not require nonintegrality of individual exponents.

## THREE-32 · Exact number of branches

For X>1 work in Ω_X={Re s>1/X, Im s>0}. Start with the germ at 2+i and continue around loops avoiding the scaled zeros. Define D(X) as the number of different returning values there. This is the order of the subgroup generated by the local phase factors. Indeed the singular set is locally finite, every loop has compact support with only finitely many contributing winding numbers, and each puncture can be circled individually using a connecting path. All denominators divide a fixed squarefree integer, since

    φ(m)/m = ∏_{p|m}(p−1)/p

and only m<X can contribute. Thus D is the least common multiple of reduced denominators and also the smallest positive integer for which F^D is single-valued and holomorphic on Ω_X, filling zeros. On the full half-plane, allowing meromorphic powers and the real ladder, the corresponding degree is exactly ∏_{p<X} p by the local pole exponent at 1/p. Keeping to the upper half-plane removes this real contribution.

Let Θ be the supremum of real parts of nontrivial zeros. For a prime p let Θ_p be the supremum among upper zeros whose multiplicities are not divisible by p, with empty supremum zero. Then

    D(X) = ∏_{p prime, p<X Θ_p} p.                         (B1)

For necessity a denominator containing p must come from some m divisible by p with p not dividing ν(mw). Thus p≤m<X Re(mw)≤X Θ_p. Conversely if p<XΘ_p take an upper zero ρ=β+iγ with β>p/X and p not dividing its multiplicity. By reflection about the critical line we may take β≥1/2, preserving multiplicity. At w=ρ/p the m=p term is (p−1)ν(ρ)/p. No other multiple of p contributes, because Re(kρ)≥1 for k≥2 and ζ has no zeros there. Every other denominator is prime to p. Therefore the p in the reduced denominator survives all coincidences. This establishes (B1). Standard inputs are the functional equation, conjugation and the classical zero-free line Re s=1. No simple-zero assumption enters.

## THREE-33 · An unconditional growth law and ordinary RH

For any fixed upper zero of real part β≥1/2 and multiplicity v,

    ∏_{p<βX, p∤v} p  divides  D(X)  divides  ∏_{p<ΘX} p.

Taking logs and using the prime number theorem in the form Σ_{p<t} log p ∼ t gives liminf log D(X)/X≥β and limsup≤Θ. The finite set of primes dividing v costs at most log v. Take the supremum over fixed zeros **after** the limit. This establishes

    lim_{X→∞} log D(X)/X = Θ.                              (B2)

There is no uniform multiplicity estimate or attainment assumption in this passage. By symmetry Θ≥1/2, and ordinary RH is equivalent to each of the following.

* D(X) divides ∏_{p<X/2}p for every X>1.
* The same divisibility holds at arbitrarily large integer X.
* log D(X)≤(1/2+o(1))X along some unbounded sequence.

The first follows on RH from (B1). Either of the weaker conditions implies Θ≤1/2 by (B2), and symmetry then places every nontrivial zero on the critical line. These are equivalences. The missing independent step is the subcritical degree bound from the source. The finite prime calculation in THREE-37 concerns the full real ladder only.

## THREE-34 · Resolving multiplicity from the returning phase

For a rational phase class r mod 1 of squarefree denominator define a_p(r) in {0,…,p−1} by reducing pr modulo p (divide by its remaining denominator, prime to p). This is well-defined modulo addition of an integer to r. For any w in the upper half-plane with Re w≥1/2,

    a_p(r(w/p)) = −ν(w) mod p.                             (B3)

Only m=p among multiples of p can contribute, exactly as above. Thus (−a_p mod p) eventually equals the exact integer multiplicity. For instance a double zero gives residue component 3 modulo 5 irrespective of coincident contributions of denominator prime to five. The phase itself suffices even when integer parts of local exponents have been discarded. Reflection supplies the left half of the critical strip. This is a statement about local continuation data, with no claim that finite samples at regular points supply them.

## THREE-35 · Shrinking heights suffice

Let D_g(X) use instead 0<Im s<g(X)/X with g(X)>0 tending to infinity arbitrarily slowly. Choose a regular base point at real part two inside the strip. Then log D_g(X)/X→Θ. In the lower bound from a fixed ρ, keep only primes γX/g(X)<p<βX. The removed primes cost o(X) by the prime number theorem. The upper bound is unchanged.

For g(X)=C>0 constant a different limit is obtained. Let

    U_C = union over upper zeros ρ=β+iγ and integers k≥1 of (γ/(kC), β/k).

Then log D_C(X)/X tends to the ordinary length of U_C. In fact a contributing prime p must divide some m=kp with ρ=mw in the strip, so p/X lies in this union. Only finitely many zeros with γ<C can matter. Fix ε>0 and restrict p/X≥ε. Now k<1/ε, giving a finite union of intervals. Conversely for p/X there, take a witnessing point w=ρ/(kp). For large X the prime p exceeds 1/ε. The terms with index divisible by p at w give

    (p−1)/p · Σ_{l<1/ε} (φ(l)/l) ν(lpw),

where only positive integers l occur. The sum is a positive rational in a finite set independent of X, since lpw=lρ/k. Therefore sufficiently large p cannot divide its numerator or denominator. Other terms do not affect this component. Apply the prime number theorem on the finite union, then send ε to zero with the discarded log mass at most (ε+o(1))X. The multiples k are essential. The initial k=1-only suggestion in outbox.jsonl was corrected in the subsequent note.

## THREE-36 · What information can be lost harmlessly?

Any change of bits on a set with counting function O_δ(x^δ) for every δ>0 adds an absolutely locally convergent Dirichlet series throughout Re s>0 by dyadic summation. It multiplies F by a single-valued nonvanishing factor and leaves every phase, degree and criterion above unchanged. This covers small prime ladders even with arbitrary choices on their sites.

## THREE-37 · Reproduction and limits

Run python3 -B jumps.py and compare jumps.log. SAMcalc sieve_primes supplies events, with a private dense digit extension because base54_differences returns differences at square samples only. An independent exact lcm loop verifies every digit through 8192. The extension matches all 32 available square differences at this horizon. Of 1078 prime powers, 1052 produced a bit and 26 were missed, all on small-prime ladders. The log expansion coefficients through 400 and the real denominator formula through the displayed scales pass. Synthetic coincidence checks cover 75 residue cases. No zeta ordinates were supplied.

The native expression THREE_BRANCH40 in THREE_BRANCH40.json returned COMPLETED and exact_zero true for Σ_{p≤40} log p − log 7420738134810 (branch.json). This is the full real-ladder degree at X=41. It is distinct from the upper-half-plane D(X). The experimental code does not estimate that analytic continuation degree.

## THREE-39 · Reading a whole contour in residue classes

Let Γ be a positively oriented simple closed contour in Im s>0, Re s≥σ>0. Write N(kΓ) for the number of ordinary zeta zeros inside its k-fold dilation, counted with multiplicities. Avoid singularities on each measured contour (an arbitrarily small perturbation is possible since only finitely many scaled zeros are nearby). Write r(C) for the returning phase of F around C as a fraction of one turn, modulo one. This is the sum of the local exponents from THREE-31 modulo integers. For every prime p define a(k)=φ(k₀)/k₀ where k₀ is k stripped of all factors p. Then

    −a_p(r(Γ/p)) = Σ_{k<1/σ} a(k) N(kΓ) mod p.

Indeed scales not divisible by p disappear under a_p. At scale pk the coefficient φ(pk)/(pk)=(p−1)a(k)/p gives exactly the claimed contribution. In particular a contour to the right of the critical line needs one phase per prime. All foreign scales vanish in this projection even if some lie inside the measured contour. The answer is a congruence, so knowing a bound below p on the count gives the count itself.

For general σ invert the finite dilation sum. The Dirichlet inverse h of a is multiplicative, with h(1)=1, h(p)=−1, h(p^e)=0 for e≥2, and h(l^e)=(1−l)/l^e at other primes l for e≥1. The local series of a is 1/(1−x) at p and (1−x/l)/(1−x) elsewhere, establishing the formula. Thus

    N(Γ) = −Σ_{d<1/σ} h(d) a_p(r(dΓ/p)) mod p.

For p=2 only powers of two can contribute to the initial sum, since any odd prime factor gives an even numerator. The inverse reduces to two terms. The returning phase of F(s/2)/F(s) around Γ has even denominator exactly when N(Γ) is odd. This parity statement holds arbitrarily far left in the open right half-plane.

## THREE-40 · An actual thin strip

Take C=32 and X=100 in THREE-35. The supplied Companion, ../../reading/text/10_Companion.pdf.txt page 38 lines 2800–2801, gives the first ordinates 14.13472514173469… and 21.02203963877155… . Use the finite reconstruction theorem in ../../reading/11_paper.tex lines 957–959 for simplicity, critical-line location and completeness through height 100. This calculation depends on that finite theorem.

Here any contributing zero has γ<Cβ<32. Thus it is on the line by the stated enclosure result, forcing γ<16. Only the first zero remains. If γ₁ is its ordinate, allowed indices satisfy Xγ₁/32<m<X/2. At X=100 the five exponents are

    m=45,46,47,48,49       r=8/15, 11/23, 46/47, 1/3, 6/7.

The exact nonreal degree in this strip is 113505. The factor two has disappeared despite two even indices. At X=1000 and 10000 the corresponding degrees have 286 and 3022 binary digits. These follow from finite denominators, not numerical continuation around computed paths.

At the same fixed C the asymptotic logarithmic coefficient is

    1/16 + (1/2−γ₁/32) Σ_{j=1}^7 1/j = 0.213637226238907623… .

Indeed with a=γ₁/32 the intervals (a/k,1/(2k)) for k≥8 overlap successively, filling (0,1/16), whereas the first seven remain separate since 7<a/(1/2−a)<8. This exhibits the effect of all prime multiples in the corrected THREE-35 formula.

THREE-41. Run python3 -B contours.py. It checks the inverse and projection on 880 synthetic prime-index pairs, a finite synthetic count vector per prime, and the stated actual strip calculations using a widened ±10^(−29) ordinate enclosure. See contours.log. It uses exact rational arithmetic with SAMcalc prime enumeration.

# THREE · Reading every interval from one site

An observer can tell whether a whole interval is lit by inspecting just one address. In 11101 the five sites have weights 1,4,1,2,1. Adding only lit weights gives seven, the number of uninterrupted lit substrings. The rule also works when the observation ends halfway through a run.

**Keywords** binary persistence, lowbit, interval products, dyadic roots, spectral norms, Riemann hypothesis

## THREE-1 · Interval reduction

The question was how much interaction information the persistence sum really needs. SAMcalc 3.4 PersistenceBlock combines adjacent blocks with a crossing term. The forced tents of ../../reading/11_paper.tex lines 407–410 suggest assigning each crossing to one site.

In THREE-1–30, y denotes a **height**. For the supplied arithmetic orientation choose ε=±1 once, use the same digit index b as in THREE-31, and set

    D_j=b(2j²)−2b(j²),    t_i=floor(1/2+D_{2i}/(128i)),
    y_0=0,    y_i=max(0, ε t_i).

This is the receiver of ../../reading/11_paper.tex lines 233–243. The two orientations refer to the choice of ε. In the jump sections y instead denotes the bit indicating b(m)>b(m−1). Both measurements use the same unrounded integer least common multiples. Only the results about the exponents of the supplied threshold words invoke the persistence and moment laws from that paper.

Take heights y starting at zero with increments at most one in absolute value. Set h_i=i&−i (largest power of two dividing i), z_i=[y_i≥h_i]. Either signed arithmetic receiver of the supplied paper satisfies these hypotheses. On [a,b] let i maximize h. It is unique since between any two odd multiples of h lies a multiple of 2h. Both endpoints are strictly less than h away from i since i±h have higher divisibility or are outside the positive indices. If i hits then at distance 0<d<h the threshold divides h and d, hence is at most h−d≤y_{i±d}. Conversely all hits include i. Therefore

    product_{j=a}^b z_j = z_i.

For arbitrary signed or complex interval prices, the payment for fully lit intervals is linear in the bits. Sum each price into the bin of its maximum-threshold address. In particular for prefix n write H_i=min(h_i,n−i+1), A_m(t)=1+t+…+t^(m−1). Left and right extensions from i have independently h_i and H_i choices, respectively. Thus the substring polynomial with exponent length minus one is

    P_n(t)=Σ_{i≤n} z_i A_{h_i}(t) A_{H_i}(t),    W_n=P_n(1)=Σ z_i h_i H_i.

The rule includes the endpoint 11 with weights 1,2. On complete horizons n=2^k−1 all H_i=h_i. These formulas also apply to any window after clipping both sides. A single pass at known horizon uses no previous bits. The scalar count discards positions. The polynomial retains the entire run histogram since the coefficient at length m counts Σ_runs (length−m+1)_+, whose second forward difference counts runs of length m.

## THREE-2 · Readout at dyadic roots

On a complete horizon group hits by threshold h=2^j, count c_j. Then P=Σ c_j A_{2^j}². Evaluate at primitive roots of orders 2,4,…,2^k. Row r (order 2^r) kills j≥r and has nonzero diagonal j=r−1 by geometric summation. This recovers all k counts and hence the full polynomial from k values. The final row can instead use t=1. Conversely a linear measurement scheme on the real span needs at least k scalar coordinates over the same field because single fully lit aligned subtrees of sizes 2^r−1 for r=1,…,k have distinct polynomial degrees and are realized by single unit-slope tents. This dimension statement concerns linear inversion on the span.

THREE-3. For 1111111, samples at −1,i,1 are 4,4+4i,28. GEN3_COMPLEX_SOLVE key THREE_SPECTRUM recovered 4,2,1 at 128 bits with zero residual (THREE_SPECTRUM.json, returned.result.output). This finite example also explains the usefulness of complex phases. The generic menu launcher lacked CURRENT_REVISION/capability_menu.py here. The staged ../../reading/00b_CAPABILITY_MENU.md and the installed contract at CURRENT_REVISION/engines/SLC/MODULAR.md relative to the engine root supplied the operation details. The --full display cut at 12000 characters, so the complete engine file was retained separately.

## THREE-4 · A continuum of spectral readings

Use normalized angular measure. For each fixed 1≤p≤∞ and either arithmetic orientation,

    ||P_n||_p = n^{1+(1−1/p)I+o(1)},   I=2Θ−1,

where Θ is the supremum of real parts of nontrivial ordinary zeta zeros. Indeed Cauchy–Schwarz and orthogonality give ||A_h A_H||_1≤√(hH)≤h. At most n/h sites have threshold h, so ||P||_1≤n(1+log₂ n). The supremum is W by coefficient positivity. Use ∫|P|^p≤W^{p−1}||P||_1. Conversely for |θ|≤1/L with L longest run, every term in the substring expansion has real part ≥cos(1) times its magnitude. This gives ||P||_p≥cos(1)W(πL)^{−1/p} whenever L>0. Apply the supplied Theorems 3–4 growth laws W=n^{1+I+o(1)}, L=n^{I+o(1)} (../../reading/11_paper.tex lines 288–331, using its three arithmetic estimates). No uniform rate in p is needed.

Thus any fixed p>1 gives ordinary RH iff the norm is at most n^{1+o(1)} along an unbounded sequence, using the zeta functional equation for Θ≥1/2. At p=1 the exponent loses the distinction. The arithmetic estimate at p>1 remains open (THREE-5). The transform and norm inequalities are independent of the arithmetic growth input.

## THREE-6 and THREE-7 · Reproduction

Run python3 -B check.py with local samcalc_v3_4.py (byte-identical to ../../reading/03_samcalc_v3_4.py, SHA-256 e60d221adf410dbbab6314b016bdea5b493f34b8f092b5727b561c5951cf2a52, imported version 3.4.0). See check.log. All distinct outputs of ternary increment walks through length 11 passed the interval identity and SAMcalc total comparison, including 131 at length 11. Both 128-site arithmetic words were zero, so the walk examples supply the nonzero tests. The illegal word 01 gives linear score 2 versus true count 1. This isolates the forced-tent hypothesis.

## THREE-8 · A pointwise law throughout the closed complex disk

Even when the input violates the walk condition, changing the phase cannot cancel out the scale of the substring response anywhere in the disk. For **any** finite binary word let m range over lengths of its maximal one runs. Write δ=|1−z|, B=1/δ (∞ at 1), and D=Σ m min(m,B). Then for |z|≤1,

    D/4096 ≤ |P(z)| ≤ 2D.

Here P uses the original substring definition. Each run contributes R_m=Σ_{j=0}^{m−1}(m−j)z^j. The triangle estimate and (1−z)R_m=Σ_{j=1}^m(1−z^j) give the upper bound. At z=1 the lower bound is immediate. For the remaining disk two projections suffice. First Re R_m≥m/2 by the boundary identity 2 Re R_m−m=|A_m|² and harmonic minimum principle. Second Re((1−z)R_m)≥½Σ_{j=1}^m |1−z^j|² by |z|≤1. Both are nonnegative for every run.

If mδ≤1/2, then |1−z^j|≤jδ implies Re R_m≥m²/4. If δ≥1/4 then Re R_m≥m/2≥m min(m,B)/8. Otherwise for mδ>1/2 and δ<1/4 put d=floor(1/(2δ)). We have d≤m and 1/4≤dδ≤1/2. Since Re A_d≥d/2 we get |1−z^d|≥1/8. For m<2d, every j from ceil(d/2) through d gives |1−z^j|≥jδ/2≥1/16. Thus Σ|1−z^j|²≥m/1024. For m≥2d, pair j and j+d for 1≤j≤m−d. The identity 1−z^(j+d)=(1−z^d)+z^d(1−z^j) shows that their absolute differences from 1 sum to at least 1/8. Squaring and counting each index at most twice gives Σ|1−z^j|²≥(m−d)/256≥m/512. In both cases Re((1−z)R_m)/δ≥mB/2048. Add the two nonnegative projections over runs. Their sum is bounded above by 2|P|, establishing the assertion.

## THREE-9 · One complex sample and the boundary

For either arithmetic orientation take **any** sequence |z_n|≤1 with |1−z_n|=n^{−a+o(1)}, a≥0 fixed. Then

    |P_n(z_n)| = n^{1+min(a,I)+o(1)}.

Indeed S₂ min(1,B/L)≤D≤min(S₂,nB). Apply THREE-8 and the supplied Theorem 4. For each a>0, a bound n^{1+o(1)} on any unbounded subsequence is equivalent to ordinary RH. This extends the cap response to complex phase measurements with no exceptional frequencies in the closed disk. The arithmetic upper estimate remains to be derived. Example P for 11101 is 4+2z+z². At −1 its value is 3, despite alternating signs. The result controls values only, with no assertion about stability of analytic continuation outside the disk.

## THREE-10 · The low moment range

For any binary word, normalized circular L¹ norm is comparable with Σ m log(1+m) by THREE-8 and integration of min(m,1/θ) over 0<θ≤π, since 2θ/π≤|1−exp(iθ)|≤θ. For fixed 0<p<1 the Lp quasi-norm is comparable with Σ m, using Re P≥Σ m/2 and integrability of θ^(−p). Constants may depend on p. Thus the arithmetic exponent is one throughout 0<p≤1 by supplied Theorem 4 at order one. These estimates explain why shifting p past one changes what exponent the observer reads.

## THREE-11 · How the roots approach one

Each long run leaves a measurable concentration of polynomial roots near 1. Write d=L−1. For d≥8 log W let R be the distance from 1 to the nearest complex zero of P. Then

    1/d ≤ R ≤ 128 log W/d.

More generally take a polynomial Q with nonnegative real coefficients, degree d≥1, both endpoint coefficients at least 1 and sum W. For Q the lower bound may be replaced by 1/(2d), by |Q(1+u)−W|≤W((1+|u|)^d−1). For P, consecutive coefficients a_j satisfy a_j/a_{j+1}≥1+1/d because each run contributing at j+1 adds one extra at j and contributes at most d at j+1. Thus P((1+1/d)z) has nonincreasing positive coefficients. Multiply by 1−z and compare the constant term with the sum of all other terms in modulus for |z|<1 to exclude roots.

For the upper bound the product formula gives a root of modulus ≤W^{1/d} by the product of roots, but that bound alone loses angular location. For substring P we also have a_0/a_d≤W. When d is small relative to log W a separate estimate is needed. The following precise **local** version applies to both P and Q whenever d≥8 log W. Put r=8 log W/d≤1. If R>16r, log(Q(1+u)/W) has an analytic branch f vanishing at zero on |u|≤16r. Its real part is ≤16dr. For k≥1 its Taylor coefficients satisfy |f_k|≤32dr/(16r)^k by integrating the nonnegative function 16dr−Re f on that circle (mean 16dr). Thus |f(r)+f(−r)|≤64dr/255. On the real segment the leading and constant coefficients yield

    f(r)+f(−r) ≥ d log(1+r)−2 log W ≥ (log 2−1/4)dr.

This exceeds 64dr/255. Hence R≤128 log W/d in this regime.

THREE-12. The small-degree exception matters. A word with M separated singleton runs and one doubleton has P=M+2+z, R=M+3. For legal examples starting at site one, a clipped final doubleton can be placed by using horizon 4k+2, earlier isolated odd hits through 4k−1, zero at 4k, then heights 1,2. In particular there is no absolute upper bound of order log W/d without a range restriction. For all words use min(1,R), setting R=∞ for constant or empty readings by convention.

## THREE-13 · A local counting theorem for positive polynomials

Let Q vary as in THREE-11, with d→∞, r>0 tending to zero and e=log W/(dr)→0. In the coordinate w=(z−1)/r the root counting measure divided by dr converges on bounded sets with limit-null boundary to length on the imaginary axis divided by 2π. In particular the number in |z−1|≤r is asymptotic to dr/π, with multiplicities. This holds around the positive real direction even though all coefficients may vary with d. Only the endpoint lower bounds, nonnegativity and total enter.

**Proof.** Use first z=exp(rw), w=x+iy. Write u=log|Q(exp(rw))|/(dr) and H=max(x,0). By the triangle inequality u≤H+e. On the entire real axis u≥H by the endpoint coefficients. The nonnegative deficit v=H+e−u tends to zero in local L¹. Here is an elementary quantitative argument. On any disk centered at a real point and contained in one closed half-plane x≥0 or x≤0, H is harmonic in the interior and the average deficit is at most e by the submean inequality for log modulus. Logarithmic singularities are locally integrable.

Fix A≥1 and 0<s<1. Inside |x|,|y|≤A+5, the region |x|≥s lies in two such disks centered at ±B with radius B, B=2(A+5)²/s, since x²+y²≤2B|x|. Its deficit integral is O_A(e/s²). For |x|≤s, |y|≤A, divide the y range into intervals of length s, extending the last interval as needed. For each interval J select a point in [2s,3s]×J with v at most the average there. The disk of radius 5s about that point covers [−s,s]×J. Its average deficit is at most the chosen deficit plus 5s by the submean inequality and the Lipschitz bound on H. Hence the integral on the strip is O_A(e/s²+s²), by disjointness of the selection rectangles. Take s=e^(1/4) to obtain O_A(√e). This establishes the convergence without any zero spacing hypothesis.

Distributionally Δ log|f| is 2π times the zero measure of a nonzero analytic function, by local factorization and Δ log|w|=2πδ₀. Thus testing against smooth compactly supported functions and integrating twice by parts gives convergence of the normalized zero measures to ΔH/(2π), precisely the stated line measure. Positivity allows smooth upper and lower approximation for bounded continuity sets. On every fixed disk exp(rw) is eventually injective and (exp(rw)−1)/r tends uniformly to w, with inverse log(1+rw)/r likewise. This transfers the assertion to the specified linear coordinate. □

## THREE-14 · Arithmetic consequences

Take either actual word, n→∞. Its polynomial has W≤n(n+1)/2 and L=n^{I+o(1)} by the supplied arithmetic growth result. Then

    min(1,R_n)=n^{−I+o(1)}.

For I>0 use THREE-11 on both sides, and for I=0 use just the lower bound. For fixed 0<a<I the count in |z−1|≤n^(−a) is asymptotic to (L−1)n^(−a)/π by THREE-13. For a>I it is eventually zero. At a=I the subpower factors matter. In particular RH is equivalent to the following exclusion for these finite substring polynomials. For every a>0 there are arbitrarily large n with no polynomial root within n^(−a) of 1. On RH exclusion holds eventually at each such a. Conversely if Θ>1/2 choose 0<a<2Θ−1 and the count diverges. The open step is establishing this shrinking-disk exclusion directly from the arithmetic. These roots belong to the observed words. Their relation to ordinary zeta uses the longest-run theorem, with no individual identification of roots.

## THREE-15 · The transition scale resolves a distribution of run sizes

There is more structure at the scale where the endpoint estimate stops deciding the local count. Take **any sequence of legal lowbit words** with n→∞ and L/log n→∞. Put b=log n, r=b/L. For each distinct run length m let C_m be its multiplicity. Define

    F_n(x) = max_m { log(C_m m²)/b + (m/L) max(0,x) }.

Take any subsequence with locally uniform limit F. Such further subsequences always exist since the functions are 1-Lipschitz with intercepts in [0,2]. For z=exp(rw), the polynomial zeros in the w-plane divided in mass by b converge locally to

    (1/(2π)) Σ_t (F'(t+)−F'(t−)) · vertical length on Re w=t,

where t ranges over slope jumps, including possibly zero. The jumps sum to one. Linear coordinates (z−1)/r give the same limit. Thus the location of the concentration can move **away from the axis** by an amount visible at this scale. The statement also applies whenever the limiting envelope is locally piecewise affine off a closed countable set with only countably many possible slopes.

**Real-axis calibration.** Every completed run has length 2^q−1 by the forced interval argument (both neighboring higher thresholds are misses). A final clipped run adds at most one extra length. Hence there are O(log n) different lengths. For real |x|≤A,

    log P(exp(rx))/b = F_n(x) + O_A(log(b+2)/b).

Indeed every run contributes at most m² exp(rm x_+). For the reverse bound take j among the first or last k=ceil(m/b) exponents of R_m according to the sign of x. Their coefficient sum is at least k²/2. Relative to the maximum exponential they lose a factor at most exp(Ark)≤exp(A(1+r)). Apply this to a maximizing length. Complex values have the corresponding upper bound by the triangle inequality.

**Why the slope set is discrete away from zero.** Pass to a further subsequence where the ratio of the largest completed length to L tends to λ∈[0,1] (zero if absent), and the ratio of the clipped length to L tends to μ (zero if absent). Every nonvanishing limiting length ratio belongs to {μ} ∪ {λ/2^j:j≥0}. For any differentiability point x>0 choose maximizing lines along that subsequence. Any limiting line supports F there, so its slope must equal F'(x). At x<0 the derivative vanishes. By monotonicity and density of differentiability points all one-sided derivatives lie in this closed set with 0 added. Where positive slopes are bounded below, only finitely many changes are possible. The zero-slope region is an initial interval. Consequently outside a closed countable set F is affine locally. Its second derivative measure is pure jump, with total one because F(x)≥x for x≥0 from the longest run and slopes are at most one.

**Complex passage.** Set u_n=log|P(exp(rw))|/b. In any vertical strip on which F is affine, u_n tends in local L¹ to F(Re w). Here are details since saturation at real points alone needs care in a narrow strip. On a bounded rectangle inside the strip use v_n=F(Re w)+ε_n−u_n≥0 with ε_n→0 chosen by the upper estimate. On disks centered on the real axis inside this rectangle the mean deficit tends to zero by the preceding calibration. Propagate up and down by a finite chain of overlapping disks. More explicitly, choose radius ρ with the 3ρ neighborhoods of the path inside the strip and rectangle. From vanishing integral on one ρ disk pick a point within ρ/4 of its center with vanishing deficit. The disk of radius 3ρ there contains the next ρ disk whose center is within ρ of the old center (enlarge the rectangle to allow 4ρ clearance). Its average deficit tends to zero by superharmonicity. A finite cover establishes the claim on compact subsets.

For clarity, one can finish without any estimate on the number of thin strips. By the standard compactness theorem for locally uniformly upper bounded subharmonic functions, any subsequence has a further subsequence converging in local L¹ or diverging locally uniformly to minus infinity. The latter is impossible at zero by real-axis calibration. Every limit equals F(Re w) almost everywhere by the open strips, whose complement has planar measure zero. This gives convergence for the full chosen subsequence. Taking the distributional Laplacian as in THREE-13 establishes the asserted measure. The imported compactness theorem can also be avoided by the strip estimate below.

**Elementary completion.** In a bounded x range, the exceptional set is covered by finitely many strips of arbitrarily small total width. For a single vertical line t and fixed small s use radius 5s disks as in THREE-13 with points chosen from [t+2s,t+3s]×J. The selection rectangles may meet other exceptional lines. To avoid that issue first enclose the only possible accumulation point (the end of the zero-slope interval) in a strip of width 2s and choose the rectangles on its left in the constant region. On the remaining compact set there are finitely many exceptional lines. For each use width tending to zero with selection rectangles in its adjacent affine region. The deficit integrated over each such strip has limsup O_A(s²) for its own half-width s, by the 1-Lipschitz bound and the same mean estimate. Work on a slightly larger compact rectangle throughout. Taking widths to zero establishes the required local L¹ convergence.

## THREE-16 · A family that shifts the line

Let L=2^q−1, start with a single full run of length L followed by a zero, then append L³ copies of 10. This is legal by using the initial tent and isolated unit heights on odd sites. Now n=L+1+2L³, P=R_L+L³, and F=max(1,2/3+x_+). All limiting mass in THREE-15 lies on Re w=1/3. For |z−1|≤(1/3−ε)log n/L, 0<ε<1/3, the bound |R_L|≤L² exp((1/3−ε)log n)=o(L³) rules out any root. Conversely every fixed neighborhood of w=1/3 has positive limiting mass. Thus R∼(log n)/(3L), establishing the logarithmic factor is needed even for legal words. For a single all-one full run with n=L the line instead lies at zero. These are model sequences, with no identification of a specific arithmetic limit profile.

## THREE-17 · A histogram from derivatives at one ninth root

**Keywords** Phase9, Euler derivatives, cyclotomic field, exact recovery, integer lifting

How much information can one phase retain? SAMcalc has an exact Phase9 representation with six rational coordinates. The effect of doubling is special. Only four independent directions occur in its primitive orbit. Integrality then allows recovery beyond the dimension of the linear inverse.

Consider any histogram c_q of runs with lengths 2^q−1, 1≤q≤k. These are all completed runs of a legal lowbit word. A final clipped run may be removed using its known suffix length (subtract its polynomial separately, even if full). Every histogram of nonnegative integers with Σ 2^q c_q≤n+1 is realizable. Place tiles of 2^q−1 ones followed by a zero in descending length order, discarding the last separator if necessary and padding with zeros. Each tile begins after a multiple of its size and a unit-slope tent realizes it.

Set ζ=exp(2πi/9), D=t d/dt. Observe the J≥1 exact values (D^j P)(ζ), 0≤j<J. Equivalently observe the same jet of A=(1−t)²P by the triangular product rule since ζ≠1. Write

    B(x)=Σ c_q(x^q−2^q),     A(t)=Σ c_q(t^(2^q)−2^q t+2^q−1).

The second identity follows from the triangular coefficients of each run. The first is a bijection from rational histograms of k slots onto polynomials of degree ≤k vanishing at 2. Let σ act on the ninth cyclotomic field by ζ↦ζ². Then

    (D^j A)(ζ) = B(2^j σ)ζ − [j=0] B(1).

Indeed σ^q ζ=ζ^(2^q). The orbit span has basis ζ,ζ²,ζ⁴,ζ⁸. Here ζ⁸=−ζ²−ζ⁵, and ζ⁷=−ζ−ζ⁴. Independence and exclusion of 1 follow from the cyclotomic polynomial X⁶+X³+1 (also irreducible by Eisenstein at 3 after shifting by one). Thus the minimal annihilator of ζ under σ is X⁴+X²+1. The j-th scaled annihilator is X⁴+4^j X²+16^j. They are pairwise coprime by distinct root moduli and have no real roots. Therefore two histograms have identical jets iff their difference polynomial B is divisible by

    G_J(x)=(x−1)(x−2) ∏_{j=0}^{J−1}(x⁴+4^j x²+16^j).

This establishes exact rational rank min(k,4J+1) by counting multiples of a monic polynomial of degree 4J+2. No assertion about approximate numeric phases is needed.

## THREE-18 · Integer lifting and sharp order of the number of derivatives

Let M=G_J(0)=2·16^{J(J−1)/2}. If n+1<M the jet uniquely determines the integer histogram. Indeed a nonzero difference divisible by the monic integer G_J has integer quotient by long division. Its first nonzero coefficient has magnitude at least M. The constant coefficients of either input lie in [−(n+1),0], and all others in [0,n+1]. This establishes uniqueness.

To decode, first determine B modulo G_J by the measured orbit coordinates and the values at 1,2. The representative of degree below deg G_J is unique by the preceding proof and has integral coefficients for valid data. Take the constant term modulo M in (−M,0], then each successive coefficient in [0,M). At position i add an integer multiple of x^i G_J to realize the selected representative without changing earlier positions. Stop at floor(log₂(n+1)). Induction comparing to the actual B establishes this recovers all counts. This is exact integer recovery. The cost in bits of a derivative grows with its order.

Conversely split the nonconstant coefficients of G_J into positive and negative parts. Their two histograms have difference polynomial G_J since G_J(2)=0. Each costs at most

    G_J(−2) = 6 M ∏_{j<J}(1+4/4^j+16/16^j) = O(M),

because the coefficients alternate and the product converges as J grows. They are realizable at the same horizon by padding. Consequently the worst-case minimal number J of exact jet entries to determine all such histograms at horizon n is sqrt(log₂ n/2)+O(1), even allowing nonlinear decoding. For J=1 the two lists in increasing q are (0,3,0,3,0,1) and (3,0,3,0,3,0), costing 124 and 126. The first phase alone agrees despite different longest runs. The next derivative separates them. Clipping can be handled by supplying the final suffix as side data. The lower examples can be padded to end in zero, so this extra datum does not change the order.

## THREE-19 and THREE-20 · Demonstration

Run python3 -B phase.py and compare phase.log. SAMcalc Phase9.root and balanced_polynomial implement the cyclotomic and polynomial arithmetic. The additional rational elimination solves the simultaneous residue system, an operation absent as a single Phase9 jet inverse in the staged menu. The sparse formula is checked against direct dense polynomial differentiation for the J=1 collision and the first two recovery cases. Jet collisions at J=1 through 6 all separate at J+1. Six recoveries use 2,3,4,6,7,9 entries. The 120-slot case covers horizon 3172995860905928212738120079378887049 in compressed form. No word of that length was materialized. The first test harness (phase_initial.py, phase_initial.log) compared a four-slot input ending in zeros to the three slots permitted by n=9 and raised AssertionError. The corrected comparison uses the horizon length. The decoder was unchanged.

This recovery retains the polynomial, longest run and W needed for THREE-14. It discards run order. Obtaining exact derivatives still requires access to the source or its aggregate. The theorem counts observations, with no claim of reduced source evaluation time.

## THREE-21 · Exact first collision for every jet length

The asymptotic integer threshold admits an exact answer. Define ||H||_* = Σ |H_i|2^i for ascending coefficients. For J≥1 put

    T_J = ½ ||G_J||_*                   if J=1,
          ½ ||(x+2)G_J||_*             if J≥2.

Then the full-run histogram is uniquely recoverable for every word of horizon n exactly when n+1<T_J. The first three T_J are 126, 4032, 1256448. The domain here includes full runs ending exactly at the last site and has no extra observations. For words required to end in zero, replace n+1 by n.

**Proof.** Every nonzero jet difference B=G_J H has integral H. Since B(2)=0, its positive and negative weighted coefficient masses including the constant are equal. Removing the constant leaves the larger of the two tile costs equal to ||B||_*/2. By the packing construction this cost is achievable, and any common extra counts can only increase it. It remains to minimize the weighted norm.

Write M=G_J(0). The alternating coefficients imply ||G_J||_*=G_J(−2). If H(−2)≠0 then ||G_J H||_*≥G_J(−2) by integer evaluation. For J≥2 this latter value is at least 378M. For H(−2)=0 write H=(x+2)K. We use the Mahler measure of a polynomial, defined by its absolute leading coefficient times the product of max(1,|root|) over all roots. It is multiplicative and bounded by the coefficient 1-norm by Jensen's circle formula. For G_J(2x) the measure is 32M. Indeed (2x−1)(2x−2) contributes 4, the j=0 factor contributes 16 and j≥1 contributes 16^j. Thus the measure of (2x+2)G_J(2x) is 64M. For J=1 a competitor with norm at most 126M must have K constant because deg K≥1 forces measure of K(2x) at least 2. The constant choice already costs 192M in norm, establishing J=1.

For J≥2 the candidate P_*=(x+2)G_J has norm below 332M as shown below. Therefore the measure of K(2x) is <332/64. In particular deg K≤2, and the coefficients k_i of K satisfy |2^i k_i|≤binom(deg K,i)·332/64 by elementary symmetric functions. This gives |k₀|≤5, |k₁|≤5, |k₂|≤1. Up to global sign there are 181 nonzero choices with positive leading coefficient.

Here are exact finite bounds establishing the minimization (sharp.py, sharp.log). At J=2,3,4 the norms for K=1 divided by M are 252, 306.75, 323.73046875. The least other norms before division by M are 8320, 2795520, 12165414912. Reproduction uses the following loop, over a superset of allowable coefficients.

    for a in −5..5, b in −5..5, c in −1..1:
        skip if the last nonzero entry of (a,b,c) is negative or absent
        compute sum_i 2^i |a p_i + b p_{i−1} + c p_{i−2}|
        where p_i are coefficients of (x+2)G_J, zero outside support

For J>4 the additional factors normalized to constant one have product U with nonnegative coefficients and ||U||_*≤48/47. Indeed each contributes 1+t+t²≤1/(1−t) with t=4/4^j, and Σ_{j≥4}t=1/48. Thus multiplication by U changes each normalized norm by a factor in [46/47,48/47] by the triangle inequality applied to U−1. At J=4 even the inflated candidate stays below 332M and below the deflated runner-up. This establishes all remaining cases. □

## THREE-22 · Listing the entire fiber

Given a valid jet and a finite horizon the polynomial remainder method also lists all possible histograms. Branch over the possible residue lifts in THREE-18. The constant is minus total tile cost S. The unit coordinate of A(ζ) in the power basis gives the number of ones A₀=−B(1), hence A₀≤S≤min(n+1,2A₀). For each such S consistent modulo M, consume costs 2^q c_q in increasing q, always taking all nonnegative representatives consistent modulo M within the remaining budget. Enforce the degree bound, remaining cost zero and the measured number of ones. Each branch preserves all residues. Each actual histogram follows one branch and its coefficients determine that branch uniquely. At N=n+1≤T_J only slots with 2^q≤166 can branch after the constant choice, since T_J≤166M. This bounds ambiguous branching independently of n for that range.

Run python3 -B exact.py. In exact.log the three examples have exactly one candidate at N=T_J−1 and two at N=T_J. The smaller costs are 124,3968,1240064 respectively. These are sharper collisions than the generic G_J construction for J≥2. The latter remains a valid asymptotic witness.

## THREE-23 · Which derivatives to buy

Instead of a consecutive jet choose any finite set S of nonnegative orders. Each question returns D^j A(ζ) exactly, with A=(1−t)²P. For nonconsecutive orders this definition matters. The kernel and exact first collision become

    G_S=(x−2)(x−1)^[0∈S] ∏_{j∈S}(x⁴+4^j x²+16^j),
    T(S)=½ ||G_S(x)(x+2)^[1∈S]||_* .

The bracket is a truth indicator. The divisibility proof of THREE-17 uses the scalar coordinate only when order zero is queried. The factor x−2 is automatic. The packing and integer arguments are unchanged. In particular a single order j≥2 already gives T=2(16^j+4^j+1). Higher order entails larger exact operands.

Here are the full minimization details. Normalize by M=|G_S(0)|. Evaluation at −2 handles multipliers not vanishing there. The norm of the candidate is below 332M with 0 present and below 6M otherwise, by the finite checks below. For multipliers (x+2)K, the Mahler measure of (2x+2)G_S(2x) is 64M with 0 present and 2M otherwise. Hence every possible minimizer in this class again has K among the 181 choices of THREE-21. Check all 32 subsets of {0,1,2,3,4}. Write g=G_S, p=(x+2)g, w the proposed witness. Put T=192/191. In subsets.py the exact checks are

    T ||w||_* < (332 if 0∈S else 6) M,
    ||g||_* > T ||w||_* if 1∈S,
    (2−T) min_K ||p K||_* > T ||w||_*,

where the last minimum excludes K=1 only when 1∈S. The loop and output are in subsets.py and subsets.log. For arbitrary extra orders j≥5 the normalized tail has norm ≤T because Σ_{j≥5}4/4^j=1/192. The same two-sided multiplication estimate as in THREE-21 applies. The alternating g has normalized norm nondecreasing under these extra factors, so the second check persists. This establishes the formula. The script also compares sparse jets through order five for the two sides of each witness, seeing equality precisely on the selected subset.

## THREE-24 · Adaptation cannot buy additional guaranteed range

Consider a specified experiment. A question of order j costs j+1 units, with no faults. Cost here counts derivative order plus one and is independent of runtime or bits. Seek the entire histogram for every input of budget N=n+1. With total question budget B≥4 the best guaranteed range, even adaptively, is exactly

    N < 126(16^(B−2)+4^(B−2)+1).

A fixed pair {0,B−2} achieves it by THREE-23. For B=1,2,3 the first failures are respectively 126,126,4032. These follow by inclusion of available sets, since after the first distinct question at those budgets there is at most one further distinct affordable order. Repetition gives no extra information.

**Constructing the adversary.** Take N equal to the displayed threshold, a=16^(B−2). Write p for the odd-index histogram of absolute coefficients of G_{0,B−2} at odd q. It costs N, and collides with the positive nonconstant half on this pair. The three counts at q=1,3,5 are each ≥3a. We will change p without changing its order-zero reply, so as to hide a collision for every strategy using only orders through B−3.

Call S cheap if all j≤B−3 and Σ_{j∈S}(j+1)≤B. Orient G_S to have positive constant. It alternates, so it suffices to have at each odd q a count at least

    d_q = max_{cheap S} |[x^q]G_S|.

Then adding the nonconstant coefficients of the oriented G_S produces a different nonnegative histogram of smaller cost with every selected reply unchanged. The same starting histogram works for all cheap S. The bounds we need are

    d₁,d₃,d₅ ≤ a,     T = Σ_{odd q≥7} 2^q d_q ≤ 35a.

**Proof of the bounds.** For k=|S| remove 16^{Σ j} from the product. The remaining factors have absolute coefficients 1,4^(−j),16^(−j) in degrees 0,2,4, decreasing coefficientwise with j. They are therefore bounded coefficientwise by the first available k factors with the same presence of zero. For j≥1 their total product evaluated at x=1 is at most 3/2 by Σ4^(−j)=1/3. Evaluated at x=2 it is at most 3·(3/2)=4.5 by separating j=1. For S containing zero the absolute odd part before the positive-order factors is 3x+3x³+3x⁵ of weight 126. Without zero it is x of weight 2.

For S containing zero and k≥2 the scale is at most a/16 (use j≤B−3 for k=2, Σj≤B−k otherwise), so each low coefficient is at most 9·1.5 a/16. For S without zero and k≥2 the scale is at most a. The normalized odd coefficients are at most one since the first is one and the others sum to at most 1/2. Singletons and the empty set meet the bounds directly.

For the high tail add the following bounds for the separate families. In each family at fixed k the preceding coefficientwise domination bounds the coordinatewise maximum, so no count of subsets is needed.

* With zero and k=2 the high cost is at most 384·4^(B−3)+1920 by direct expansion. For B≥5 this is ≤1.969a.
* With zero and k=3 subtract at least 126 from the normalized total of at most 567 to remove the first three odd positions. This gives 441a/16. For k≥4 the sum is at most 567a/240 by geometric summation.
* Without zero and k=2 the normalized high cost is at most 2(4.5−2)=5 since the first two terms of the dominating product at x=2 contribute at least two. In fact the odd part x multiplies the factors at j=1,2. The first **three** terms of that product contribute at least three (constant, quadratic and quartic from j=1). Including the j=2 cross terms these first three contribute 1+1.25+1.3125=3.5625. Hence the high cost is at most 2a. For k≥3 it is at most 9a/15.
* Singletons contribute zero to the high tail. At B=4 only {0,1} can contribute and gives T=3456=13.5a.

For B≥5 these bounds sum to less than 35a.

**Changing the histogram.** Move d_q tiles for each odd q≥7 from r=q mod 6 to q. This increases cost by D=Σ d_q(2^q−2^r), divisible by 126, with D≤T. Set h=D/21. Additionally remove h tiles at each of 1,3,5 and add h at each of 2,4. This saves 22h so final cost is N−h. At each low odd index the total removed is ≤T/128+T/21<2a, enough to leave at least d_q. The new histogram u thus dominates every required negative half.

The number of tiles falls by h and cost falls by h, preserving the number of ones. The order-zero orbit sum Σ c_q ζ^(2^q) changes by −hζ since the three odd orbit vectors sum to zero and the two at 2,4 sum to −ζ. This cancels the change in the linear term −Sζ for tile cost S. Thus p and u return the same order-zero value.

**Decision argument.** A strategy starting at B−1 has no further budget and already fails by the singleton threshold in THREE-23. Starting at B−2 permits at most order zero, so the p collision applies. Starting strictly between 0 and B−2 leaves only cheap orders and the transcript on u has a second compatible input by construction. If starting at zero, p and u agree. A subsequent B−2 question forces the pair collision, and any other distinct choice or stopping keeps the transcript cheap. The adversary therefore covers all strategies. Padding preserves the obstruction at every larger N. This establishes the claim.

## THREE-25 · A replayable optimal strategy on the witness table

Run python3 -B adaptive.py. For each B from 4 to 12 this builds p,u, their needed rivals and the singleton collision, using exact Phase9 coordinates as reply labels. The finite witness set already forces cost above B. The fixed pair for B+1 suffices by THREE-24 and is present among the columns. SAMcalc ObservationPlan.strategy found exactly B+1 in each case (adaptive.log). For B=6, N=8388576, there are 16 distinct inputs and the optimum is seven. The serialized policy jet_strategy.json is the B=6 example. The script verifies the loaded graph and follows each truthful source path. This is a restricted table witnessing the lower bound. The full-domain guarantee comes from the proof.

## THREE-26 · Resolution of the longest-run exponent

An exact histogram is more than the RH test requires. What can be missed if the only target is the longest run? Use the THREE-24 oracle model on completed tiles. Write B(n)/log₂ n→b≥0, where B(n) is a nonnegative integer cost budget. Then the optimal worst possible unresolved exponent gap for log_n(max(1,L)) tends to

    α = max(0,1−4b).

Here the gap is the largest diameter of the answer set of a deterministic adaptive observer on length n, with zero padding permitted. Below we establish the limit also for words with an extra supplied suffix by using a common final zero in the lower examples. Even requiring asymptotic run moment laws at every prefix does not remove this obstruction to **eventually correct one-horizon estimation**, as THREE-27 shows.

For the upper estimate ask just order j=B−1 once B≥2. If two histograms differ, their difference polynomial B_diff is divisible by (x−2)(x⁴+4^j x²+16^j) of degree five. Suppose the largest differing slot is q. The quotient in B_diff(2x) has leading coefficient at least 2^{q−5} in modulus by integrality. The divisor evaluated at 2x has Mahler measure 2·16^j. The weighted norm of B_diff is ≤2(n+1) since its positive and negative weighted masses are each bounded by the larger tile cost. Therefore

    q ≤ log₂(n+1)+5−4j.

All larger slots agree. If the largest run differs it can thus have exponent at most α+o(1). For b=0 the trivial upper bound one suffices. Removing a common suffix or restoring it cannot increase the gap. On the actual arithmetic source this gives an exact phase observation sufficient to recover the exponent clipped from below at α, up to o(1). For example take the maximum of α and the exponent of the shortest compatible longest run. At b≥1/4 this converges to I, using the supplied longest-run theorem. The input to this statement includes any needed suffix information. It counts exact derivative orders only.

**The invisible counts.** For a set S put U(x)=∏_{j∈S}(x⁴+4^j x²+16^j), u=U(0), and use x^q as a histogram slot. For q≥3, a low list and a high list are

    (2^{q−1}−1)x² U,                  ((2^{q−1}−2)x + x^q) U.

They have the same value at 1 and 2, and their difference is divisible by U. Thus they agree on every question in S by THREE-23. Their common tile cost is at most 2^{q+1} U(2). They have nonnegative integer coefficients. The high list supplies u slots at q, the low list stops at 2+4|S|. For example S={1}, q=5 gives U=16+4x²+x⁴, so 15x²U and (14x+x⁵)U agree on order one.

**Uniformity over adaptive choices.** A set with total price ≤B has cardinality ≤√(2B), so there are at most (B+2)^{1+√(2B)} affordable sets. Uniformly U(2)/u is bounded by 21·3·(3/2), using the product estimates in THREE-24, and u≤2^{4B}. Suppose α>0. Take m=floor(log₂ n) and q=min(m−floor(m^0.8),m−4B−floor(m^0.8)). Superpose one low list per affordable S. All together cost at most 2^{m−m^0.8+O(√m log m)} times a constant, which fits with a final zero. The low answer has longest length n^{o(1)}. Follow its adaptive transcript and replace the low list of the actual queried set by its high list. Replies do not change even adaptively, and the high list has a run of length 2^q−1=n^{α+o(1)}. Pack as before and pad. This establishes the matching diameter lower bound. For α=0 no lower construction is required.

## THREE-27 · Two infinite walks defeat the same sparse observer

There is a stronger order-of-quantifiers statement. For any deterministic family as above with b<1/4 there are two **single infinite** legal walks whose replies at arbitrarily large common horizons coincide. They have, respectively, exponents β=0 and β=α=1−4b in

    L_n=n^{β+o(1)},     S_p(n)=n^{1+(p−1)β+o(1)} for every fixed p≥1

through **all** prefixes, not just those horizons. This concerns separate observation at each requested horizon, without side information from earlier horizons. The walks are mathematical controls for the information carried by the growth laws. They are not asserted to come from base-54 arithmetic.

**Stage construction.** Start with identical prefixes of repeated 10 of sufficiently large power-of-two length P so floor(α log₂ P)≥3. Suppose the two prefixes end at P a power of two, with terminal zeros. Choose the next horizon N=2^m so large that log P=o(m) over the stages, for example m=(log₂ P)³ once sufficiently large, increasing it further if necessary. Let B=B(N) and

    t = floor min(m−m^0.8, (m−4B−m^0.8)/α).

Then t=m−o(m), and t>log₂ P. From P up to 2^t, fill the low word with 10 tiles. Prescribe for the high word each dyadic shell of sites 2^l+1 through 2^{l+1}, log₂ P≤l<t, entirely tiled at slot q=floor(αl). Start with sufficiently large identical prefixes so q≥3. These are aligned. Let d_q be the total prescribed multiplicity at q, so Σ d_q 2^q≤2^t.

For each affordable S include ceil(d_q/u) copies of the low list of THREE-26 for each occupied q. Its high replacement has enough tiles to supply the prescribed part. For each S, total cost of its lists is at most

    189 Σ_{occupied q} 2^q(d_q+u) = O(2^t + 2^{αt+4B}).

After summing over all S this is o(N), since the number of sets is at most exp(O(√m log m)). Use as baseline inventory all these low lists, plus both old prefixes as tile inventories, and enough singleton tiles to fill to N. The cost left for singletons is even since every tile has even cost and prefixes use only complete tiles. The low word uses its own old prefix first and places the old high copy late. This baseline is fixed before observing S.

Follow the low transcript. Switch just the actual S lists to high, preserving every reply, and place the high word's own old prefix first, then its prescribed tiles. The old low prefix replaces the late copy. Equal tile costs ensure the same number of filling singletons. To see alignment explicitly, on either word put singleton tiles from 2^t through the boundary N/2 (sites 2^t+1 to N/2). From there place all remaining nonsingleton tiles in decreasing sizes, then remaining singletons. The low prefix section already used 2^t−P sites in singletons. Both have enough because all listed costs plus both previous prefixes are o(N). Every remaining size is a power of two at most N/2, so the late packing is aligned. The order of the copied prefix tiles can change since only the histogram enters. Both words end at zero. This completes the induction.

**All-prefix estimates.** Up to 2^t each completed high shell of length 2^l contributes 2^{l−q}(2^q−1)^p comparable with 2^{l(1+(p−1)α)} for fixed p, with largest length comparable to 2^{αl}. The low shells give linear moments. During a partial shell the preceding shell supplies the lower estimates. At a stage boundary the preceding stage already supplies those exponents at P, as follows. For the whole range 2^t to N use monotonicity from the last prescribed shell at 2^t=N^{1−o(1)}. The largest late tile on the low side has size at most max(P,2^{2+4√(2B)})=N^{o(1)}. On the high side it is at most max(P,2^{αt+4√(2B)+2})≤N^{α+o(1)}. The upper bounds now follow from S_p≤nL^{p−1} and the same maxima, including during clipping. Initial finitely many sites have no effect. Unit-slope tents on the aligned tiles give actual walks. This establishes the all-prefix assertion.

## THREE-28 · A bounded substitute for arbitrarily high runs

For the same U,u and any q≥12 let t=2^q. Form

    B(x)=U(x) [ x^q + t x³ − (8t−1)x + 7t−2 ].

The bracket vanishes at 1 and 2. Thus the positive and negative nonconstant halves agree on S. The high positive half supplies at least u tiles at q. The negative half uses **only slots 1,3,5,7,9**, regardless of the selected orders. Indeed write U/u=Σ a_l x^{2l}. In every product term of degree index l≥5 some j≥2 is used, since j=0,1 together supply at most four. Lower its multiplicity by one. Summing over choices gives a_l≤(Σ_{j≥2}4^{−j})a_{l−1}=a_{l−1}/12, since for each fixed j this lowering is injective. Hence t a_{l−1}≥(8t−1)a_l there. The negative half has tile cost ≤16t U(2)≤1512tu. The positive half costs less by (7t−2)u. Unused sites are zeros.

THREE-29. The exact Phase9 test in packets.py and packets.log covers every nonempty subset of orders 0 through 7, q=13+max S. It compares the selected replies and checks the support, multiplicity, cost difference and a relaxed cost bound 2048tu. All 255 cases passed.

## THREE-30 · Retaining the small-energy and variation constraints

The two infinite walks of THREE-27 can additionally satisfy these conditions, using the nonnegative integer heights that generate the bits.

* On the low walk, Σ_{i≤n} y_i²<n/128 at **every** n≥1 and max height O(log n). Its total variation through n is O(log² n).
* On the high walk total variation through n is O(n^α), and Σ_{i≤n} y_i=n^{1+α+o(1)}.
* Every fixed dyadic threshold has positive lower hit density on both walks. The two exponents and indistinguishable horizons remain as in THREE-27.

Here are construction details. Use lengths P,N as before with m≥P². Start with a sufficiently large identical zero prefix. Zero padding anywhere at aligned boundaries is now allowed. On each shell from 2^l to 2^{l+1} within the stage, place on both walks a common collection starting at the midpoint boundary. For 1≤v≤floor(log₂ l) use a block of length 2^{l−4v−16} at tile slot v, ordered by decreasing v. For large l these lengths are divisible by their tile sizes and their sum is less than a quarter-shell. Only on the high walk, for l<t, use the first half-shell at slot q=min(l−1,floor(αl)). Choose initial P so q≥12 and the divisibility requirements hold. Let d_q count these required high tiles. The remaining early positions outside the common collection are zero on the low walk.

Use the substitution of THREE-28 in THREE-27 with the same rounding up of d_q/u. The cost estimate now uses 1512 in place of 189 and remains o(N). Include both old inventories as before. The low candidate places the added low lists and copied old high runs after the 7N/8 boundary ordered by decreasing tile size. Pad the end with zeros. The actual adaptive transcript determines the high substitution. On the high walk put its required tiles in the early half-shells and all remaining list tiles and copied old low runs after 7N/8. The common collections are left in place. Both added costs fit, and any difference in total tile cost is absorbed by zeros. Copies here refer to run counts only. The common collection on the last shell begins at 3N/4 and ends before 7N/8. All placements are aligned. Separate terminal zeros keep runs distinct. The unchanged initial histories plus exchanged copies ensure equality of the selected observations, since zero padding contributes no polynomial terms.

**Height lift.** On a block of repeated slot v tiles starting at boundary a and ending at b, use y_i=min(i−a,b−i,2^{v−1}) on [a,b]. Every interior nonmultiple of 2^v hits since its lowbit divides both distances and is at most the plateau height. Multiples miss. This realizes the tiles with total variation exactly 2^v for the whole block, independent of the repetition count. Put zero height in gaps. Each common collection costs at most 2l in variation and less than 2^{l−16} in squared energy, by summing the geometric series in 2^{−2v}. Each fixed v thus supplies block centers at density bounded below through every sufficiently large prefix, using the previous full shell. The common slot one alone gives linearly many hits.

On the low side late blocks, grouped once per slot, have largest tile ≤max(P,512)≤m for sufficiently large stages. Their added variation is ≤2m. Their squared energy is o(N) since their length is at most O(P)+N·2^{−m^0.8+O(√m log m)} and heights are at most m. Choose each stage large enough that late energy ≤N/4096. At any prefix n the accumulated late energy is ≤(16/7)n/4096 since those endpoints N≤8n/7 grow at least geometrically by factor two. The cumulative common energy is ≤2n/65536. This gives the strict bound claimed even at intermediate prefixes. Summed variation is O(log² n).

On the high side the early blocks have variation bounded by a geometric sum of 2^{αl}. Late blocks have largest size at most max(P,2^{αt+O(√m)}), hence O(N^α) by t≤m−m^0.8. Geometric grouping controls their variation as well. The area bound follows from the prescribed plateaus, each half-shell contributing order 2^{l(1+α)}, and the upper bound n times maximum height. The same prefix argument as THREE-27 gives the run moments. The low word has logarithmic maximum length and a linear number of hits. This shows precisely which additional estimates still allow the hidden exponent in this observation model.

## THREE-42 · Certified sign change on a small circle

A disk centered at s₀=1/4+7.06736i with radius 1/10000 gives phase 1/2, so continuation of the digit-jump F returns its negative. Moving the center up by .001 gives phase zero. The supplied first ordinate informed the test location. The certificate uses the analytic transfer of THREE-31 and independent SAMcalc eta evaluations. No zero count was supplied to the calculation.

Only scales m=1 through 4 can contribute. Put f_m(s)=η(ms)=(1−2^{1−ms})ζ(ms). At m=2 the prefactor is nonzero throughout either disk. For the other m exclusion of eta zeros suffices. The script certify.py computes the Euler-transformed alternating series and its derivative in s with 112-trit TernaryBall and GaussianBall arithmetic. Specifically the first 160 terms are

    Σ_{k=0}^{159} 2^{−k−1} Σ_{j=0}^k (−1)^j binom(k,j) (j+1)^(−ms).

For u=ms, Re u>0, insert the Laplace integral of (j+1)^(−u). The geometric sum in (1−exp(−x))/2 gives eta, and the tail is bounded by 2^(−160) Γ(Re u)/|Γ(u)|. For a=Re u, b=Im u the Euler gamma product gives the ratio as ∏_{j≥0} sqrt(1+b²/(a+j)²). Bounding the decreasing log sum after j=0 by the integral from zero to infinity yields ≤sqrt(1+b²/a²) exp(π|b|/2), using ∫₀^∞ log(1+b²/x²)dx=π|b|. On the circle of radius R=.15 in s around each center we have |b|≤32.6, |b|/a≤81.5. Thus the tail is <10^(−22). Cauchy's estimate bounds its derivative at the center by 10^(−22)/R.

Abel summation of the alternating series gives |η(u)|≤|u|/Re u<90 on that circle. Hence on radius r=.0001 the error after the calculated linear part is ≤90r²/[R(R−r)]+10^(−20). The script compares this plus the smaller of the two terms with the larger using outward rational norm bounds. In the first disk the m=2 constant is below .000009681 and the linear magnitude exceeds .0003765. All other comparisons favor the constant, including m=2 on the displaced disk. Rouché's theorem gives the count vectors (0,1,0,0) and (0,0,0,0). Multiply by φ(m)/m for the stated phases. The exact inequalities are in certify.log. This measures the continuation via its factorization.

## THREE-43 · A finite graph of coefficients reads meromorphic functions

How can the source itself be used without providing a continuation formula at query time? Let f be meromorphic on a neighborhood of the closed unit disk and regular at zero. Its Taylor coefficients through k define the lower triangular convolution T. Equip pairs (Q,P) of polynomials of degree ≤k with the Euclidean norm of their combined coefficient vectors. Use the graph P=TQ, equivalently P is Qf truncated through degree k. Allow observed coefficients with convolution operator error ε_k→0. For an interior argument w minimize the pair norm subject to Q(w)=1 and call the minimum M_k(w). This is an ordinary positive quadratic minimization.

Let B cancel all poles including multiplicities on the closed disk, with no other roots, and A=Bf. These two analytic functions have no common zero on the disk. They are only used in the proof. At any fixed |w|≤r<1 each observed graph pair satisfies

    |A(w)Q(w)−B(w)P(w)| ≤ C_r (|w|^{k+1}+ε_k) ||(Q,P)||.

Indeed the low coefficients of AQ−BP have norm ≤||B||_∞ ε_k ||Q||. The whole Hardy coefficient norm is bounded by the suprema of A,B times the pair norm by circle integration. Cauchy–Schwarz on the remaining series gives the displayed estimate. No separation of poles is required. Away from the poles the minimum is locally bounded by using Q=B/B(w), since the exact product is A/B(w). Hence the minimizing P(w) tends to f(w) at that rate on compact sets avoiding poles.

For a simple pole a, locally

    M_k(w) ≍ 1/(|w−a|+|a|^k)

when ε_k=O(|a|^k). For the lower bound evaluate the residual at a, then use |Q(w)−Q(a)|≤C_r |w−a| ||Q|| by the coefficient derivative estimate. For the upper bound use B/B(w) or the normalized polynomial B(z)/(z−a). The latter product before truncation has one simple pole at a, so the coefficient norm through k is O(|a|^(−k)) by geometric summation. This establishes the claim even when other poles have multiplicities.

**Projective version.** Evaluate an orthonormal basis of the observed graph at w. Call the resulting two-row matrix V with Q first and P second. Put K=VV*, independent of basis. Then M_k=1/sqrt(K₁₁), and the minimizing P(w) equals K₂₁/K₁₁ by least squares. Throughout compact subdisks K/trace K converges to the orthogonal projection onto the complex line through (B(w),A(w)), uniformly including poles, with error O_r(|w|^{k+1}+ε_k). Indeed the norm of V is uniformly bounded by coefficient evaluation. It is also bounded below by evaluating the graph pair with Q=B, whose second coordinate converges to A(w) uniformly, and using the positive minimum of |A|+|B|. The residual inequality bounds the norm of V projected onto the perpendicular line by O_r(|w|^{k+1}+ε_k). In these two orthogonal coordinates the normalized transverse diagonal is quadratic in that error and the cross terms are at most linear. This establishes convergence without selecting a rational denominator or discarding a neighborhood of a pole.

## THREE-44 · From finitely many jump bits to exact returning phases

Fix any contour in a compact subset of Re s>γ, with 0≤γ<1. Take Y′ from THREE-31. For branch recovery keep the contour in the upper half-plane and avoid poles on it. The first N bits may contain N^{γ+o(1)} arbitrary flips, whose positions may change with N. The following estimates give eventual exact rational phase recovery. No zeta values or candidate ordinates are needed by the coefficient observer.

Choose δ strictly between zero and the leftmost contour real part and below 1. Take center c=σ+iT for a fixed real T and radius R=σ−δ, with σ large enough that the contour lies inside. Use z=(c−s)/R and f(z)=Y′(c−Rz). Choose 0<ε<1 sufficiently small. Set λ=(1−ε)σ and k=floor(λ log N). For 0≤j≤k feed the graph

    c_j = −Σ_{2≤n≤N} observed_y_n log n · n^(−c) (R log n)^j/j!.

The convolution operator error is bounded by the sum of coefficient errors. For the last coefficient alone each flip has magnitude bounded by log N · (R/σ)^k, by comparison to the exponential series.

**Correction to the attempted flip estimate (THREE-45).** One flip at n=2 changes the zeroth coefficient by a fixed nonzero amount. Thus decay for the entire list cannot be inferred from the last coefficient. Instead leave arbitrary early damage in place as an entire function and remove it by contour integration. Let Δ_N(s) be minus the sum of the changed terms (observed minus true bit) times log n · n^(−s). It is entire and has sup norm N^{γ+o(1)} or smaller on Re s≥δ. Apply THREE-43 with coefficients N^(−γ)c_j, approximating

    f_N(z)=N^(−γ)(Y′+Δ_N)(c−Rz).

The true denominator B for Y′ is fixed and A_N=B f_N is uniformly bounded on the disk by N^{o(1)}. The comparison argument away from poles in THREE-43 uses only these bounds and the fixed nonzero |B| there. Its constants thus grow at most subpolynomially. In particular this application needs no lower bound on the pole residues of f_N.

The sole Taylor coefficient error is now the omitted true tail. For σ large R>λ. On n>N the positive terms (R log n)^j/j! increase through k. The function x^(−σ)(log x)^{k+1} is decreasing past N for large N and σ−1>λ. Integral comparison, setting x=N exp u and bounding (1+u/log N)^{k+1}≤exp((k+1)u/log N), gives a total unscaled error

    ≤ N^{1−σ+λ(1+log(R/λ))+o(1)}.

Here we used k!≥(k/e)^k. For fixed ε this exponent tends to minus infinity as σ→∞ since (1−ε)(1−log(1−ε))<1. Choose σ so this tail is smaller than N^(−3) and smaller than any desired fixed power below. This includes the factor k+1 for the number of coefficients.

For a target contour with minimum real part β₀>γ and any tolerance η>0 choose the constants so that, after rescaling P(w) by N^γ, the uniform estimate there is

    estimated value = Y′(s)+Δ_N(s)+O(N^{γ−β₀+η}).

Indeed λ log(|c−s|/R)→−(1−ε)(Re s−δ) uniformly on the contour as σ grows. In this step choose δ small. The initial last-coefficient attempt used δ above γ. The entire-function bound works for any δ>0. Take 0<δ<min(β₀,η/4), ε sufficiently small, then σ large with the tail bound above. This completes the correction to the parameter choice. For arbitrary additional coefficient rounding, error ≤N^(−3−β₀) per scaled coefficient is sufficient with the same choices.

Integrate this estimate in s around a fixed piecewise smooth upper contour and divide by 2πi. The Δ_N term vanishes exactly. For a finite implementation, summing left endpoint values times complex chord increments on arcs of length ≤N^(−3) adds o(1) for the exact function plus Δ_N, since the latter derivative is O(N^{γ+o(1)}) and γ<1. The uniform value error costs only that error times contour length. For η<β₀−γ the result tends to the exact sum of residues. Multiplying by ∏_{p<1/β₀}p and rounding the real part eventually yields the exact integer by THREE-32. Thus the phase is recovered eventually from prefixes alone, with no assertion of a numerical cutoff for eventual correctness.

On a fixed contour contained strictly in Re s>1/2 there are no scaled nonreal terms other than m=1. Hence the **integer before reduction modulo one** counts the ordinary zeros directly. This tolerates up to N^{1/2+o(1)} arbitrary errors at each prefix. This conclusion is local to each fixed contour. Exhaustion of all such contours with no zeros is still the open RH condition.

## THREE-46 · Empirical graph measurements

graph.py implements the convolution graph by floating-point QR (an independent numerical instrument, no native operation for this full projection scan). For the model f=1/(z−.7), M_k(.7)·.7^k is 1.612825, 1.612815, 1.612815, 1.612815 at k=4,8,16,32. SAMcalc sieve_primes generates the full prime-power mask through 2^22 for the arithmetic example. Filling every missed small-prime rung is phase-equivalent by THREE-36. The scan was aimed at the known first zero. It minimizes K₁₁/trace K on a .005 grid, .25≤Re s≤.75, 13.75≤Im s≤14.45, center 2+14.1i and R=1.95.

The uncorrected degree-16 minimum hits the right boundary .75+14.29i. As an exploratory correction subtract the integral of x^(−c)(R log x)^j/j! from the last available prime power to infinity, evaluated by integration by parts. This represents a unit continuous density for the log-weighted events. It moves the degree-16 minimum to .49+14.12i, while degree 24 returns .485+14.245i. All six depths and both routes are retained in graph.log. This comparison identifies finite truncation sensitivity. It does not implement the asymptotic parameter choice of THREE-44–45. Offline run OPENBLAS_NUM_THREADS=1 python3 -B graph.py with NumPy and the staged calculator.

# THREE · The half-unit left by the squares

## THREE-47 · A finite arithmetic test at every integer scale

Once the smooth prime contribution is removed, the single digit-change bit should leave half a unit. This half comes from the first repeated scale of the prime powers. A zero farther right than the critical line forces the largest discrepancy in **every** sufficiently late block to grow exponentially in the square of the block index.

Let y_n be the bit of THREE-31 and take integers k≥64. Write

    σ=k+1/2,    N=2^ceil((k²+3 k^(3/2))/log 2),
    J_k={k³−k,…,k³},
    C_{k,j}=(k/(σ−1))^(j+1) − Σ_{2≤n≤N} y_n (k log n)^(j+1) n^(−σ) / j!.

Then the following statements are equivalent.

1. Ordinary RH.
2. |C_{k,j}−1/2|<1/4 for every k≥64 and every j in J_k.
3. For arbitrarily large k the same bound holds throughout J_k.
4. The maximum of |C_{k,j}| over J_k is at most exp(o(k²)) along an unbounded sequence.

In fact

    lim k^(−2) log max_{j∈J_k}|C_{k,j}| = Θ−1/2,

and on RH the error from 1/2 is at most 10⁴ k⁴ exp(1−k)+exp(−k²) uniformly on the block. The test uses no zeta ordinate or phase choice. Its finite horizons are very large. The proof below establishes the growth law and equivalence. An independent proof that the finite bounds recur unboundedly remains open.

### Coefficients and the finite cutoff

Write f(s)=Y′(s)+1/(s−1) and H(z)=k f(σ−kz). Denote its Taylor coefficients by c_j. Differentiating the absolutely convergent source gives exactly the displayed C with the sum extended to infinity. The finite error is positive and at most exp(−k²). Here is an explicit estimate. Put L=log N and h=1/√k. The summand without y decreases after N since (j+1)/σ<L. Bound the tail by the integral from N to infinity, substitute u=log x and keep the factor exp(−(kh−1/2)L) outside. The remaining integral enlarged to zero gives

    exp(−(kh−1/2)L) · (j+1)/k · (1−h)^(−j−2).

Its log is below −k² by −log(1−h)≤h+h²/(2(1−h)), h≤1/8 and L≥k²+3k^(3/2).

### On the critical line

From THREE-31,

    f(s)=g(s)+g(2s)−1/(2s−1)+Σ_{m≥3} φ(m)ζ′(ms)/ζ(ms)−E′(s),
    g(u)=ζ′(u)/ζ(u)+1/(u−1).

Thus the half-pole contributes exactly 1/[2(1−z)] to H. We give constants to control everything else. On RH the classical completed zeta product gives

    Σ_ρ |ρ|^(−2)=2+EulerGamma−log(4π)<1/10,
    ξ′/ξ(u)=ξ′/ξ(0)+Σ_ρ u/[ρ(u−ρ)].

Indeed ξ(s)=s(s−1)π^(−s/2)Γ(s/2)ζ(s)/2, its logarithmic derivative at 1 is 1+EulerGamma/2−log(4π)/2 by the Laurent expansion, and the functional equation gives the opposite value at zero. Subtract the two Hadamard formulas. On RH ρ(1−ρ)=|ρ|². This also gives |ξ′/ξ(0)|<1/10 and γ²>9.75 for each ordinate.

On |z|≤1+1/k² the real part of s=σ−kz is ≥.48. The distance of s to every zero is ≥sqrt(k²+9.75)−k−1/k>2/k and that of 2s is ≥.46. For u=s,2s we have |u|≤5k. Use |ρ|/|u−ρ|≤1+|u|k and the preceding trace bound. Also

    g(u)=ξ′/ξ(u)+log(π)/2−ψ₀(1+u/2)/2,

with ψ₀ the digamma function. Its expansion −EulerGamma+Σ_{n≥1}(u/2)/(n(n+u/2)) bounds the modulus by 1+|u| for Re u≥0. These estimates give |g(u)|≤10k³.

The missing-ladder derivative is bounded by Σ_{n=2}^{53} log n/(n^.48−1)<700. For the remaining sum use φ(m)≤m and von Mangoldt weights ≤log n. Since x≤2^(−.48) implies Σ_{m≥3} m x^m≤40 x³, the bound is 40 Σ_{n≥2}(log n)n^(−1.44)<400 by integral comparison. Hence |H−1/[2(1−z)]|≤10⁴ k⁴ on this disk. Cauchy's estimate and (k³−k)log(1+1/k²)≥k−1 give the claimed uniform error, below 1/4.

### The unconditional upper exponent

For fixed small τ>0 with Θ+τ<σ, take |z|≤1−(Θ+τ−1/2)/k. The source argument has real part ≥Θ+τ. The same Hadamard formula gives a polynomial bound in k with τ-dependent constant since every zero is at least τ away and Σ |ρ|^(−2)<∞ by classical zero counting. The other terms are also polynomially bounded. Cauchy's estimate gives limsup at most Θ+τ−1/2, and τ is arbitrary.

### Why every block sees the boundary

This is the key step. Work first without truncation. Cancel all poles of H in |z|≤1+1/(8k) by the polynomial B(z)=∏_a(z−a) over distinct poles. These are simple poles of a logarithmic derivative even at multiple zeros. Here Re s≥3/8, so only scales one and two and the real half-pole can occur. Each included nonreal point has |Im s|=O(√k), by the circle equation and Re s≤1. By the classical Riemann–von Mangoldt upper bound the degree d is O(√k log k), hence eventually ≤k. Also ||B||₁≤4^d for the coefficient 1-norm.

On |z|≤1+1/(10k), A=B H is holomorphic with maximum exp(o(k²)). To see this directly, in each Hadamard expansion cancel denominators of the included poles by their corresponding factor of B, costing at most 4^d per product and a polynomial in k for the summed terms. An excluded zero is at least 1/40 away in the s coordinate (at least twice that for 2s). For those use the same ratio bound and convergent inverse square sum as above. The terms m≥3 are uniformly bounded there by absolute convergence at Re(ms)≥1.2. The possible shared poles have residues of the same sign and require only one factor. The missing-ladder series is bounded there as well.

Fix a single upper zero ρ=β+iγ with β≥1/2, or use the real pole at s=1/2. Let a=(σ−ρ)/k in the former case and a=1 in the latter. This is eventually an included pole (for β=1/2 the radius excess is O(k^(−2))). The distance from its fixed s coordinate to any distinct pole in Re s≥3/8 is bounded below by a positive constant by local finiteness. Therefore

    |A(a)|=|Res_a H| ∏_{a'≠a}|a−a'| ≥ exp(−O_ρ(d log k)).

The residue magnitude is fixed and positive. This uses no spacing bound for any pair of moving zeros. Truncate the Taylor series of A through J=k³. Its tail at a is exp(−Ω_ρ(k²)) by the preceding circle bound and |a|≤1+O_ρ(1/k²). Through degree J this truncation agrees with B times Σ_{j≤J} c_j z^j. The latter product vanishes at a. Its only excess degrees J+1 through J+d use coefficients c_j from the final d slots. Hence

    exp(−o(k²)) ≤ d ||B||₁ |a|^J max(1,|a|^d) max_{J−d<j≤J}|c_j|.

Since −J log|a|=(β−1/2)k²+O_ρ(k) (take β=1/2 for the real pole), the desired lower exponent follows first for each fixed pole and then by the supremum. The finite cutoff error cannot change it. This establishes the growth law, including when no zero attains Θ. Symmetry supplies Θ≥1/2 and equality exactly on RH. No tensor estimate enters.

## THREE-48 · Stability of the growth measurement

The source prefix can be changed afresh at each k. For 0≤γ≤1/2 suppose the number of flips is N^{γ+o(1)} or less. Each summand is at most

    (j+1)(k/σ)^(j+1)

by bounding one term of the exponential series by the whole series at σ log n. Consequently the perturbation is ≤exp((γ−1/2+o(1))k²). For γ<1/2 the growth law is unchanged, with convergence to 1/2 on RH, though initial inequalities may change. At γ=1/2 the same exact exponent holds for max(1,max_j |C|). This permits every k to have different damaged sites. It is a finite observation statement with known precision needs for the large real terms.

## THREE-49 · The global maximum is decided at the first block

Keep exactly the same formulas for every integer k≥1. Write D_{k,j}=|C_{k,j}−1/2|. Then ordinary RH is equivalent to

    D_{k,j} ≤ D_{1,1} for every k≥1 and every j∈J_k.

On RH the maximum is unique. Its value is between 2.231214289820 and 2.231214289821. Thus the single constant 9/4 can replace the right side, even with a strict inequality. Conversely failure of RH makes the block maxima grow by THREE-47. This is a new all-index equivalence. It does not assume the maximum principle independently.

### THREE-50 · The first two blocks

smallk.py constructs the actual bits with SAMcalc prime enumeration and integer threshold comparison. It verifies the binary cutoff exponent by native logarithm and square root and evaluates the sums with 60-trit intervals. smallk.log records outward integer endpoints in units of 10^(−12). The first block has N=64 and readings 1.518892650817… and 2.731214289820… . The second has N=524288 and readings .568323476080…, .305536472571…, .083605734986… . Of 43579 prime-power events in the latter, 39 were missed. The comparison replacing every missed rung by one gives respectively −1.285328983557…, −1.333306167225…, −1.327662136442… in that block. Invariance of the branching under these edits does not mean invariance of finite readings.

### THREE-51 · Bounding the remaining initial range

For k≥64 THREE-47 suffices. Here are details for 3≤k≤63. Assume RH throughout this comparison. Write J=k³−k, j≥J in the prescribed block, d_m=σ−1/m. We use the following four-term decomposition of the difference from half.

    C_{k,j}−1/2 = Z − V + E₀ + T.

Z comes from g(s)+g(2s), V≥0 from the negative logarithmic derivatives of scales m≥3, E₀≥0 from the missed prime powers, T≥0 from the finite cutoff. We establish |Z|<.1, V<1.8, E₀≤1.5 and T<.1. Consequently the absolute difference is below 2.

For Z use the same completed product with the sharper 2+EulerGamma−log(4π)<1/20, so every γ²>19. For j≥1 the constant terms disappear and each g(ms) contributes the nontrivial zeros and the trivial zeros −2l, l≥1. This follows directly by differentiating the Hadamard and digamma expansions in THREE-47. A zero ρ contributes in modulus at most (km/|mσ−ρ|)^(j+1). Bound two factors using |mσ−ρ|≥|ρ|, the remainder by |mσ−ρ|²≥m²k²+19. For the trivial zeros compare the decreasing sum to its integral from zero. This gives

    |Z| ≤ Σ_{m=1,2} (k²m²/20) (k²m²/(k²m²+19))^floor((J−1)/2)
           + 2(k/σ)^J k/J.

For 3≤m≤30 majorize Λ(n) by log n. The resulting sum of a unimodal function at integers n≥2 is at most its integral on [1,∞) plus its maximum (bound each monotone side by integral rectangles, allowing the unmatched peak). Integrating with u=log x and bounding the peak by Stirling's lower bound for (j+1)! yields the sum over m of

    φ(m) (j+1)/(m² d_m) · (k/d_m)^(j+1)
      + φ(m)/m · sqrt((j+1)/6) · (k/σ)^(j+1).

Both decrease in j≥J since J+1≥6k. For m≥31 use

    k(ku)^j exp(−ku)/j! ≤ k/sqrt(6J) = H

with u=m log n. The residual sum Σ log n · n^(−m/2) is ≤3·2^(−m/2) by log n≤n and integral comparison from 2. With x=.71 the remaining V contribution is ≤3H x^31 (31−30x)/(1−x)².

For E₀ at k≥4 use the same peak bound tilted by 1/4. This gives

    E₀ ≤ H (k/(k+1/4))^J Σ_{p<54} (log p) p^(1/4)/(p^(1/4)−1)²,

and the finite sum is below 112. For k=3 bound every power of p<54 through 8192 as missed, giving less than 1 for each of j=24,…,27. Remaining small-prime powers have Σ(log n)/sqrt n below 1.7 by subtracting the initial powers from the geometric derivative sum. Multiply by H=1/4, giving E₀<1.5.

For T use the explicit cutoff bound in THREE-47 at k=3,4,5. At k≥6 that bound is below .01. For example divide its logarithm by k² and apply the same log inequality to obtain at most

    −2.5 + 1.5/√k + 1/(2(1−h)) + 2(h+h²/(2(1−h)))/k² + log(2k²)/k²

with h=1/√k. All positive terms decrease and their sum at six is below 1.7.

gate.py evaluates these displayed bounds using SAMcalc at 90 trits. gate.log gives integer upper endpoints at scale 10^7. After the initial small-ladder sums, columns are k, integral part, peak part, m≥31 tail, Z bound, cutoff bound, E₀ bound. At k=3 the V parts sum to less than 1.734, Z is below .024 and T below .046. The assertions check the stated bounds at every k through 63. This completes the conditional maximum estimate and hence the unconditional equivalence.

## THREE-52 · A test using integers throughout

The decimal scale and irrational functions in THREE-49 can be removed from the test itself. Only integer operations occur in integer.py. For any k≥1 let

    r=ceil(sqrt(10^8 k)),    d=ceil(14427(10000k²+3kr)/10^8),
    B=d+16+8 bitlength(k),    D=2^B.

Use horizon 2^d. It agrees with the former cutoff for k=1,2. It is at least as large for every k since 1.4427 log 2>1 by the first ten terms of the series below. Thus the same uniform upper bounds apply, and truncation cannot disturb the lower exponential estimate since the new error is no larger.

Define H(p,q) by summing floor(2D² p^i/(i q^i)) over positive odd i<2B. Put e=bitlength(n)−1,

    l_n=floor((e H(1,3)+H(n−2^e,n+2^e))/D),    b_n=ceil(sqrt(n D²)) n^k.

Here l_n is a scaled integer logarithm distinct from the base-54 digit count. At m=j+1 form the integer

    V_{k,j}=floor(D(2k)^m/(2k−1)^m)
             − Σ_{2≤n≤2^d} y_n floor(D² (k l_n)^m/(b_n j! D^m)).

Then RH is equivalent to the integer comparison

    |4V_{k,j}−2D| < 9D

for every block and position. It is also equivalent to the entire block passing at arbitrarily large k.

**Error proof.** The identity 2Σ_{i odd>0} t^i/i=log((1+t)/(1−t)) is used at 0≤t≤1/3. Its omitted tail after i<2B is <D^(−2) by the geometric series. Flooring each term costs less than B/D². Therefore 0≤log n−l_n/D≤1/D+(d+1)(B+1)/D²≤2/D. The positive summand before rounding is at most m since exp(k log n)≥(k log n)^m/m!. With the denominator n^σ held fixed, its derivative as a function of the logarithm in the numerator is bounded by km throughout [0,log n], by the same comparison at m−1. Rounding sqrt n upwards with denominator D costs at most m/D in the summand. Thus the error in V/D is ≤[1+2^d(1+2km+m)]/D<1/1024. This is smaller than the gap between the first maximum and 9/4. The lower exponential growth in THREE-47 exceeds every fixed rounding allowance off RH. This establishes both assertions.

THREE-53. Run python3 -B integer.py to reproduce integer.log. At k=1 the numerators are 1630898572 and 2932619021 with denominator 2^30. At k=2 all three pass with denominator 2^51. The private script uses the unchanged SAMcalc prime sieve for events, followed by exact integer LCM threshold updates, integer square roots, powers and divisions. This is a finite definition for all k, with practical direct trials limited to the first two blocks.

# THREE · A single real data table for all fixed poles

## THREE-54 · The distance profile

The finite graph of THREE-43 can be made independent of the point of observation. Its minimum cost measures how close the query lies to a pole, down to a resolution set by the number of altered bits. This is an arithmetic construction from the digit-change bit, with a wider optimality result below.

For integer k tending to infinity take δ=k^(−1/4), σ=k+δ, d=k³ and N=ceil(exp(k²+4k^(3/2))). Use the first N jump bits with at most N^{γ+o(1)} arbitrary flips, 0≤γ<1. Form the single **real** coefficient table

    t_j = −N^(−γ) Σ_{n≤N} observed_y_n (log n) n^(−σ) (k log n)^j/j!,     0≤j≤d.

Coefficient error at most N^(−2) per entry is allowed. Use the graph of the triangular convolution defined by these coefficients. For complex s put w=(σ−s)/k. Let M(s) be the minimum Euclidean pair norm with Q(w)=1, as in THREE-43. Write log_N for logarithm to base N. On each compact subset of Re s>0 away from poles, log_N M(s)→0 uniformly. Around any fixed pole a of Y′ with β=Re a, in a sufficiently small fixed disk,

    log_N M(s) = max(0,min(β−γ, −log_N |s−a|)) + o(1)              (L1)

uniformly, with infinite distance exponent at s=a. This includes real poles and all scaled coincidences, since Y′ has only simple poles. Equivalently up to factors N^{o(1)} the minimum is the reciprocal distance capped at N^{β−γ} when β>γ. The same table works throughout every fixed compact region without specifying any pole count or lower separation to the observer.

### Proof

Write w_a=(σ−a)/k and f_N(w)=N^(−γ)(Y′+Δ_N)(σ−kw) with the entire flip polynomial of THREE-45. The observed table differs from its Taylor convolution in operator norm by N^{−2+o(1)} or less. Indeed for each j≤d the omitted tail before scaling is bounded by

    (j+1)/k² · exp(−(√k−1+δ)log N) · (1−1/√k)^(−j−2).

This follows from the same decreasing integral as in THREE-47, with the extra 1/k in the coefficient. Its log is at most (−5/2+o(1))k² by expanding −log(1−1/√k). Rounding and d+1 entries give the stated bound.

Let B(w) have a simple factor w−w_b for every distinct pole b inside |w_b|≤1+δ/(2k). There are k^{5/4+o(1)} or fewer factors. To see this, the real part cutoff δ/2 allows m≤2/δ, and |Im b|≤2k. At each scale use O(mk log(mk)) ordinary zeros by the classical counting bound. This crude summation would give k^{3/2+o(1)} and already suffices. More sharply |Im b|≤2√k by the circle equation and Re b≤1. Thus O(k log k) factors suffice. Either bound times log k is o(k²).

The sup norms of B and A_N=B f_N on the unit disk are N^{o(1)} or smaller. Here and below this notation is an upper bound, allowing exponential decay. Each factor is bounded by three. For scales m≤4/δ use the logarithmic derivative expansion in THREE-47. Each included denominator cancels against one B factor. For all excluded poles the s-distance is ≥δ/2, so the inverse-square sum bound, gamma series and elementary terms give polynomial losses in k. For m>4/δ use the convergent geometric tail of Σ m Σ_{n≥2} log n · n^(−mδ), polynomial in 1/δ. The small-prime error E′ has the same type of bound by geometric summation. The normalized flip term has sup norm at most N^{o(1)} on Re s≥δ. This establishes the estimates.

At any fixed pole a the product B_a=B/(w−w_a) has modulus ≥N^{−o(1)} throughout a fixed small disk about a in the s-plane. Indeed the distance to every other pole there is bounded below by a positive constant in s, and the factor count times log k is o(k²). Thus |A_N(w_a)|≥N^{−γ−o(1)} since the residue of Y′ is nonzero. Likewise B is bounded below by N^{−o(1)} on compact sets avoiding poles.

Apply the residual inequality of THREE-43 at w_a. The geometric evaluation factor (1−|w_a|²)^(−1/2) is polynomial in k. Since |w_a|^d=N^{−β+o(1)}, we get

    |Q(w_a)| ≤ N^{γ−β+o(1)} ||(Q,P)||.

Coefficient differentiation on the fixed s-disk costs only polynomial factors in k. The triangle inequality between w_a and w therefore bounds M from below as in (L1), also using |Q(w)|≤N^{o(1)}||Q||.

For the upper bound the choice B/B(w) gives cost ≤N^{o(1)}/|s−a| locally, and N^{o(1)} off the poles. The second choice B_a/B_a(w) costs at most N^{max(0,β−γ)+o(1)}. Indeed multiply f_N by B_a and subtract its sole remaining polar part on the disk. The residue has size ≤N^{−γ+o(1)}. The remainder has boundary norm ≤N^{o(1)} since the distance from w_a to the circle is of order 1/k. Apply the maximum principle to the remainder and geometric summation to the pole. Together these establish (L1).

## THREE-55 · From the table to a census

At every fixed s with Re s>γ the limit is Re s−γ at poles and zero elsewhere. On a fixed closed rectangle inside Re s>γ with no poles on the boundary, all poles can be recovered simultaneously with errors N^{γ−Re a+o(1)}. One deterministic implementation uses the mesh N^(−2), takes points whose log_N M exceeds half the gap between the left boundary and γ, and connects retained points within 1/log N. Every pole eventually has a mesh neighbor above threshold by (L1). Every selected point lies in a shrinking neighborhood of one pole, of diameter o(1/log N). Components therefore give exactly one estimate each. In each take a maximizing mesh point. Comparing with the near neighbor in (L1) establishes the rate. This is an existence algorithm with a large mesh.

The graph also gives exact rational residues eventually. Use a circle of radius 1/log N about each estimated pole and integrate N^γ P(w) in the s variable, with P taken from the minimum-norm solution at each evaluation. The circle lies at comparable distance from the true pole, whence the lower bound for |B| and the upper bound for M remain subpower. The residual inequality gives uniform value error ≤N^{γ−Re a+o(1)} against Y′+Δ_N. The entire perturbation integrates to zero. Chord quadrature of mesh N^(−3) suffices as in THREE-45 since Y′ has derivative O(log² N) on the circle. Divide by 2πi and round with the known common denominator from the positive left cutoff. In Im s>0, Re s≥1/2 the recovered residues are exactly ordinary zero multiplicities since no higher scale contributes. A rectangle extending a little to the left can first be used to capture zeros on the line when γ<1/2. Retaining estimates within 1/log N of that line or to its right then recovers the center and right zeros in the fixed region. Reflection gives left zeros with their multiplicities when their partners are included.

## THREE-56 · Why this exponent cannot be improved on the broader binary class

Consider binary records with logarithmic transform −Σ b_n log n · n^(−s) meromorphic in Re s>0. Fix 0≤γ<β<1. There is a subfamily with just three poles there, at 1 and β±it, in which no deterministic single-prefix estimator of the upper ordinate can guarantee error o(N^{γ−β}) on every record under up to floor(N^γ) changes. Indeed one fixed record defeats any chosen estimator at infinitely many prefixes. This is a lower bound on the wider class. It does not assert that ordinary zeta zeros are free to move.

For t∈[1,2], prescribe a fractional probability at sufficiently large n,

    p_n(t)=[1−2 n^(β−1) cos(t log n)]/log n.

It lies in [0,1]. Any binary rounding with prefix discrepancy O(log n) against these probabilities has the stated three poles. Summation by parts gives a holomorphic rounding error on Re s>0 after the extra log n. Up to finitely many terms the main transform is −ζ(s)+ζ(s+1−β−it)+ζ(s+1−β+it). Thus the residues are −1,+1,+1.

Here is a simultaneous rounding rule for two candidates. At each site assign four probabilities to outcomes (1,1),(1,0),(0,1),(0,0) by the minimum of the two probabilities, their respective positive differences and one minus the maximum. Add the probabilities to four running deficits initially zero, choose a largest deficit and subtract one there. The sum before choosing is one, so the chosen entry was at least 1/4. By induction every deficit stays above −1 and hence below 3. Each coordinate has bounded prefix error. The number of disagreements is at most the sum of the absolute probability differences plus two (each of the two off-diagonal deficits exceeds −1).

For γ>0 choose two parameters in the interior of the current closed interval separated by h=c N^{γ−β} with c small fixed. Over the new block through N their probability difference sum is at most 2h Σ_{n≤N} n^(β−1)≤2c N^γ/β. Choose N large enough to fit and ensure the disagreement count is ≤floor(N^γ). Show the estimator the first rounded block appended to earlier committed bits. Select the farther of the two parameters from its answer, commit that parameter's rounded block as truth and shrink the interval tightly around it. The displayed prefix then differs from truth in at most the allowed count. For γ=0 the probability difference sum can be made <1. Use just one rounded block for both candidates, giving bounded error against either, so no alterations are needed.

Choose successive N at least doubled, leaving a closed subinterval of radius ≤min(h/8,N^(−β)) inside the old interval at each step. The limiting parameter changes the probability sums on any part of the committed block by at most 2/β. Each stage thus contributes bounded prefix discrepancy, giving O(log n) overall. The estimator misses the limiting ordinate by at least 3h/8 on every chosen prefix. This establishes the claim. The same proof works along the specified horizons of THREE-54 by using a subsequence.

# THREE · Pole locations as pulses in a finite rotation

## THREE-57 · Searching without an exponential mesh

The census of THREE-55 needs only polynomially many graph evaluations in k, hence polylogarithmically many in N after the data table is built. On a rectangle as in that result use centers on a square grid of step 1/k, extending one mesh beyond the edges. At each center c use radii 2/k,3/k,4/k. For large k there is at most one pole within 6/k of c since only a fixed compact region is involved. At most one of the circles comes closer than .4/k to a pole. On either safe circle the graph errors in THREE-55 hold with exponent γ−Re c+o(1) uniformly, since inverse distance costs only a polynomial in k. A circle centered at the closest grid point to a pole has all three circles safe and enclosing it.

For each radius b use k³ equally spaced roots of unity t to average

    bt N^γ P(w(c+bt)),          (c+bt)bt N^γ P(w(c+bt)),

where P(w) is the minimizing value from THREE-43. For the exact analytic target plus entire damage this trapezoid rule on safe circles has error exp(−Ω(k³)). Indeed the integrands in t are analytic on .95≤|t|≤1.05 with sup ≤N^{γ+o(1)}+O(k) by the clearance. Summing Laurent coefficients at nonzero multiples of k³ establishes the estimate. For the fitted values use the uniform point error, requiring no analyticity of the fit. Thus the first average recovers the total residue by rounding as in THREE-55. The second divided by the rounded nonzero residue estimates the enclosed pole with error N^{γ−Re c+o(1)}.

Require three nonzero rounded readings, take coordinatewise medians of the three location estimates and the median residue. An unsafe circle can be arbitrary, but at least two safe circles must then enclose the same pole. Every pole is detected at its nearest center. Merge estimates within 1/k and keep those in the rectangle. This establishes the claim in exact arithmetic with O(k^5) queries. It counts query points, excluding the input scan and bit precision work.

## THREE-58 · Spherical recursion

The finite graph can be transformed without solving a separate system per argument. For a Taylor list through degree d write c=f(0). Rotate each pair of coefficients by the unitary matrix

    U_c=(1+|c|²)^(−1/2) [[1,conj(c)], [−c,1]].

The graph condition P=fQ modulo z^(d+1) becomes a rotated second coordinate with zero constant. Remove that zero by dividing by z. The new graph, one degree shorter, is for

    f_next(z)=(f(z)−c)/(z(1+conj(c)f(z))).

The last coefficient of the rotated first coordinate is entirely free, contributing one orthogonal unit vector. This establishes by orthogonal direct sum that the evaluation matrix K from THREE-43 satisfies

    K_d(w)=U_c* [diag(1,w) K_{d−1}^{next}(w) diag(1,conj w)
                     + |w|^(2d) diag(1,0)] U_c

with K_{−1}=0. At d=0 take |w|^0=1. Store all c₀,…,c_d by starting with p=f,q=1 and repeatedly replacing (q,p) by

    ((q+conj(c)p)/(1+|c|²), (p−cq)/(z(1+|c|²))),

dropping the last coefficient of the first, with c=p(0), q(0)=1. This yields O(d²) arithmetic preparation, O(d) stored scalars and O(d) work per point. No numerical conditioning bound is implicit.

At w=0 the **squared** minimum graph cost equals ∏_{j=0}^d (1+|c_j|²). Moreover c_d equals the coefficient of z^d in the minimizing P for Q(0)=1. Indeed the rotated first coordinate has constant sqrt(1+|c|²). Its free final coefficient is zero at the minimum. Undoing the rotation on the last coordinate multiplies the shorter graph's last output by 1/sqrt(1+|c|²), cancelling the change of normalization. Iterate to degree zero.

## THREE-59 · The pole threshold and the shape at transition

Let f be meromorphic on a neighborhood of the closed unit disk, regular at zero, with only simple poles. For each d feed the recursion the Taylor list of u r^d f, u>0 and 0<r<1. Write

    B(z)=∏_{|b|<r} (z−b)/(1−conj(b)z)

over the poles strictly inside radius r. With no pole on |z|=r, the squared minimum at zero tends to 1/|B(0)|² and c_d→0. Thus the logarithm of the limiting squared cost jumps by −2 log r per pole crossed. If exactly one pole a is on |z|=r, of residue ρ, set

    S=u² |ρ|² |B(a)|⁴/(1−r²)².

Then

    M_d(0)² = (1+S/r²)/[(1+S)|B(0)|²] + o(1),
    c_d = −(uρ/a)(r/a)^d B(a)² conj(B(0))/[B(0)(1+S)] + o(1).

In particular |c_d| tends to (1/r−r) sqrt(S)/(1+S). At log gain x=log sqrt(S) this is (1/r−r)/(2 cosh x). The center of the pulse records the residue magnitude and the ratio of consecutive final complex outputs at fixed u,r tends to r/a. The inputs for consecutive d use their respective factors r^d. The phase ratio recovers the angular location without scanning angle.

### Derivation

Identify coefficient vectors with the Hardy space H² of square-summable analytic coefficients, padding by zeros. A candidate Q has constant one and degree ≤d. Reverse the output coefficients (without conjugation), padding again. For bounded ||Q||, in the resulting sequence space they equal

    −Σ_{|b|≤r} (u Res_b f/b) (r/b)^d Q(b) v_b + o(1),
    v_b=(1,b,b²,…).

To check uniformity, separate each polar part Res_b f/(z−b). The analytic remainder extends to a radius larger than r. Choose an intermediate radius r<R<1 on which it is bounded and apply Cauchy–Schwarz to Q there. Its truncated output norm is O((r/R)^d) after scaling. Replacing Q by Q(b) in a polar term leaves the divided difference (Q(z)−Q(b))/(z−b) of norm ≤||Q||/(1−|b|) by the geometric backward shift series. Extending the reversed geometric tail past d costs O(r^d). This establishes the formula.

The minimum stays bounded by taking a fixed polynomial vanishing at all listed poles with constant one. The vectors v_b are independent by a Vandermonde minor. Thus for minimizing Q the displayed scalar coefficients are bounded, and Q(b)→0 for every interior b. Pass to a weakly convergent subsequence of inputs and a further subsequence along which the unit phase (r/a)^d converges when applicable. Evaluation at each interior point is continuous. The limiting input has the form Q=B h with h(0)=1/B(0), ||Q||=||h|| by the finite Blaschke isometry. The limiting output may vary freely by a vector in the span of the strictly interior v_b. In detail, to realize prescribed scalar contributions there, truncate the chosen limiting Q through degree d, then correct its finitely many evaluations by Lagrange interpolation at the interior b and at zero. The desired new values at interior b are O((|b|/r)^d), and the corrections tend to zero in norm. This also leaves the boundary pole evaluation converging to the desired value. Hence the weak lower bound from lower semicontinuity and the constructive upper bound agree.

With no edge pole the best output is zero and h is constant. With a unique edge pole take the orthogonal projection of v_a off the interior span. Viewing these vectors as series, the orthogonal complement consists of functions vanishing at the conjugate interior points. Its projection of v_a is

    B(a) conj(B(conj z)) /(1−az),

by the reproducing kernel identity and the Blaschke isometry. Its squared norm is |B(a)|²/(1−r²). The remaining minimum is

    min_{h(0)=1/B(0)} ||h||² + λ |h(a)|²,
    λ=u² |ρ|² |B(a)|⁴/[r²(1−r²)].

Evaluation at a on the zero-constant subspace has squared norm r²/(1−r²). Completing the square gives h(a)=1/[B(0)(1+S)] and the displayed minimum. The zeroth coordinate of the reversed projected output gives the formula for c_d by THREE-58. Strict convexity gives the same answer on every phase-convergent subsequence, establishing the full asymptotics.

## THREE-60 · Returning to the digit source

Take f(z)=Y′(s₀−Rz) for Re s₀>1, 0<R<Re s₀. The theorem applies by THREE-31. Inside any fixed disk there are finitely many poles. All radii are distinct for centers avoiding the countable union of perpendicular bisectors of distinct poles. Even shared radii are counted by the jumps between adjacent regular values. At a unique edge the residue conversion is Res_a f=−r(s₀−Ra)/R with r(·) the local exponent of THREE-31. Thus the rotation coefficient reads the very phase weight needed in THREE-32. This is a limiting observation law. For fixed s₀ and d growing slowly enough, e.g. d=floor(sqrt(log N)), the first N exact bits suffice since the omitted Dirichlet tail gives exponentially small in log N operator error by integral comparison. Such an o(1) error in the scaled convolution leaves the variational proof unchanged because the minimizing input norms stay bounded.

## THREE-61 · Finite graph and pulse tests

rotate.py compares recursion with dense numerical QR on 64 arguments per degree for six seeded complex tables. Largest observed difference was below 2.3·10^(−13). In a model with analytic nuisance terms the contour estimates initially move away from the target. At degree 96 the residue and position errors are about 2.2·10^(−9) and 1.4·10^(−10). The same exploratory correction as THREE-46 on the prime-power mask at degree 16 gives residue .8769+.1188i and location .5051+14.1268i. Degree 24 worsens both. See rotate.log. The test uses a single known neighborhood and is separate from the three-radius search.

pulse.py uses mpmath 1.3.0 at 100 decimal digits for a pole at .6+.35i of residue 2−.4i, an outer pole at .93, a low-degree analytic perturbation and optionally an inner pole at −.33+.22i. The degree-144 absolute errors in the complex pulse formula are below 1.5·10^(−18) in both cases. The seven gain levels 10^(−3)…10³ at degree 96 passed the script's 10^(−5) comparison. See pulse.log. These are numerical comparisons. The default interpreter lacked mpmath, so the run used the supplied engine environment's Python with mpmath already installed.

# THREE · Distinguishing poles at the same radius

## THREE-62 · Two waves between transitions

In THREE-59 a gain scan detects each pole radius. Between two radii the small remaining output has structure as well. The closest interior and exterior poles can produce exactly opposite signals. Two gains separate these signals.

Take f as in THREE-59. Let 0<t<R<1 with no pole at radius R. List all poles a inside R, with residues ρ_a. Define v_a=(1,a,a²,…), and let V have these columns. Let E map a Hardy coefficient vector Q to the evaluations Q(a). The reversed Taylor output at gain u t^d is approximated in operator norm by

    V D E,        D_aa=−u ρ_a/a · (t/a)^d,

with error O(u(t/R)^d) for fixed t,R and the given f. This assertion holds on the whole Hardy space if the finite map ignores input slots after d and pads the reversed output by zeros. Indeed on polynomials through d the divided-difference, analytic remainder and geometric tail bounds from THREE-59 apply. For later input slots evaluation at a costs O(|a|^{d+1}), cancelling large D entries to O(u t^d). The minimizer with constant one for that padded finite map has zero unused input slots.

The minimum **pair** changes by O(u(t/R)^d) on replacing the map, for bounded u. Here is why large inner entries do not amplify this error. A pair (Q,TQ) of norm one is within ||T−T′|| of the other graph via the same Q and conversely. Their orthogonal projections differ in norm by at most twice that amount, by splitting the difference as Π(I−Π′)−(I−Π)Π′. The minimizing pair is the projection of (1,0) divided by its squared norm. The projected norm stays bounded below by testing a fixed polynomial vanishing at the listed poles with constant one. This establishes the asserted stability.

Suppose now t is not a pole radius and at least one pole is listed. Let I and O denote the inner and outer groups relative to t. Put

    α=max({|b|/t:b∈I} ∪ {t/|a|:a∈O}) <1.
    G=V_I* V_I,     L=E_I restricted to inputs of zero constant,
    h₀=(LL*)^(−1) 1,     B(z)=∏_{b∈I}(z−b)/(1−conj(b)z).

Here 1 is the vector of ones. Empty groups give empty sums. For fixed u>0 the final rotation coefficient is

    c_d(u t^d f) = u Σ_{a∈O} A_a (t/a)^d
                   + (1/u) Σ_{b∈I} H_b (conj(b)/t)^d
                   + O(α^{3d}+(t/R)^d),
    A_a=−ρ_a B(a)² conj(B(0))/(a B(0)),
    H_b=−conj(b) (1ᵀ G^(−1))_b (h₀)_b / conj(ρ_b).

All displayed amplitudes are nonzero. The formula is useful when t/R<α, as holds by including a nearest exterior pole with R larger than its modulus.

**Proof.** For the finite rank substitute write y=VDEQ, the reversed output. With h=D_I* V_I* y the normal equations on zero-constant inputs give

    Q=1−L* h−(E_O restricted to zero constant)* D_O* V_O* y.

The pair has bounded norm. The maps V_I and L* are injective by interpolation at distinct nonzero nodes, so h is bounded. Since V_I* y=(D_I*)^(−1) h and (I−Π_I)y=(I−Π_I)V_O D_O E_O Q with Π_I the projection onto the inner span, we have ||y||=O(α^d). Taking the bounded left inverse of V gives E_I Q=O(α^{2d}). The normal equations now imply h=h₀+O(α^{2d}) and Q=B/B(0)+O(α^{2d}), since that Blaschke quotient is the minimum-norm interpolant. Recover the inner projection of y as V_I G^(−1)(D_I*)^(−1)h. For the orthogonal projection use the kernel identity of THREE-59. Taking coordinate zero establishes the formula. Nonzero entries of h₀ follow since 1−L* h₀=B/B(0) has a genuine partial-fraction pole at each 1/conj(b). Similarly the coordinates of G^(−1)1 are nonzero because projecting the constant onto the v_b span gives 1−conj(B(conj z)) B(0), with a pole for each b. Hermitian symmetry then establishes the claimed row statement.

## THREE-63 · Two gains determine the nearest radius

Take output at gains one and two. The coefficient pairs (1,1) and (2,1/2) invert the displayed two-wave system. Within either group the dominant angular frequencies are distinct. Consequently, if t/R<α, for any integer window lengths W_d tending to infinity,

    lim ( max_{d≤j<d+W_d, u=1,2} |c_j(u t^j f)| )^(1/d) = α.

The upper bound follows geometrically. For the lower bound invert the two gains and take as many consecutive coefficients as there are dominant terms in a winning group. After division by α^j the Vandermonde matrix on those frequencies has a bounded inverse independent of the starting index. The amplitudes have fixed nonzero moduli. This yields a constant lower multiple of α^d. Thus −log α is the nearest distance on the logarithmic radius axis. No spacing among distinct radii or angles is assumed uniformly over functions.

THREE-64. One gain can miss this distance. Set b=1/4, a=16/25, t=2/5, ρ_b=1, B(z)=(z−b)/(1−bz), H=−(1−b²)²/b and ρ_a=aH/B(a)². Let f be the sum of those two simple polar parts. Here b/t=t/a=.625 and A_a=−H. The leading wave vanishes at u=1 and equals 5.2734375·.625^d at u=2. Choose R>.64 in the theorem for exponential separation. In waves.log the normalized gain-one coefficient at d=96 is about −1.43·10^(−37), while gain two yields 5.2734375 to displayed precision.

## THREE-65 · Shared radii and exact frequencies

Now allow several poles on radius r, put t=r and take u=1/d. Then

    d c_d(r^d f/d) = Σ_{|a|=r} A_a (r/a)^d + O(d^(−2)),

with B formed from strictly interior poles. In the normal-equation proof take O to include the edge and I strictly inside. The outer diagonal has size O(1/d), the inverse inner diagonal is exponentially small times d. Thus y=O(1/d), Q=B/B(0)+O(1/d²), and the projected outer coordinate yields the formula. Fixed R>r makes the substitution error negligible. At a regular radius the left side tends to zero exponentially up to polynomial factors by the same estimates.

Cesàro correlation with exp(i d θ) now returns A_a when θ=arg a and zero at every unmatched angle, by geometric summation. This separates conjugate pairs from a single real table. The plateau jumps in THREE-59 locate the radii in the limiting data. Sorting the finitely many circles up to a fixed r and using the already known interior nodes determines B and hence every complex residue. This removes the generic-center restriction for the digit-source application THREE-60. The finite-bit approximation there decays faster than every inverse power of d and hence suffices here too.

THREE-66. waves.py also checks the pair at .42±.56i with conjugate residues 1.25±.4i. At d=144 the absolute error in the normalized sum was .000467 or less. The errors need not decrease at every degree. Run python3 -B waves.py with mpmath 1.3.0 and compare waves.log.

# THREE · One bit of total logarithmic cost

Start with the ordinary completed zeta function ξ used in THREE-47 and write

    s(z)=(2+z)/(1−z),   L(s)=ξ′(s)/ξ(s),    a=L(2),    f(z)=L(s(z))/a.

The disk corresponds to Re s>1/2. The positive constant a is fixed by the observation point, since the Hadamard product grouped in conjugate and reflected pairs gives L(2)=Σ Re(1/(2−ρ))>0. In particular f(0)=1. For every d take the coefficients through d of this single function and compute the rotation parameters c₀,…,c_d of THREE-58. Each c_j uses only its own prefix. The first is one. Define the cost after that first rotation by

    H_d=Σ_{j=1}^d log₂(1+|c_j|²).

The unit bit here measures a logarithm to base two. There is no stochastic entropy assumption.

## THREE-67 · The one-bit criterion

Ordinary RH holds iff H_d≤1 for every d. On RH the increasing limit is exactly one. Off RH some finite d exceeds one and every later prefix does also.

The equivalent return experiment sets m(z)=(1+f(z))/2, with coefficients m₀=1,m₁,… . Define

    r_n=m_n−Σ_{j=1}^{n−1} r_j m_{n−j},   n≥1,
    R(z)=Σ_{n≥1} r_n z^n = (f(z)−1)/(f(z)+1).

Then ordinary RH holds iff Σ |r_n|² is finite, and in that case the sum equals one. These identities provide two different scalar records. The missing independent step is establishing the uniform cost or finite energy from the arithmetic.

**Proof.** On the imaginary boundary of the shifted half-plane, the functional equation and conjugation make L purely imaginary except at poles. Therefore f has purely imaginary radial boundary values almost everywhere on the circle. This statement does not require RH. On RH the real part of L is positive to the right of the line, by summing Re(1/(s−ρ)) over the zeros with their multiplicities. To justify this expansion, take real parts of the completed Hadamard formula. The constant cancels since L(0)=−Σ Re(1/ρ), by the functional equation evaluated at 0,1 and the convergent sum of their difference. Thus on RH R is analytic with modulus below one on the disk and unit boundary modulus almost everywhere, an inner function. Parseval gives total energy one.

Conversely if the return coefficients are square summable then their series defines a Hardy H² function in the disk. It agrees by meromorphic continuation with the displayed quotient. Its boundary modulus is one almost everywhere. The Hardy bound by the Poisson integral of its squared boundary modulus gives |R|≤1, strictly inside since R(0)=0. Then f=(1+R)/(1−R) has no interior poles. A zero right of the line would supply a genuine pole of f. Symmetry gives RH.

By THREE-58, 2·2^H_d is the minimum squared graph norm with Q(0)=1. On RH the functions Q=1−R, P=1+R are in H² with P=fQ, Q(0)=1, and combined squared norm four. Truncating both is feasible at every degree. Conversely if all costs pass, the finite minimizing pairs, padded by zeros, have a weakly convergent subsequence in H²⊕H² with limit norm squared at most four. Each coefficient relation passes to the limit, so P=fQ meromorphically and Q(0)=P(0)=1. Almost everywhere on the boundary Re(P conjugate Q)=0. Hence

    ||Q+P||²=||Q||²+||P||²≤4=|Q(0)+P(0)|².

This forces Q+P identically two. Consequently R=(P−Q)/2 belongs to H², which gives RH. The same argument precludes a limiting cost below one.

**Arithmetic input.** This uses a different transfer from THREE-31. From the jump word recover the prime indicator for n≥54 by retaining a jump unless its index is an exact higher power. Indeed all other composite indices are silent. Append the finite primes below 54 by trial division. Form Λ(p^j)=log p. For Re s>1,

    L(s)=1/s+1/(s−1)−log π/2+ψ₀(s/2)/2−Σ Λ(n)n^(−s).

Thus every Taylor coefficient at the chosen center is specified by SAM bits, finite small-prime data, and standard archimedean terms. The derivation uses the Euler product, completed zeta continuation, functional equation and Hadamard product. It is a criterion, with no tensor step.

## THREE-68 · Exact excess beyond the bit

Let h=R/z, regular at zero by removal. Let B be a Blaschke product of the poles of h in the disk, counted with order. Then

    lim H_d = 1 + 2 Σ_{poles b of h} log₂(1/|b|).

These are the uncancelled zeros of ξ′+aξ in the mapped half-plane, with common factors removed. Here are details justifying the factorization, including the possible boundary point z=1. The shifted function L(s(z)) is of bounded type on the disk, i.e. a quotient of bounded analytic functions. For a direct verification put b_ρ=(ρ−2)/(ρ+1). Interior poles obey the Blaschke condition since 1−|b_ρ|²=3(2 Re ρ−1)/|1+ρ|² and Σ |ρ|^(−2)<∞. Multiply L by their Blaschke product B₀. This gives an H^p function for 0<p<1/2 as shown next.

Use the expansion L(s)=L(2)+Σ(2−s)/[(s−ρ)(2−ρ)]. After mapping, each summand has modulus bounded after multiplication by B₀ by

    3/(|2−ρ|·|1+ρ|) · 1/|1−u_ρ z|,

up to a bounded factor for finitely many low zeros. Indeed inside poles use the individual Blaschke cancellation, u_ρ=conj b_ρ. For exterior poles take u_ρ=1/b_ρ and the extra factor 1/|b_ρ|≤1. For all |u|≤1 the circular integrals of |1−u z|^(−p) are uniformly bounded for p<1. A higher exponent handles the summation. Choose 1/2<q<1. The q-th powers of the individual weights are summable by standard zero counting and (Σ x_i)^q≤Σ x_i^q. Thus B₀L belongs to H^q and hence to H^p. This establishes bounded type by the standard Hardy factorization theorem. The same holds for the Möbius quotient h.

Since h has unit boundary modulus almost everywhere, its reduced canonical factorization is a quotient of inner functions. On every open arc except z=1 it extends meromorphically with no boundary zeros or poles (a pole of L is removable in the quotient). Any singular factors are therefore supported at 1. The quotient has zero net singular mass there. Indeed for a bounded-type function the radial mean type at 1, limsup as r↑1 of (1−r) log|h(r)|, equals twice the signed mass of the denominator minus numerator atom there when the radial limit stays finite and nonzero. For a direct justification, the Blaschke products of the numerator and denominator have zero radial mean type on a common subsequence, since their product is itself Blaschke and limsup (1−r)log|B_1(r)B_2(r)|=0. The elementary proof follows. Stirling's formula and the absolutely convergent Dirichlet series give L(s)→+∞ on the positive real axis, so h(r)→1. Hence the exponential singular factors cancel and h=I/B for coprime Blaschke products, allowing a unit constant.

For the stated subsequence, integrate −log|B(r)| on 1−2u≤r≤1−u. Each individual factor's contribution is maximized at positive real zero |b|. With v=1−|b| bound its integral by ∫_u^{2u} log((x+v)/|x−v|) dx. This is O(v) uniformly, by scaling for u/2≤v≤4u, and by the elementary bound log((1+t)/(1−t))≤3t for t≤1/2 otherwise. For each fixed v it tends to zero. Dominated convergence and Σv<∞ make the total integral tend to zero. A point on each interval therefore gives the required subsequence.

After the first rotation the graph is exactly that of h. In the infinite graph with Q(0)=1, Q must vanish at every pole of h with its order. Thus Q=B g, P=I g, giving minimum squared norm 2/|B(0)|², attained by constant g=1/B(0). Dividing by inner factors preserves the Hardy norm. The finite minima converge to the infinite one by truncation and weak compactness as above. This establishes the exact formula. The shell of zeros of ξ′+aξ is a separate divisor from that of ξ.

## THREE-69 · A scalar product of jumps and the number of poles

The preceding argument for the exact excess uses only the reduced inner quotient for h and the identity h=R/z after the first rotation. Thus for any meromorphic inner quotient h=I/B with no singular denominator, regular at zero, the product of squared rotation factors for h tends to 2/|B(0)|². The same calculation with a singular denominator works with its value at zero included. A single pole b increases the limiting cost in bits by 2 log₂(1/|b|), independent of the residue when the boundary modulus is one. Example h(z)=(1−bz)/(z−b) for real 0<b<1 has cost limit 1−2 log₂ b. At b=1/2 the limit is three bits.

# THREE · The return distribution on the line

## THREE-70 · Conditional sharp order

Use the normalized function R and coefficients r_j of THREE-67. On ordinary RH,

    Σ_{j>N} |r_j|² ≍ N^(−1/2),
    Σ_{j≤N} j |r_j|² ≍ √N.

Consequently Σ j^p |r_j|² is finite exactly for real p<1/2. At the critical power its partial sums are comparable to log N. In particular unit total return probability coexists with infinite mean. No simplicity or spacing hypothesis is used.

The proof below uses standard one-variable complex analysis, the completed zeta product, the classical zero count, Stirling estimates and the elementary prime bound ψ(x)≤3x from the supplied paper. A short prime polynomial estimate is derived explicitly.

### The circle defect

Put u=1−r and

    D(u)=∫ (1−|R(r exp(iθ))|²) dθ/(2π)
        = Σ |r_j|² (1−r^(2j)).

The equality uses the one-bit theorem and Parseval. Let T>2 be chosen by T log T=u^(−1/2). We establish D(u)≍√u. In shifted coordinates write

    w=s−1/2=(3/2)(1+z)/(1−z)=x+iy,
    L₀(w)=ξ′/ξ(1/2+w),       V(w)=Re 1/(a+L₀(w)).

On RH, Re L₀>0. The defect at a point is

    1−|R|² = 4a Re L₀/|a+L₀|² = 4a V · Re L₀/(a+Re L₀).

### Upper bound

For |θ|≤1/T use 1−|R|²≤2 Re(1−R). The latter harmonic function is nonnegative. Its angular integral over the arc at radius r is bounded by a constant times 1/T times its value at r(1−1/T), by the Poisson kernel lower bound on the arc. At that real point s is of order T, so Stirling and the Euler series give L(s)∼(log T)/2. The contribution is O(1/(T log T)).

On the complement Julia's boundary inequality gives 1−|R(r exp(iθ))|²≤4u |R′(exp(iθ))|/(1+r). Indeed the boundary Schwarz–Pick inequality bounds |R(boundary)−R(interior)|² divided by the interior defect by u |R′|/(1+r), while the numerator is at least the squared defect divided by four. At a pole of L the quotient extends. The integrated boundary variation on this complementary arc is O(T log T). It maps to |y|≤C T and L₀(iy) is imaginary. Between consecutive zeros its imaginary part is strictly decreasing since its derivative there is −Σ_γ m_γ/(y−γ)² by the completed product. The Cayley quotient thus traverses at most one circle per interval. The classical zero count suffices. The second contribution is O(u T log T), yielding D(u)≪√u.

### A set of well-controlled times

There exists a fixed A sufficiently large such that for x₀=A/log T and a subset G of [T,2T] of length at least T/2,

    |L₀(x₀+it)−(log T)/2|≤(log T)/4.                         (R1)

Here is a derivation. Choose a sufficiently small fixed c>0, X=T^c, and s=1/2+x₀+it. Smooth the Euler sum by weights 1 up to X, log(X²/n)/log X up to X², then zero. Call the resulting sum of Λ(n)n^(−s) times these weights P. With K(v)=(X^(2v)−X^v)/(v² log X), Perron integration of −ζ′/ζ(s+v) K(v) on Re(s+v)=2 and shifting to Re(s+v)=−1 gives

    P=−ζ′/ζ(s)+K(1−s)−Σ_ρ K(ρ−s)+O(X^(−1−Re s) log T/log X).

For detail, the inverse integral of y^v/v² is log_+ y, giving the weights. The shifted vertical integral has the stated bound by the zeta functional equation and absolute series at real part 2. Horizontal ends can be taken through heights avoiding zeros by ≫1/log H using the classical O(log H) local count. The completed product gives O(log² H) there on the fixed horizontal strip by comparing to the value at real part two at that height, bounding distant differences by inverse squared ordinate distances and summing the unit neighborhoods. Thus the quadratic denominator removes the ends. The pole term K(1−s) is o(1). On RH

    Σ |K(ρ−s)| ≤ 2 exp(−cA)/(cA) · Re L₀(x₀+it)

by the Poisson form of the completed product. Take A large enough after c that the coefficient is ≤1/100.

Finally the mean square of P on [T,2T] is O((log X)²) with absolute constant for 0<c<1/8. The diagonal sum is bounded by Σ_{n≤X²} Λ(n)²/n ≪(log X)² by partial summation of ψ. For the mean off-diagonal use |log(n/m)|≥1/X² for unequal integers in range and Cauchy–Schwarz, giving at most 2X⁴/T times the diagonal. Choose c small enough that |P|≤(log T)/10 on at least half the interval by Chebyshev's inequality. The logarithmic derivative of the archimedean factor is (log T)/2+O(1) there by Stirling. Absorbing the small zero sum establishes (R1).

### Transfer to a thinner strip

Take x₁=1/(log T)². On G, V(x₀+it)≫1/log T. Its integral over G is therefore ≫T/log T. For the wider interval [T/2,3T] we also have

    ∫ V(x₁+it) dt ≪ T/log T.

Indeed move the integral of 1/(a+L₀) horizontally to x=2. The horizontal ends cost O(1) since the function has modulus at most 1/a. On the new line its magnitude is O(1/log T) by absolute Euler convergence and Stirling.

Use the half-plane Poisson formula for bounded positive harmonic V from x₁ to x₀. Contributions to the integral over G from outside [T/2,3T] are O(x₀) since V≤1/a. Inside that interval but farther than K x₀ from G, the integrated Poisson kernel is O(1/K) uniformly by its tail. Choose the fixed K sufficiently large. It follows that on the K x₀ neighborhood U of G,

    ∫_U V(x₁+iy) dy ≫ T/log T.

At each y in U the positive harmonic function Re L₀(x₀+iy) is ≫_K log T by horizontal-line Harnack comparison with (R1) (same x₀, imaginary coordinates separated by at most K x₀). Equivalently compare the Poisson kernels in the sum over zeros. At x₁ its value is at least x₁/x₀ times the value at x₀ by the same kernels. This is bounded below by a positive constant.

The circle |z|=1−u maps to a circle centered at c₀=(3/2)(1+r²)/(1−r²) on the x-axis, radius 3r/(1−r²), with center squared minus radius squared 9/4. For y∈U the small-x branch is x=(y²+9/4)/(c₀+sqrt(c₀²−9/4−y²))≍u T²=x₁. Thus Harnack's inequality preserves both lower comparisons at the circle. The angular Jacobian is comparable to T^(−2) there, from z=(w−3/2)/(w+3/2) and dx/dy=O(T/c₀). The defect formula now yields D(u)≫1/(T log T)=√u.

### Passing to tails

The factors 1−(1−u)^(2j) are comparable to min(1,ju). At u=1/N the upper estimate gives both upper bounds. At u=ε/N the contribution of j≤N is O(ε/√N) by the truncated mean bound. Compare with the lower estimate of order √ε/√N for a sufficiently small fixed ε. This establishes the tail lower bound. At u=K/N with K large fixed, the contribution of j>N is O(1/√N), smaller than the lower estimate by a fixed factor. This gives the lower bound for the truncated mean. Summation by parts then gives the claimed moment threshold and logarithmic critical growth.

## THREE-71 · Independent interpretation

The proof of this return law uses RH, while the identity of total energy with the RH criterion was established by equivalence. In particular an independent estimate Σ_{j>N}|r_j|²=O(N^(−1/2)) would itself imply RH by THREE-67. No such independent bound has been assumed as evidence here.

# THREE · Two tests with different resolution

## THREE-72 · The pressure deficit

H_d and r_j are from THREE-67. On RH set D_d=1−Σ_{j≤d}|r_j|². For d≥1,

    D_d ≤ 2−2^H_d ≤ 2 D_d.

Indeed the first rotation leaves h=R/z. Its triangular convolution T through degree d−1 is a contraction since h is inner. The squared minimum cost subject to constant one is the reciprocal of the top left entry of (I+T*T)^(−1). Taking Q=1 gives the upper cost 2−D_d. Write S=I−T*T, 0≤S≤I, S₀₀=D_d. Since 1/(2−x)≤(1+x)/2 for 0≤x≤1, the lower cost is 2/(1+D_d). This establishes both inequalities. In particular THREE-70 implies 1−H_d≍1/√d. Even for a general germ with f(0)=1, the trial Q=1 shows that crossing the graph threshold implies a return-energy crossing by the same degree.

## THREE-73 · Arithmetic computation

pressure.py implements the two tests through degree 64 using SAMcalc outward ternary intervals. All printed integer pairs enclose the stated quantity in units 10^(−18). At degree 64 the return energy is in [.987270856458993108,.987270856458993109], and the product after the first rotation in [1.986577135747925432,1.986577135747925433]. Both are increasing prefix records and hence pass throughout that range. The initial rotation c₁ after c₀=1 lies in [.992858948494740177,.992858948494740178]. The tests use no ordinate inputs.

**Reproduction details.** Run python3 -B pressure.py and compare pressure.log. K=420 ternary places. The finite digit extension from jumps.py supplies the jumps through 640. Recover primes by THREE-67, form log n=Σ_{l|n} Λ(l), and compare every interval with native_log. This realizes the logarithms for Euler acceleration of eta. Euler order 640 is used for the Taylor list of η(2+u). On |u|=1 the integral estimate from THREE-42 gives at most 8·2^(−640) for its omitted tail and hence for each coefficient. Divide the derivative list by the value list and subtract the logarithmic derivative of 1−2^(−1−u). For ψ₀(1+u/2) use coefficients (−1)^(j+1)ζ(j+1)/2^j at j≥1, with the same Euler acceleration on the real eta values and tail ≤2^(−640). The constant is minus Euler's constant. The latter is enclosed by Euler–Maclaurin at 1024 using the harmonic expansion through B₁₉₀ and absolute next term B₁₉₂/(192·1024^192), the usual alternating harmonic remainder (also obtained by expanding the positive integral kernel for the digamma remainder). Insert the rational terms and log π. The substitution u=3z/(1−z) sends u^j to coefficients 3^j binom(n−1,j−1) for n≥j≥1. Divide by the computed constant a and apply the rotation and renewal recurrences. The data are an arithmetic construction with standard analytic acceleration. A finite list of digits alone would not specify the tail of an arbitrary source.

## THREE-74 · A quartet control

To L(s) add simple poles at 1/2±ε±it with residue one, counting collisions when ε=0. Renormalize by the resulting value at 2. This is the logarithmic derivative of multiplying ξ by a symmetric quartic. The input here is a model perturbation. perturb.py uses the same enclosures and exact rational parameters. With w=s−1/2, each conjugate pair contributes 2(w−x)/((w−x)²+t²) for x=±ε. The first columns below are the first degree where the respective record exceeds its limit. A dash means no crossing through 64.

| t | ε | return energy | graph cost |
|---|---|---|---|
|1|0|—|—|
|1|.1|34|—|
|1|.25|3|3|
|1|.4|2|2|
|2|0|—|—|
|2|.1|—|—|
|2|.25|10|37|
|2|.4|5|6|
|5 or 10|0, .1, .25, .4|—|—|

No conclusion about the unperturbed later coefficients is inferred from the controls. Run python3 -B perturb.py and compare perturb.log.

## THREE-75 · Resolving a small symmetric displacement

Assume ordinary RH for the original ξ and fix t>0 away from an original zero ordinate. Let D_R(ε) and D_G(ε) be the first strict return and graph crossings after the quartet addition above. Write b=3/2, let a₀ be the normalized experiment's **unnormalized** logarithmic derivative at 2 with the quartet at ε=0, and c=b a₀/(b²+t²). As ε decreases to zero,

    D_R(ε) ∼ log(1/ε)/(2 c ε²),          D_G(ε) ≍ ε^(−4).

This concerns the designed displacement model, with no assumption about actual spacings among zeta zeros.

### Local pole and uniform remainder

Write L_ε for the shifted logarithmic derivative in the w variable including the quartet, a_ε=L_ε(b), R_ε=(L_ε−a_ε)/(L_ε+a_ε), and h_ε=R_ε/z. At ε=0 the new pair lies on the line and h₀ is inner. Its squared coefficient tail from index d onward is comparable to d^(−1/2) by THREE-70 because the additional paired terms preserve positivity, add finitely many variation intervals and are O(1/T) on the large-height good set, leaving the proof unchanged.

Near w=it put v=w−it and write L_ε=2v/(v²−ε²)+A_ε(v) with analytic A depending analytically on ε². Then

    R_ε = 1−2a_ε(v²−ε²)/[2v+(v²−ε²)(A_ε(v)+a_ε)].

By the implicit function theorem the denominator has a unique nearby zero v=(A₀(0)+a₀)ε²/2+O(ε⁴). Since A₀(0) is imaginary, this gives a disk pole p and its distinct conjugate with

    |p|=1−c ε²+O(ε⁴),       |Res_p h_ε| ≍ ε².

The modulus formula follows from z=(w−b)/(w+b). Away from fixed small neighborhoods of ±it the change in L is uniformly O(ε²) on the right, and Re L₀≥0, so no other poles of R_ε occur and R_ε−R₀=O(ε²) uniformly there. Around each added pair subtract its simple polar part. Analytic division of the displayed denominator by v−v(ε²) gives a regular remainder analytic in v and ε² on a fixed smaller neighborhood. Dividing by z at zero is harmless since both returns vanish there. Thus on the disk

    h_ε=h₀+e_ε+u/(z−p)+conj(u)/(z−conj(p)),   ||e_ε||∞=O(ε²),    |u|≍ε².

### Return crossing

At the first d coefficients the two polar parts have squared norm comparable to ε² |p|^(−2d) once d ε²→∞. The geometric diagonal sums give this value and the mixed sum is O(ε⁴ |p|^(−2d)) because the limiting arguments are distinct. Their inner product with the first d coefficients of h₀+e_ε is O(ε² |p|^(−d) log(d+1)). Indeed the partial sums of a bounded analytic function on the unit circle are O(log(d+1)) by the L¹ norm of the geometric Dirichlet kernel. Apply summation by parts to the increasing weights |p|^(−j). The regular perturbation alone changes the squared partial norm by O(ε²).

Take d the nearest integer to (1±η) log(1/ε)/(2c ε²), for fixed 0<η<1. The polar squared norm is comparable to ε^(1∓η), and its cross term is smaller in order. The baseline deficit is comparable to ε/sqrt(log(1/ε)). Hence the smaller degree passes and the larger fails. Monotonicity establishes the first asymptotic.

### Graph crossing

Let B be the two-factor Blaschke product with zeros p and conjugate p. Then I=B h_ε is inner by the decomposition and unit boundary modulus. Write τ_d(J) for the squared tail of a Hardy function J from slot d. For d on the scale C ε^(−4), fixed C>0,

    τ_d(I) ≳ d^(−1/2),        τ_d(B I) ≲ d^(−1/2),

with comparison constants independent of fixed C once ε is sufficiently small for that C. For the first estimate, multiplication by B cannot reduce the tail norm of h₀ since it preserves full norm and contracts the prefix. The term B e_ε has norm O(ε²). The two remaining products B/(z−p) and B/(z−conj p) are rational with tail exponentially small on this scale by Cauchy on |z|=1+c ε²/2, with at most polynomial losses in 1/ε. For the second estimate use the same decomposition with B² and split h₀ at d/2. Its late part has norm O(d^(−1/4)), while multiplication of its early polynomial by B² contributes only an exponentially small tail by the same circle estimate applied to coefficients of B². These arguments also apply with integer rounding of d.

The degree d graph test after rotation is the minimum of ||Q||²+||P||² for length d with Q(0)=1, P=h_ε Q modulo z^d. Truncating B/B(0), I/B(0) gives an upper bound (2−τ_d(I))/|B(0)|². Since |B(0)|²=|p|⁴=1−4cε²+O(ε⁴), this passes for small fixed C.

For the reverse bound take a minimizing pair of bounded norm, guaranteed by that trial. Then I Q=B P modulo z^d. At p the omitted tail error is O(|p|^d/sqrt(1−|p|²)) by the inner norm bounds. Moreover |I(p)|=|u B′(p)| is bounded below since |u|≍ε² and the second Blaschke factor has modulus tending to one there. The same holds at its conjugate. Adjust Q by a degree-two interpolant preserving Q(0)=1 to vanish at both points, with exponentially small norm cost. The interpolation nodes stay separated. Write the corrected function as B g. It has ||g||=||Q|| up to exponentially small errors and g(0)=1/B(0). The norm of P dominates the prefix norm of I Q by contraction of multiplication by B. Thus the graph cost is at least

    [2−2τ_d(B I)]/|B(0)|² − exponentially small error

by the contraction estimate of THREE-72 on the inner function B I with input g. Terms of g beyond the first d only increase the input norm. This exceeds two for sufficiently large fixed C. Monotonicity establishes the second order estimate.

# THREE · The prime distribution in a one-way Fourier tail

## THREE-76 · One shift, two directions

Fix b>0, h>0 and σ=1/2+h. Put s(z)=1/2+b(1+z)/(1−z) and

    G_h(z)=ξ(s(z)−h)/ξ(s(z)+h).
    g_h(θ)=G_h(exp(iθ))=conj ξ(σ+iy)/ξ(σ+iy),    y=b cot(θ/2).

Take removable values where necessary. Let c_j be the bilateral Fourier coefficients in the convention Σ c_j exp(ijθ). This is a different receiver from the log derivative of THREE-67. Its modulus on the circle is one. The unconditioned answer is strongly directional. As N→∞,

    Σ_{j>N} |c_j|² ∼ (√b/π) √(log N/N),
    Σ_{j<−N} |c_j|² = O_{b,σ}(N^(−1/2−η))

for some η>0 depending on σ. A sharper positive-tail formula below gives a power saving after an explicit mixture of cutoffs. It reveals a probability law on rational numbers.

The presence of **any** negative coefficients has separate arithmetic significance. Ordinary RH holds iff every negative coefficient vanishes for every h>0. It suffices to require this along any sequence of positive h tending to zero. To see the forward implication pair the centered zeros of the completed product. In the right half-plane w=s−1/2, a denominator node at d=ρ−1/2−h pairs with numerator node −conj d. On RH each factor (w+conj d)/(w−d) has modulus below one. Group conjugate pairs to use the convergent even product for ξ(1/2+w), so the quotient is bounded by one. This also holds for h≥1/2 without RH, and more generally if all Re ρ≤σ, by the same reflection pairing with symmetric height truncation. The bounded analytic quotient has no negative coefficients.

Conversely a unimodular boundary function with no negative coefficients extends to a bounded analytic function by Poisson integration. It agrees with G_h across every regular arc by local continuation (the analytic difference has continuous zero boundary values there and extends by reflection). If there is a fixed zero with real part β>1/2, then for all sufficiently small h>0 the denominator has an interior zero at s=ρ−h and the numerator there is ξ(ρ−2h)≠0 by isolation. This contradicts analyticity. Thus a small negative tail by itself cannot replace complete absence of the negative direction.

## THREE-77 · An explicit probability law for the full asymptotic

Let W(x)>0 solve W exp W=x for x>0. For coprime positive integers m,n put

    λ=log(m/n),
    a_{m,n}= μ(n) (mn)^(−σ) / [ ζ(2σ) ∏_{p|n}(1−p^(−2σ)) ].

The weights |a_{m,n}|² sum to one. With expectation under these weights,

    Σ_{j>N}|c_j|² = (1/π) √(b/N) E √W(bN exp(−2λ)/π²)
                     + O_{b,σ}(N^(−1/2−η)).                       (F1)

The shift can be arbitrarily small but is fixed before taking N→∞. There is no claimed uniformity as h decreases to zero. We give the proof in detail to distinguish the arithmetic phase from its archimedean carrier.

### Step 1. Short rational-frequency representation of the phase

For y away from zeros let Z(y)=conj ζ(σ+iy)/ζ(σ+iy). Define H=floor(N^(1/400)), K=floor(H^e) for a sufficiently small fixed e>0 depending on σ. Write

    Z_{H,K}(y) = (Σ_{m≤H} m^(−σ+iy))(Σ_{n≤K} μ(n)n^(−σ−iy)).

For T≥N^.45 the mean squared error on [T,2T] is O(N^(−c)) with c>0 depending only on σ, and likewise at negative heights. Here are elementary estimates establishing this.

Take σ₀=min(σ,3/4)>1/2. There are constants κ>0 and C such that the normalized L² error of the length-H zeta sum is at most C(H^(1/2−σ₀)+T^(−κ)). Indeed truncate first at M=floor(T^(1+v)) where v>0 is small enough that (1+v)(2−2σ₀)<1. In the Euler–Maclaurin formula the integral term is O(M^(1−σ₀)/T), the endpoint corrections are O(M^(−σ₀)) for each fixed order, and the remainder after sufficiently many derivatives l is O_l(M^(1−σ₀)(T/M)^l). On the remaining polynomial from H to M the diagonal mean square is O(H^(1−2σ₀)). The off-diagonal is O(T^(−1) M^(2−2σ₀) log M), by |log(m/n)|≥(m−n)/m for m>n, splitting n≤m/2 and n>m/2. This establishes the estimate.

Let M_K be the second polynomial in Z_{H,K}. The crucial equality is

    |Z−conj(ζ) M_K|=|1−ζ M_K|.

It avoids dividing by values near zero. Replacing ζ on both sides by its H-sum costs at most K times the preceding L² error. Choose e small enough that this is a negative power of N. In the product without conjugation the coefficients after the constant vanish through K by Möbius inversion, and thereafter have magnitude ≤τ(n)n^(−σ), τ the divisor count. Its mean square after removing the constant is O(Σ_{n>K} τ(n)² n^(−2σ))=O(K^(−c₁)) by the elementary divisor bound τ(n)≪_ε n^ε. The off-diagonal is absorbed since length HK gives relative cost O((HK)²/T) by the same spacing bound and Cauchy–Schwarz. This establishes the asserted approximation without zero-density assumptions.

Group the conjugated product into reduced ratios m/n. The finite coefficient is

    a^{H,K}_{m,n}=(mn)^(−σ) Σ_{l≤min(H/m,K/n)} μ(ln) l^(−2σ).

Here μ(ln) denotes the Möbius function of l times n. The infinite sum gives the displayed a by the Euler product. Finite and infinite coefficients are bounded by ζ(2σ)(mn)^(−σ). Their ℓ² difference, even with weight 1+|λ| in the squared sum, is O(K^(−c₂)) for some c₂>0. Split at m,n≤√K, where the omitted l-tail is O(K^((1−2σ)/2)), and use the summable bound elsewhere. Independently the infinite squared weights factor over primes. For each q=p^(−2σ) the local mass at exponent zero is (1−q)², at positive exponent j it is (1−q)² q^j, and at exponent −1 it is q. These sum to one. This establishes normalization.

### Step 2. The only angular region that matters

Let T₀=N^(1/2−δ), with 0<δ<.05 chosen much smaller than the power saving c of Step 1. Use the arc |y|≥T₀, i.e. 0<|θ|≤2 arctan(b/T₀) in [−π,π]. On this arc the mean-square approximation of Step 1 and |dθ/dy|≤2b/y² give integrated squared error O(N^(−c)/T₀). Multiplication by a phase of modulus one preserves this bound.

On the complementary arc the total variation of g_h, including the cuts, is O(T₀ log T₀). Indeed differentiating its phase in y gives −2 Re L(σ+iy). The Hadamard expansion bounds the absolute integral by the sum of integrals of |σ−β|/((σ−β)²+(y−γ)²), with zero contribution for β=σ away from removable points. Every zero at |γ|≤2T₀ costs at most π, and the others cost O_σ(T₀/γ²). Classical zero counting establishes the variation bound. For a bounded function of total variation V the squared Fourier tail outside ±N is O(||g||∞ V/N) as seen by integrating the squared increment over shifts between 0 and 2π/N, using the L¹ translation bound V times shift, and applying Parseval (the mean multiplier is bounded below for |j|>N). Thus the complementary arc costs O(N^(−1/2−δ) log N) in squared norm. These bounds hold with no hypothesis on zero locations.

### Step 3. A single frequency has a sharp moving cutoff

On the small arc write the remaining phase as

    v_λ(θ) = [conj A(σ+iy)/A(σ+iy)] exp(iλ y),
    A(s)=s(s−1) π^(−s/2) Γ(s/2)/2.

All finite frequencies have |λ|≤(log N)/400. Stirling's formula with differentiated remainder and y=b cot(θ/2) give the angular phase derivative

    (2b/θ²) [log(b/(π|θ|))−λ] + O_{b,σ}(log N+|log|θ||).

It is positive and strictly decreasing in |θ| on this arc for large N. For clarity, differentiating in y first gives −log(|y|/(2π))+λ+O_σ(y^(−2)), with derivative −1/y+O_σ(|y|^(−3)). These estimates imply both assertions. The leading angular derivative equals N at

    θ_λ = √[b W(bN exp(−2λ)/π²)/N] ≍ √(log N/N).

Let P_{>N} denote the positive-frequency tail projection. The L² difference between P_{>N} of the arc-restricted v_λ and v_λ cut to |θ|<θ_λ has squared norm

    O(θ_λ N^(−1/12) + N^(−11/12)).

To verify, remove the transition intervals ||θ|−θ_λ|≤θ_λ N^(−1/12). Their total length gives the first term, by contraction. On the inner pieces the phase derivative exceeds N by at least a constant times N^(11/12). For modes j≤N the first-derivative oscillatory integral bound is O(1/(N^(11/12)+N−j)) on each monotone piece, by integration by parts (take an endpoint limit at zero). Sum the squares. On the outer pieces use j>N and the reverse gap. This gives the second term. The same argument with all j<−N over the entire small arc gives squared norm O(1/N).

### Step 4. Summation and orthogonality

The sum of absolute polynomial coefficients is ≤HK≤N^(1/200), so the triangle inequality preserves a power saving relative to N^(−1/4) in the L² errors. In the squared norm of the sum of cut waves the diagonal is Σ |a^{H,K}_{m,n}|² θ_λ/π. Distinct reduced ratios have log separation at least 1/(HK) by the integer cross-products. The mixed integral is over |θ| below the smaller cutoff, where the carrier cancels. Substituting y and integrating exp(i(λ−λ′)y) against 2b/(b²+y²) gives O(HK log N/N). Thus all mixed terms together are O((HK)^3 log N/N). The diagonal is O(√(log N/N)). Cauchy–Schwarz now absorbs the previous L² errors into a negative power relative to N^(−1/2). Replacing finite coefficients by infinite ones uses Step 1 and θ_λ≪_b√((1+log N+|λ|)/N), valid for all λ. This establishes (F1) and the negative tail estimate. Dominated convergence gives the leading constant in THREE-76.

## THREE-78 · The first arithmetic correction

Put L=W(bN/π²). The probability generating function near v=0 is

    E exp(vλ) = ∏_p [1−2q+q p^(−v)]/[1−q p^v],      q=p^(−2σ).

This follows by summing the local exponents of Step 1. It implies E λ=0 and E λ²=2Σ_{n≥2} Λ(n)² n^(−2σ), with all moments finite by exponential integrability. Differentiating the cutoff twice in λ and applying Taylor's theorem gives

    π √(N/(bL)) Σ_{j>N} |c_j|²
       = 1 − L^(−2) Σ_{n≥2} Λ(n)² n^(−2σ) + O_{b,σ}(L^(−3)).

Indeed the relative first derivative at zero is −1/(1+L) and the second is (1−L)/(1+L)^3. The third derivative relative to √L is O(L^(−3)) throughout |λ|≤L/4 by W′(x)=W(x)/(x(1+W(x))). The omitted part has exponentially small mass. More generally repeated differentiation shows that the j-th derivative at zero, divided by j!√L, has leading term binom(1/2,j)(−2)^j L^(−j). The chain rule is the operator −2W/(1+W) times differentiation in W. All lower-order corrections are rational functions after dividing by √L. The same tail argument at each fixed order gives a triangular expansion that determines every moment from the full asymptotic. Exponential integrability then determines the probability law. This statement uses exact asymptotic information, with no stability guarantee for recovering high moments from finite data.

## THREE-79 · Numerical comparison

chirp.py uses SAMcalc prime enumeration in a truncated Euler product to 127, shifted Stirling evaluation with seven correction terms, and midpoint FFT grids of 2^18 and 2^20. It tests the absolutely convergent cases σ=6,8 and two b choices. These shifts have no negative modes in exact continuum data. The nonzero FFT negative half at σ=6,b=1.5 falls from .0017935 to .0009667, diagnosing grid aliasing. At N=16384 the fine-grid tail proxy 1−Σ_{0≤j≤N}|c_j|² times √(N/log N) is .30629 versus the ultimate constant .38985. The finite correction through W is essential for interpreting this slow approach. See chirp.log. This floating comparison is outside the proof. The private NumPy implementation uses no SciPy dependency (SciPy was unavailable).

# THREE · A finite band that reads signed arithmetic

## THREE-80 · Recovery without an infinite tail

Keep b>0 and σ>1/2 fixed as in THREE-76. For N large take L=W(bN/π²), Y=2√(bN/L), and let B_N be Fourier projection onto N<j≤64N. Write U(y)=conj A(σ+iy)/A(σ+iy), with A the gamma and elementary factor in THREE-77. Select a nonnegative smooth weight ψ supported on [1.5,5], of integral one. For example the normalized sixth power of sin(π(u−1.5)/3.5) there, zero outside, is C⁵ and sufficient. Define the linear measurement

    D_N(x)= ∫ ψ(u) (B_N g_h)(2 arctan(b/(Yu))) conj U(Yu) exp(−ixYu) du.

It needs only positive coefficients from that band. With coprime integers m,n≤N^α, λ=log(m/n), and |t|≤N^α, there exist α,η>0 depending on σ such that uniformly

    D_N(λ+t/Y) = a_{m,n} ∫ ψ(u) exp(−itu) du + O(N^(−η)).       (S1)

Take α smaller if necessary so 2σα<η. The error is then smaller in order than every nonzero amplitude in this box. This recovers even a vanishing Möbius value among neighbors with nonzero values. At t=0, for example, D_N(−log 2)/D_N(0) tends to −2^(−σ)/(1−2^(−2σ)), D_N(log 2)/D_N(0) to 2^(−σ), and D_N(−log 4)/D_N(0) to zero. Positive and negative here concern ratios. The input modes all have positive index.

**Derivation.** As a circle inner product the test vector is 2π ψ(y/Y)|dy/dθ| U(y) exp(ixy)/Y supported on the positive arc. Its phase derivative divided by N is

    u² (1+(2 log u−2x)/L) + o(1)

uniformly, since log(Y/(2π))=L/2. For |x|≤.01 log N it lies strictly between 1 and 64 with fixed margins. In the variable u, the amplitude after changing measure is ψ, and the derivative of the phase minus jθ has magnitude ≫ (N+|j|)/Y for j outside the band. Derivatives through order three are bounded by constants times the same scale, by Stirling and θ=2 arctan(b/(Yu)). Two integrations by parts give an outside coefficient O((Y/(N+|j|))²). The outside projection has norm O(Y²/N^(3/2)), so replacing B_N g_h by g_h in D_N has at most that error by Parseval and unit norm.

Now use the short rational approximation in THREE-77 Step 1 on this fixed range of u, at a cost O(N^(−c/2)). Choose α smaller than half the growth exponent of K and below .001. Every other reduced ratio in the polynomial is separated from λ by at least 1/(H N^α), by cross multiplication. After the t/Y shift the separation is still at least half this for large N. Integration by parts costs O(H N^α/Y) per frequency, and the sum of absolute coefficients is ≤HK. For the matching ratio the tail in the l-sum costs O((K/N^α)^(1−2σ)). These give an η uniform for all sufficiently small α. This establishes (S1). The infinite-product coefficient formula requires no hypotheses on zeros.

**Sharper unsmoothed comparison.** Instead pair B_N with the unrestricted U(y) exp(iλy), using the smaller band (N,4N]. For each fixed rational ratio the result divided by (θ_λ(N)−θ_λ(4N))/π tends to the same a with power error. Indeed project both inputs onto >N. The test carrier admits Step 3 of THREE-77, and on the complementary arc its variation is O(T₀ log T₀), with a removable quotient at y=0 if σ=1. The mixed integrals and diagonal of Step 4 now give a θ_λ(N)/π plus power error. Subtract the corresponding 4N identity. The difference of cutoffs is asymptotic to half the first. This measurement requires no local window but the nearby ratios can interfere strongly at finite N.

## THREE-81 · Finite band experiment and sign correction

Use σ=2, b=1.5 and the finite product through 127. With N=2048 and the sixth-power window, Y=53.54815. The two midpoint grids of lengths 524288 and 2097152 agree to displayed precision. Read columns as measurement from the band, measurement using every mode, and exact product prediction rounded.

    m/n     band         full         target
    1       .92396444    .92396444    .92393843
    2       .23091269    .23091269    .23098461
    1/2    −.24632486   −.24632486   −.24638358
    1/3    −.10377179   −.10377179   −.10394307
    1/4     .00009585    .00009585    0
    1/6     .02805668    .02805666    .02771815
    3/2    −.02764943   −.02764943   −.02737595

For comparison the rectangular band (16384,65536] on the fine grid reads .2520126 at 2 and −.0740549 at 1/3. Its first implementation multiplied the phase by the Euler contribution a second time while constructing the carrier. The signs at 2 and 1/2 reversed. See demod_initial.py and demod_initial.log for that fault, demod.py and demod.log for the corrected sign, smooth.py and smooth.log for the final window. All three use chirp.py and SAMcalc prime enumeration. The tests use finite products and floating arithmetic. A finite product uses the displayed a with its normalization product only over included primes and zero if either integer has another prime divisor. The theorem uses the full ζ.

## THREE-82 · What happens to the probability law near the critical line

Under the squared weights of THREE-77 put ε=2σ−1. Then

    (ε log m, ε log n) → independent unit exponentials in distribution,
    ελ → the density exp(−|x|)/2.

The joint moment generating function near the origin tends to 1/((1−v)(1−w)). Indeed each local factor is (1−q)²/(1−q p^(εv))+q p^(εw). On extracting ζ(1+ε−εv) ζ(1+ε−εw)/ζ(1+ε)² from the product, the residual factors tend individually to one and are 1+O(p^(−2)) uniformly for |v|,|w|≤1/2. This follows by cancellation of the three first-order terms, since q, q p^(εv), q p^(εw) are all ≤1/p in modulus. The pole at one gives the limit. The same formula for a small fixed complex neighborhood gives convergence of all moments. In particular the arithmetic coefficient of L^−2 in THREE-78 grows in magnitude like ε^−2. This identifies the scale of loss of uniformity of that coefficient. It leaves open the joint limit ε log N bounded for the actual measured tail, which requires uniform estimates beyond fixed σ.

# THREE · A moving line and a single reverse coefficient

## THREE-83 · Measure all zeros on any vertical line by displacing it

Use THREE-76 with b>0 and permit real h, assigning removable values on the circle. Denote the normalized circle norm by ||·||₂. Write d=β−1/2 for a zero ρ=β+iγ, and repeat every zero according to its multiplicity. Put

    M(h)=4b Σ_{d=h} 1/(b²+γ²).

For every fixed real h, as δ↓0,

    ||g_{h±δ}−g_h||₂²/δ → M(h).                                  (M1)

For displacement +δ the entire limit comes from strictly positive Fourier indices. For displacement −δ it comes from strictly negative ones. In particular M(0) measures only the zeros on the critical line. For b>1/2,

    M(0) ≤ 4 L(1/2+b),          L(s)=ξ′(s)/ξ(s),

with equality iff ordinary RH, since the remaining terms in the real Hadamard sum are strictly positive. The value of b can also vary. This is a Poisson transform of the counting measure at each displacement.

**Proof.** Write w=b(1+z)/(1−z), so w=iy on the boundary. In the symmetric completed product group by |γ| and include all reflected zeros. The ratio g_h is the product of

    R_{h−d}(y−γ),      R_a(t)=(it−a)/(it+a),

with R₀=1. Indeed the numerator zeros have centered real parts d+h which, on relabeling d by −d in each group, are h−d. The leading factors of the grouped polynomials cancel. This uses the even product for ξ(1/2+w), with conjugate ordinates grouped.

A single factor changes in absolute value by at most min(2,2δ/|t|), by differentiation in a. On a fixed compact y-interval the factors not crossing there have a smooth, uniformly converging product for sufficiently small δ, once the crossing factors are removed. This follows also by grouping γ and −γ in the logarithmic derivative in a, whose distant terms are O_h((1+|y|)/γ²). At each crossing of multiplicity m the local difference, after division by g_h, is R_{±δ}(t)^m−1 up to O(δ). Outside disjoint small neighborhoods it is O(δ). The normalized angular measure is

    dν(y) = b dy/[π(b²+y²)].

On scaling t=δu we use

    ∫_ℝ |R_1(u)^m−1|² du = 4πm.

For example expand the squared modulus as 2 Re(1−(1−2/(1+iu))^m). The first real term integrates to 4πm, and ∫(1+iu)^−k du=0 for integer k≥2 by antiderivatives. The opposite sign gives the conjugate. This yields (M1) locally by dominated convergence.

For clarity, the following bound justifies the unlimited height range, even if infinitely many different shifts accumulate at h. On T≤|y|≤2T, T large, the zeros |γ|>4T cost O_h(δ log T) pointwise by the grouped derivative estimate and zero counting. Those |γ|≤4T and |y−γ|≥1 cost O(δ log² T) pointwise by summing the standard O(log T) count per unit interval against inverse distance. For the others, square the sum of individual bounds using Cauchy–Schwarz with O(log T) terms. Each squared bound has integral O(δ) in dy, and O(T log T) zeros occur. Thus the squared integral against ν on that shell is

    O_{b,h}((δ log² T+δ² log⁴ T)/T).                              (M2)

The dyadic sum beyond large T, divided by δ, tends uniformly to zero for 0<δ≤1. This also justifies approximating the full difference up to o(√δ) in norm, in the iterated limit, by finitely many waves g_h(γ)[R_{±δ}(y−γ)^m−1]. Here g_h(γ) means the boundary value at ordinate γ. Replacing the smooth local multiplier by its central value has squared error o(δ) by the same rescaling. Each positive wave extends bounded analytically in Re w>0. Each negative one is its conjugate apart from the constant multiplier. Their constant coefficients are O(δ) by evaluation at w=b. Contractivity of projection gives the direction assertion.

## THREE-84 · Reverse amplitude at zero shift

At h=0, g₀=1, so (M1) gives Σ_{j<0}|c_j(δ)|²=o(δ) **unconditionally**. Information on zeros away from the line survives one scale deeper. For k≥1 put

    z_ρ=(d+iγ−b)/(d+iγ+b),  A_ρ=(1−z_ρ)²/(2b)=2b/(b+d+iγ)²,
    S_k=Σ_{d>0} A_ρ z_ρ^(k−1).

These sums converge absolutely. Then

    lim_{δ↓0} c_{−k}(δ)/δ = −2 S_k.                                (M3)

For b=3/2 the first limit is strictly positive if a right zero exists and zero otherwise. In fact every individual Re A_ρ<0, since |γ|>b+1/2 by the standard first-zero bound, and the conjugate ordinates pair. An elementary substitute for that bound uses Σ Re(1/ρ)=1+γ_E/2−log(4π)/2<.024. A zero with β≥.5, |γ|≤2 would alone contribute at least .1. Thus ordinary RH is equivalent to vanishing of this one derivative. The derivative is a real scalar and no subtraction between oppositely signed right-zero contributions occurs.

**Proof of (M3).** First work against any smooth circle test function, with a smooth height cutoff. At any finite height split g_δ into line factors (d=0) and paired factors (±d, d>0). The latter have product D_δ, equal to one at δ=0 and smooth on this compact interval for δ sufficiently small. There

    (D_δ−1)/δ → −2 Σ_{d>0} [1/(iy−d−iγ)+1/(iy+d−iγ)]

uniformly with symmetric ordinate grouping. The full line product B_δ is inner by the argument of THREE-76 and converges to one almost everywhere. To extract negative modes use (g_δ−B_δ)/δ=B_δ(D_δ−1)/δ. It remains to justify removal of the cutoff **in weak tests**, since an absolute derivative bound at every height would impose extra assumptions on d.

Here are the details. Use a smooth dyadic partition in |y| on the tail, supported on shells T≤|y|≤4T with derivatives O(1/T). In dy the test weight W, including ν and a fixed Fourier factor, satisfies |W|≪T^−2 and |W′|≪T^−3. For g_δ or B_δ separately, remote paired ordinates |γ|>8T contribute O(δ log T) pointwise to the difference from the truncated product. For |γ|≤8T group at each ordinate the factors for ±d into a single unit wave F and take individual line factors for d=0. Every such F equals one at δ=0 and satisfies

    |F−1|≤min(2,4δ/|y−γ|),   F(γ−t)=conj F(γ+t).

Replacing the product minus one by Σ(F−1) costs pointwise at most (Σ |F−1|)² by telescoping. By exactly the close and distant split in (M2), its integrated cost is O_b(δ log⁴ T/T). For each linear term the real part is −|F−1|²/2. Thus its integral against W is O(δ/T²). For the imaginary part integrate symmetrically about γ, replacing W by a difference bounded by O(t/T³) for 0<t≤12T, zero beyond. This again gives O(δ/T²). Multiplication by O(T log T) terms and dyadic summation justifies removal of the cutoff uniformly after division by δ. The same oddness bound with 4/|t| applies directly to the derivative pair, which is purely imaginary, also for arbitrary finite symmetric subsets. Hence termwise full-circle integration of the grouped derivative is valid.

Finally 1/(w−d−iγ) has its disk pole at z_ρ, with principal part A_ρ/(z−z_ρ). Its negative coefficient is A_ρ z_ρ^(k−1). The reflected summand is analytic and bounded on the closed disk, including the removable point z=1. The line product has no negative coefficients for any δ>0. This yields (M3).

The result distinguishes three measurements. The large-index tail at fixed h in THREE-77 reads the Euler coefficients, the first displacement energy in (M1) reads mass exactly on a line, and the first reverse amplitude (M3) sees the complementary right zeros with strictly positive weight. An arithmetic argument forcing that amplitude to be o(δ) remains open.

## THREE-85 · The full second-order limit, including infinite energy

With b>0 fixed and S_k as in THREE-84,

    lim_{δ↓0} δ^−2 Σ_{k≥1}|c_{−k}(δ)|² = 4 Σ_{k≥1}|S_k|²          (M4)

in [0,∞]. Its finiteness is equivalent to

    ∫ [Σ_{d>0} d/(d²+(y−γ)²)]² dν(y) < ∞.                         (M5)

In particular the negative energy lies between the scales δ² and o(δ) off RH for b=3/2, in the sense of a positive lower bound times δ² and a little-oh upper bound at scale δ. The possible infinite limit in (M4) is governed by how close the right zeros can come to the line and to one another.

**Proof of the criterion.** Discard a fixed finite set of low zeros for this part. For all remaining d>0 write −A_ρ=p_ρ+i q_ρ with p_ρ comparable to b/(b²+γ²) and |q_ρ|≤p_ρ/2. The series Σ A_ρ/(1−z_ρ u) has Taylor coefficients S_k starting at k=1. At any radius r<1 the squared norm of the series with q in place of A is at most 1/4 that with p, by expanding in pairs. The scalar product has kernel 1/(1−r² z_ρ conj z_{ρ′}), whose real part is positive. Hence the p-series belongs to H² iff the original series does. Twice the real part of the p-series on radial circles minus Σp is the Poisson smoothing of the L¹ density

    Σ p_ρ (1−|z_ρ|²)/|e^(iθ)−z_ρ|²

up to reflection θ↦−θ. This density belongs to L² iff the p-series belongs to H², by Fourier coefficients. In ordinate coordinates each Poisson kernel equals d(b²+y²)/(b(d²+(y−γ)²)). On |y−γ|≤1, multiplying by p gives a summand comparable to that in (M5). On the complement both sums are O_b(1+log(2+|y|)), using the unit-interval zero count near y and, for |γ|<|y|/2, the summability of 1/(b²+γ²). These parts are square integrable. This establishes the criterion.

**Proof of convergence.** If (M5) fails, (M3) and Fatou already give (M4). Suppose it holds. For integer j let I_j=[j,j+1), and let C_j consist of positive d with ordinate γ in [j−1,j+2]. Set P_j(t)=Σ_{C_j} d/(d²+(t−γ)²). Then

    Σ_j (1+j²)^−1 ∫_ℝ P_j(t)² dt < ∞.                              (M6)

Indeed within distance four of j the bound follows by positivity and bounded overlap from (M5), and outside this region the integral is O(log²(2+|j|)) by elementary decay. Also Σ_{d>0} (1+γ²)^−1 /d<∞, by retaining the diagonal terms in (M6).

Split the off-line product D_δ into near-line pairs d≤2δ and other pairs. For the former each ratio R_a with a<0 is the reciprocal of R_{−a}. Thus their product is U/V with U,V inner products from nonnegative widths ≤3δ, using symmetric ordinate pairing. On the boundary

    ||U/V−1||₂ ≤ ||U−1||₂+||V−1||₂.

For either product the squared norm on the right equals 2(1−Re U(0)) or its V counterpart. Each conjugate pair at evaluation w=b contributes a positive factor ((b−|a|)²+γ²)/((b+|a|)²+γ²), with deficit ≤4b|a|/(b²+γ²). Thus the squared cost of dropping these near-line pairs is

    O_b(δ Σ_{0<d≤2δ} (1+γ²)^−1)=o(δ²)

by the summability just derived. This argument avoids any requirement of a minimum zero spacing.

For the remaining pairs let the displacement increase from zero to δ. Their logarithmic derivative at 0≤v≤δ is the sum of

    2i(t−γ)/((t−γ)²+(d+v)²) + 2i(t−γ)/((t−γ)²+(d−v)²),

where t is the ordinate. Outside C_j the sum on I_j is O_b(log²(2+|j|)) by the distant split used in (M2), with symmetric grouping at large ordinates. Inside C_j each of the two sums has L²(ℝ) norm bounded by a constant times ||P_j||₂. Indeed the Hilbert transform carries a/(a²+x²) to x/(a²+x²) up to sign and is an L² isometry. The input Poisson terms have widths between d/2 and 3d/2, so their sum is bounded by twice P_j. The restriction d>2δ can only decrease that positive majorant. Integrate the derivative multiplied by the unit product, divide by δ and use the triangle inequality. By (M6) the normalized increments have uniformly small L² tails in ν. On compact intervals they converge uniformly to the displayed derivative of D in THREE-84, since the removed pairs have ordinates escaping each compact set and their grouped logarithmic derivatives have uniformly summable tails there. This gives strong L² convergence for (D_δ−1)/δ. Multiplication by B_δ preserves it because |B_δ|=1 and B_δ→1 almost everywhere. Projection onto negative modes and (M3) give (M4).

This criterion is unconditional. Determining independently whether (M5) holds, or whether its integral is zero for actual ζ, are separate questions.

# THREE · Recovering a vertical zero set from intensity alone

## THREE-86 · Multiplicity in the displacement profile

Take the difference g_{h+δ}−g_h in THREE-83 at fixed real h, δ>0. Put mass δ^−1 times its squared Fourier amplitude at x=δj for each integer index j. As δ↓0 these measures converge weakly to an absolutely continuous finite measure supported on x≥0, of density

    F_h(x)= Σ_{γ} 4 κ_γ² exp(−2κ_γ x) [L_{m−1}^1(2κ_γ x)]²,       (M7)
    κ_γ=2b/(b²+γ²),   L_{m−1}^1(v)=Σ_{r=0}^{m−1} binom(m,r+1)(−v)^r/r!.

Here γ ranges over distinct ordinates of zeros at β=1/2+h, each with its own multiplicity m. For the displacement −δ reflect the limiting measure across zero. The density determines all these ordinates with multiplicities from its exact values on **any open positive interval**, at a single b. The inversion in this statement uses exact continuation. Finite-precision continuation is a separate problem.

**Proof.** By THREE-83 it suffices to calculate for a finite set of the waves there. Indeed for two arrays of Fourier coefficients p,q the total variation of the difference of intensity measures is bounded by δ^−1 ||p−q||₂(||p||₂+||q||₂). Fix one crossing. With θ_γ the angle belonging to γ, the relation y=γ+δu gives θ=θ_γ−κ_γ δu+O(δ²u²) on bounded u sets. The shape in variable u has an elementary Fourier integral

    R₁(u)^m−1 = ∫₀^∞ H_m(v) exp(−iuv) dv,
    H_m(v)=−2 exp(−v) L_{m−1}^1(2v).

This follows by expanding the power and integrating each exponential moment. Hence the coefficient at j has leading form

    δ κ_γ g_h(γ) exp(−ijθ_γ) H_m(κ_γ δj)

with H extended by zero on negative arguments, in the squared-sum sense described next.

First replace the shape by a smooth compact truncation in u. On each bounded x range the coefficient formula with the truncated Fourier transform in place of H has error o(δ) uniformly by the change of variables. Standard Riemann sums give the limiting individual intensities. Mixed terms between two different ordinates tend to zero by bounded geometric sums of exp(ij(θ_γ−θ_γ′)) and smooth summation, then approximation of continuous tests. Removing the truncation is legitimate by Plancherel on the real line and the scaled circle norm estimate from THREE-83, since the u-tail of the squared shape is O_m(1/U) beyond U. This gives convergence for compactly supported tests. Total mass also converges by (M1), since ∫ |H_m(v)|² dv=2m by the integral in THREE-83 and Plancherel. It follows that no mass escapes. The finite-height approximation from (M2) completes the argument.

The right side of (M7) extends to an entire function of x. On |x|≤R the Laguerre polynomial has modulus at most m exp(2m κ_γ R), and m=O(log(2+|γ|)). Thus the series converges locally uniformly. Conjugate heights occur together and have identical parameters. If the function is nonzero, let κ_* be the largest κ in it. Then

    lim_{r→∞} log F_h(−r)/r = 2κ_*.

To justify isolation, finitely many lower κ give slower exponentials times polynomials. In the remaining infinite tail choose the starting height so large that 2κ+4mκ≤κ_* there. That tail is O(exp(κ_* r)) by the same polynomial bound and summability. The top pair has positive leading coefficient and polynomial degree 2m−2 after removing its exponential. Thus κ_* gives |γ| and the logarithmic growth exponent after removing exp(2κ_*r) gives m. Subtract the pair and repeat. Ordinary ξ has no real zeros. This recovers every height by a finite number of removals for that height. Equality of the profile on an open interval gives equality of the entire continuations. No sign or phase measurement of individual Fourier coefficients is required.

For h=0 this gives the complete multiset of critical-line ordinates from a one-sided intensity. Inserting that set into the mass comparison of THREE-83 gives the RH equivalence. An ordinary finite positive-band measurement alone supplies no such all-height equality.

## THREE-87 · Rational model and the cost of looking at only one mode

Take b=1 and a model containing a conjugate pair ±i of centered zeros, each of multiplicity m. The displacement by δ=1/q gives the exact function

    [((w−δ)²+1)/((w+δ)²+1)]^m,      w=(1+z)/(1−z).

For the band q≤j≤3q multiply the sum of squared coefficients by q. The limiting answer is the integral of 8 exp(−2x) L_{m−1}^1(2x)² from 1 to 3. At m=1,2,3 respectively the values are

    m        q=16         q=64         q=256        limit
    1        .606489      .549023      .535756      .531426
    2        .841502      .829647      .826119      .824892
    3        .961883      .900358      .885341      .880398

The individual amplitudes behave very differently. At m=1, q=256, q times the absolute coefficients at q and q+1 are 1.4715299 and .00287402. The relative phase of the two waves alternates by π at each step. At m=2 the polynomial itself vanishes at 2, suppressing both. The two mechanisms are separated by the band integral.

lagwave.py uses SAMcalc convolve at scale zero to form the exact denominator, its reversal for the numerator, and integer recurrence for Taylor coefficients multiplied by the constant denominator coefficient to power j+1. It uses polynomial_square and native_exp on 144-trit balls to enclose the limiting integral. lagwave.log gives floors or pairs of outward bounds in units of 10^−10. This is a model with the prescribed pair. The proof of (M7) handles the actual arithmetic source.

# THREE · A zero detector using one bit per grid point

Each square has four signs. Mark the square if **both pairs of diagonal corners disagree**. In a grid around the first zero the rule marked exactly one square. Applying the same rule inside the open right half of the critical strip gives an RH criterion indexed by scale, with a finite arithmetic test at each scale. Weighted signed counts recover the rightmost real part, even with sparse adversarial changes of the signs.

This construction came from asking how little of the phase in THREE-83 has to survive observation. The answer here is one scalar sign at each point, alternating which coordinate is measured. The proof uses complex function theory and the ordinary eta series. The implementation uses SAMcalc signed intervals. This is a broader arithmetic route, separate from the digit-change source of THREE-31 and THREE-47.

## THREE-88 · Alternating sign observations give an integer degree

Let f be holomorphic near a square mesh. On the vertex indexed by (i,j), measure the sign s_{ij}∈{−1,1} of Re f at even i+j, Im f at odd i+j. Either sign can be assigned to an exact tie. On each square with lower left (i,j) put

    Q_{ij}=(−1)^(i+j) (s_{ij}−s_{i+1,j+1})(s_{i+1,j}−s_{i,j+1})/4.  (B1)

This is 0 or ±1. Give the even vertices angles 0 or π according to their signs, and the odd ones π/2 or 3π/2. An oriented edge from even to odd has signed shortest change s_even s_odd in quarter turns. In reverse it has the negative. Summing counterclockwise around a square gives 4Q, so interior edges cancel exactly in every union of squares.

If f has no zeros on the boundary of a grid region, and its continuous argument on each boundary edge varies by less than π/2, then the sum of Q inside equals the number of zeros, with multiplicity. Indeed at a vertex the representative differs from a true lifted angle by at most π/2. Along an edge the lifted representative difference has magnitude strictly below 3π/2. It is an odd multiple of π/2, hence exactly the chosen shortest one. This is the argument principle. It allows an approximate measurement as well, whenever the phase error at each vertex is bounded by e and the edge variation plus 2e is strictly below π/2. No measurement accuracy is needed at interior vertices. Holes can be included with their oriented boundary.

## THREE-89 · A finite forbidden square for ordinary RH

Use n=2^k, k≥1, mesh 1/n, the full rectangle 1/2≤x≤1, |y|≤n, s=x+iy. For the local test retain only squares contained in

    1/2+n^(−1/2) ≤ x ≤ 1−n^(−1/2).

Take f=η(s)=(1−2^(1−s))ζ(s). Measure the alternating signs of the Euler sum

    Σ_{l=0}^{M−1} 2^(−l−1) Σ_{a=0}^l (−1)^a binom(l,a)(a+1)^(−s),
    M=4n+k³,

using scalar error at most 2^(−k³) in evaluating that finite sum. Take a fixed choice such as + on a rounded zero. A wholly rational rule is to enclose the finite sum's selected coordinate to absolute width ≤2^(−k³) and take the sign of the midpoint. Standard rational log, exponential, sine and cosine Taylor enclosures with increasing precision suffice. Different choices in the error tolerance lead to the same eventual criterion.

**Ordinary RH holds iff for arbitrarily large k no retained square has both diagonals disagreeing.** On RH this happens for every sufficiently large k. Off RH a marked square occurs for every sufficiently large k.

**Uniform phase bounds.** For z=x+iy on the rectangle let r be its distance to the nearest eta zero capped at one, and let B=log(3+|y|). There is an absolute C with

    |η′/η(z)| ≤ C B/r,     log |η(z)| ≥ −C B (1+log(1/r)).           (B2)

Here and below logarithmic derivatives are evaluated off zeros. For detail, on the disk of radius 1.9 about 2+iy, Abel summation of the alternating series gives |η(u)|≤|u|/Re u≪3+|y|. At the center the modulus is at least 1/(2ζ(2)) by the Euler product. Jensen bounds the count out to 1.8 by O(B). Factor the zeros within 1.8 by disk Blaschke factors for radius 1.8 (boundary zeros can be left outside). On that disk the remaining function is nonvanishing with the original upper bound by the maximum principle, and with at least the same center lower bound. Harnack applied to the constant upper logarithm minus the logarithm of the modulus gives a lower logarithm ≥−C B on radius 1.65. Standard interior harmonic gradient bounds then give logarithmic derivative O(B) within 1.5. Each removed factor has modulus ≫r there and logarithmic derivative O(1/r). This establishes (B2), with the same estimates on a slightly enlarged region by using intermediate radii. The same disk argument gives O(B) relevant zeros per unit ordinate interval by a finite cover.

The Euler remainder from THREE-42 is ≤2^−M sqrt(1+4n²) exp(πn/2), below 2^(−k³) for large k. Thus at distance at least

    R_n=(log n)²/n

from all zeros the phase error tends uniformly to zero by (B2). On edges whose points all have that separation the argument variation is O(1/log n). As a consequence all cells away from the R_n neighborhoods have zero charge and every region with such boundary has its exact integer count. On RH the eta zeros in or near this strip lie on x=1/2 or x=1. The extra factor's zeros lie at x=1, except that the pole at s=1 cancels its zero. This yields the first implication. Off RH surround any fixed right zero by a small closed rectangle strictly within the strip avoiding other zeros. Round its sides onto the mesh. Its boundary remains separated, so the sum inside is the positive multiplicity. This yields the other implication.

Only ordinary convergent arithmetic sums are required by the test. If the starting data are the digit-change bits, the primes above 53 are precisely the hits which are not perfect powers by THREE-31. Together with the fixed small primes they generate the logarithms of the integers through M by addition. The direct implementation below uses native_log on integers. No zero location enters the growing test. The independent missing step is excluding marked squares on unbounded scales.

## THREE-90 · Robust extraction of the real-part supremum

Restore the full rectangle, including the margins. For a function φ on the strip vanishing on x=1/2,1 and satisfying

    |φ|+|∇φ| ≤ A/(1+y²)

(piecewise Lipschitz suffices, with continuity), measure Σ Q φ at cell centers. With E arbitrary changed vertex signs,

    |Σ Q φ − Σ_{β>1/2} m_ρ φ(β,γ)| ≤ C A ((log n)^4+E)/n.            (B3)

In the right sum take distinct ordinary zeros with multiplicities. No finiteness of the number of distinct real parts, separation of ordinates or lower bound on distance to the critical line enters.

**Proof.** First consider the exact prescribed observations. Call a cell bad if it meets a closed R_n disk of an eta zero. Each zero touches O((log n)^4) such cells. On unit height intervals there are O(log n) relevant zeros, and in fact O(log(3+|y|)). One can obtain the stated power in (B3) without any loss for clustering by using flux on the edges. Move the mesh by an arbitrarily small generic translation so it avoids zeros on all edges, keeping the bit data unchanged. The following comparison is between the discrete flux on the original edges and the exact continuous phase change on the translated edges. On good edges the difference in turns is a vertex coboundary, the endpoint rounding errors subtracted, each of magnitude at most 1/4+o(1). Choose these errors at every vertex by the closest lift, with absolute value ≤1/2 even on bad vertices. Subtract this coboundary everywhere. The remaining difference is zero away from bad cells.

On any bad edge the exact phase change in turns is O(log(3+|y|)). Indeed use the disk factorization of (B2) for that edge. Each straight numerator segment avoiding the origin changes argument by at most π, each Blaschke denominator contributes O(1/n), and the remainder contributes O(log(3+|y|)/n). The coboundary and the observed edge are bounded as well. Pair the remaining edge difference with the center-weight difference across it, at most C A/(n(1+y²)) for interior edges. Summing gives O(A(log n)^4/n) since Σ_{l≥0} log²(3+l)/(1+l²) converges. On a vertical boundary the adjacent weight has the same small bound by vanishing. On horizontal boundaries even all O(n) edges at height n contribute O(A log n/n). Exact continuous circulation gives the true counts in the translated cells. Replacing their center weights by zero positions costs O(A/n), using the same convergent count sum. Taking the translation to zero handles any original boundary zeros. Vertical ones have weight zero. Omitted heights ≥n cost O(A log n/n). This gives the unaltered estimate. A changed vertex affects at most four incident edges, each by at most half a turn. The same differences of weights, including both boundary cases, give O(A E/n). This establishes (B3).

In particular, for φ=(x−1/2)(1−x)/(1+y²), the limit is nonnegative and vanishes iff RH, even for E=o(n). To read Θ itself take l=max(1,floor(√k)), φ_l=(x−1/2)^l(1−x)/(1+y²). Then

    1/2 + |Σ Q φ_l|^(1/l) → Θ

for E=O(n^(1−ε)) with any fixed ε>0. Indeed (B3) applies with A=O(1+l), so the l-th root of its error tends to zero. The positive moments of the finite measure with weights m_ρ(1−β)/(1+γ²) have l-th roots tending to the supremum of β−1/2, or zero for the empty right set. The proof gives the same supremum over all positive and negative heights without locating any zero.

## THREE-91 · A signed grid on the actual first zero

spineta.py evaluates 441 signs on a 21 by 21 grid with center .5+14.13472i and step .00001. It reuses the Euler weights through 160 terms in certify.py, separating real exponential columns from trigonometric rows. The smallest lower bound for a measured coordinate in absolute value exceeds 2.18×10^−8, compared to the truncation bound below 10^−20. The only marked square has lower left indices (10,10) with charge +1, indexing from zero. All signs are retained in spineta.log. The grid includes the critical line for this demonstration.

Here is an independent boundary check for this particular grid. The local expansion in THREE-42 for m=2 gives central constant below .000009681 and linear slope above 1.8826 in the present variable. On the boundary the radius is between .0001 and .000142. Using the same bound 90 and radius .30 gives remainder ≤90(.000142)²/(.30(.30−.000142))+10^−20<.000021. The deviation from the linear phase is less than .17 radian, and the change in linear argument per edge is at most .1. Thus the boundary count is exact. Rouché on the square also gives one.

## THREE-92 · Sharp corruption order for the weighted sum

Two interior flips at (4,4),(4,5) in that grid create a dipole at cells (3,4),(4,4). Total charge stays one and twice the horizontal center moment changes from 21 to 19 in mesh units. A constant + field gives all zero charges. Flipping the five vertical dominoes in spineta.py produces five +,− pairs and changes twice that moment from zero to −10.

More generally in a constant field flip a vertical domino with even lower vertex. Formula (B1) gives +1 immediately to its left and −1 to its right. Place cn disjoint such dominoes separated by at least three mesh steps in a fixed interior area where a smooth compactly supported weight equals x. For any fixed c>0 there is room for all of them eventually. The weighted change tends to −c. Thus the o(n) guarantee is sharp in order for this observable on arbitrary sign fields. The same construction works on the arithmetic field in any fixed small open rectangle where both η coordinates are positive, with a translated or reversed choice if a coordinate is negative. Such a constant-sign patch exists by the open mapping theorem and continuity. This argument concerns a given readout under worst-case errors. It places no lower bound on a different estimator using further observations.

# THREE · Larger error budgets and the exact price of one square

## THREE-93 · A fixed-area vote tolerates o(n²) changes

Use the same unmodified full grid of n³ order in THREE-89, with up to E corrupted vertex signs. For a candidate 1/2≤a<1 consider all squares of side r in the open substrip a<x<1, |y|<n, with corners on the mesh. At each corner allow a closed square neighborhood of common radius t in the maximum norm, 0<t≤r/10, also a mesh multiple. Require these neighborhoods to lie in the sampled rectangle. Let d be the minimum distance of the enlarged box from x=a,1 and let Y be the maximum absolute ordinate there. Impose

    d > 10^6 r (1+ceil(log₂(3+Y))).                               (V1)

This conservative explicit constant is for the theorem. It does not affect the limiting existence of neighborhoods. Vote at each corner using only the nearby signs of its required parity. Use even (real) at lower left and upper right, odd (imaginary) at the other corners, independent of the parity of the coarse side length. Also test the simultaneous interchange of real and imaginary at all four corners, and take the larger score. Use majority sign, with arbitrary ties. If both diagonals disagree, give the test score equal to the minimum over corners of the absolute difference between plus and minus votes. Otherwise score zero. Let V_n(a) be the maximum score or zero for an empty search. This is a finite rule. Prefix arrays of signed sums for the two parities suffice for each neighborhood.

* If Θ≤a, then V_n(a)≤2E for every sufficiently large n.
* If Θ>a, then V_n(a)≥c(a)n²−2E for every sufficiently large n, with c(a)>0.
* Thus vanishing of V_n(1/2)/n² in the limit is equivalent to RH for arbitrary E=o(n²).

**Upper bound.** To make (V1) transparent, use the disk argument for (B2) with upper bound 40(3+Y) and center lower bound 1/4. Their log ratio D≤6(1+ceil(log₂(3+Y))). Jensen gives at most 20D factors as log(1.9/1.8)>1/20. Harnack bounds the positive harmonic difference of logarithms by 23D at radius 1.65. Its gradient at radius 1.5 is at most 2·23D/.15 by the disk gradient formula. A Blaschke logarithmic derivative has modulus at most 1/d+1/.30 since all zeros are at distance ≥d when Θ≤a. This gives |η′/η|≤10⁴(1+ceil(log₂(3+Y)))/d everywhere in the enlarged square. Even allowing travel from one sample in a corner box to the corner, across a side and out to a neighboring sample, the phase change is below .02. The finite eta error of THREE-89 gives an additional o(1) uniformly since d≥1/n.

If a marked square had score >2E then its four majority signs occur among honest readings nearby. The votes therefore admit a common lift of the continuous phase, with corner errors at most π/2+.02+o(1), and adjacent lifted changes of magnitude below 3π/2. All four oriented quarter turns telescope to zero, a contradiction. This argument uses only the existence of an honest witness for each sign.

**Lower bound.** Fix a zero in a<x<1 and surround it with a small closed box carrying no boundary zero. Subdivide a slightly adjusted box into sufficiently small squares so (V1) holds strictly, with room to enlarge neighborhoods, and boundary argument changes are below π/4. The whole grid may be translated by an arbitrarily small generic vector so neither coordinate of η vanishes at any of its finitely many vertices. Indeed the forbidden sets have empty interior and are closed by analyticity. Assign alternating parities on this coarse grid. By THREE-88 there is a charged square. Either starting parity is included in the maximum. Continuity gives a fixed small neighborhood of each selected vertex on which its required sign is constant with positive margin. Approximate the selected square and neighborhood radius by mesh multiples, shrinking neighborhoods if necessary. Each contains ≫n² readings of the required parity and the finite Euler error is negligible. Before corruption the square has score ≥c n². Changes reduce any vote margin by at most 2E. This gives the lower bound, trivially true if the right side is nonpositive.

The threshold can be localized. With known E=o(n²), take the largest mesh a≥1/2 for which V_n(a)>2E, with default 1/2. It tends to Θ. The upper bound is uniform in a, and each fixed dyadic a<Θ eventually contributes. Without a known error count the vanishing criterion still works for each fixed a. This is a stronger corruption regime than the linear readout (B3). Its tradeoff is a more expensive search and a source-dependent limiting score off RH.

## THREE-94 · Exact adaptive price for the four bits

Consider arbitrary corner signs, a unit price per individual binary observation and at most e adversarial wrong replies over the whole adaptive transcript. Repeated queries are allowed. The exact worst price to determine signed Q is

    4(e+1)+e.                                                     (V2)

Under a promise Q≠0 the price falls to 2(e+1)+e. The distinction applies to determining orientation even if the charge has already been found.

For the upper bound repeat each necessary observation until a sign has e+1 votes. Every losing vote is an actual wrong reply, so there are at most e of these in total. With the promise the two endpoints of each diagonal are opposite, so two adjacent observations suffice before error correction.

For the lower bound take a charged input. Each individual-bit change gives an uncharged input. On the truthful path each bit must therefore be queried at least e+1 times. Choose the last bit to reach this count and pause just before it does. At least 4(e+1)−1 observations have occurred. The original input and its neighbor differing in that bit are both possible. Answer as that neighbor for another e observations. It remains possible with e past errors and the original input remains possible with at most e new errors. At least one more observation is necessary. Under the promise the same argument uses two independent diagonal signs, allowing a query at either end as an observation of that sign. This gives (V2) and its promised form. For any simple mesh boundary of length P divisible by four, determining its winding from arbitrary signs costs P(e+1)+e. The maximally winding assignment increments by one quarter turn per edge so changing a single sign reverses its two adjacent edges and reduces winding by one. This supplies the same lower bound, and the repetition bound gives equality.

chargegame.py constructs SAMcalc ObservationPlan tables, emits six Strategy files, loads and verifies each, and replays every binary answer history with up to e mistakes for e=0,1,2. The unpromised worst costs are 4,9,14 over 16,128,952 source/history paths. With the promise they are 2,5,8 over 4,20,100 paths. See chargegame.log. The binary transcript model differs from permanent changes at spatial vertices in THREE-90 and THREE-93.

# THREE · The number of isolated bits is a zero measure

Take a column of binary observations and circle every bit that disagrees with **both** neighbors. The only events are 010 and 101. A controlled rotation before taking each sign makes this simple operation a detector for ordinary zeta zeros. Changing the initial angle regularly between columns gives a quantitative law. A zero of order three contributes nine times the weight of a simple zero.

## THREE-95 · Finite arithmetic criterion and weighted limit

Write i for the imaginary unit and use integer column p and row j. For integer k tending to infinity put

    n=k³,     x=p/n,    y=j/n,
    1/2+10/k ≤ x ≤ 1−10/k,     |y|≤k,
    θ_p=π (p mod k)/(2k).

With E_M the Euler eta sum from THREE-89 and M=4k+k², output just the sign

    t_{p,j}=sign Re [ (−i)^j exp(i(ky+θ_p)) E_M(x+iy) ].           (I1)

Evaluate the indicated real coordinate with absolute error ≤2^(−k²) as in THREE-89. Either sign on a computed tie works. Equivalently use the finite cosine sum with term angles ky+θ_p−πj/2−y log(a+1) in the binomial formula. Let I_k be all centers (x,y) where t differs from both vertical neighbors, requiring both neighbors in the column.

**Ordinary RH iff I_k is empty for arbitrarily large k.** Under RH it is empty for every sufficiently large k. Moreover for every continuous f on the closed right half-strip with |f(x,y)|≤C/(1+y²),

    lim k^−2 Σ_{(x,y)∈I_k} f(x,y)
       = (1/2) Σ_{β>1/2} m_ρ² f(β,γ).                             (I2)

Take distinct zeros in this sum. A bounded number of moment terms or ordinate gaps is never assumed. At most E arbitrary changed bits alter the left side by ≤3E sup |f|/k². Hence o(k²) adversarial changes preserve the limit. With f=1/(1+y²) its vanishing is another equivalent of ordinary RH. None of these equivalences establishes the required absence by an independent arithmetic bound.

### Cross-reference to the endpoint comparison

The convention in (I1) is the one in ONE-164 at ../ONE/REPORT.md, with residual phase ky+θ_p+arg E_M wherever the finite expression is nonzero and before observation rounding. For a triple (a,b,c) of observed signs the isolated event here means a=c=−b. The endpoint product ac alone also accepts the constant triples. Multiplying successive signs by (−1)^j exchanges constant and isolated triples and preserves ac. See FOUR-154 at ../FOUR/EDGE.md for the conjugation convention and FOUR-119 at ../FOUR/BITS.md for its arithmetic clock. For already rounded ties the sign itself must be transformed consistently. The proofs below retain the tolerance in (I1) and use no arithmetic bound from the other clock.

### Why true phase motion controls the bits

The eta truncation error is ≤2^−M sqrt(1+4k²) exp(π k/2) by THREE-42. Thus all coordinate errors against actual eta are at most 2^(1−k²) for large k. Denote by φ a continuous phase of exp(i(ky+θ_p)) η(x+iy) on an interval without zeros. Its vertical derivative is

    φ′=k+Re(η′/η).

The axis choices in (I1) are the alternating observations of THREE-88 with signs reversed in rows j≡2,3 mod 4. In quarter turns the chosen edge increment is **t_{p,j} t_{p,j+1}**. When true phase steps have magnitude <π/3 and measurement phase errors are o(1), the same lifting argument as for (B1) applies. An isolated bit requires two consecutive −1 increments. Their sum is −π, impossible if the true phase increases across those two steps by more than twice the sign rounding's additional phase error, since each vertex costs at most π/2 plus this additional error. Conversely, if the two-step phase crosses a coordinate axis downwards, so that the selected coordinate at the endpoints changes sign, both increments must be −1 provided the signs are exact and the phase is strictly decreasing there. The two endpoint axes are of the same type. In this converse the sign change refers to the original alternating observations before the known row reversals.

More explicitly, on a monotone decreasing phase interval with steps <π/3, each crossing of a zero of the cosine is seen between successive even rows and each crossing of a zero of the sine between successive odd rows, provided the crossing stays at least two steps from the ends. Each gives one isolated bit. A zero exactly on a sample contributes once regardless of the choice of sign there, when the crossing is simple. This description persists with errors smaller than the phase change on a step by a factor tending to zero and with derivative bounded away from zero in the rescaled coordinate near the crossing. At most one sample of the required parity is then ambiguous and either assignment gives one event.

### Localization and the empty case

Let B=log(3+|y|). From the zero factorization in (B2) one has, in a disk about the height under consideration,

    Re(η′/η)= Σ_{local zeros} (x−β)/((x−β)²+(y−γ)²) + O(B).

Use the disk centered at 2+iy of radius 1.8, valid uniformly for evaluations out to 1.55 after factoring, with O(B) zeros. The denominator terms of the disk factors are absorbed in O(B). There is at most one zero of the extra eta factor in that disk since its spacing is 2π/log 2. This term has magnitude ≤k/10. Every term with β≤1/2 is nonnegative. Thus except within distance C₀B/k of an ordinary right zero, φ′≥k/2 for large k and sufficiently large absolute C₀. There also |φ′|=O(k B) by the margins and the disk factorization, and |η|≥exp(−C log² k) by (B2). The whole two-step interval satisfies these estimates if we double C₀ in the exclusion radius. With step 1/k³ and exponentially small additional phase error there can be no isolated bit there. This already gives the empty conclusion on RH.

## THREE-96 · Uniform local count, even for arbitrarily close zeros

In each unit height interval around ordinate T the number of events is at most

    C k² log⁴(3+|T|).                                               (I3)

We give details because recovering the unlimited-height statistic (I2) from a local picture requires control of possible near ties and crowded zeros.

Put B=log(3+|T|). Localization covers the events by O(B) disks of radius C₁ B/k about right zeros. Such a disk meets O(B k²) columns. Fix a column of one disk centered at ordinate t₀. Each event in this disk gives either a zero of the real or imaginary coordinate on the segment between its two neighboring rows, or an endpoint where the coordinate is within 2^(1−k²) of zero. This follows directly from the row reversal at separation two. We bound each count by O(B²) per column in that disk.

Set R=D B²/k with a sufficiently large absolute constant D. For large k, R=o(1) uniformly. Inside |y−t₀|≤R/2 there is an interval of length 20/k at distance ≥A B/k in ordinate from all local zeros, including those of the extra factor, with A large and then D large. Indeed excluding these intervals and allowing the extra 20/k padding costs O(A B²/k) by the unit count. There the absolute logarithmic derivative of η is ≤k/2 by the disk estimates, after enlarging A. Thus the rotating phase sweeps more than a full turn. For either coordinate choose a point y_* in this interval where its magnitude equals |η(x+iy_*)|, in particular ≥exp(−C log² k).

Extend the coordinate holomorphically in the ordinate variable z by taking the half sum or the difference divided by 2i of

    V(z)=exp(i(kz+θ_p)) η(x+iz),       conj V(conj z).

Call this extension H(z). On |z−y_*|≤8R,

    sup |H(z)| ≤ |H(y_*)| exp(C₂ B²).

Indeed the clock contributes at most exp(8kR). For the eta factors compare each numerator with its value at y_* using distance ≥A B/k and at most O(B) factors, for an increase by at most (1+C B)^{O(B)}. Their disk denominators and the zero-free factor cost exp(O(B R)) by bounded logarithmic derivatives there. These estimates use the same disk around 2+it₀, since 8R=o(1) and the column is within its inner radius. They apply to both reflected functions. Jensen bounds the number of zeros of H within 2R of y_* by O(B²). A zero can be incident to only a bounded number of step segments.

For the near ties, suppose there are l=ceil(C₃ B²) distinct mesh points of the indicated small magnitude within 2R. If one is y_* we have a contradiction immediately. Otherwise interpolate H at y_* from these nodes. The Lagrange terms sum in magnitude to at most

    l (2R k³)^(l−1) 2^(1−k²),

by mesh separation. This is o(|H(y_*)|) uniformly. The remainder, by the Cauchy interpolation integral on radius 8R, is at most sup |H| times (2/6)^l, below half the central magnitude for C₃ sufficiently large. This is impossible. Enlarging D ensures that the target disk and neighboring steps lie within 2R. This supplies the near-tie bound, and multiplying by columns and disks gives (I3). The proof also gives a bounded count per column per disk on every fixed bounded height range.

## THREE-97 · Local limiting profile and the role of the angle schedule

Work now in a fixed compact ordinate range with one selected ordinary right zero ρ of multiplicity m. In a sufficiently small neighborhood write η(s)=(s−ρ)^m H₀(s) with H₀ nonvanishing. Use scaled coordinates

    u=k(β−x),     v=k(y−γ).

On compact sets avoiding the origin the phase, up to an additive constant kγ+arg H₀(ρ)+θ_p, tends with first derivative in v to

    Φ(u,v)=v+m arg(−u+iv),
    ∂_v Φ = 1 − mu/(u²+v²).

Thus for u>0 the decreasing part is the inside of the disk u²+v²<mu. For u<0 or u>m there is none. We may restrict u,v to a fixed large box around the zero by localization. Enlarge it so that near its horizontal ends φ is strictly increasing uniformly. For fixed u≠0,m, and a clock offset α modulo π/2 avoiding tangencies, count the intersections of Φ+α with (π/2)ℤ on the strictly decreasing portion. By the phase argument above this count is the limiting number of isolated symbols in that column. More precisely the count agrees for all large k along every sequence whose scaled column and offset tend to these values. This follows from simple transverse crossings on the decreasing interval, eventual absence on positive derivative subintervals, and separation from the axes near the extrema. The mesh in v is 1/k² and the phase errors there are exponentially small. The excluded parameters have area zero, since for each u only finitely many offsets modulo π/2 are extremal values.

In each k consecutive columns the scaled horizontal range is ≤1/k, and the offsets modulo π/2 are an equally spaced grid up to a common translation. Thus the empirical measure with mass 1/k² per column converges on bounded u ranges to du times uniform phase measure modulo π/2, even with the k-dependent translation. The count is uniformly bounded per column on this fixed range by THREE-96. The preceding sequential convergence therefore permits integration, by removing small neighborhoods of exceptional sets and using compactness on the remainder. Averaging the crossing count over phase gives 2/π times the negative variation, so the local mass limit is

    (2/π) ∫∫ (mu/(u²+v²)−1)_+ du dv = m²/2.

Indeed in polar coordinates about the origin the integral before multiplying by 2/π is ∫_{−π/2}^{π/2} ∫₀^{m cos t} (m cos t−r) dr dt=πm²/4. All events concentrate at the zero in original coordinates. The compact result follows by adding the finite list, and (I3) permits passage to the stated weights at unlimited height. This establishes (I2). In particular any right zero forces events at every sufficiently large k.

Even without the angle schedule, a fixed phase per column common to all columns, possibly depending on k, still gives the empty-set criterion. For u>0 sufficiently small the drop over the decreasing portion exceeds 3π/4, since its limit as u↓0 is mπ. Uniformly over offsets at least one crossing is interior with a fixed phase margin on some closed small positive u range. This gives ≫k² events. The exact mass can then depend on the offset. Averaging the phase recovers the universal coefficient.

## THREE-98 · Angle control in a local calculation

isolated.py evaluates the scaled model exp(iv)(−u+iv)^m and a local eta expansion centered at .5+14.134725141734694i, using the Euler weights and SAMcalc logs, sine, cosine and exponential in certify.py for Taylor data, followed by floating NumPy evaluation to degree 14. The grid is centered locally, the constant phase is reset and the first zero is on the line. This tests the local rule, outside the right-only domain of (I1). Reported counts at k=24 follow.

    source      schedule      fixed 0     fixed π/4    asymptotic reference k²m²/2
    model m=1      291           575          186          288
    model m=2     1157          1528         1019         1152
    model m=3     2590          3026         2433         2592
    eta            299           481          198          288

The fixed-angle difference persists even for a simple model zero. At offset zero, for every 0<u<1 the interval of phase decrease is centered on an axis, has length strictly between 0 and π, and contains precisely one axis value. Hence the scaled mass is one, twice the scheduled mass. The same crossing argument handles endpoints by the uniform per-column bound (or by direct monotonicity in the model). The full k=8,16,24 comparison is in isolated.log. The model samples and floating Taylor test are distinct from the exact criterion.

# THREE · A binary SAM source with missing and extra events

## THREE-99 · The jump-only isolated symbol theorem

Read y_m=[b(m)>b(m−1)] of THREE-31 through a damaged channel. Let v_m be the received bits for m≥2, with

    #{m≤X : v_m≠y_m} ≤ C √X                                            (J1)

for all X, where C is any fixed constant. One may flip all the perfect squares. No indication of damaged positions is provided. Define Dirichlet convolution by (r*s)_n=Σ_{d|n} r_d s_{n/d}, set v₁=0 and form

    a=Σ_{j≥0} v^{*j}/j!,     A_N(s)=Σ_{m≤N} (a_m−2a_{m/2}) m^−s.       (J2)

The zeroth power is supported at one and equals one there. A nonintegral subscript contributes zero. Only j≤log₂ m occur at coefficient m. This uses the received bits directly, without extracting primes, correcting powers, recovering missing hits or evaluating ζ. For instance at the unaltered input through 25 the coefficient a₂₅ is 3/2, from the single event at 25 and the pair of events at 5.

In (I1) use L=ceil(log₂ k), N=2^(L⁵), margins 1/L at both edges of the half-strip, and replace E_M by A_N. Evaluate the real coordinate to absolute error ≤2^(−k²). Keep n=k³, height k, clock k and the same column schedule. The following conclusion uses only this finite prescription in the jump arithmetic.

* Ordinary RH holds iff for arbitrarily large k **no isolated bit occurs**. On RH there are none at every sufficiently large k.
* The complete weighted law (I2) is unchanged. Thus the receiver retains the square of each multiplicity. An additional o(k²) adversarial changes at the output preserve that limiting law.

The decisive open step is an independent proof that these forbidden symbols eventually disappear or even disappear along an unbounded sequence. Conditions (J1) allow a deterministic error pattern without any stochastic model.

**Proof.** Let z_m=1/j at prime powers m=p^j, zero otherwise. The series for log ζ on Re s>1 has exactly these coefficients. By THREE-31, v−z is supported on O(√X) sites through X. Indeed the true discrepancies are confined to the fixed small primes and perfect powers, whose count is ≤√X+O(X^(1/3)log X). Its entries have absolute value ≤1. Set

    D(s)=exp Σ_{m≥2}(v_m−z_m)m^−s.

It is holomorphic and nonzero on Re s>1/2. For x≥1/2+τ, 0<τ≤1, partial summation gives

    |log D| ≤ C₁/τ,     |D′/D| ≤ C₁/τ²,     Σ |d_m| m^−x ≤ exp(C₁/τ),

where d denotes the Dirichlet coefficients of D. The last inequality uses the exponential with absolute inputs. These estimates are independent of ordinate. On Re s>1 the exact product of series identifies (J2) as the partial sum of ηD. More precisely the coefficients are d convolved with (−1)^(m−1). Abel summation bounds the alternating tail at cutoff T≥1 by O((1+|s|) T^−x) in the indicated strip. Taking τ=1/(2L), the error from terms with d-index m≤N costs

    O((1+k) Σ_{m≤N}|d_m| m^−x (m/N)^τ)
      = O((1+k) N^−τ exp(C₁/τ)).

The omitted m>N have the same bound. Consequently the uniform absolute error is at most exp(−c L⁴) for large k, with c>0.

Apply the proof of THREE-95–97 to ηD. The clock derivative changes by O(L²), small compared with k. The lower bounds off zeros lose at most exp(−O(L)), and the comparison on the small disks in THREE-96 is valid because 8R=o(1/L), with extra log variation O(L² R)=o(1). The near-tie interpolation cost exp(O(log³ k)) times exp(−c L⁴) remains negligible. The additional factor changes the limiting local phase by a constant modulo π/2 absorbed by the offset schedule, and its scaled derivative tends to zero. No right zero is gained or lost. These are all the uses of the source in the isolated symbol proof.

The finite output at early k need not agree with the unaltered output. Even at late k the phase of the bits is not asserted to agree. It is the limiting measure, and absence in the zero-free case, that survive.

## THREE-100 · Sharp exponent and deliberate extra zeros

The power 1/2 is sharp among bounds O(X^a) for the universal recovery law. For **any** 1/2<b<1 one can delete O(X^b/log X) actual hits through X to force a spurious positive isolated-bit mass near the real point b. The phenomenon does not depend on RH. A more general construction writes conjugate pairs with prescribed multiplicities at height offsets on that line. This is a statement about the input channel (J1), separate from the damage budget on the final signs.

**Construction.** Take a real nonnegative trigonometric polynomial

    P(t)=Σ_{r} m_r exp(i r t)

with finitely many distinct real frequencies and nonnegative integer coefficients m_{−r}=m_r, m₀>0. The simplest case is P=1. For any desired positive heights and multiplicities one may take m₀≥2Σ_{r>0}m_r. For sufficiently large primes p>53, t_p=p^(b−1)P(log p) lies in [0,1]. Delete the hit at p if the floor of the running sum of t_p increases. Write r_p for this deletion indicator. Then Σ_{p≤X}(r_p−t_p)=O(1) including the starting exceptions. Partial summation and the elementary prime bound give O(X^b/log X) deletions. Summable rounding errors in t_p are harmless, provided one continues to use [0,1] weights and the floor rule.

Near Re s=b the new series has analytic continuation

    η(s) D₀(s) H(s) ∏_r ζ(s+1−b−i r)^(−m_r),                         (J3)

where D₀ is the undamaged multiplier in THREE-99 and H is holomorphic nonvanishing in a neighborhood of the line. In fact exp(−Σ r_p p^−s) gives the change. Replacing r_p by t_p costs an exponential of a series converging on Re s>0 by the bounded partial sums of the differences. Completing the Euler logarithms introduces only higher powers absolutely convergent for Re s>b−1/2. This yields (J3) first on the far right and then by continuation. The classical zero-free line Re s=1 gives a zero at s₀=b+i r of order m_r in addition to any original multiplicity there. In particular P=1 gives a real simple zero, where η is nonzero.

**Why finite partial sums see it.** Analytic continuation alone would not justify the assertion. We supply the truncation estimate. In the remainder of this proof the classical de la Vallée Poussin form of the prime number theorem for the Möbius sum is used, namely Σ_{l≤X}μ(l)≪X exp(−c√log X). No assertion in this proof about its strength uses RH.

At a fixed point s₀=b+i r, absorb n^−s₀ into each coefficient. The deletion multiplier has an ordinary partial-sum limit there with error O(exp(−c′√log X)) and absolute mass through X bounded by a power of log(2X). To see this, each reciprocal ζ factor contributes μ(l)l^−1 times a fixed imaginary power. Partial summation gives the error from the stated classical bound and absolute mass O(log X). The higher powers have absolute convergence a fixed distance left of b. The remaining exponential has input u_p=(t_p−r_p)p^−s₀ supported on primes, with partial-sum tail O(X^−b) and absolute mass through X at most C log log(3X), by summation by parts using the deletion count.

Here are details for that last exponential. For a convolution power j≥1 compare the sum over product ≤X with the j-th power of the full scalar sum of u. Replacing that scalar sum by its restriction to p≤X costs at most j C^j X^−b after enlarging C. Within the resulting cube the omitted products have at least one entry exceeding X^(1/j). Partition by the first such entry. Fix all other entries. The selected one lies in a single final interval above X^(1/j) and has sum O(X^(−b/j)). The total error is bounded by

    C j X^(−b/j) [C log log(3X)]^(j−1).

Divide by j! and sum through j≤√log X. The result is O(exp(−c′√log X)), since the sum of the remaining factors is polylogarithmic. For larger j the factorial tail against absolute mass C log log(3X) is smaller still. This establishes the estimate and the absolute mass bound. Finite products preserve both properties by the hyperbola formula splitting at √X, using the polylogarithmic absolute masses on both sides.

It remains to multiply by the undamaged ηD₀. Its coefficients at s₀ have partial sums converging with a power saving by the alternating estimate of THREE-99, now with fixed b−1/2>0. Their absolute mass through U is O(U) by absolute convergence one unit to the right. Use the hyperbola formula with undamaged index ≤U=exp(λ√log X) or deletion index ≤X/U. In the first piece the deletion tail costs O(U exp(−c′√log(X/U))), a stretched exponential saving for small fixed λ. In the second the undamaged tail at argument ≥U costs O(U^−c″) times polylogarithms. Subtract the rectangle counted twice, with errors of the same type. Hence the tilted coefficients of (J2) at s₀ have the stated stretched exponential remainder for the full product. By Abel limits the scalar sum agrees with (J3) there.

The estimate persists under any fixed number of derivatives at s₀ by partial summation with powers of log. For clarity, for the finite sums and any fixed order j their derivatives stay bounded on |s−s₀|≤C/k since log N=O(log⁵ k)=o(k) and the preceding convergent partial sums can be multiplied by n^−(s−s₀) with total variation O_C(log N/k). At the center, derivative tails O_j(exp(−c‴√log N)) are smaller than every k^−A. If M is the resulting order at s₀, Taylor expansion therefore gives

    k^M A_N(s₀+z/k) → c₀ z^M,      c₀≠0,

with the first scaled derivative as well, uniformly on bounded z sets. This is the finite-scale reason the added zero is visible.

Restrict the local proof of THREE-97 to compact sets of parameters away from the center, phase tangencies and endpoint ambiguities. There the new polynomials give the same transverse crossings with multiplicity M. By exhaustion, every fixed small neighborhood of s₀ has liminf of the k^−2 weighted event count with weight one there at least M²/2. In particular take a nonnegative compact cutoff equal to one near the artificial real zero and supported in an originally zero-free disk. Its original limit is zero and the altered liminf is at least 1/2. This establishes sharpness for the recovery law. It does not require estimating coefficients far to the left of the new zeros.

## THREE-101 · Replay of the jump transform

dirspin.py forms (J2) through 65536 with SAMcalc PairedPrimeEngine.dirichlet_convolve, clearing denominators by the factorial of the maximum possible order based on the first event. The comparison sets are all square bits flipped from 4 on, and prime deletion with b=3/4, P=1 from p>53. The deletion weight is rounded down on a dyadic grid of denominator 2^(2 bitlength(p)), giving summable errors. Integer fourth roots enclose the real m^−3/4 in units of 2^−96 independently of SAMcalc. At N=65536 the respective values of A_N(3/4) lie in

    original        [ .1229836409, .1229836410 ]
    255 square flips[ .2731509868, .2731509869 ]
    562 deletions   [ .0063664247, .0063664248 ].

The last case has limit zero by THREE-100, whereas the first two have positive limits by THREE-99 and positivity of the alternating eta series on the real interval. All dyadic cutoffs from 256 and the first coefficients are in dirspin.log. These measurements check the input transform and its controls. They do not simulate the huge full grid of THREE-99.

# THREE · Recovering the divisor when even the event positions change

## THREE-102 · Signed prefix errors suffice with a positive taper

The cumulative discrepancy formulation extends THREE-99. Let v be any nonnegative real source, v₁=0, with

    |Σ_{m≤X}(v_m−z_m)| ≤ C√X                                         (T1)

for all X, z_{p^a}=1/a and zero elsewhere. Equivalently one can use the jump bits y in this bound. Compute a as in (J2), c_m=a_m−2a_{m/2}. Set L=ceil(log₂ k), M=L⁵ and N=2^(8M). To the right of x=1/2 use the finite sum

    P_k(x,y)= Σ_{m≤N} c_m m^(−2−iy)
                    Σ_{j=0}^M ((2−x) log m)^j/j!.                    (T2)

This applies a weight between zero and one to each original term c_m m^(−x−iy), namely the probability that a Poisson variable with mean (2−x) log m is ≤M. Use (I1) with P_k in place of E_M, height L, margins 1/L and the same clock k and mesh 1/k³. Assume the indicated real-coordinate accuracy as before, for example for rational inputs. Then the isolated-bit criterion and weighted limit (I2) hold unchanged. Arbitrarily many individual errors are allowed subject to (T1).

**Proof.** Abel summation makes

    H(s)=Σ (v_m−z_m)m^−s

analytic on Re s>1/2 with |H(s)|≪(1+|s|)/(Re s−1/2) on the bounded horizontal ranges needed here. On a disk of radius 3/2−1/(2L) centered at 2+iy, |y|≤L, this is O(L²). Its exponential gives D in THREE-99. Meanwhile Σ |c_m| m^−1.25<∞ since the input has O(X) cumulative mass and nonnegative entries, so the exponential is absolutely convergent there. The complete series on Re s>1 equals η exp H. On the disk just specified the analytically continued function has modulus ≤exp(O(L²)). Taylor expansion about its center to order M at x+iy incurs error

    ≤exp(O(L²)) O(L) (1−1/(3L))^M ≤exp(−c L⁴)

for sufficiently large k. The coefficients of that expansion come from absolutely convergent arithmetic at the center, so truncating the original Dirichlet series before expansion gives exactly (T2). On the circle of radius 1/2 the discarded tail is O(N^−1/4), hence its Taylor polynomial out to distance 3/2 costs O(N^−1/4 3^M)=O((3/4)^M). Cauchy gives |H′|=O(L³) near the grid, leaving the estimates in THREE-99 intact with the smaller height. This establishes the theorem. Unlike the raw cutoff argument this one uses no absolute convergence of H on the observation strip.

The same proof handles any nonnegative v with O(X) cumulative mass if H initially defined on Re s>1 has a holomorphic extension to Re s>1/2 with sup |H|=O(L³) on the indicated disks and their reflected range (enlarge the disk radius to 3/2−1/(4L) for the derivative estimate). One may restrict the heights to any increasing cutoff Y_k≤L tending to infinity, requiring only those disks. H need not be generated by a source of sparse discrepancies.

## THREE-103 · Direct and compressed examples

1. With b the digit floor, take v_m=(log 54)(b(m)−b(m−1))/log m for m≥2. The discrepancy from z has bounded partial sums by summation by parts, since (log 54)b(m)−ψ(m) is bounded and 1/log m decreases to zero. This is a direct use of all digit changes.
2. One can shift a positive event many sites or replace each block by a concentrated weighted pulse. For example retain only Σ_{j²≤m<(j+1)²} y_m for each completed block and put its whole weight at the last site. At any cutoff only the unfinished block differs, by ≤2√X+1. Even a single output bit per block works. Keep a residual starting at zero, add the true count, emit the full block length as a pulse at its last site if the sum reaches that length and subtract it, otherwise emit zero. The residual is nonnegative and strictly less than the last block length by induction. At arbitrary cutoffs the discrepancy stays O(√X). The initial block starts at one with y₁=0. This applies the square-block construction to the isolated-symbol detector.
3. A log-domain example with bounded startup exceptions uses a balanced rounding of the first example. Write S_m=Σ_{j≤m}v_j. A pulse of height one is emitted at m if the cumulative emitted count is below floor S_m. For m≥54 a prime event contributes at most 1+(log 54)/log m, and the total on any interval [a,b] with a≥54 is at most its length plus one by the summation-by-parts bound on the rounding error and z_m≤1. Consequently the backlog stays bounded. This produces a binary sequence directly from the digit source with bounded cumulative discrepancy from z. In the interval estimate the discrete derivative of the floor error telescopes with coefficients 1/log m, leaving an upper error at most (log 54)/log a.

## THREE-104 · A second smoothing route

A Gaussian in Mellin space works under (T1) as well. Take X=2^(L⁵), width one in log coordinates, and weight a term at m by

    W(log(X/m)) = (1/(2√π)) ∫_{−∞}^{log(X/m)} exp(−u²/4) du.

Keep m≤X². Before truncation this equals the integral of η(s+w) exp H(s+w) X^w exp(w²)/w on Re w=2 divided by 2πi. To check the weight differentiate the scalar Mellin integral in log(X/m), use the Gaussian Fourier integral and take the left limit zero. Shift to Re w=−1/(2L). The only residue is the target value, since the product is analytic there. On horizontal segments and the new vertical line the growth from H is at most exp(C L(L+|Im w|+1)), absorbed by exp(−(Im w)²) at total cost exp(O(L²)). This gives error exp(−c L⁴). Past X² the Gaussian tail absorbs any fixed power of m, with residual O(exp(−c log² X)) using Σ |c_m| m^−1.25<∞. This supplies a second valid taper under prefix control. The polynomial in (T2) is simpler to evaluate with the available operations and only needs local growth.

# THREE · One sign per perfect power preserves the analytic information

## THREE-105 · A sparse representation at every fixed order

Fix an integer d≥2. Given **any** binary word y_n, n≥2, write Y(s)=Σ y_n n^−s on Re s>1. The causal construction below emits a sign q_l∈{−1,1} at l^d, l≥2. Put

    C=4d 3^(d−1),     Q(w)=Σ_{l≥2} q_l l^−w,    w=ds−d+1.

Then

    C Q(ds−d+1)=Y(s)+H(s),                                          (P1)

where H extends holomorphically to Re s>0 and grows at most polynomially in |Im s| on each closed finite vertical strip there. Thus for the actual jump bits, the logarithmic exponents and all return phases of THREE-31–40 survive after rescaling. The difference is single-valued holomorphic even across the logarithmic branch points. The derivative Q′ inherits the natural boundary Re w=1−d. For integer d this represents the full right-half-plane continuation using only floor(X^(1/d))−1 transmitted signs through X. This claim concerns analytic information in the infinite stream. It does not reconstruct an arbitrary input word from its shorter finite record.

### Step one. Interpolate positions

Ignore finitely many n<2^d. For l^d≤n<(l+1)^d distribute y_n among nodes (l+j)^d, 0≤j<d, by the Lagrange weights at n for these d nodes. Denote the total at index a by B_a. The weights are rational and may have either sign. The coefficient of the first node has absolute value ≤1. That of node j≥1 is at most binom(d−1,j)/j. Indeed the ratio for node zero in its product is ≤1/j by convexity, and the factors with r≥1,r≠j are at most r/|r−j|. Thus at node a the absolute sum is at most

    d(a+1)^(d−1) 2^(d−1) ≤ d 3^(d−1) a^(d−1).

One has to buffer the node until the end of its own block, including the input before (a+1)^d. To emit a sign strictly at a^d, use instead the **delayed stencil** described below. The first convention, with that one-block lookahead, is used in powerspin.py for the finite cutoff as explained in THREE-106.

Interpolating u^−s has error O_d((1+|s|)^d n^(−Re s−1)) for bounded real parts in Re s>0. This follows from the d-th derivative and the node distances O_d(n^(1−1/d)), applying the real interpolation inequality separately to both coordinates. Consequently the grouped difference Σ B_a a^−ds−Y(s) extends holomorphically as claimed, with polynomial vertical growth. The grouping is by input n. It equals the indicated difference by absolute convergence on Re s>1.

### Step two. One-bit feedback

Set g_a=B_a/(C a^(d−1)), so |g_a|≤1/4. For j=0,…,d−1 take delays D_j=8^j and coefficients h_j given by Lagrange interpolation of the nodes D_j at zero. Then Σ h_j D_j^r equals one for r=0 and zero for 1≤r<d. Also Σ |h_j|<3/2. Indeed ∏_{r≥1}(1−8^−r)≥6/7, so |h₀|≤7/6 and |h_j|≤(7/6)² 8^(−j(j+1)/2) for j>0. Start with u_a=0 before a=2. Recursively compute

    v_a=g_a+Σ h_j u_{a−D_j},
    q_a=+1 if v_a≥0 and −1 otherwise,
    u_a=round toward zero (v_a−q_a) on mesh 2^(−(d+1) bitlength(a)).

The interval |u|≤1 is invariant since |v|<7/4. The rounding error is at most a^(−d−1). This is an explicit high-order one-bit feedback rule. For the series against f(a)=a^(d−1−ds) the discrepancy q−g contributes, apart from an absolutely convergent rounding series,

    Σ_{a≥2} u_a [Σ_j h_j f(a+D_j)−f(a)].

The bracket is O_d((1+|s|)^d a^(−1−d Re s)) by Taylor cancellation, with constants allowed to depend on the closed vertical strip. This establishes (P1). Coefficients of H need not form an absolutely convergent Dirichlet series throughout that region. The grouped representation is essential.

### Timing and exact implementation

The first stencil can transmit index l at (l+1)^d−1 after processing its block. For literal emission at l^d use the following rule.

**Delayed stencil.** For l^d≤n<(l+1)^d use nodes (l+1)^d through (l+d)^d. Their Lagrange weights at n have magnitude ≤binom(d,j+1) at index l+1+j. For r<j each ratio is ≤(r+1)/(j−r), and for r>j it is ≤(r+1)/(r−j), by convexity. Multiplying gives binom(d,j+1). Hence at a the total absolute weight is ≤d a^(d−1) (2^d−1)≤d 3^(d−1) a^(d−1). The same C, proof and sign recursion apply. There is initially no weight at index two, so it is allowed to emit a startup sign there. The receiver must consistently use whichever transmitted sequence is chosen. All analytic conclusions in this section hold for either convention.

The arithmetic per event is rational, using O_d(log X)-bit operands by collecting weights with the common denominator of each fixed stencil, buffering only d stencils and keeping the dyadically rounded feedback states. The number of delayed states is fixed for fixed d. Reading all X input positions is still necessary for this particular encoder. Storage of the transmitted prefix alone costs O(X^(1/d)) bits.

## THREE-106 · Closure under multiplication and a latency control

Place weights C l^(d−1) q_l only at m=l^d in (J2). Every product index remains a perfect d-th power, and the arithmetic of these indices is exactly multiplication of the roots. Thus applying the Dirichlet exponential at length X is equivalent to applying it at length floor(X^(1/d)) and spreading the result. The final factor 1−2^(1−s) is applied separately. This equality is coefficientwise, including finite cutoffs.

The sign stream can feed the positive taper of THREE-102. For the ordinary jump input the correction to log ζ has a polynomial vertical bound of degree d from (P1) plus O(L) on Re s≥1/2+1/(4L). Take the height cutoff floor(L^(1/d)) and keep the other parameters of (T2). The proof of THREE-102 applies verbatim since the absolute Dirichlet norm of the signed input on Re s=1.25 is finite, ensuring the same bound for the exponential. In particular the one-bit isolated-symbol criterion survives, and the full weighted multiplicity law holds. The sign expansion can be slow for large fixed d.

There is also a direct time bound. With input limit X=2^(8M) take M=k in the taper, L=ceil(log₂ k), height floor(L^(1/d)) and the same margins as before. Taylor and coefficient errors are then exp(−c k/L), still more than sufficient for the interpolation argument of THREE-96. Use at most floor(log₂ X) Dirichlet convolutions on roots with factorial denominators cleared. For each order this takes O(X^(1/d) log X) multiply-adds by the divisor sum. The positive absolute Dirichlet norm bound at 1.25 bounds every cleared intermediate coefficient by X^1.25 times exp(O_d(log X log log X)), giving polylogarithmic bit length. The number of grid evaluations is polynomial in log X. Rational evaluation to 2^−k² absolute error also takes polynomial in log X bit cost per term. Indeed arguments and log magnitudes are polynomial in log X, and elementary range reduction with Taylor remainders and polynomially many guard bits suffices. Thus the receiver, given the signs, takes O_d(X^(1/d) polylog X) bit operations in this choice of parameters. This is an operation count for the construction.

powerspin.py uses the first stencil on the word through X=65536, assigning zero to unobserved entries of the last block. Its final sign is for that zero-extended finite word. One may discard it until the actual block is complete. For d=2,3,4 the script emits 255,39,15 signs. SAMcalc PairedPrimeEngine.dirichlet_convolve checks equality of the root-index and spread versions through all possible orders 8,5,4 respectively. The outputs differ from an empty input at 111,17,0 positions respectively. Without feedback the sign of g alone disagrees with the empty input at zero places for these samples. In particular the shortest record here with d=4 cannot even distinguish the input from empty yet. This is a finite latency control. See powerspin.log for the actual words, coefficients and counts.

# THREE · An eventual integer law on one sign per square

## THREE-107 · A floor with no zero data in the test

Use the SAM digit-change bits of THREE-31 and either full sign convention of THREE-105 at d=2. In particular one can use strictly causal emission. Only q₂,q₃,… are needed after encoding. At each integer N≥2 form the real sum

    M₂(N)=24 Σ_{l≥2} q_l log l (l/N)² exp(−l/N).

Then ordinary RH is equivalent to

    floor M₂(N)=2N for every sufficiently large integer N.              (F2)

The same equivalence uses only l≤N² and a rational approximation of the sum to absolute error ≤1/N. Indeed under RH eventually

    2N+.48 < M₂(N) < 2N+.52,

and off RH the two deviations above and below 2N are each unbounded along integer subsequences. The constant half comes from the repeated scale of the prime squares in Y. No arithmetic proof of the eventual floors independently of RH is supplied. The two foldings in this result are different. The input stores one signed pulse per square, and the output tests a single integer at each scale.

## THREE-108 · Quantitative law at every compression order

For d≥2 fixed, let C be as in (P1), X>0 real, and set

    M_d(X) = C Σ_{l≥2} q_l log l (l/X)^d exp(−l/X),
    a=1−d/2,        r=1−d+dΘ,
    B_d(X)=M_d(X)−Γ(1+d) X−(1/2) Γ(1+d/2) X^a.

Unconditionally, for each ε>0,

    B_d(X)=O_{d,ε}(X^(r+ε)),      B_d′(X)=O_{d,ε}(X^(r−1+ε)).

For every ν<r both signed ratios ±B_d(N)/N^ν are unbounded above at integers N→∞. Thus smoothing can reveal disturbances substantially smaller than one even in a stream of unit signs. On RH the leading oscillations are

    B_d(X)/X^a = −Σ_ρ Γ(1+dρ) exp(i dγ log X) + O_d(X^(−d/10)).        (F3)

Here zeros repeat with multiplicity. The series converges absolutely and has absolute sum less than .01 Γ(1+d/2). In particular for d≥3, M_d(N)−d!N tends to zero on RH and stays between .48 and .52 times Γ(1+d/2)N^a eventually. These assertions refer to the exact sums. For this finer scale one can retain l≤N² and use error ≤N^−d.

**Proof.** Mellin inversion of t^d exp(−t) with u the Mellin variable gives the integrand

    −C Q′(u) Γ(d+u) X^u,
    −C Q′(u)=−[Y′(s)+H′(s)]/d,       s=(u+d−1)/d.

Start on any vertical line Re u>1, with factor 1/(2πi). By (P1) and THREE-31, −C Q′ has residue 1 at u=1 and 1/2 at u=a. At u=1−d+dρ of real part ≥a its residue is minus the ordinary multiplicity. No other scaled zeros reach this region. The weight Γ(d+u) is regular on Re u>1−d. Horizontal differentiation of H by Cauchy retains polynomial growth.

For the upper estimates shift to Re u=r+ε, picking up the main pole if crossed. If r=1 the original integral on 1+ε already suffices. Otherwise take ε sufficiently small. The required polynomial bounds on the zeta logarithmic derivatives in the shift follow from the local product for ζ or the completed Hadamard sum. More explicitly, in any fixed positive real strip and |t| large remove the O(log(2+|t|)) zeros within one ordinate unit, each contributing 1/(s−ρ). The remaining terms are O(log²(2+|t|)) by summing inverse distance to height 2|t|, grouping the more distant conjugates to obtain O((1+|t|)/γ²) per pair, and subtracting the elementary and gamma derivatives by Stirling. This applies to the finitely many required scaled arguments. The others converge normally with bounded derivatives by the Euler product. Stirling decay justifies both contour displacement and differentiation in X. The subtracted secondary term fits the bounds since a≤r.

On RH shift instead to Re s=2/5. The only poles crossed are the two real ones and those from ordinary zeros. The new line is a fixed distance from all such poles and scaled copies. For the horizontal segments take ordinates in successive unit intervals avoiding the relevant zero ordinates by ≫1/log(2+|t|), possible by the same local count. The residues and new line give (F3). For its numerical estimate use the gamma product

    |Γ(A+iT)|/Γ(A)=∏_{j≥0}(1+T²/(A+j)²)^−1/2.

On RH, Σ_ρ (γ²+1/4)^−1=2+γ_E−log(4π)<.048, and each conjugate pair gives |γ|>6. Hence Σ γ^−2<.049. With A=1+d/2 and T=dγ, the first five factors bound the product by 22.5/|γ|⁵, using d≥2. The sum of these bounds is below .01. This suffices for the displayed intervals.

For the signed lower claims, the Mellin integral ∫₁^∞ B_d(X) X^(−u−1) dX has meromorphic continuation to Re u>1−d. In fact integrate M_d first over (0,∞) to obtain −C Q′ Γ(d+u), remove an entire small-X integral by exponential decay and subtract the two real principal terms. The resulting transform is regular on the real axis from a to infinity and still has every nonreal pole from ordinary zeros of real part at least a in u coordinates. It is also regular on a short real segment below a, since the next real scale s=1/3 is separated. For any ν<r choose a real v strictly between ν and r, close enough to r that the real ray from v is regular. Some such nonreal pole has real part >v by the definition of Θ and symmetry. If one sign were bounded above by X^v eventually, then X^v minus that signed B_d would be nonnegative eventually. Its Mellin abscissa is finite by the upper bound and at least the real part of the pole. Landau's theorem for integrals of eventually nonnegative functions forces a real singularity there, contrary to regularity beyond v. This gives arbitrarily large X exceeding X^v in each sign. Landau's assertion here follows by moving the starting point past the sign exceptions, expanding at a real convergence point to the right of the abscissa and using monotone convergence of the Taylor series toward the left. If analytic at the abscissa, a sufficiently close starting point would give convergence past it.

Taking v>r−1/2 and using the derivative bound with ε<1/2 transfers these peaks to the nearest integers with relative loss o(1). The omitted l>N² cost O_d(exp(−N/2)) by the exponential weight. This gives all claims, including (F2) since r>0 at d=2 off RH. The limited-precision rule of (F2) is insensitive to ties at early scales.

The exact link still needed for closure is a uniform arithmetic bound on that eventual sequence of floors. Failure of (F2) on a finite prefix does not decide the eventual statement.

# THREE · The exact starting point is 41

## THREE-109 · A universal floor criterion from the digit jumps

Use b_m=floor(log₅₄ lcm(1,…,m)) and y_m=[b_m>b_{m−1}]. The following specialization of THREE-105 fixes every convention. For l≥2 let

    B_l = Σ_{(l−1)²≤m<l², m≥4} y_m ((l+1)²−m)/(2l+1)
          + Σ_{(l−2)²≤m<(l−1)², m≥4} y_m (m−(l−1)²)/(2l−1).

Start u_j=0 for j<2. In increasing order l≥2 set

    v_l=B_l/(24l) +(8u_{l−1}−u_{l−8})/7,
    q_l=+1 if v_l≥0, otherwise −1,
    u_l=trunc(2^(3 bitlength(l)) (v_l−q_l))/2^(3 bitlength(l)).

Here trunc is toward zero. All encoder arithmetic is rational. For N≥2 define

    R_N=24 Σ_{l=2}^{N²} q_l log l (l/N)² exp(−l/N) −2N.

**The following are equivalent.**

1. Ordinary RH.
2. For every integer N≥41, floor R_N=0.
3. For every integer N≥41, .01<R_N<.99.

The same equivalences hold with any rational approximations within .001 of R_N, so the finite tests can be implemented with rational inequalities alone. At N=40 even the lower endpoint is above 1.0048. No earlier universal starting point is possible. The reverse implication uses THREE-108. Below is the proof of the forward implication with the constants and finite bridge. The existence of the arithmetic bounds independently of RH remains unresolved.

### Infinite tail estimate on RH, N≥10000

Let φ(t)=t² exp(−t), f(r)=log r φ(r/N). First compare the infinite signed sum M₂(N) with the uncompressed positive sum

    U(N)=Σ_{m≥2} y_m f(√m)/√m.

**Feedback.** With g_l=B_l/(24l) the state bounds in THREE-105 give

    |24Σ(q_l−g_l) f(l)| ≤ 96 ∫₂^∞ |f″(r)| dr +24 Σ_{l≥2} l^−3 f(l).

Indeed the absolute interpolation kernel for f(l)−(8f(l+1)−f(l+8))/7 is K(t)=(8−t)/7−(8/7)(1−t)_+ on 0≤t≤8, zero elsewhere. It is nonnegative and the sum of all its integer translates is 4 (on each unit cell the sum is linear and 4 at both endpoints). The rounding discrepancy has magnitude ≤l^−3. Its last sum after the factor 24 is ≤24/N since log l≤l and Σ_{l≥1} exp(−l/N)≤N.

One has

    ∫₂^∞ |f″| ≤ (1.4 log N + 12)/N.

For detail, ∫₀^∞|φ″|=2(φ′(2−√2)−φ′(2+√2))<1.4. The extra integral ∫₀^∞ |log t| |φ″(t)| dt is ≤2+16/e<8 using |φ″|≤2 up to one, then log t≤t/e and |φ″|≤(2+4t+t²)e^−t. The other derivative terms cost 2∫|φ′|/t+∫φ/t²=2(1+2e^−2)+1<4. The complete feedback cost is therefore less than .242 for N≥10000.

**Moving an event to two square sites.** For r=√m≥2 put h(m)=f(r)/r. Then

    h″(m)=e^−t [(t²−t−1) log r−2t]/(4 N² r³),    t=r/N.

The delayed stencil evaluates the linear extrapolant at m using (l+1)²,(l+2)² where l=floor r. The error is bounded by half the product of distances times the supremum of |h″| between m and (l+2)². The product is at most (2r+1)(4r+4)≤16r². Integrate this bound over a unit cell z∈[m−1,m] with w=√z/N. Throughout the derivative range the scaled argument lies in [w,w+.001], and log of the square root is at most log N+w. Thus the error per cell is bounded by the integral over it of

    2 e^−w [(w²+2w+2)(log N+w)+2w+1]/(N²√z).

Summing, extending to zero and infinity and changing variable to w costs at most 4(6 log N+15)/N<.029. There are no events at 2,3. This gives |M₂−U|<.271.

**The lost small-prime events.** Restore every prime power to U, calling the result U*. At each p≤53 put t=p^(a/2)/N. The missed contribution is at most (1/N)Σ_{a≥1} (log N+t)t e^−t. For either t e^−t or t² e^−t the sum over this geometric progression is ≤4 by comparison in log t with its integral divided by (log p)/2 plus its maximum. Indeed the functions are unimodal, the two integrals are one and the maxima are less than .55. With 16 small primes this gives

    0≤U*−U≤64(log N+1)/N<.066.

**The restored sum.** Grouping prime-power contributions by divisors gives

    U*=Σ_{a≥1} φ_E(a) V_a,       V_a=(1/2)Σ_{m≥2} Λ(m) m^(−a/2) φ(m^(a/2)/N),

with φ_E Euler's totient. At p^j the identity is Σ_{a|j}φ_E(a)=j. For a=1,2,3 Mellin inversion shifts the integral with integrand

    (1/a)(−ζ′/ζ)(s) Γ(1+2s/a) N^(2s/a−1)

from Re s=2 to −1/4. The horizontal segments vanish along the standard sequence in THREE-108. The pole at one gives Γ(1+2/a)N^(2/a−1)/a. The totals for these three main terms with the totient factors are 2N, 1/2 and a number between 0 and .031 (log convexity gives Γ(5/3)≤1).

Here are explicit error bounds. On the new line |ζ′/ζ|≤30+2|Im s|, from the functional equation. The four terms are bounded by log(2π), (π/2)cot(π/8), 2+2|Im s| for the digamma by its convergent difference series at Re(1−s)=5/4, and Σ log m/m^1.25≤17 by the integral and maximum. Rotating the gamma integral by ±π/4 gives

    |Γ(1−1/(2a)+2it/a)| ≤4 exp(−π|t|/(2a)).

The three weighted line costs total at most

    (4/π) Σ_{a=1}^3 φ_E(a)/a (60a/π +8a²/π²) N^(−1−1/(2a)) < .003.

The zeros at a=1 cost <.0052 by THREE-108 (22.5·.049/6³). For a=2,3 use the first two gamma product factors there. With A=1+1/a the weighted costs are at most

    (φ_E(a)/a) N^(1/a−1) A(A+1)(a/2)² · .049,

since Γ(A)≤1. Together these two cost <.0016. The combined error for a=1,2,3 is less than .011.

**Higher scales.** The elementary bound ψ(x)≤3x follows by summing ψ(2m)−ψ(m)≤log binom(2m,m)≤2m log 2 up to the next power of two. For a≥4 use this bound on the increasing portion of the unimodal summand by replacing it by its maximum, then integrate on the decreasing portion by parts. The result is

    φ_E(a) V_a ≤ (3/2) φ_E(a) N^(2/a−1) (.368+2/a).

Indeed the maximum of t e^−t is 1/e, the peak occurs at m=N^(2/a), and the integral uses Γ(1+2/a)≤1. The sum of these bounds for 4≤a≤27 is less than .107 at N=10000 and decreases. A rational check is recorded in bounds41.py.

Put J=ceil(2 log₂ N)≥27. For 28≤a≤J the total is at most .67 J(J−27) N^(−13/14)<.010. To see the last bound write N=10000 exp u, u≥0. Then J≤28+3u and (28+3u)(1+3u)e^(−13u/14)<70 by maximizing the three monomials separately.

For a=J+j, j≥1, the summand is already decreasing for m≥2. With x₀=2^(a/2)/N≥2^(j/2) integration by parts from 2 gives at most

    (3a/(2N)) [2x₀e^−x₀+(2/a)N^(2/a) ∫_{x₀}^∞ u^(2/a)e^−u du]
       ≤ (4a/N) x₀ e^−x₀.

Here N^(2/a)≤2 and the integral is at most (x₀+1)e^−x₀. For g(t)=2^(t/2) exp(−2^(t/2)), Σ_{j≥1}g(j)≤∫₀^∞g(t)dt<1.1 and Σ_{j≥1}j g(j)≤∫₀^∞(t+1)g(t)dt<5 using log x≤x−1. Thus the last contribution is ≤4(1.1J+5)/N<.015.

Putting the signed bounds together gives

    .5−.271−.066−.011 < M₂(N)−2N
       < .5+.271+.031+.011+.107+.010+.015 = .945.

At N≥10000 the l>N² tail costs less than .001, for example by geometric comparison as in THREE-110. This completes the infinite part. Only the bound for the zero contributions used RH.

## THREE-110 · Exact finite bridge, early failures and how to reproduce it

The finite bridge is unconditional. Each interval below is for the residual R_N, using the stored finite terms and a bound for any terms not stored.

    N             lower bound          upper bound
    40            1.004881021          1.004881022
    41             .967375395           .967375396
    41…704         .470145320           .967375396
    705…10000      .524782              .581894

Thus all 9960 required floors through 10000 hold. At N=2 the residual has floor −30, and the N² cutoff differs materially from a longer sum there. In 2…704 the zero residual-floor class occurs 669 times, and class +1 occurs at 24…40. The full records including the earlier negative classes are in longfloor.log and longfloor.dat.

**Input.** squarefloor.py uses dense lcm digit changes and SAMcalc interval logarithms and exponentials. squarefloor.log records the signs and the sums through N² and through 256 for 2≤N≤16. longfloor.py extends the source through 2^28 with SAMcalc sieve_primes and a 128-bit directed mantissa interval. It merges prime and higher-power events in order. Starting at one, multiply by p at n=p^a, determine the number j of factors 54 to remove to keep the mantissa in [1,54), and divide by 54^j rounding out. The script checks at each event that the endpoints identify the same j. It found 14,632,960 events, 64 missed. The 16,383 transmitted signs are in longfloor.bits, with the first 255 checked against the smaller direct version.

For 2^36 sites the listed menu lacks a segmented prime-power digit sweep and an interval batch for this full family of weighted sums. A separate integer C++ instrument uses the staged engine's exact list of primes through 262144 as seeds (seg.in). seg.cpp crosses off odd multiples beginning at the larger of p² and the first odd multiple in each segment. Every odd composite has a prime divisor among these seeds. It emits 2 and the surviving odd primes merged with all higher powers, and accumulates just the number and sum of hit positions per square block. This suffices by linearity of the two weights in THREE-109. seg.log has 2,874,422,303 prime-power events through 2^36 and 87 misses recorded individually in seg.skip. The final event at exactly 2^36 is outside the completed blocks. seg.dat records the 262143 completed blocks beginning with index one.

For the large sweep the directed lower mantissa is an integer lo in units of 1/S, S=2^56. Each multiply/divide step discards less than one unit against a retained value ≥S. At event count j the ratio of true to retained mantissa using the same exponents is between one and (1+1/S)^j≤1+2j/S for this range. At every p<54 the code checks lo(S+2j)<54 S² before and after multiplication and normalization. Thus both endpoints of that step have the exact digit index. At larger p every event is a hit independently of the index. This explains why the directed comparison needs only the sparse small-prime checkpoints. All exact products in this normalization fit unsigned 128-bit arithmetic, since S=2^56 and p≤2^36. sweep.py reconstructs B_l, rounds the states exactly with rational arithmetic, and checks the common prefix against longfloor.bits. The 262143 signs of sweep.bits contain 131552 plus signs.

**Evaluation.** For each N use exp(−1/N) enclosed by SAMcalc native_exp and directed repeated multiplication. For 2≤N≤704 longfloor.py uses 60-trit native_log and native_exp enclosures with integer accumulation. longfloor.dat stores lower and upper residual endpoints in units of 10^−9 and a certified floor. For the larger range sweep.py emits the log enclosures in units 2^−48 and the one-step exponential enclosures in units 2^−63 to sweep.in. sweep.cpp multiplies the positive exponential intervals by each other and by the log endpoints with outward integer divisions. It accumulates signed integer products with l² before the final scaling. For example, absolute per-term unweighted log-exponential integers are below 14·2^48, and Σ_{l≤L}l²<6.1·10^15 at L=262144. Even multiplying these bounds by 24 and the final display factor 10^6 stays below 2^127. sweep.dat gives outward endpoints in units of 10^−6. sweep.log records zero exceptional floors.

For truncation at L<N² the bound for the remaining terms follows from the ratio estimate for positive log l l² exp(−l/N). Its successive ratio for l≥L≥3 is at most exp(3/L−1/N). Thus the missing unsigned cost is bounded by

    24 log L (L/N)² exp(−L/N)/(1/N−3/L)

whenever L>3N. At L=16384 use log L<10. At L=262144 use log L<13 and (1/N−3/L)^−1<12000. This also bounds the tail to infinity. Applied at L=N² for N≥10000 it gives the stated .001 bound with considerable room. All displayed finite bounds are insensitive to an additional .001 absolute error for the criterion at N≥41 and the exclusion at N=40.

**Commands in the peer directory.** Python uses the staged SAMcalc 3.4 module, jumps.py and powerspin.py. The C++ programs require a compiler with 128-bit integer support. Keep assertions enabled in both languages.

    python3 -B bounds41.py
    python3 -B squarefloor.py > squarefloor.log
    python3 -B longfloor.py > longfloor.log
    python3 -B -c 'from samcalc_v3_4 import sieve_primes;print(*sieve_primes(262144))' > seg.in
    g++ -O3 -std=c++17 seg.cpp -o seg
    ./seg < seg.in > seg.log
    python3 -B sweep.py emit
    python3 -B sweep.py spins > sweep.log
    g++ -O3 -std=c++17 sweep.cpp -o sweep
    ./sweep < sweep.in >> sweep.log

The large calculation is optional for inspection. All operands, signs and intervals are retained. bounds41.py uses SAMcalc 96-trit intervals for the analytic constants, including the finite totient sum.

## THREE-111 · Parity alone eventually suffices

For every fixed d≥2 the parity of floor M_d(N) is eventually always even on RH. Off RH it has arbitrarily long constant blocks of both parities. Here use the exact infinite M_d, or truncate at N² with error ≤N^−d. The statements refer to each convention in THREE-105.

Indeed for the centered function T(X)=M_d(X)−d!X the derivative tends to zero unconditionally. This follows from THREE-108 unless r=1. A direct argument also covers that case. By the Mellin representation there the H contribution and its derivative can be moved to any line Re s=ε>0 below 1/2. The Y contribution is exactly

    Σ_{m≥2} y_m (log m/d) m^(1/d−1) φ_d(m^(1/d)/X),     φ_d(t)=t^d exp(−t).

By the prime number theorem Σ_{m≤x} y_m log m∼x, as the higher powers and finitely many small prime ladders cost o(x). Partial summation gives Σ_{m≤U^d} y_m (log m/d) m^(1/d−1)∼U. Differentiation of the smoothed sum therefore gives limit ∫₀^∞ −t φ_d′(t) dt=d!, by scaling the counting measure and using exponential decay. This establishes T′=o(1).

On RH the assertion follows from THREE-107–108. Off RH, if r>0, both signed excursions of T are unbounded and T′=o(1), forcing arbitrarily long visits to fixed interior intervals such as (1/4,3/4) and (−3/4,−1/4). If r≤0, both signs reach magnitude ≥X^(r−ε) for arbitrarily large integer X by THREE-108 since r>a. Choose ε<min((r−a)/3,1/6). The derivative bound gives same-sign intervals of length X^(1−3ε) at such peaks with a retained half of this size. For r<0 choose ε also below −r, so T→0 and these intervals give both parities. For r=0 either both signs have arbitrarily large excursions in magnitude above 1/2 (giving visits inside the two intervals about ±1/3), or on each side use the following argument separately. If that sign reaches 1/2 infinitely often, interpolate against opposite-sign peaks to obtain long visits to magnitudes between 1/4 and 1/2. Otherwise all sufficiently late excursions of that sign are below 1/2 and the derivative intervals just obtained apply. The truncation and indicated error are smaller than the retained margins. Since d!N is even, the conclusion follows.

## THREE-112 · Taper controls and a shorter deletion proof

At s=3/4, X=16384 terms, taper.py uses 64-trit SAMcalc logs and intervals to compare the unaltered jumps, shifting every hit forward one place, and the b=3/4 thinning of THREE-100. The shift leaves only one hit position in common among 1933, but changes every prefix count by at most one. At polynomial degree 16 the three respective values lie in [.1190564622,.1190564623], [.1191337583,.1191337584] and [.0111400701,.0111400702]. The shift preserves the limiting divisor. It need not preserve the numerical value of the function. See taper.log for the full order scan. This small example uses a fixed length independently of the asymptotic tuning.

For the deletion control of THREE-100 the positive taper of THREE-102 gives a shorter route. At a specified new zero b+i r the factorization (J3) extends analytically to a disk centered at 2+i r of radius strictly greater than 2−b. Indeed the pole candidates of the shifted reciprocals are all strictly left of Re s=b by the classical zero-free line, only finitely many are near that disk, and the other factors extend a positive distance farther. The same strict gap holds for nearby heights. The Taylor estimate in THREE-102 therefore gives exponential accuracy in M at scale 1/k around the new zero, including its fixed-order derivatives by Cauchy estimates. The absolute coefficient tail on Re s=1.25 uses only the binary input. The same transverse crossings occur and the same spurious mass lower bound holds. This argument needs no Mertens remainder. That remainder was used for the separate raw cutoff result.

# THREE · How few multiplicative generators can carry a whole Dirichlet word?

## THREE-113 · Statement and scope

This is a general coding theorem. Start with any one-sided binary word y_n, n≥2. An encoder emits signs at fixed generalized positions 2^u, in increasing u, using only inputs n≤2^u. Positions and positive weights A_u do not depend on the input. Its transform and the reference transform are

    V(s)=Σ_u A_u q_u 2^(−us),        Y(s)=Σ_{n≥2} y_n n^−s,    q_u=±1.

Require absolute convergence on some right half-plane and that V−Y continue holomorphically to Re s>0. For any arbitrarily slowly increasing overhead tending to infinity there is a causal encoder with these properties, in fact with **entire** difference, sending at most O((log X)² times the overhead) bits through X. The positions all belong to the multiplicative monoid generated by

    2,    2^α,    2^(α²),              α=∛2.

The number of generators three is minimal for this model. Every such universal causal encoder needs ω((log X)²) bits through X, even with arbitrary fixed positions and only right-half-plane holomorphy of the difference. The lower bound pertains to all binary words. It need not hold for the single arithmetic word if one allows an encoder already supplied with its law.

Consequently the jump word has a three-generator representation preserving the logarithmic exponents, pole residues of its derivative, the branch counts and the lifting laws of THREE-31–40. The coefficient ring for multiplication of generalized Dirichlet series is just the ordinary power series ring in three variables since 1,α,α² are rationally independent. Keeping all positions through X uses at most O((log X)³) coefficient slots in that ring, including possible products. This result concerns the analytic content retained and the number of transmitted signs. It is separate from the computational cost of processing the original input or resolving tiny analytic continuations.

### What gave the construction

The perfect-power encoding of THREE-105 keeps multiplicative closure but still needs a positive power of X bits. The resulting question was whether near-quadratic logarithmic cost can coexist with closure under multiplication on a fixed finite set of generators. Quantizing polynomial moments separately loses that closure. The construction below instead makes each binary digit itself a movable mass at an admissible monoid point. Repeatedly changing the interpolation interval supplies enough distinct points to do this without reusing an index. The matches are in polynomial moments of the logarithm, not individual integer locations.

## THREE-114 · Available points and moving grids

We give the proof with log coordinates to base two. In each shell [L,2L), L a sufficiently large power of two, choose a power of two h=h(L) tending to infinity as slowly as desired, with h≤log L and h≥4 eventually. Divide the shell into h² subintervals of length b=L/h². Put D=Lh. For a particular subinterval [A−b,A), use D successive Chebyshev grids, each of D nodes. They are strictly to the right of A and contained in [L,4L). Positions for shells two generations apart are therefore disjoint. Tag the parity of log₂ L by the parity of the first exponent coefficient and tag the subinterval by the second coefficient modulo h².

For step t=1,…,D let the center be A+2b+L/2 plus a small translation and the radius L/2+t b/(2D). Choose each translation in [0,b/(8D)]. These intervals are nested. Each grid consists of the affine images of z_j=cos θ_j, θ_j=(2j+1)π/(2D), 0≤j<D. The full set can be arranged so that any interval of length 4δ, δ=L^(-7/4), meets a bounded number of grid nodes for this subinterval, independently of L.

To verify, choose translations independently and uniformly on equally spaced meshes of L⁵ points in their allowed ranges. For a fixed interval of length 10δ, at most O(√D) nodes per grid could meet it under translation, because an interval of length O(L/D) in a grid of length comparable to L contains O(√D) nodes by the cosine spacing. Each potential node has probability O(h³δ+L^−5) of doing so. Within a single translated grid at most one node meets this interval for large L, since the minimum spacing is ≫L/D². The expected number of contributing grids is at most

    O(D^(3/2)(h³δ+L^−5)) = O(L^(-1/4) h^(9/2)).

For independent indicators the probability of at least 20 hits is at most the twentieth power of this mean divided by 20!, by summing over subsets. Cover the relevant length by O(L/δ) such test intervals, placing starts on a mesh ≤δ. The union bound tends to zero. Hence suitable deterministic grids exist. One can take the first successful translation list in a fixed order, or fix the variables in turn without increasing the conditional expected total number of offending 20-subsets.

**Cubic lattice.** For each node x one can reserve O(log D) distinct points

    u=a+cα+eα²,            a,c,e nonnegative integers,

within δ of x, satisfying both tags, with no point reserved twice. The constants in O(log D) can be any fixed choice. Here are details justifying the mesh and positivity.

Let λ=α−1. Multiplication by λ on the coefficient triples is an integer unimodular matrix M, since the norm of λ is one. Its eigenvalues are λ and a conjugate pair of modulus λ^(−1/2). For any real triple v the integer triple M^m round(M^(−m)v) has coefficient error O(λ^(−m/2)) and projection error O(λ^m) under the map (a,c,e)↦a+cα+eα². This follows from diagonalizing M and from the real projection being a left eigenvector with eigenvalue λ. To stay in a prescribed coset, subtract a tag representative, divide by 2h², apply this rounding and undo the change. Start at the positive real triple (x/3,x/(3α),x/(3α²)). Choose m as large as permitted by 2h² λ^(−m/2)≤c₀L, with a fixed sufficiently small c₀. Coefficient errors leave all entries positive, and the projection error is O(h⁶/L²). The same estimate holds for every nearby target. As δ/(h⁶/L²) grows faster than log D, separated targets in the allowed interval provide more than enough different points. At most a bounded number of other nodes have overlapping neighborhoods by the preceding construction. Greedy reservation therefore works. Tags exclude any conflict between different subintervals or adjacent shells.

## THREE-115 · Binary approximation of the moments

Represent the input events by unit masses at log₂ n. We may first move each of these coordinates by at most 2^(−D) to a rational point in the subinterval. This incurs an entire error after summing over shells, since D/L tends to infinity and there are at most 2^(2L) events per shell. Subinterval membership is exact using the integer endpoints in log coordinates. An algorithm can enclose the logarithm to the required tolerance and clip its approximation to the interval. The remaining computations can use real algebraic numbers.

We will match all polynomial moments through degree D/2 to exponentially small error, in the sense specified below. Use coordinates normalized affinely to [−1,1] on each grid. The ordinary cardinal polynomials are denoted by ℓ_j. For the first grid assign coefficients at its nodes by applying these cardinal polynomials to the input masses and summing. Each coefficient has magnitude ≤R₁=2^(100L). To see this, each input is within 4b of the left endpoint, hence its normalized coordinate has magnitude ≤1+8/h². The cardinal expansion

    ℓ_j(z)=D^−1(1+2 Σ_{r=1}^{D−1} T_r(z) cos(rθ_j))

uses the Chebyshev polynomials T_r. On the indicated range |T_r|≤exp(4D/h) by cosh u≥1+u²/2. Multiplying by twice the number of events gives the stated bound. The extrapolation is what permits causal transmission even though all output nodes lie strictly later.

For subsequent grids we require an interpolation rule that does not magnify the total absolute mass very much. Use

    K_j(z)=D^−1(1+2 Σ_{r=1}^{D−1} χ_r T_r(z) cos(rθ_j)),
    χ_r=min(1,2−2r/D).

By discrete cosine orthogonality, Σ_j K_j(z)p(z_j)=p(z) for every polynomial of degree ≤D/2. For z=cos θ the kernel is the half sum of the translates by ±θ_j of 2F_D−F_{D/2}, divided by D, where F_m(t)=|Σ_{r=0}^{m−1} exp(irt)|²/m. The 2D angles ±θ_j are equally spaced. Their translated F_m sum is 2D for m≤D, so Σ_j |K_j(z)|≤3. Also

    |K_j(cos θ)| ≤ C₁/(1+D²|θ−θ_j|²),    0≤θ≤π.

This follows from the sine formula for F_m and the circular distance of θ+θ_j to zero being at least |θ−θ_j|.

Suppose the preceding grid has residual coefficients bounded by R_t=2^(100L−t+1). Transport them to grid t by K evaluated at the old nodes in new coordinates. Their new magnitudes are at most R_t w_j with

    w_j=Σ_{old i} |K_j(new coordinate of old i)|.

Here Σ w_j≤3D and each w_j=O(√D). For the latter, partition the new angular interval into pieces of length 1/D. Each corresponds to physical length O(L/D), containing O(√D) old nodes. Sum the kernel bound over pieces. For the first grid take w_j=1.

At each node allocate the least integer b_j≥1 for which 2^b_j≥16(1+w_j). At the reserved distinct points send signs with weights

    (R_t/8) 2^l,         0≤l<b_j.

All these choices of positions and weights are independent of the input. If concentrated at their grid node the signed amplitudes approximate any coefficient in [−R_t w_j,R_t w_j] to error ≤R_t/8 by choosing the nearest odd-multiple level. There are O(D) bits per grid since Σ w_j≤3D, and at most O(log D) bits at one node.

We must account for sending each weight at a different point. Represent each transmitted mass back on this grid by the cardinal polynomials. A normalized displacement is at most ε=2δ/L. For each row j the sum over i of the largest possible change of ℓ_j at node i is

    O(D² ε log D).

Indeed |ℓ_j|≤2 on the interval by its expansion, and Markov's polynomial inequality bounds the diagonal change by 2D² ε. All perturbed points stay inside the interval by the endpoint spacing. For i≠j use ℓ_j(z)=T_D(z)/(T_D′(z_j)(z−z_j)), |T_D′(z_j)|=D/sin θ_j, |T_D′|≤D² and |z_i−z_j|≥c sin θ_j |i−j|/D. This yields O(D² ε/|i−j|) per node. The last separation follows directly from the difference of cosines. Total amplitude emitted near i is O(R_t(1+w_i)), so each row error is at most

    O(R_t √D D² ε log D) = o(R_t).

Thus after subtracting the actual signed masses the residual represented on the grid has each coefficient bounded by R_t/2=R_{t+1}. Its action on polynomials of degree ≤D/2 is exactly that of the remaining discrepancy. This induction validates every step of the encoding. It is the reason for using two different interpolation kernels.

### Passing from moments to analytic continuation

After D layers the residual coefficients are bounded by 2^(100L−D). The total variation of all transmitted masses on the subinterval is O(D 2^(100L)) since the step sizes halve. For any fixed disk |s|≤R approximate 2^(-su) on 0≤u≤4L by its Taylor polynomial in u through D/2. The error is at most

    exp(C_R L) (C_R L)^(D/2+1)/(D/2+1)!.

This decays faster than exp(−cL) for every fixed c as h→∞. The polynomial has supremum at most exp(C_R L) there. Its integral against the discrepancy is its action on the final residual, bounded by D·2^(100L−D) exp(C_R L). The resulting error, summed over the h² subintervals and dyadic shells, converges locally uniformly throughout the complex plane. Initial shells can be omitted, contributing a finite entire correction. For Re s>102 the signed output series itself converges absolutely since u≥L and total amplitudes are bounded as above. This identifies the continuation of V−Y.

The cost per shell is O(h²D²)=O(L² h⁴). Take nondecreasing h slow enough that h⁴ is bounded by the desired overhead, using its nondecreasing lower envelope if necessary. Summing over dyadic L≤log₂ X gives the cost asserted in THREE-113. The exact signs can be selected by algebraic comparisons after the first approximation of the input logarithms. For example, with all output nodes chosen, at each node take the smaller admissible signed aggregate in a tie, then use its unique binary encoding in the indicated weights. Omit any small shell where the separation or perturbation checks do not yet hold. All these checks can be made on the grids independently of the input and succeed for all sufficiently large L. The construction is mathematical and no capacity benchmark for its encoder is claimed.

## THREE-116 · Causal lower bound, including nonuniform analytic error

Suppose the positions and weights are fixed, and the output converges absolutely somewhere, so its absolute sum is independent of the sign word. In this proof only, use natural logarithm u for the position. Let B(X) be the number of transmitted binary decisions through position X. If every binary input has holomorphic discrepancy on Re s>0, then

    B(X)/(log X)² → ∞.

The conclusion does not assume a uniform bound for those analytic discrepancies on any compact set.

**A localization consequence.** Write F(s)=Σ a_u exp(−su) for the difference of the two streams of a particular input. Choose c>1 where both converge absolutely and set σ=1/2. For every fixed finite H, analyticity forces

    sup_{|t|≤H} |Σ a_u exp(−(σ+it)u) exp(−(u−L)²/(4L))|=O_{F,H}(1)    (C1)

as L→∞. Indeed the sum equals

    √(L/π) ∫ exp(L(w²+w)) F(σ+it+w) d Im w

on Re w=c−σ by the Fourier integral of the Gaussian. Truncate the integral at |Im w|=B with B²>(c−σ)²+(c−σ)+2. The discarded tails are exponentially small by absolute convergence. Shift the finite segment to Re w=0. The horizontal segments are exponentially small by the finite compact bound for F, and the central integral is bounded by that compact bound since the Gaussian there has normalized mass one. This establishes (C1).

Choose a fixed K large enough that for all u≥K L,

    (c−σ)u−(u−L)²/(4L) ≤ −L.

Then terms later than that position cannot change the smoothed sum by more than O(exp(−L)), uniformly in input, by the common absolute majorant at c.

**Forcing a contradiction.** If the conclusion fails there is a sequence of arbitrarily large L with B(exp(KL))≤C L², for one finite C. Fix h a positive integer as large as needed depending on C. In [L,1.1L] use points u_j=L+j/h, 0≤j≤floor(.1Lh). At the j-th point allow as input ones the first r_j consecutive integer positions beginning at ceil(exp u_j), with independent integer 0≤r_j≤floor(exp(.7L)). The clusters are disjoint for large L. They lie within O(exp(−.3L)) in log coordinate of their assigned points. The log of the number of choices before spacing is at least .07 h L².

First compare the smoothed input sums of two choices in |t|≤πh. In fact replacing the cluster by its count at u_j costs uniformly O_h(L exp(−.1L)) over all clusters, by the derivative of the weighted exponential, since .7−.3−.5=−.1. After replacement the difference is a common phase times a trigonometric polynomial whose frequencies are j/h. Orthogonality gives squared mean equal to the sum of the squared weighted count differences. If a single count differs by one, that alone would be exponentially small. For this reason the next spacing correction is necessary.

**Quantization of the packing.** Restrict every r_j to a multiple of ceil(exp(.6L)). This still gives at least exp(.09L) choices per cluster for all large L. Choose h larger if necessary so .009 h>C log 2. Every differing coefficient now has magnitude at least exp((.6−.55−.0025)L), since the envelope at u_j is ≥exp(−(.55+.0025)L). Thus the separation grows exponentially on this restricted family.

Freeze the word inductively along a sufficiently lacunary subsequence of the indicated L. At a new stage keep the earlier prefix fixed and fill the rest through log position K L by zeros apart from the new clusters. Two choices must yield the same output through K L by the bit count and causality. At least one therefore has a truncated discrepancy whose band supremum is at least half their separation. Choose it and freeze. Later stages change that supremum by at most the exponentially small tail bound. The resulting single infinite word violates (C1). This establishes the claim.

This argument also excludes a fixed amount of power-law lookahead by enlarging the frozen interval and using common decisions through K L. A fixed monoid with only two generators greater than one has at most O(log² X) positions through X. With one fixed-weight sign per position it cannot carry every word in this sense. Combined with THREE-113–115 this determines the minimum rank. The proof applies more generally when the output through X is described by B(X) bits and has a common absolute majorant on some right half-plane. The cost of specifying positions must then be included.

## THREE-117 · Exact cubic mechanism and a rank-loss control

The native operation GEN3_PARAMETRIC_CHARPOLY, key THREE_CUBIC, used the matrix

    T=[−1,0,2; 1,−1,0; 0,1,−1],   K₁₃=1,

with all other entries of K zero. Its exact ascending coefficients give

    det(xI−T−gK)=(x+1)³−(2+g),       discriminant=−27(2+g)².

In particular at g=0 it is unimodular and the real contraction is α−1. The repeated-root point g=−2 is different from the loss of invertibility at g=−1. The latter, tested with GEN3_COMPLEX_SOLVE against the first coordinate vector, returned INVERTIBILITY_UNRESOLVED and control_outcome COMPLETED_AS_DECLARED under key THREE_COLLAPSE. At g=−1 the rows sum to the zero row vector when added, so the chosen right-hand side is even outside the range. The determinant and range statements follow by elementary algebra. The retained returns are THREE_CUBIC.json and THREE_COLLAPSE.json, with inputs cubic.json and cubiccontrol.json.

## THREE-118 · A finite transport example

cubicgrid.py demonstrates the arithmetic of moving the masses, using 160-trit SAMcalc intervals. Here L=2^36, A=2L, and the two unit inputs are at log₂ positions A−L/2048 and A−L/4096. There are 16 layers of eight nodes, using six signs per node and center A+L/2+L/1024, radius L/2+tL/32768 for t=0,…,15. The one-packet example has no tagging requirement. At each node reserve six targets spaced by 2^−20, rounded to actual monoid points by 20 cubic-unit iterations. Their observed absolute projection errors were below 10^−10 and all 768 points are distinct, positive in all three coefficients and later than A. Within a layer the code selects the sign group at a node after applying preceding groups' displacements.

With R=8·2^−t, the maximum of the 16 upper bounds for the post-layer residual divided by R is .124429. For powers 0 through 4 of u/L−2 the final absolute moment errors are bounded above by (61036,24559,14443,8975,5561)·10^−9. The table in cubicgrid.json records layer, node, binary place, three integer coefficients, sign. Reconstruct its signed amplitude by multiplying the sign by R times two to the binary place divided by eight. The absolute position is specified by the three coefficients, without expanding a number of size 2^u. This finite example uses a chosen scale and direct node separation. The asymptotic theorem uses nested grids, tags and the crowding argument to handle all shells.

# THREE · Two-dimensional motion and signed counting

The line profiles of THREE-83 and the squares of THREE-88 have a continuous counterpart. The following results concern holomorphic functions on a plane domain, not only the completed zeta function. For f holomorphic and not identically zero on a connected domain Ω set g=conj f/f away from its zeros. Values at individual zeros do not matter for area integration. Let dA denote area.

## THREE-119 · Nonlinear intensity of a phase singularity

For real δ↓0 the following are local weak limits of measures in Ω when tested against continuous functions of compact support.

    |g(z+δ)−g(z)|² dA / (δ² log(1/δ)) → 4π Σ m_ρ² δ_ρ,
    |g(z+δ)−g(z)|^p dA / δ² → Σ C_{p,m_ρ} δ_ρ,       p>2,
    C_{p,m}=∫_ℂ |(((conj u+1)u)/((u+1)conj u))^m−1|^p dA(u).

Here δ_ρ is a point mass at the distinct zero ρ. The first measure assigns weight proportional to squared multiplicity. The second measures a different function of multiplicity.

**Derivation.** Outside small disks about the finitely many zeros near the support the increment is O(δ). At a zero translate it to zero and factor g as a smooth unit times (conj z/z)^m. For p>2 scale z=δu. The p-th power is bounded by C min(1,|u|^−p) on the scaled disk, since the smooth factor also has O(δ) variation. Dominated convergence gives the formula. For p=2 the disk |z|≤2δ costs O(δ²). For larger radius r the squared increment of the pure power equals

    4m² δ² sin²(arg z)/r² + O_m(δ³/r³).

The remainder costs O(δ²) in area. The smooth factor adds O(δ²/r+δ²), integrable with the same bound. Integrating the first term gives the stated coefficient. Testing against a continuous function is justified by shrinking each fixed disk after the limit.

For f=ξ the measure restricted to Re s>1/2 vanishes iff RH. A compact set on which the limit is nonzero already contains a right zero. These statements are local. The separate estimates (M2) and (I3) are needed for their respective unlimited-height results.

## THREE-120 · Quartic response and high multiplicities

Write u=t/(1−t) in the preceding integral. The angular phase becomes (t/conj t)^m and the area weight is |1−t|^−4. Inversion of the radius shows the contributions inside and outside the unit disk are equal. On the disk put v=|t|². Expanding both geometric derivatives gives the angular coefficient of index l≥0 of |1−t|^−4 as

    v^(l/2) ((l+1)+(1−l)v)/(1−v)³.

Since |exp(2imθ)−1|⁴=6−8cos(2mθ)+2cos(4mθ), one obtains

    C_{4,m}=2π ∫₀¹ [6(1+v)−8v^m((2m+1)+(1−2m)v)
                        +2v^(2m)((4m+1)+(1−4m)v)]/(1−v)³ dv.

The numerator is divisible by (1−v)³ by direct differentiation (also by integrability of this rational function). Thus every answer is a rational multiple of π. At m=1 the quotient is 6, giving 12π.

For every p>2 the ratio C_{p,m}/m² tends as m→∞ to

    2^p π ∫₀^∞ |sin t|^p dt/t³.

Indeed put u=m r exp(iθ). The absolute phase difference tends to 2|sin(sin θ/r)|. Its p-th power is bounded by C_p min(1,r^−p) by the triangle inequality for a power of a unit number. Substitute t=|sin θ|/r to integrate the limit. At p=4 two integrations by parts reduce the integral to ∫₀^∞(cos(2t)−cos(4t))dt/t=log 2, by exponential damping and passage to the limit. Hence the quartic leading constant is 16π log 2. The ratio at one already differs from the limiting value.

## THREE-121 · Recovering linear multiplicities

Let e be either of the two positive coordinate unit vectors. Use the oriented central increments

    J_{δ,e}(z)=Im[conj g(z−δe/2) g(z+δe/2)]/δ.

These two components converge locally in L¹ to J=−2∇arg f with error O_{f,K}(δ) on each compact K. To verify, away from zeros the error is O(δ²) by central differentiation of the phase and the cubic sine error. At a zero of multiplicity m the phase derivatives through order three are O_{f,m}(r^−j) at order j. Thus outside r≤2δ the error is O(δ²/r³) with integrated cost O(δ). The remaining disk costs O(δ) by the bounds 1/δ and O(1/r) for the two fields. The distributional scalar curl ∂_x J_y−∂_y J_x is −4πΣ m_ρ δ_ρ by small-circle circulation. Pairing the curl of the measured field with a smooth compactly supported weight gives the count with error O_{f,K}(δ ||∇weight||∞). Constants are local for fixed f. No uniformity as arbitrary zeros approach each other is assumed.

The linear measure retains orientation and adds over products. The squared one sees coincidence. For example its value on fg minus its values on f and g separately is 8π times the measure of common zeros weighted by the product of multiplicities. All statements follow from the local limits, so no global growth assumptions are required.

# THREE · What the compressed signs let a receiver calculate

## THREE-122 · A density equal to 2Θ−1

Use the generalized sign code of THREE-113 for the true SAM jumps. Positions and amplitudes are public rules. Write V for its generalized series, and set

    G(s)=V′(s)+1/(s−1)+1/(2s−1).

In this section n is the **logarithm to base two of the available horizon**. Write G_n for the same function with only positions through 2^n used. For real c≥120 let a_{cj} be the j-th Taylor coefficient of G_n at c. Given a rational a between 1/2 and 1 return a bit

    I_n(a) = [max |(c−a)^j a_{cj}| > 2^ceil(√n)],                    (D1)

where j=n,…,n+floor(log₂ n). Use all integer c from 120 through C_n as specified below. It is enough to approximate each tested product to absolute error one, using the same rounding convention throughout.

For the generalized code take L_n the greatest power of two ≤(log₂ n)/1000, defining small n arbitrarily before this exists. With the nondecreasing h of THREE-114 set

    C_n=120+floor(h(L_n)/100000).

For the uncompressed jump source V=Y or either fixed perfect-power source V=C Q(ds−d+1), one may take C_n=120+n. The following two assertions hold for sufficiently large n.

* I_n(a)=0 simultaneously for all a≥Θ.
* For every ε>0, I_n(a)=1 simultaneously for 1/2≤a≤Θ−ε, with the starting n allowed to depend on ε.

Take r=floor √n and a_n=1/2+(n−r²)/(2(2r+1)). The output bit I_n(a_n) has ordinary density **2Θ−1**. Indeed these thresholds visit uniform grids on successive blocks of length 2r+1, each negligible compared with the elapsed time. Squeeze using the two assertions. The density persists after o(N) arbitrary output-bit edits through N. On RH the unedited bits are eventually all zero. Off RH they have strictly positive density. Scanning a finite grid of mesh tending to zero and taking the greatest activated threshold with default 1/2 yields estimates converging to Θ and eventually ≤Θ.

**Proof of the upper conclusion.** For each center use the closed disk with radius c−Θ. In this disk the singularities at the real scales 1 and 1/2 have been removed. No other pole of Y′ occurs because ordinary nonreal zeros have real parts ≤Θ, with equality only potentially meeting the disk at its real tangency, and scaled nonreal zeros have strictly smaller real parts. In fact every nonreal pole from scales 1 and 2 stays at distance ≫1/c. Indeed for a node β′+iγ′ of real part ≤Θ,

    |c−β′−iγ′|−(c−Θ) ≥ sqrt((c−Θ)²+γ′²)−(c−Θ),

and their heights are bounded away from zero. Remaining scales have real parts ≤1/3 and normally convergent tails. The local logarithmic-derivative estimate used in THREE-108 gives a polynomial bound in c on the regularized Y′ on this disk, including compact neighborhoods of the two removed real poles. For the perfect-power sources (P1) adds only a polynomial by Cauchy.

For the generalized code we give the growth detail. Write H=V−Y. Uniformly on Re s≥1/4, |s|≤2C_n+2, we have |H(s)|≤O(1+n) for large n. Indeed shells L<L_n contribute at most their absolute masses, bounded in total by O(n) by 2^(100L) times polynomial factors. In the remaining shells h(L)≥h(L_n) and, eventually, |s|≤h(L)/10000. Apply the Taylor estimate at the end of THREE-115 with |s| in this range. On 0≤u≤4L the argument of the exponential has modulus ≤.0004 D. The error through degree D/2 is bounded by exp(.0004 D)(.0008 e)^(D/2) for large D. Multiplication by 2^(100L) times polynomial factors still gives exponentially small error in D. The polynomial contribution from the final residual is bounded using exp(.0004 D) and 2^(100L−D). The input coordinate rounding error is summable there as well, by the 2^−D accuracy and Re s≥1/4. These estimates hold even at centers increasing according to C_n, though the onset can be extremely late. Cauchy on a fixed small circle bounds H′ on the required disks. This is why a slow schedule appears in (D1).

Thus the true normalized coefficients on all the tested disks for a≥Θ are polynomially bounded in n. Replacing V by its finite prefix creates an exponentially small error. To check this explicitly let u be log₂ position, l=u log 2 and let A denote unsigned amplitude at a position. In all three cases Σ A exp(−103l)<∞. For u>n the omitted terms after normalization are bounded in sum by

    Σ A exp(−103l) · sup_{l>n log 2} l exp(−(c−103)l) (c l)^j / j!.

Use (v^j/j!)≤exp v with v=(c−103)l/2. This leaves the factor (2c/(c−103))^j≤15^j and the supremum of l exp(−17l/2), giving O(exp(−2n)) for large n. This establishes the first assertion.

**Proof of the lower conclusion.** If the lower range is nonempty choose one ordinary right zero with β>Θ−ε/2 and a sufficiently large fixed integer c so c−|c−ρ|>Θ−ε. The regularized function G has a genuine pole there. The disk to this node lies entirely in Re s>1/2 when Θ−ε≥1/2, and only finitely many poles are as near or nearer. At the nearest distance R₀<c−(Θ−ε), the Taylor coefficients multiplied by R₀^j are a finite sum of distinct unit exponentials with nonzero coefficients plus exponentially small error. This follows by subtracting the principal parts and using a slightly larger circle. If there are b nearest poles then every b consecutive terms have maximum bounded below eventually by a positive constant, by invertibility of the fixed Vandermonde matrix, since the vector of amplitudes is only multiplied by unit phases as the starting order changes. The schedule eventually includes c and b consecutive orders. For all a≤Θ−ε the ratio (c−a)/R₀ is uniformly above one. The truncation estimate and allowed rounding preserve the resulting exponential dominance. This gives the lower assertion.

The generalized version uses O(n² times an arbitrarily slowly growing overhead) **input signs**. The asymptotic threshold is intentionally independent of the unknown onset of the bounds for any given right zero. Neither bit production nor reading uses zero data. A proof of the zero-density outcome from the input alone remains open.

## THREE-123 · All zeros, with multiplicities, using count bits only

The preceding bit reads a supremum. Another schedule recovers the entire divisor including zeros on the line. Again use the generalized code and the true jump input. For integer P≥2 let B be the product of primes ≤P and form

    J_P(s)=exp(−B V(s)).

In Re s>1/P this is meromorphic by THREE-31 and the entire correction H. Indeed the denominators of φ_E(m)/m divide B for all contributing m≤P. Every nonreal scaled zero w contributes a pole of order

    b_P(w)=B Σ_{m≤P} (φ_E(m)/m) ν(mw).                              (D2)

Real singularities of the log at positive reciprocal integers give zeros instead. There are no cancellations at nonreal nodes. The exponential of the entire correction is nonzero.

Fix a rational real center c≥120 and rational radius 0<R<c−1/P. Expand J_P on the far right as the Dirichlet exponential of the signed generalized input with coefficient multiplier −B. Use only terms at generalized positions ≤2^n in this expansion. Products add nonnegative integer triples, and every input required is already in the read prefix. Form the real symmetric matrix

    W_n(i,j)= R^(n+i+j) [z^(n+i+j)] J_{P,≤2^n}(c+z),
    0≤i,j<floor(log₂ n).

The number of singular values exceeding 2^ceil(√n) is eventually the exact number of poles of J_P **strictly** inside that disk, repeated by order. Entrywise absolute accuracy one suffices. In particular the result is valid for a radius passing through poles. One can use rational interval midpoints and count the positive eigenvalues of W_n²−2^(2 ceil(√n)) I by exact rational inertia.

**Proof.** For fixed P, absolute convergence with weights exp(−103l) again holds, now by exponentiating that absolute sum times B. The omitted terms satisfy the same bound as for (D1), with the extra l unnecessary and orders n+O(log n). Subtract all interior and boundary principal parts. The remainder is analytic on a slightly larger circle and gives exponentially small entries. Each boundary pole gives at most polynomial growth. An interior node of order m gives normalized coefficients λ^k p(k) where λ=R/(w−c), |λ|>1, and p has degree m−1 with nonzero leading coefficient. Its Hankel matrix has rank at most m.

Let q be the total interior order. In the leading q by q block the sum of the interior matrices factors as

    U diag_w(λ_w^n D_w(n)) U^T,
    U_{i,(w,a)}=λ_w^i i^a,       0≤a<m_w,

where D_w(n) is the matrix of coefficients of X^a Y^b in p_w(n+X+Y). This matrix is anti-triangular with constant nonzero antidiagonal and entries polynomial in n. Its inverse grows at most polynomially. U is an invertible confluent Vandermonde matrix because the evaluation functionals on polynomials of degree <q at distinct nonzero nodes with powers of the Euler derivative span all jets of the indicated orders. Therefore the least singular value of this block is bounded below by a positive constant times min_w |λ_w|^n divided by a polynomial in n. Compression cannot increase the q-th singular value. In the full matrix the (q+1)-st is at most the norm of the remaining terms, polynomial in n. Perturbing entries by at most one is harmless by the singular value norm inequality. For q=0 only the polynomial upper bound is needed.

**Recovering the geometry.** The cumulative strict counts at all rational radii determine the weighted distance list for each rational center in its allowed disk by taking one-sided limits. As c varies, squared distances minus c² are the affine functions −2c Re w+|w|². A neighborhood of any compact disk strictly within the allowed range meets only finitely many nodes. Apart from conjugate pairs the affine functions are distinct, with only isolated intersections there. Values on dense rational centers therefore recover every segment by continuous extension and matching off intersections. Equivalently a segment from one proposed divisor agreeing with a second list over an interval must agree on a subinterval with a single affine function of the second list. The slope gives Re w, the intercept gives |Im w|, and halving the weight gives b_P for each conjugate. Every fixed w with Re w>1/P is covered at sufficiently large c. In (D2), solve descending in real part along integer multiples. The terms ν(mw), m>1, involve only larger real parts and vanish once m Re w≥1. This gives every ordinary multiplicity as P increases.

Finally enumerate fixed quadruples (P,c,R,h) as above with h a positive integer. At n use the quadruple of index 1+v₂(n) and output one bit saying whether the count estimate is at least h. Every fixed quadruple occurs with positive density and is eventually answered correctly there. Even o(N) adversarial bit changes through N preserve the limiting majority on every such subsequence. All counts are then determined. This is an asymptotic decoder with no uniform finite recovery time for the infinitely many queries. It does not assume a bound on zero separation or on multiplicities.

# THREE · A simpler near-optimal code using only unit signs

## THREE-124 · One theorem for ordinary integers and three generators

A stream of bits can be moved to a much sparser stream of signs while keeping all the singularities of its Dirichlet transform. The observer knows the new positions in advance. There are no fitted weights. In the following construction **any** binary word y_m has a causal encoding q_i=±1 at predetermined positions n_i with

    Σ_i q_i n_i^−w − Σ_{m≥2} y_m m^(−1−w)   extending to an entire function of w.      (S2)

The new positions can be ordinary distinct integers. Alternatively they can all belong to the fixed multiplicative monoid of THREE-113. They use O((log X)² times an arbitrarily slowly diverging overhead) bits through X. The lower bound THREE-116 applies to the equivalent form V(s)=Σ q_i n_i^(1−s), and so the overhead cannot be bounded for all words. In the monoid option the rank three is again minimal.

The translation by one in (S2) is explicit and necessary for this interpretation because the sparse unit series converges absolutely for Re w>0. At w=s−1 the amplitudes in the previous coding notation are exactly the positions. There is no additional packet of amplitude information. This second construction supersedes the more complicated moving grids for this particular application. The earlier method demonstrates independent resampling of a whole packet and is retained in THREE-114–118.

### Grid

Use t=log₂ position. On dyadic shells [L,2L) choose a power of two h=h(L) nondecreasing to infinity, h≤log L eventually. Use spacing H=1/(Lh) starting at L. Since the spacings divide earlier ones, every continuation of the current grid by integral steps is a future grid point. Write t_i for the ordered grid, and let u_i=log₂ n_i be any predetermined choices satisfying

    t_i ≤ u_i ≤ t_i+.01 H_i.

Use a sufficiently late starting shell throughout, omitting the finite initial part of the word. At ordinary integer positions take n_i=ceil(2^t_i), and the upper bound then follows for large shells. For the fixed monoid take the first triple in a fixed ordering in this log interval. The cubic-unit argument of THREE-114 without tags gives a point within O(L^−2) of its midpoint using nonnegative integer coefficients. This is much smaller than H. The intervals are disjoint and ordered. Thus causality and the claimed bit count follow once the following rule is established.

### Put a mass on future sites

For each grid i of shell L put r=floor(L√h/16). Use the future target indices k(i,j) specified by

    t_{k(i,j)}=t_i+H(1+64j²),           j=0,…,r.

The first target is i+1. The span is at most L/4+H. For any fixed j a destination can receive at most two origins because within each shell the shift is fixed, and only its own shell and the preceding one can reach it. The target values used in interpolation are the **actual** coordinates x_j=u_{k(i,j)}. For any z in [t_i,t_i+H] disperse a mass at z with the Lagrange weights

    p_{ij}(z)=∏_{l≠j}(z−x_l)/(x_j−x_l).

They reproduce polynomials of degree ≤r. Uniformly,

    |p_{i0}|≤1.03,             |p_{ij}|≤3/(64j²)  (j≥1).            (S3)

Indeed normalize by subtracting t_i and dividing by H. Now x_j=1+64j²+ε_j with 0≤ε_j≤.01. The first bound follows from ∏_{l≥1}(1+1.01/(64l²−.01))<1.03. For j≥1 the ratio to the first weight has a factor |x₀−z|/|x_j−z|≤1.01/(64j²) times ∏_{l≥1,l≠j}|x_l−x₀|/|x_l−x_j|. Without perturbation this product is

    2(r!)²/((r−j)!(r+j)!) ≤ 2.

The change factor is at most exp((.01/64)Σ l^−2+(.02/64)Σ_{l≠j}|l²−j²|^−1)<1.01, since the second sum is ≤2Σ l^−2. This gives (S3).

### Online feedback

Disperse each input y_m/m at z=log₂ m in [t_i,t_{i+1}) from origin i to its future targets. Call the incoming total at index i, including all earlier state contributions, b_i. Use a rational approximation a_i to b_i within 2^−r_i, with r_i the order at i. Emit sign q_i=sign a_i, taking + at zero. Disperse the signed state e_i=a_i−q_i from z=u_i by the same rule. No future data enter b_i since even a bin feeding its very next site ends at t_{i+1}≤u_{i+1}. For example choose a fixed enclosure algorithm and dyadic midpoint to the stated precision, retaining each rational state. All coordinates and weights can be approximated by rational interval arithmetic. For ordinary positions the bin comparison log₂ m<t reduces to an integer-power comparison because t is dyadic. The feedback does not require measuring a continuous value from outside the encoder.

Every input bin has absolute mass ≤H log 2+2^−L≤.1 eventually. Assuming earlier states of size ≤1, the incoming absolute sum is at most

    1.1(1.03+2 Σ_{j≥1}3/(64j²)) < 1.31.

There is only one origin at delay zero in the j-index. Thus |a_i|≤2 and |e_i|≤1 inductively. The implementation may use smaller rounding errors. A deterministic implementation needs only the prior states and input contributions still pending, although the number of pending sites grows.

### Entire discrepancy

On the initial half-plane Re w>0 all rearrangements converge absolutely by (S3), the count of sites, and positivity of the forward shifts. Put F(t)=2^(−wt). From q_i=b_i−e_i+(a_i−b_i), the left side of (S2), apart from omitted startup terms, is exactly

* the sum over all input masses of their interpolated F minus the original F, multiplied by the mass,
* the analogous sum for all states e_i, and
* Σ_i(a_i−b_i)F(u_i).

On |w|≤R the last series converges locally uniformly since r/L→∞. All the interpolation nodes and source coordinates of an origin are in [L,3L]. The error of interpolating F at a point of the source bin is bounded by

    2 exp(3R L log 2) (2R L log 2)^(r+1)/(r+1)!.

Use the real interpolation remainder on real and imaginary parts, allowing extrapolation. This is smaller than exp(−A L) for any fixed A eventually because r/L grows like √h/16. There are only L²h origins in a shell and their total input per origin is bounded. The three sums thus give an entire continuation. In particular the proof never assumes that the new sign series converges to the continued values outside its original half-plane.

## THREE-125 · Consequences and cost boundary

For y_m the SAM jump bits, Q_sparse(w)=Σ q_i n_i^−w has its singularities shifted left by exactly one. Its derivative has natural boundary Re w=−1, the real branch ladder lies at w=1/m−1, and nonreal phase recovery applies at w=ρ/m−1 with the multiplicities of THREE-31. All ordinary zeros can be read from these signs alone by THREE-123 with V(s)=Q_sparse(s−1). Ordinary integer positions alternatively permit direct multiplication of Dirichlet series without triple labels.

For clarity, at fixed P in THREE-123 and threshold 2^n even the ordinary integer version need not enumerate all integer products. Taylor coefficients of exp(−B V) through order n+O(log n) at c≥120 may instead be obtained by exponentiating the truncated Taylor series of V_{≤2^n}. On |z|≤(c−103)/2 the exponent error is O_P(2^(−(c−103)n/2)) by absolute convergence at 103. Its exponential has the same error up to a constant depending on c,P. Cauchy bounds the normalized coefficient error by this times (2c/(c−103))^(n+O(log n)), exponentially small. This gives the same pole counts with polynomially many arithmetic operations on the sign prefix for each fixed query. It does not include the cost of the initial encoder's access to the input word.

The density receiver THREE-122 also applies, with a slower explicit schedule if necessary. Use L_n there, and C_n=120+floor(√h(L_n)/10^6). For |s|≤2C_n+2 the interpolation error bound just derived has a decaying exponential in r on shells L≥L_n for all sufficiently large n, since |w|/√h(L) is eventually below 10^−5. The rounding series also decays there. On smaller shells and Re s≥1/4 bound the grouped terms directly by (S3) and |F(t)|≤2^(3L), so total O(1+n) as required. Cauchy supplies the derivative bound. This establishes the density law using signs alone at the stated cost, with the same robustness to changes at the decoder output.

## THREE-126 · A finite causality and moment check

sparse.py uses a single spacing 1/64 beginning at 16, with r=2 and delays 1,65,257, and ordinary integer positions. The input is the 16458 primes in [2^16,2^18), a controlled finite word supplied by sieve_primes. Integer positions are obtained from SAMcalc native_exp with directed 84-trit bounds and powers of two at exact integer logs. Native logarithms locate inputs and determine the interpolation weights. States are rounded on a 2^−64 mesh with enclosure width below 2^−100 before rounding. This is a finite packet of the L=16,h=4 schedule.

For 320 emitted signs the first and last positions are 65536 and 2074562. Including all pending mass, the errors against the original input moments for powers 0,1,2 of the log coordinate are below (1,2,32)·10^−18. For the empty source the bounds are (1,5,91)·10^−18. Incoming rounded values remained below 1.041 in absolute value, and 184 signs changed between the two words. See sparse.log and sparse.bits, first row the prime input, second row empty. Pending mass is essential to this finite identity. Equation (S2) is the separate infinite-word theorem.

# THREE · Two information channels in the same signed series

## THREE-127 · The raw analytic continuation is sensitive to sparse errors

Take the ordinary integer version of THREE-124 for the actual SAM jump input. At log₂ shell starts L=2^j the transmitted positions are exactly n=2^L. Flip signs there on **any infinite subsequence**, leaving the others unchanged. Even an arbitrarily sparse such set creates a natural boundary on Re w=0 for the altered unit series. The undamaged one continues through all nonreal points of this line, by (S2), THREE-31 and the classical zero-free line for ζ.

Indeed with z=2^−w the difference has coefficients ±2 at a subset of powers 2^j, and zero elsewhere. On any open angular arc of positive length its squared integral at radius r tends to infinity as r↑1. The diagonal grows without bound, while the cross terms are bounded by a constant times Σ_{j>k}1/(2^j−2^k)<∞. Continuation through a point would give bounded integrals on a smaller closed arc. This supplies a direct obstruction for raw edits. The following construction permits repair using the very same signs.

## THREE-128 · Arbitrary balanced data in asymptotically all sign positions

Modify the quadratic delays in THREE-124. Take h increasing by at most a factor two per dyadic shell (one may slow it further to achieve this). Put

    M=64 floor(√h),       r=floor((L/2)√(h/M)),       b=2 floor(h^(1/8))+1.

Use delays H(1+Mj²), 0≤j≤r. In each shell partition the grid into consecutive groups of b positions, with an incomplete final group if necessary. At the first b−1 positions of each complete group choose **any** signs summing to zero, using any information already available. At the last position restore the feedback rule q_i=sign a_i. Also restore at every position of an incomplete group. At every step, including the prescribed signs, use e_i=a_i−q_i and send the state forward as before.

Every such assignment still satisfies the entire-discrepancy identity (S2). Here is the stability argument. The range of transmission is at most L/4+H, and (S3) with 64 replaced by M gives

    |p_{i0}−1|≤3/M,        |p_{ij}|≤3/(M j²) for j≥1.

The origin of the first term arriving at a site is its immediate predecessor. All other contributions have at most two origins for each j, with M at least half the current M (for the stated floors the preceding integer part of √h is at least half the current one). The mass in an input bin is O(1/(Lh)), uniformly for this and the preceding shell, with the finite omitted startup as before. If preceding states have modulus at most b+2, then

    |a_i−e_{i−1}| ≤ C((b+2)/M +1/(Lh)+2^−r).

For the initial position set its predecessor state to zero. Multiplication of the displayed error by b gives o(1). Start late enough that this accumulated error is below 1/2. Beginning each group with state bounded by one, any partial sequence of prescribed signs therefore leaves a state of modulus at most b+2. At the restoring position their sum is zero, so the incoming modulus is at most 3/2 and the restored state has modulus at most one. This is an induction, including incomplete groups. The bound remains valid at shell transitions as b is nondecreasing.

In the proof of (S2), the state growth is now at most polynomial in L while r/L tends to infinity like a constant times h^(1/4). The entire convergence proof is unchanged. Thus the observer may vary a density-one subset of the sign locations subject to a balance rule and still receive exactly the same singular part. Indeed the number of choices per group is binom(b−1,(b−1)/2), whose logarithm to base two is b−O(log b). The incomplete groups are negligible. This is a second information channel coexisting with the analytic one.

## THREE-129 · Eventual decoding through less than half arbitrary errors

Group successive dyadic shells into epochs, using s shells in epoch s for s=1,2,… . The number of earlier transmitted signs divided by the number in epoch s tends to zero because each shell has L²h sites and the next has at least four times as many. Within epoch s take the prescribed signs of each group to be a fixed balanced pattern (for example alternating) multiplied by the sign encoding y_{2+v₂(s)}. If that input has not yet arrived use a fixed default instead. For each fixed input index only finitely many defaults concern it.

Suppose an adversary changes bits with upper natural density strictly below 1/2 **among transmitted positions**. At the ends of epochs undo the prescribed pattern on the free slots and take a majority. The fraction of free slots in the epoch tends to one, and the preceding total is negligible. Hence all sufficiently late epoch majorities are correct. Each input bit is requested infinitely often, and taking its latest available majority recovers the original word coordinatewise in the limit. One may equally use this mechanism for an independent causally supplied auxiliary word. The raw unaltered signs simultaneously retain (S2), even before any majority computation.

To see sharpness for arbitrary-word recovery, split the disagreeing coordinates of two encoded words alternately. A common received word then differs from each on at most half the first n positions plus one for every n. Their original inputs cannot both be uniquely recovered. The construction offers no bounded delay and no finite stopping certificate based on a limiting density promise. It does not assert continuation of the corrupted series without repair, as THREE-127 illustrates.

## THREE-130 · A bounded power of delay for errors below one quarter

For any fixed ε<1/4 a different allocation of the same balanced positions supplies the following guarantee. At every sufficiently large X reconstruct the sign prefix through X up to a **fixed finite set** of errors using received bits through X^C with an absolute exponent C depending on ε. This suffices for the analytic channel since finitely many altered coefficients add an entire function.

Choose constants δ and J with ε/(1−4^−J)<δ<1/4. Group J consecutive shells per epoch. In each epoch of length m (counting all signs) transmit the entire raw sign string of the previous epoch on the balanced slots, using an error-correcting binary code of minimum distance >2δm. This is possible on increasing J further. Indeed the balanced alphabet has 2^(m−o(m)) words, and a binary ball of radius floor(2δm) has at most 2^(m H₂(2δ)) words by the binomial bound, where H₂ is binary entropy. Greedy deletion leaves at least 2^(m(1−H₂(2δ)−o(1))) words, while the previous length is at most 4^−J m by the shell ratios. Fix the first such greedy code in lexicographic order for each length. No computational efficiency of this step is assumed. The rule is causal since the previous signs are already known.

Upper density at most ε implies eventually fewer than δm corruptions in each epoch, because including all earlier epochs multiplies its length by at most 1/(1−4^−J). Nearest codeword decoding on the balanced slots returns the exact preceding signs. Decode each completed epoch once. Only finitely many early epochs may be wrong. To get a prefix ending within an epoch, read through the end of the next, which uses at most a fixed power of the original horizon by the dyadic log scale, for example C=2^(2J+1) for large X. This construction trades the unlimited delay of THREE-129 for a fixed power of delay and a smaller guaranteed error regime. No optimality assertion for this second regime is needed.

# THREE · The one-quarter threshold is sharp for power delay

## THREE-131 · A simultaneous prefix bound

For every ε>0 and K>1 there is a finite number M such that among M binary strings of length B agreeing up to position A≥1, with B≤K A, there is a pair whose Hamming distance through **every** prefix b between A and B is ≤(1/2+ε)b. The strings may be labeled by different messages even when their contents coincide.

Choose finitely many integer checkpoints from A through B so each b is followed by a checkpoint no larger than (1+ε/2)b. This needs only a bounded number in terms of K,ε, for instance handle integers below 4/ε individually and then increase geometrically with rounding. Assume 0<ε≤1/2, reducing ε if needed. If no pair satisfies the desired conclusion, color each pair by a checkpoint where its distance exceeds (1/2+ε/4) times that checkpoint. Such a checkpoint exists by monotonicity of the distance and the spacing. By the finite Ramsey theorem, sufficiently many strings give a monochromatic subset of any prescribed finite size m. At that common checkpoint the sum of pairwise distances is at most m²/4 times the prefix length by counting opposite signs per coordinate. For m>1+2/ε this contradicts the prescribed distance for all m(m−1)/2 pairs. This is the binary Plotkin argument applied after the checkpoint selection. It is important that one pair works for all the intermediate times.

## THREE-132 · No universal analytic repair at one quarter

Let a deterministic causal encoder on arbitrary binary inputs transmit bits at fixed positions. Assume the count B(X) through X is unbounded and O((1+log X)^A) for a fixed A. A decoder emits a corrected series at fixed generalized positions, with a common absolute majorant converging on some right half-plane. Each corrected coefficient through X is final after observing bits through X^C, for a fixed C≥1. The goal is that the corrected series minus the source Y extend holomorphically to Re s>0 for every binary input. Then **some input and some edits with upper natural density at most 1/4 defeat this goal**. In particular the result applies to restoring the raw sign code up to finitely many sign errors. Together with THREE-130 this gives the sharp threshold in this model, allowing the encoder and the finite power C to depend on the desired error tolerance below 1/4.

**Proof.** Use (C1) of THREE-116 at t=0. Fix K>1 large enough that the tails beyond log position K L of the input and of every possible corrected series have Gaussian-weighted sum in absolute value O(exp(−L)). For arbitrarily large L,

    B(exp(C K L)) ≤ (C K)^(A+1) B(exp L).

Otherwise iteration along a geometric progression contradicts the power bound in log X. Use such L for the following stages. If necessary increase K so CK>2.

Suppose earlier input and transmission prefixes have been frozen. At stage j let ε_j↓0 and choose M as in THREE-131 for that tolerance and length ratio (CK)^(A+1). Take L so large that B(exp L) exceeds the number of earlier edited bits divided by ε_j and all prior frozen positions lie before exp L. Extend the input by zeros to that point and transmit this part without changes. Consider M alternative new inputs that differ only in the count of consecutive ones beginning just after exp L. Use counts

    l ceil(exp(.6L)),                  l=0,…,M−1.

For this stage M is fixed before L, so all new ones are within log distance O_M(exp(−.4L)) of L. Complete all alternatives by zeros through exp(C K L). Their smoothed sums from (C1) at frequency zero differ pairwise by at least exp(.09L) for all sufficiently large L, because at least exp(.6L) individual positive contributions of size asymptotic to exp(−.5L) separate them.

By causality the clean transmissions of these alternatives agree through exp L. Apply THREE-131 to obtain two that differ by at most (1/2+ε_j)b through every intervening transmitted prefix of length b. In the new part make one common received stream by choosing alternately from the two at their disagreements, keeping the previously received prefix. Relative to either possible clean word, the total number edited through such b is at most

    ε_j b + (1/4+ε_j/2)b +1.

The corrected coefficients through exp(K L) are identical for the two choices by the delay restriction. One alternative therefore has truncated Gaussian discrepancy at least half their separation. Freeze this input through exp(C K L) and the common received prefix. No future choices can remove the discrepancy at the tested scale, by the uniform tail estimate. Repeat at later scales. Between stages unedited extensions only decrease the error fraction. Thus the limiting upper density is at most 1/4 and the discrepancy is unbounded along the selected scales. This contradicts the necessary condition (C1), establishing the assertion.

This lower bound is about preserving analytic information for **all** inputs with a finite power delay. For a fixed source known in advance, that source could be hardcoded. The separate half-density guarantee in THREE-129 uses coordinatewise eventual recovery without a deadline. The distinction is operational even when the cost of computation is unrestricted.

# THREE · All local statistics compatible with one analytic record

## THREE-133 · Cancellation required of every representative

Use either of the position sets of THREE-124, with h increasing by at most a factor two per dyadic step. Let x_i=log n_i use natural logs. For each binary input y define the set of representatives

    C_y={q∈{±1}^ℕ : F(w)=Σ_i q_i exp(−w x_i)−Σ_{m≥2} (y_m/m) exp(−w log m)
                            extends to an entire function}.

The same results below hold if one only requires extension to Re w>−1. Put h_R=h(L) on L≤R/log 2<2L. There are ≍R² h_R sites through log position R. Uniformly on each compact band |t|≤T, every q in C_y satisfies

    Σ_{x_i≤R} q_i exp(−it x_i) = o(R h_R).                          (H1)

This is stronger than an overall mean-zero statement. In **every** interval of log positions [R,R+c] with c>0 fixed the fraction of plus signs tends to 1/2. The same holds on every ordinary long prefix of indices.

**Proof.** Let ν be the signed point measure in the definition of F. Its total variation is polynomially bounded. Fix a nonnegative Schwartz function K with integral one and compactly supported smooth Fourier transform, for instance a normalized squared absolute value of the inverse Fourier transform of a smooth compact bump. Let K_B(x)=B K(Bx), B≥1. For each fixed B and T,

    K_B * (exp(−it x)ν)

is a Schwartz function with bounds uniform for |t|≤T. Indeed multiply ν first by exp(−εx), ε>0. The Fourier transform of the convolution is the compactly supported smooth factor times F(ε+i(t+ξ)) in angular frequency ξ. All derivatives converge uniformly on compact sets as ε↓0 by analyticity. The physical-space convolution converges pointwise by polynomial growth, establishing the claim.

The integral of this convolution through R is bounded by a constant depending on q,B,T. Its difference from the sharp integral against exp(−it x)ν is bounded by

    C ∫ (1+B|x−R|)^−6 d|ν|(x) ≤ C′(1+R h_R/B).

To see the latter, on [R/2,2R] an interval of length 1/B contains at most C(1+R h_R/B) sites by the grid spacing, including the .01 shifts. The weighted input there costs O(1+1/B) per such interval by summing 1/m. Sum the decay weights over intervals on either side. The rest is bounded using the O((1+R)³) growth and dyadic subdivision. Constants C,C′ do not depend on B. Now divide by R h_R and take R→∞ first, then B→∞. The sharp original input sum has magnitude O(R)=o(R h_R), giving (H1). Subtract at the two endpoints of a fixed window and note there are ≍_c R h_R sites there. This establishes the local assertion.

## THREE-134 · Exact stationary laws and dimension

Give the sign space the binary metric in which a common prefix of length n corresponds to a cylinder of diameter 2^−n. A word has law μ if the frequencies of all finite consecutive patterns converge to their probabilities under μ. Entropies below use natural logs.

**For every fixed y the possible laws in C_y are exactly the shift-invariant probability measures with mean zero.** For each such μ the set of representatives with that law has Hausdorff dimension

    h(μ)/log 2,                                                    (H2)

where h(μ)=lim_k H(μ_k)/k is the entropy rate of its k-letter distributions. The lower construction even realizes the same laws in every moving fixed positive log-width window. There is no ergodicity assumption.

Necessity follows from (H1) and the shift-invariance of limiting block frequencies. For sufficiency use the b−1 prescribed slots of THREE-128. The following elementary fact applies as their even length m tends to infinity.

**Balanced blocks.** There exist sets of exactly balanced words of length m with cardinality ≥exp(m(h(μ)−o(1))) whose internal pattern frequencies, uniformly over the set, approach those of μ for each fixed finite pattern. To see this, draw independent blocks of length k=floor √m from μ_k, padding the final short piece arbitrarily. For each fixed pattern the mean internal frequency tends to the required probability by stationarity and the O(k^−1) loss at joins. The variance tends to zero because the block contributions are independent and bounded after normalization by their length. The same holds for sign mean zero. A diagonal choice of slowly increasing pattern lengths and slowly decreasing tolerances therefore gives a simultaneous good set of probability 1−o(1). The entropy of the whole random word is floor(m/k) H(μ_k)≥m h(μ)−o(m). Splitting into good and bad sets costs at most log 2 plus the bad probability times m log 2 in addition to log of the good-set cardinality. Thus that cardinality has the required lower bound. Changing o(m) entries to balance exactly preserves the limiting frequencies, and every resulting word has at most exp(o(m)) preimages by the binary ball bound. This establishes the fact.

Choose independently and uniformly from those balanced sets in each group and use the causal restoring rule at its last position. The entire transform relation holds for **all** choices by THREE-128. Restoring positions and incomplete groups have density zero, and each group has length negligible even compared with the number of sites in a fixed log-width window. Pattern counts crossing joins cost only the pattern length per group. This gives the claimed limiting laws. Every length-n cylinder has probability at most exp(−n(h(μ)−o(1))), since its complete groups fix all their prescribed choices. The mass distribution bound gives Hausdorff dimension at least (H2).

For the upper bound fix k. Partition a long n-word in each of its k offsets into disjoint k-blocks, leaving fewer than 2k outside letters per partition. The weighted average of the resulting k-block types is exactly the overlapping frequency vector. By concavity some partition has type entropy at most that of this average. For a given type p and offset the number of words is ≤2^(2k) exp((n/k)H(p)) by the multinomial bound. There are at most k(n+1)^(2^k) choices of offset and type. Words with overlapping frequencies close to μ_k therefore need at most exp(n(H(μ_k)+o(1))/k+o(n)) cylinders as the tolerance tends to zero, first fixing k. Taking a countable union over permitted onset times, then sending the tolerance to zero and k to infinity gives (H2).

Examples include normal representatives with every length-m pattern of frequency 2^−m, representatives asymptotically alternating, and representatives with limiting law equally split between the two constant words. All three can encode the very same jump input. In particular a detector based solely on the limiting frequencies of finite patterns cannot distinguish two different input profiles across all legitimate representatives.

## THREE-135 · Full dimension, zero probability, and a typical natural boundary

For every fixed y, C_y is dense, has Hausdorff dimension one and is meager and null for the fair independent sign measure. Its normal members alone have dimension one. Almost surely under fair signs the discrepancy itself has natural boundary Re w=0. There are continuum many pairwise disjoint sets of this kind.

Density follows because any finite change of signs adds an entire function. Dimension follows from (H2) with the fair law. For the probability assertion, take a fixed rational t and w=ε+it. Among all x_i≤1/ε a growing number of the sign coefficients in the first series have real parts of absolute value ≥1/(e√2), or a growing number have imaginary parts this large. Choose the larger class. Condition on all other signs and choose the relevant coordinate, reversing signs to make the coefficients positive. The probability that its sum lies within any fixed interval of length M tends uniformly to zero as the number of selected signs tends to infinity. Indeed split into a bounded number of intervals shorter than twice the lower coefficient bound. Subsets of positive signs hitting one such interval form an antichain. Sperner's inequality bounds their fraction by the central binomial probability, tending to zero. The deterministic input series only shifts the interval. Hence boundedness of F(1/n+it) for all large n has probability zero. Taking a countable intersection of the unboundedness conclusions over rational t excludes continuation through every open arc of the line.

For t=0 alone, the sets sup_{n≥1}|F(1/n)|≤M are closed by absolute convergence at each point, and null as just shown. Every nonempty cylinder has positive measure so these closed sets have empty interior. Their countable union contains C_y. Finally choose inputs supported at floor(j^(1/a)), j≥2, for distinct real 0<a<1. The larger-exponent Dirichlet series is unbounded as the positive real argument decreases to that exponent, while the smaller one is regular there. Their difference cannot be holomorphic throughout Re s>0, so the corresponding sets C_y are disjoint. This gives the stated continuum. All these arguments concern the positions of the thin transmitted stream, not the statistics of the original primes.

# THREE · How fast does the necessary cancellation set in?

## THREE-136 · No universal rate, even at a prescribed stationary law

In the whole setting of THREE-133–135, fix an input y, any shift-invariant mean-zero law μ and **any** function ε(R)>0 tending to zero. There are members of C_y with that law for which

    |Σ_{x_i≤R} q_i| > ε(R) R h_R

infinitely often, even though (H1) requires little-oh of R h_R. In fact the subset with these infinitely many discrepancies still has Hausdorff dimension h(μ)/log 2. This is a limitation on a proposed improved rate for the whole family. It does not assert slow convergence of a particular canonical encoder.

**Analytic perturbation.** Work in base-two log coordinate t as in THREE-124. On dyadic shells [L,2L) choose a nondecreasing sequence d_L→∞ slowly enough that

    d_L≤h(L)^(1/32),     d_L³ sup_{R≥L/2} ε(R) →0.

For example use the minimum of the first bound and the inverse eighth root of that tail supremum. Write c_L=3L/2. Add to the encoder's input measure on this shell the signed density

    (L h(L)/d_L²) exp(−d_L(t−c_L)²/L) cos(d_L(t−c_L)) dt.

This has an entire transform when summed by shells. For |w|≤K extend the Gaussian integral against 2^−wt first to the full real line. The two exponential parts of the cosine give the factor

    sqrt(πL/d_L) exp(−w c_L log 2 + (±i d_L−w log 2)² L/(4d_L)),

whose modulus is at most sqrt(πL/d_L) exp(−d_L L/4+O_K(L)). The two discarded tails where |t−c_L|≥L/2 cost at most exp(−d_L L/8+O_K(L)) times a polynomial by Gaussian decay. This gives locally uniform convergence. Total absolute mass per bin is ≤1/d_L². The added transform changes no singularities.

**Feedback.** Use M and r of THREE-128, taking instead the slowly increasing group length b=2 floor d_L+1. Scatter the signed density by integrating the same Lagrange polynomials in each bin. The stability bound for the accumulated error over one group now gains O(b/d_L²)=o(1), so the same state bound b+2 holds after a sufficiently late start. For this existence result exact real operations can be used. The proof of (S2) applies by linearity and the bounded total absolute input mass per bin. The auxiliary channel still realizes μ with the lower dimension in THREE-134 since b→∞.

**Truncation at a bin boundary.** For any cut among the grid sites in one shell, the signed sum of all output signs before it equals the total input mass of previous bins up to an error O(b(1+r)). To see this, the interpolation weights sum to one. Sum the state recursion through the cut and cancel all internal transfers. Rounding errors are absolutely summable. The remaining terms are exactly the pending contributions of earlier origins to later targets. The first delay costs O(b). For each later j, only O(1+Mj²) origins in that or the preceding shell can straddle the cut, by the grid spacing in each origin shell. Each sends O(b/(M j²)) by (S3). The preceding shell has comparable M and no larger r or b. This gives the estimate uniformly in the balanced signs.

Finally choose two grid cuts just inside c_L±1/d_L. On the interval between them the cosine is at least cos(1)>0, the Gaussian is ≥1/2 for large L and the width is ≫1/d_L. The original input is nonnegative. The added mass is ≫L h(L)/d_L³ and dominates the error O(b(1+r)), since r=O(L h^(1/4)) and d_L≤h^(1/32). Thus at one or both endpoints the prefix has magnitude at least a fixed multiple of L h(L)/d_L³. Taking the natural log positions of the corresponding last sites as R gives the claim. It holds for **every** free choice in the balanced construction with this perturbation, so the dimension lower bound is preserved. The upper bound is (H2).

# THREE · A two-bit label carried by a balanced sextet

## THREE-137 · Five questions suffice even with one false reply

Take the arithmetic packet of THREE-126. In consecutive groups of seven sites prescribe the first six signs to be one of the rows

    0   +++---
    1   +--++-
    2   -+-+-+
    3   --+-++

and restore by nearest sign at the seventh. The label is available before each group. This example cycles 0,1,2,3 and uses a final partial sextet for the remaining five sites. Only the 45 complete groups carry labels. All four rows sum to zero and differ pairwise at four positions. For **one permanent sign error** and one erased coordinate the punctured code has distance at least three, so nearest decoding is unique. This holds for every erased coordinate. For **one false answer** to queries of individual sites the minimax cost is five. Five distinct queries suffice by the same argument. Pad any shorter policy to four replies. For each possible label the truthful path and the four paths with one altered reply at a specified time are distinct by first divergence. These twenty required transcripts exceed sixteen available.

The serialized SAMcalc 3.4 strategy in side.json is loaded and verified by side.py. Exhaustion of its twenty possible terminal histories gives cost four to five. Separately the punctured receiver succeeded in 144 cases, counting the possibility that the damaged site itself is erased. This distinction avoids using a repeated-query policy as a persistent damage guarantee.

## THREE-138 · Small moments can coexist with unstable feedback

With the same 16,458 primes as THREE-126, compare the cycle above with prescribing six pluses each time. Use the fixed delays 1,65,257 and the same 64-bit dyadic rounding. The following upper bounds for absolute moment errors include the still pending assignments. The last two columns are upper roundings of the measured peak state magnitudes over all positions and over seventh positions, each within one millionth.

| prescription | degree 0 ×10¹⁸ | degree 1 ×10¹⁸ | degree 2 ×10¹⁸ | peak | after restoration |
|---|---:|---:|---:|---:|---:|
| balanced cycle | 1 | 4 | 55 | 3.146807 | 0.983611 |
| six pluses | 1 | 4 | 64 | 2653.824776 | 2551.817405 |

Moment conservation comes from polynomial interpolation and holds through large stored errors. The all-plus rule forces at least five net plus signs per complete group, violating the necessary cancellation in THREE-133 if used indefinitely on that grid. Even on the small packet the peak grows by a factor above 800. This demonstrates why a numerical check of moments should carry a state bound too. The finite stencil and last incomplete group here differ from the asymptotic parameters and incomplete-group rule of THREE-128. Only the latter construction is used for the infinite theorem.

Run `python3 -B side.py` offline with sparse.py and samcalc_v3_4.py. See side.log, side.bits (balanced then biased), side.json. Importing sparse.py now prepares its grid without executing the standalone packet. The local control has no engine control_outcome.

# THREE · Compression cost for a typical binary input

## THREE-139 · Localization from conditional convergence alone

The common majorant in THREE-116 and THREE-132 can be dispensed with. For a generalized Dirichlet series F(s)=Σ a_u exp(−su) at locally finite nonnegative log positions, assume convergence at **one** complex argument and continuation to Re s>0. Then for every fixed σ>0 and H<∞,

    sup_{|t|≤H}|Σ a_u exp(−(σ+it)u) exp(−(u−L)²/(4L))| = O(1).      (G139)

For every sufficiently large fixed K the part u>KL is O(exp(−L)), uniformly in this band. The required K can depend on the particular series, independently of H. Constants in O may depend on F,σ,H. The tail assertion also holds along K→∞.

Indeed convergence at one point implies convergence at some real c>1+σ by partial summation. Let A(u) be the partial sums of a_v exp(−cv) through u. They are bounded. On Re s=c+1, summation by parts gives every partial series bounded by O(1+|s|), using the integrable derivative of exp(−(s−c)u). Thus dominated convergence against the Gaussian justifies the same inversion as in THREE-116 on Re w=c+1−σ. The Gaussian dominates this linear growth outside a fixed large imaginary interval. The compact contour shift of (C1) applies unchanged. For the tail multiply the increments of A by

    exp((c−σ)u−(u−L)²/(4L)) exp(−itu).

For all u≥KL and sufficiently large K the real exponent is ≤−L and has derivative ≤−1. The total variation on this ray is at most (1+H) exp(−L), by integrating the absolute derivative of the positive envelope and adding the phase contribution. Partial summation gives the tail bound.

**Application to delayed repair.** In THREE-132 allow stream-dependent corrected positions and arbitrary coefficients determined through X by the received prefix through X^C. Require only local finiteness, convergence somewhere on each successful path and the same continuation for the discrepancy. At stage j take K=K_j→∞, fixing it before M and L. Truncate both alternatives at K_j L in log position. The truncated discrepancy separation requires no control on tails. If the final path succeeds, its own series now satisfies (G139) with σ=1/2 and H=0, and its own tails are negligible at all sufficiently late stages. This contradicts the same frozen discrepancies. Hence the sharp obstruction still holds under this weaker convergence requirement.

## THREE-140 · Almost every word needs more than quadratic logarithmic information

Here the benchmark is the ordinary product measure of independent fair bits y_m. For each positive integer n fix an arbitrary dictionary assigning finite binary descriptions to possible output prefixes through log position n. Equivalently, each finite string names at most one list of positions and coefficients in that range. The dictionaries may depend on n and may include real constants. There is **no causality assumption**, no common majorant and no computability condition. Fix the dictionaries before drawing the input.

With probability one, simultaneously for **every** locally finite generalized Dirichlet series V converging somewhere and satisfying

    V(s)−Σ_{m≥2} y_m m^−s holomorphic in Re s>0 by continuation,

the shortest description length of V through log position n divided by n² tends to infinity. A missing description has length infinity. The same conclusion holds for countably many such systems simultaneously. For predictable positions and weights this gives the lower bound directly for sign counts. It also covers descriptions of varying positions when their specification cost is included. In particular THREE-124 is near optimal even on fair input with full future access. This concerns dictionaries for the analytic task, not encoding the bits losslessly.

**Proof.** Fix positive integers D,K, with K≥2. Set L=n/K and σ=1/8. Consider all prefixes named by strings of length ≤Dn², fewer than 2^(Dn²+1). For each, test the supremum in (G139) with the discrepancy truncated through n, against bound n. Take H=πh for a sufficiently large fixed integer h depending only on D,K. We will show that even one successful prefix at n is a summably rare event.

Place J=1+floor(.1Lh) disjoint clusters beginning at integers ceil(exp u_j) for u_j=L+j/h, j=0,…,J−1, each of size M=floor(exp(.6L)). They fit before exp n for all sufficiently large n. In each cluster independently draw a uniform random permutation and an independent Binomial(M,1/2) count r_j. Set ones at the first r_j positions of that permutation. This generates exactly the fair product law. Condition on all permutations and on the other input bits through exp n. The counts remain independent. Except on a set of probability at most

    J M /(4 exp(.62L)),

each count lies within exp(.31L) of M/2, by Chebyshev's inequality. The excluded probabilities are summable in n. This exclusion is made once for all descriptions.

Fix one candidate output. If two such typical choices of the counts pass against this same candidate, the band norm of the difference of their truncated input sums is at most 2n. Within each cluster the differing ones are nested by the common permutation, so at most 2 exp(.31L) terms change and all changes there have the same sign. Move those terms to u_j. The cost in band supremum is at most

    O_h(J exp(.31L) exp(−.4L) exp(−L/8)) = o(1),

by the log diameter and the derivative of the Gaussian-weighted exponential. The result after moving is a common phase times a trigonometric polynomial at frequencies j/h. Its squared mean on [−πh,πh] equals the sum of the squared weighted count differences. Each weight is at least exp(−(.1375+.0025)L). Thus for large n any two passing vectors differ in each coordinate by at most

    (2n+1)exp(.14L) < exp(.2L).

If the passing set is nonempty it therefore lies in a box with at most 1+exp(.2L) possible integers per coordinate. The largest probability of one binomial value is O(M^−1/2) by the central binomial estimate. Conditional independence bounds the probability of such a box by exp(−.09L J) for large L. All constants are uniform in the permutation, the frozen bits and the candidate. The union bound over descriptions costs at most

    exp((Dn²+1) log 2 − .009 h n²/K²).

Choose h so the quadratic coefficient is negative. Adding the excluded probabilities gives a summable series. Borel–Cantelli and countable intersection over D,K finish the probabilistic step.

For any successful V on this full-measure set choose K sufficiently large for its discrepancy by THREE-139. For each D, the associated band is fixed, and the truncated discrepancy is eventually bounded by n by (G139). A description of length ≤Dn² is therefore eventually impossible. This argument holds even if one selected V after seeing the entire infinite input. No measurable selection of a best encoder was used.

The same argument works for any fixed Bernoulli parameter strictly between zero and one, replacing the center by its expectation and using the corresponding binomial maximum. It also suffices to require continuation to Re s>σ₀ for any fixed σ₀<1/2. For that variant choose σ between max(σ₀,0) and 1/2. Use cluster exponent a with 2σ<a<1 sufficiently close to 2σ that a/2+a−1−σ<0. Choose a small fixed η>0 such that

    (1+η)σ+η²/4 < a/2,      a/2+η+a−1−σ < 0.

Take J=1+floor(ηLh), M=floor(exp(aL)), typical radius exp((a/2+η)L), and in place of .2 choose any exponent strictly between (1+η)σ+η²/4 and a/2. These strict gaps give summable exceptions, vanishing relocation cost and a negative multiple of L per cluster in the box probability. Increasing h again absorbs the dictionary cost.

## THREE-141 · The half-plane threshold is exact for fair input

For continuation **only** to Re s>1/2 a single fixed output V(s)=(ζ(s)−1)/2 already succeeds almost surely, with a constant description in a dictionary containing this rule. Indeed the centered partial sums of the fair bits through N are O(N^(1/2+ε)) for every ε>0 almost surely. Kolmogorov's maximal inequality at dyadic endpoints bounds each exceptional probability by O(2^(−2εj)) at N=2^j. Use Borel–Cantelli for countably many ε and then partial summation on compact subsets. Thus the fair-input cost for preserving an open half-plane changes from a constant to superquadratic in log horizon upon crossing 1/2. The same upper example with mean p works for independent Bernoulli(p) inputs. These are general mathematical source laws. They assign no probability model to the actual SAM jumps.

# THREE · What survives random thinning of the actual digit jumps?

## THREE-142 · A family of thresholds and a smooth arithmetic comparison

Take the actual deterministic y of THREE-31. Fix 0<p<1 and 0≤τ<1. At each jump m keep the event independently with probability p m^−τ. Call the observed bit Z_m, using zero at non-jumps, and put

    Z(s)=Σ Z_m m^−s,     α=1−τ,     b=α/2,     S(s)=Σ_{m≥2} m^−s/log m.

The following statements are almost sure for this specified experiment. They use no randomness assumption on primes.

1. Z(s)−pY(s+τ) extends holomorphically to Re s>b, with natural boundary on Re s=b.
2. Z(s)−pS(s+τ) extends holomorphically to Re s>b **if and only if** Θ≤(1+τ)/2. In particular at constant retention τ=0 this exact smooth-template condition is equivalent to ordinary RH.
3. The number retained through X is asymptotic to p X^α/(α log X).

The first template uses the full arithmetic rule, the second only a logarithmic weight. Both are single fixed descriptions. Increasing τ reduces the range of zeros visible above the noise. The endpoint for the second comparison follows by differentiating. In Re s>b,

    Y′(s+τ)−S′(s+τ) = ζ′(s+τ)/ζ(s+τ) + ζ(s+τ)−1 + analytic terms.

Indeed Re(s+τ)>(1+τ)/2, so all scaled terms with m≥2 in THREE-31 are regular there. The simple poles at s=1−τ cancel and each ordinary zero to the right gives its positive multiplicity as residue. If there are none, integrate on the simply connected half-plane and match the constant on the right. This establishes the second equivalence given the first statement.

**Noise.** Let d_m=Z_m−p y_m m^−τ. The sum of variances through X is O(X^α) by an integral bound. The dyadic maximal argument of THREE-141 gives partial sums O(X^(b+ε)) for every ε>0 almost surely, simultaneously. This yields holomorphy by partial summation. For the mean of the count, the prime number theorem and partial summation give the claimed asymptotic from primes ≥54. The number of higher prime powers through X is O(√X log X) before weighting, so after weighting their contribution is O((1+X^max(0,1/2−τ)) log²(2X)). Take ε<b for the centered part.

**Boundary.** For every fixed real t, the sum of variances of the complex increments d_m m^(−b−it), understood as the sum of second absolute moments, diverges since the large primes alone contribute at least p(1−p)Σ 1/q over primes q≥54. At least one of the real or imaginary projections has divergent variance. For that projection and s=b+δ+it the standard deviation tends to infinity as δ↓0 by monotone convergence. The centered variables are independent and bounded by one. Dividing by the standard deviation gives convergence in distribution to a real standard normal. For completeness, at each δ truncate so the omitted variance is ≤1, use the bounded triangular-array Lindeberg theorem on the retained variables as δ↓0, and use Chebyshev on the discarded tail after normalization. Along δ=1/k the probability of lying in any fixed bounded interval tends to zero. Eventual boundedness therefore has probability zero, by countable union over starting indices and integer bounds. Apply this to all rational t. Continuation through any point of the boundary would imply boundedness at a rational height nearby, which establishes the assertion.

## THREE-143 · Sharp information transition even for these arithmetic inputs

Use the dictionaries and log horizon n of THREE-140. For the random word Z above, almost surely **every** output V converging somewhere for which V−Z extends holomorphically to Re s>σ₀ with σ₀<b needs ω(n²) bits. It is enough to treat countably many rational σ₀ increasing to b. As before the bound allows noncausal selections. The universal unit-sign construction THREE-124 supplies the corresponding near-optimal upper bound for the whole plane. At σ₀=b the one arithmetic template of THREE-142 already suffices. The transition is unconditional at every τ in the stated range.

**The two changes in the packing argument.** Use (G139) with fixed max(σ₀,0)<σ<b. Choose a between 2σ+τ and 1 sufficiently close to 2σ+τ that

    (a−τ)/2 + a−1−σ < 0.

Take η>0 sufficiently small. With v=(a−τ(1+η))/2 require

    (1+η)σ+η²/4 < v,        v+η+a−1−σ < 0.

These inequalities are strict by construction. Use L=n/K and grid u_j=L+j/h, 0≤j≤floor(ηLh), K≥2 and h fixed as before. Reduce η below 1/2. Write d=1/(20h). In each interval [exp(u_j−d),exp(u_j)] there are ≫_h exp(u_j)/L eligible primes by the prime number theorem, uniformly as L→∞. Split it into consecutive subintervals of length at most exp(aL). At least one contains ≥M=floor(exp(aL)/L²) such primes by averaging. Fix M of them. Their common replacement coordinate u′_j can be the log of the left endpoint of that small interval. Each log distance from u′_j is O_h(exp((a−1)L)). The large intervals are disjoint. This uses only fixed-ratio prime counts.

First, the success probabilities inside each cluster vary. Generate the independent indicators as the logical OR of an independent common-rate trial of probability

    p_* = p exp(−τ(1+η)L)

and an independent flag of probability (p m^−τ−p_*)/(1−p_*). These are nonnegative and at most p. Condition on the flags. Except for summably small probabilities each cluster has at least (1−p)M/2 unflagged sites by Chebyshev and the union bound. Generate the common-rate successes on these sites by independent uniform permutations and binomial counts, freezing all other sites as before. Each conditional count variance is comparable to exp(2vL)/L². Its maximum atom is O(L exp(−vL)) by Stirling at the binomial mode, since both expected successes and failures grow exponentially. The radius exp((v+η)L) about each conditional mean excludes only summably small probabilities by Chebyshev. Conditional on permutations the nested movement estimate now costs O_h(J exp((v+η+a−1−σ)L))=o(1), with J the cluster count.

Second, the centers u′_j differ from the exact grid. For any coefficients c_j the normalized L² norm on [−πh,πh] satisfies

    ||Σ c_j exp(−it u′_j)||₂ ≥ (2−exp(πhd)) (Σ |c_j|²)^1/2.

Indeed expand exp(−it(u′_j−u_j)) in powers and subtract the constant term. Each order k≥1 costs at most (πhd)^k/k! times the coefficient norm by orthogonality on the original grid and the triangle inequality. The displayed factor is positive. The Gaussian weights at u′_j are at least a fixed constant times exp(−((1+η)σ+η²/4)L).

Thus any two typical count vectors passing the same prefix test differ in each coordinate by at most exp(λL), choosing λ strictly between (1+η)σ+η²/4 and v. The box probability is at most exp(−(v−λ)LJ/2) eventually. Choose h large enough to absorb 2^(Dn²+1) exactly as in THREE-140. The exceptional probabilities are summable and the rest of that argument applies. In particular no estimate for prime gaps of order X^a has entered.

This theorem separates the role of a random observation device from the question about the undamaged arithmetic. It gives a threshold for describing the observed series up to analytic error. It leaves the smooth-template bound at τ=0 for the underlying jumps open.

# THREE · An exact intermittent cost law for harmonic sampling

## THREE-144 · A boundary from only logarithmically many events

Use the actual digit jumps independently retained with probability p/m, 0<p<1. Write U for the random set of retained log positions u=log m, and Z(s)=Σ_{u∈U} exp(−su). Use natural logarithms throughout. Almost surely

    # {u∈U : u≤n} ∼ p log n,

and the line Re s=0 is a natural boundary. Here n measures log horizon. Higher prime powers contribute finitely many retained points almost surely by summability. Thus we may discuss only primes ≥54, adding back arbitrary finite terms. Standard prime reciprocal summation gives the expectation p log n+O(1) and variance no larger than that expectation. Chebyshev and Borel–Cantelli at n=exp(j²) give the asymptotic there and monotonicity interpolates.

For large A, on [A,2A] the expected count is bounded, and on any subinterval of length l it is O((1+l)/A), by splitting into unit intervals and using the prime number theorem upper bound. Consequently the expected number of ordered distinct pairs with first log in [A,2A] and distance ≤√A is O(1/√A) by independence, extending the range by √A at each end. Sum over dyadic A. Almost surely the distance from every sufficiently late u to every other point is at least a constant times √u. In particular

    Σ_{u≠v in U} 1/|u−v| < ∞,

by grouping by the larger dyadic scale, since there are O(j) points through 2^(j+1). On every fixed imaginary interval of positive length integrate |Z(x+it)|² as x↓0. The diagonal diverges, while the absolute integrated cross terms are bounded by twice this finite sum. This excludes continuation through any point, as in THREE-127. If the sampling exponent τ exceeds one, only finitely many events survive almost surely by summability.

## THREE-145 · Exact peak description cost

Adopt the fixed dictionaries of THREE-140 with integer log horizon n, charging **nats** (bit length times log 2). Put

    g(n)=log log n / log log log n

for sufficiently large n. Fix δ>0, also allowing δ=∞ for entire discrepancy. For any such dictionaries, almost surely every output V converging somewhere with V−Z holomorphic by continuation on Re s>−δ has shortest prefix costs D_n satisfying

    limsup D_n / (n g(n)) ≥ min(δ,1).                               (E145)

An explicit dictionary and output attain equality, with liminf D_n/n=0. Thus the universal quadratic-logarithm obstruction of THREE-143 changes at this endpoint. The new factor g(n) is unbounded even though the expected count of events in any single multiplicative interval of log positions stays bounded.

### Upper bound

Put S(n)=Σ_{u≤n, u∈U} u. The expectation is O(n) by partial summation over primes or unit log intervals as above, including higher powers. By independence and convexity on [0,1] we have for t>0

    log E exp(t S(n)/n) ≤ Σ_{m≤exp n} (p y_m/m)(exp(t log m/n)−1) ≤ C(exp t−1).

Thus Pr[S(n)/n≥z]≤exp(−z log z+O(z)) for large z, by taking t=log z. At n_j=ceil(a^j) with any fixed a>1 we have g(n_j)∼log j/log log j. Taking z=(1+ε)g(n_j) makes this probability summable. Monotonicity, then countably many a↓1 and ε↓0, give limsup S(n)/(n g(n))≤1.

Also liminf S(n)/n=0 almost surely. For any ε>0 choose a fixed small c>0 so Markov gives Pr[S(cn)≤ε n]≥1/2. The independent event of no retained sites in (cn,n] has probability bounded below for all large n since the expected number there is bounded and the individual probabilities tend uniformly to zero. Thus Pr[S(n)≤ε n] is bounded below. The event liminf S(n)/n≤ε has positive probability by the upper limit of these events, and probability one by the independent tail zero-one law. Take ε↓0.

Write κ=min(δ,1). For a retained integer m of binary length l keep its first ceil(κ l) digits and append zeroes to fill the length. Use the resulting integer m′ as the output position, combining coincidences by summation. For κ=1 this is exact. Otherwise log m−log m′=O(m^−κ), so the difference of the two terms on each compact subset of Re s>−δ is O(m^−ε) for some ε>0 by differentiating in the log position. This is summable by THREE-144. The output converges absolutely for Re s>0. For its prefix through n encode the leading digits at each included site along with l and the retained digit count in self-delimiting binary, for example each integer with its bit length in unary followed by its digits. The dictionary parses a list until its end. Every contributing u is ≤n+1 since m′≥m/2. Total cost in nats is at most

    κ S(n+1) + O((log n)²),

using the count from THREE-144. This gives the claimed upper and liminf bounds. The list need not be transmitted causally and the cost is per prefix, matching the dictionary definition. For the liminf use the integer subsequence shifted down by one.

### Localization for the converse

Fix a rational 0<d<δ, and positive rational a<1 and θ<1. Take L=2^j and n=ceil((1+a)L). For a possible discrepancy F=V−Z define the truncated Gaussian test of its coefficients f_u through n by

    T_L(t)=Σ_{u≤n} f_u W(u) exp(−itu),
    W(u)=exp(d u−(u−L)²/(4θL)),           |t|≤1.

For each such F and each d,a, all sufficiently small fixed θ give sup |T_L|=O_F(1), with parameters held fixed. Indeed in THREE-139 use σ=−d and Gaussian inversion with exp(L(θw²+w)) and prefactor √(θL/π). This change is permissible because the shifted contour is still strictly within the holomorphy domain. In terms of the convergence line c in that proof, on u≥(1+a)L the exponent

    (c+d)u−(u−L)²/(4θL)

is ≤−L and has derivative ≤−1 when θ is sufficiently small. The compact contour may require a larger fixed height depending on θ,c,d. No uniformity over the possible V is needed.

### A sequence of rare configurations

For these fixed parameters take a constant 0<b<min(a,2dθ,1/2), so on [L,(1+b)L] we have W≥exp(dL) and W′/W bounded above and bounded below by a positive constant. Put

    r=floor((1−ε) log j/log log j),            0<ε<1.

Divide this interval into r equal cells and use the first half of each. Consider the event A_j of exactly one retained prime in each of those r halves. Other positions are unrestricted. The expected number of retained primes in each half lies between constants times 1/r, uniformly in j and cell, by the prime number theorem on unit log intervals, since each half has length bL/(2r)→∞. The probability of exactly one is also ≍1/r by independence and the bounded probability of no selections there. Hence

    Pr(A_j) ≥ (c_b/r)^r = exp(−(1−ε+o(1)) log j)

for a positive constant c_b depending also on p. The events use disjoint prime sets at successive j. Almost surely infinitely many occur by independence and Borel–Cantelli.

Condition on A_j and on the retained set outside these prime groups through n. Across groups the selected coordinates are independent, with mass at m proportional to (p/m)/(1−p/m). For each group and any log interval of width Δ≤1 its conditional probability is at most

    C r (Δ+exp(−L)),

since the denominator is ≫1/r and even using every integer in the interval bounds the numerator by O(Δ+exp(−L)). The constant can depend on the fixed parameters.

### How much a passing description fixes

Freeze one output prefix through n. Take two configurations whose discrepancies both satisfy sup |T_L|≤n. Outside the groups they agree. Write u_i,v_i for the two possible selected log positions in group i and put A_i=|W(u_i)−W(v_i)|. The normalized L² norm on [−1,1] of each pair difference

    W(u_i) exp(−it u_i) − W(v_i) exp(−it v_i)

is at least A_i by the reverse triangle inequality. Distinct pair differences have inner product bounded by O(r/L) A_i A_k. Indeed integrate the derivative (W′(x)−it W(x))exp(−itx) over the interval between the two candidate positions. In the inner product of two such integrals each frequency difference has modulus at least bL/(2r). Integration by parts in t for the polynomial factors of degree at most two thus costs O(r/L) times W′(x)W′(y), since W/W′ is bounded. Integration over x,y gives the asserted bound. Summing the cross terms loses O(r²/L) times Σ A_i². The full norm is at most 2n. It follows that each A_i≤3n eventually and therefore

    |u_i−v_i| ≤ C n exp(−dL).

The passing configurations lie in a product of intervals of these widths, up to a fixed factor. Their conditional probability is at most

    exp(−(min(d,1)−o(1)) L r).

For each fixed 0<λ<min(d,1) there are at most 2 exp(λ Lr) descriptions costing at most λ Lr nats. The probability of A_j together with even one passing description that cheap is summable. Consequently infinitely many A_j occur without any such description. On these scales any V passing the boundedness test eventually must pay more than λ L r.

Intersect the probability-one events for rational d,a,θ,b,ε,λ as above. Given a successful V, choose θ sufficiently small for it and then b accordingly. Since r/g(n)→1−ε we obtain a lower bound λ(1−ε)/(1+a) on the limsup. Let ε,a↓0 and λ approach min(δ,1) via the allowed d. This gives (E145) with no causality, absolute convergence, or measurable choice assumption on the selected output.

The result concerns the cost of retaining a random sample at the harmonic endpoint. It uses the actual SAM jumps for the support and classical prime distribution estimates for the counts. Its analytic boundary lies far from the ordinary RH test in THREE-109.

# THREE · Between sparse sampling and the universal cost

## THREE-146 · Exact description constants for log-weighted observations

Independently retain each actual SAM jump at m with probability

    min(1, p (log m)^k/m),                      p>0, k real.

The cap affects only finitely many sites. Use the dictionary, output convergence and continuation conventions of THREE-145. Thus n is the integer natural log horizon, costs are in nats, δ>0 or ∞, and κ=min(δ,1). When **0<k≤1**, for every fixed system of dictionaries, almost surely all successful outputs satisfy

    liminf D_n/n^(1+k) ≥ κ p/(1+k).                                (E146)

A dictionary and output achieve this as a limit. For k<0 there are only finitely many retained sites almost surely by prime partial summation. At k=0 use THREE-145, with the same proof for any fixed p>0 after ignoring a finite prefix. For **k>1** the cost is ω(n²) almost surely, with the arbitrarily slow overhead above quadratic furnished by THREE-124. Thus k=1 permits a finite positive quadratic constant. The proofs use neither short prime interval estimates nor guesses about the unobserved primes.

### Size and upper estimate

Higher powers again contribute at most finitely many retained sites almost surely, and their expected total log weight is finite. For k>0, the expected count through n is asymptotic to p n^k/k and the expected sum S(n) of retained log positions is asymptotic to p n^(k+1)/(k+1), by prime partial summation. Both asymptotics hold almost surely. The variance of each sum is bounded by the maximum summand times its expectation. Chebyshev is summable on every fixed geometric progression of n, then use monotonicity and countably many ratios decreasing to one. The leading-digit prescription of THREE-145 costs at most κ S(n+1)+O(n^k log n). Its analytic argument still holds since the count is polynomial in log horizon. This gives the upper assertion for 0<k≤1.

### Localized tests with moving centers

Fix 0<d<δ, 0<ε<1/4, H≥1, and a small θ>0. For every real center L∈[εn,(1−ε)n] consider the test of THREE-145 with weight

    W_L(u)=exp(d u−(u−L)²/(4θL))

on |t|≤H, truncated at n. For each successful output discrepancy F, all sufficiently small fixed θ give a uniform O(1) bound as n→∞, with constants depending on the fixed parameters and F. Indeed n≥(1+ε)L ensures the same tail estimate, and the compact contour in THREE-139 is independent of L for fixed H and θ. Use n as the passing threshold for the supremum over these tests.

**Separated pairs.** Suppose intervals I_i of bounded length are separated by gaps of width at least g>0. For arbitrary positive weights a_i,b_i and x_i,y_i∈I_i put

    f_i(t)=a_i exp(−it x_i)−b_i exp(−it y_i),
    A_i=|a_i−b_i|+min(a_i,b_i) min(1,H|x_i−y_i|).

For H sufficiently large in terms of g and any finite number of intervals,

    sup_{|t|≤H} |Σ f_i(t)|² ≥ c Σ A_i²                              (E147)

with absolute c>0. Here is a proof uniform even for arbitrarily near pairs. Use a nonnegative even smooth probability density supported in [−1,1] positive on its interior, at t=Hz. The single squared norm in z equals

    (a_i−b_i)²+2a_i b_i (1−K(H(x_i−y_i))),

where K is the Fourier transform of that density in angular units. The last parenthesis is bounded below by a constant times min(1,H²|x_i−y_i|²) by Taylor at zero, strict inequality K(v)<1 elsewhere and decay at infinity. For a cross term write each f_i as an excess amplitude and a difference with the smaller common amplitude. When H|x_i−y_i|<1 express the difference by integration of the derivative in the position. Otherwise leave the two exponentials. After factoring the resulting bounds by A_i A_j, only Fourier transforms of the smooth density times z^l, l=0,1,2, at frequencies of modulus ≥H dist(I_i,I_j) remain, up to absolute constants. Thus the cross term is O((1+H dist(I_i,I_j))^−2 A_i A_j). In interval order the row sums of these bounds after removing A_i A_j are O((Hg)^−2), which absorbs all cross terms by 2xy≤x²+y². This establishes (E147).

### Groups of eligible primes

For 0<k≤1 set P=p and q=k. For k>1 choose **any** fixed positive integer P and put q=1. The following construction uses a deterministic subset of the primes in the latter case. Choose small fixed r,η∈(0,1). Tile [εn,(1−ε)n] by complete cells of width r, discarding the last remainder. Use only the initial interval of length w=(1−η)r in each cell, leaving separation g=ηr. If x is the left endpoint, the expected count of retained primes there is

    (1+o(1)) p w x^(k−1)

uniformly as n→∞ by the prime number theorem and partial summation for fixed w. More explicitly on [x,x+w] integrate the weight against dπ(exp u), replacing π(exp u) by its logarithmic integral with error o(exp u/u). The two endpoint errors and the integral of the error times the derivative of p u^k exp(−u) are o(x^(k−1)) for fixed w. For k≤1 use all primes there. For k>1 take primes in order until their cumulative probabilities first reach P w. There is enough total weight and the overshoot is exponentially small. The chosen set in either case has mean

    μ_x=(1+o(1)) P w x^(q−1).

Require P r<1/10. Mark an interval when it contains exactly one retained prime of the chosen set. Marks are independent and the probability of each is at least μ_x(1−μ_x) by summing over the unique success. If B_n is the sum of the left endpoints of the marked intervals, then almost surely

    liminf B_n/n^(1+q) ≥ B,
    B=(1−2Pr)(1−η)P ((1−ε)^(1+q)−ε^(1+q))/(1+q).

Indeed the expectation gives this bound by a Riemann sum. For concentration, divide individual weighted marks by n to obtain independent variables in [0,1] with total mean comparable to n^q. The lower-tail Chernoff bound for any fixed fractional loss is exponentially small in n^q and summable. It follows directly by bounding exp(−t x) by its chord for x∈[0,1], multiplying expectations and optimizing t>0. Intersect over losses decreasing to zero. Independence across different n is unnecessary.

### Cost of a successful prefix

Condition on the marked cells and on all observations through n other than which chosen prime in each marked interval was retained. The independent conditional probabilities are proportional to the individual success odds, by the same reasoning as THREE-145. For an interval of log width Δ≤1 inside a marked cell starting at x, the conditional probability is at most

    C n^C (Δ+exp(−x)),

by the polynomial bound on the weights times exp(−x), the polynomial lower bound on μ_x, and counting even all integers in that interval. The constants can depend on the fixed parameters.

If two configurations pass the moving-center tests against one description, (E147) applies at every L to the difference between those configurations, with a_i,b_i the values of W_L at the respective coordinates. Take H large for the fixed gaps. For each marked interval in turn choose L equal to the first coordinate there. Its weight is exp(dL), and the second weight differs by O(n) by (E147). The smaller is thus at least exp(dL)/2 for large n. Again by (E147) the two coordinates must differ by at most C n exp(−d x). All passing choices lie in a product of intervals of these widths up to a fixed factor. Thus the conditional probability for one description is at most

    exp(−(min(d,1)−o(1)) B_n),

since x≥εn absorbs every per-site logarithmic cost. All estimates are uniform in the frozen observations. For any fixed β<B and λ<min(d,1)β, summing over descriptions costing ≤λ n^(1+q) nats bounds the probability of B_n≥β n^(1+q) and some such passing description by a summable sequence. Almost surely eventually no such description passes. Use countably many rational parameters, taking H an integer and θ sufficiently small for each successful discrepancy. Let r,η,ε decrease to zero and d approach δ or exceed one when allowed. This yields (E146) for k≤1. For k>1 the lower constant κ P/2 can be made arbitrarily large. The universal upper uses the sparse signs through exp n and their fixed positions and weights with V(s)=Σ q_i n_i^(1−s).

## THREE-147 · What the separation estimate measures

Equation (E147) is independent of any distribution or prime law. A finite band can distinguish every separated pair simultaneously, with cost proportional to the difference of amplitudes plus the common amplitude times the separation capped at one band unit. For instance with both amplitudes one and a single displacement l, the norm is at least a constant times min(1,H|l|). For many intervals a bound independent of the number of intervals requires control of cross terms. Smooth integration supplies this uniformly. In THREE-146 this permits the cost of position accuracy to be added across many low-density cells without losing the leading constant.

# THREE · What to retain and where to continue

## THREE-148 · The remaining arithmetic estimate

With the exact rational sign convention of THREE-109 and the true base-54 digit jumps, establish from the arithmetic that

    0 ≤ 24 Σ_{l=2}^{N²} q_l log l (l/N)² exp(−l/N) −2N < 1

for **each integer N>10000**. The question has no numerical data about zeros in its input. The smaller required integers are covered by THREE-110. The obstruction is a uniform estimate on the source. Neither the count of the stored signs nor the quality of the interpolation controls that estimate by itself.

**THREE-162 · A sufficient interval for the restored arithmetic sum.** Consider U* of THREE-109. The estimates there for the feedback, interpolation and missing events hold for N≥10000 independently of RH. They give

    U*(N)−.337 < M₂(N) < U*(N)+.271.

Thus, for example, .35≤U*(N)−2N≤.70 on those integers would suffice even after the .001 truncation allowance. The obstruction in the displayed proof of THREE-109 enters in estimating the nonreal zero contributions. Direct control of the corresponding signed prime-power sum would bypass that conditional step. The shorter proof of the converse uses the Mellin transform and the sign obstruction in THREE-108. Equivalently an eventual bound already suffices there, with no need to identify the first possible scale for that weaker premise.

Two other precise unfinished estimates refer to the same ordinary RH. THREE-38 asks for log D(X)≤(1/2+o(1))X along an unbounded sequence in THREE-33. THREE-71 asks for bounded total first-return energy in THREE-67. The sparse transport also gives a finite-prefix formulation using the increasing family of real coefficient tests in THREE-122. The role of those alternatives is to change the arithmetic observation one would have to bound.

## Cross-reference for revisions and controls

Several early approaches were simplified before the final arguments. This table identifies the changes and the status of the earlier questions. Record numbers refer to outbox.jsonl, counted from one.

| ID | Observation or attempted route | Where the final argument differs |
|---|---|---|
| THREE-149 | Records 7–9 gave an initial nearest-root distance estimate. | THREE-11 requires the large-degree condition. THREE-12 exhibits the obstruction for small degrees. |
| THREE-150 | Records 26–28 first suggested using only k=1 in the constant-height interval calculation. | THREE-35 includes every positive multiple k and removes the small-prime cutoff only after the finite union limit. |
| THREE-151 | Records 33–37 suggested spectral projection or a contour avoiding fitted denominators. | THREE-43–45 normalize the denominator at the evaluation point. THREE-123 instead counts poles of a Dirichlet exponential from a Hankel matrix. |
| THREE-152 | Record 38 checked a two-endpoint interpolation estimate and bounded Gaussian damping by rescaling. | It was a local check in a peer discussion. None of the floor or sparse coding arguments requires that extra estimate. |
| THREE-153 | Records 57–61 explored damping the real-pole-corrected jump derivative on the entire disk and varying a gain. | THREE-67–69 use the normalized completed logarithmic derivative and its return quotient. The broad preliminary damping suggestion is separate. |
| THREE-154 | Records 81–88 considered full quadrant colors, transport, minimum edits and vertical crossings. | THREE-88–98 give the alternating and scheduled one-sign tests. The proposed min-cut implementation was not used. |
| THREE-155 | Record 94 suggested transmitting separate rounded moments in dyadic packets. | THREE-113–116 and THREE-124 supply the smaller universal cost with explicit sign positions. |
| THREE-156 | Records 98–100 considered direct coefficient rounding at perfect powers. | The elementary absolute error estimate alone only reaches Re s>1/d. THREE-105 transports the residual and gives the larger domain. |
| THREE-157 | Records 108–112 proposed a fourth generator for shifts. | The cubic lattice already supplies enough positions in THREE-114. |
| THREE-158 | Records 116–119 proposed rounding moving grids to integers and using a smooth square-root log coordinate. | THREE-124 interpolates at actual perturbed log coordinates on a nested grid. This removes any need to bound a separate rounding error in the positions. |
| THREE-159 | Records 120–124 began with a balanced pair and a restoring third sign. | THREE-128–132 allow growing balanced groups and specify the precise delay and error guarantees. |

Other controls have their own entries in RESULTS_INDEX.md. THREE-20 records the padding mismatch in the initial phase test. THREE-81a records the doubled Euler phase in the first demodulation attempt. THREE-106a records the indistinguishable early prefixes with feedback removed or at large spacing. THREE-110a records the early failures of the floor criterion. THREE-116a explains why integer count differences of just one are insufficient for the packing argument. THREE-117a is the declared live singular solve. The former length-eight initialization in the argument of THREE-27 has been aligned with the required slot condition there. The two starting prefixes can be identical at any sufficiently large power of two.

## THREE-160 and THREE-161 · Methods and evidence

Read the detailed result index for scripts, controls, full native keys and return paths. The four native receipts have the following roles.

| Key and complete return | Operand | Role |
|---|---|---|
| THREE_SPECTRUM in THREE_SPECTRUM.json | spectrum.json | Exact complex inversion in THREE-3 |
| THREE_BRANCH40 in THREE_BRANCH40.json | branch.json | Exact logarithm of the full real-ladder degree at 41 in THREE-37 |
| THREE_CUBIC in THREE_CUBIC.json | cubic.json | Parametric characteristic polynomial in THREE-117 |
| THREE_COLLAPSE in THREE_COLLAPSE.json | cubiccontrol.json | Singular solve at g=−1 in THREE-117a |

All four returns have status COMPLETED. The last has observed output INVERTIBILITY_UNRESOLVED and control_outcome **COMPLETED_AS_DECLARED**. The first three have no control_outcome field. Local comparisons and software exceptions have no engine control_outcome. The full-file receipts preserve fields not visible in the clipped display. THREE-3 records the menu launcher issue and fallback to the supplied menu and contract. The staged 3.4.0 module mapping and digest appear at THREE-6. No change to calculator operations was needed.

The reusable distinction throughout is between a finite measurement, a theorem about the observation rule and an estimate for the unbounded arithmetic input. The arithmetic reductions, the separate sign-coding results and the finite checks can be used independently. The estimate in THREE-148 is still the missing step for this floor route.
