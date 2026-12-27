# When can one tone read an entire string?

Can two instruments have all the same natural frequencies and still move differently under the same force? **Yes. Four 80-bead strings agree on every natural frequency and on both endpoint readings at a test tone. Move the pickups to beads 5 and 14 and all four separate, even with a one-cent tuning error.** The location of a pickup changes what can be learned.

The reverse surprise is that at a different, carefully chosen tone, a single signed reading at the driver identifies every light and heavy bead in order, even if the length is unknown. The two-bead calculation below lets you try that decoder by hand. These are statements about ideal vibrations. A displacement measurement can distinguish strings without telling us whether a listener could.

Keywords: string pickup, mechanical compliance, inverse vibration, isospectral strings, binary masses, phase reversal, continued fractions, balanced ternary, spectral twins, sensor placement, Chebyshev polynomials, irreducibility

**Reading routes**

- For the experiment, start with “Try two beads”, then “A pickup comparison”, “An 80-bead experiment” and “Where to fasten the pickups”.
- For practical tone choices, see “Which tones work?” and “An octave of individual probes”. Each note in a suitably placed equal-tempered octave identifies any finite string by magnitude alone in exact arithmetic.
- For the inverse problem, see “Four changes can hide from both ends” and “How many tones can the same two strings hide?” Four changes are necessary and sufficient for complete boundary agreement at selected tones free of any binary resonance. A 16-bead pair stays hidden at twelve distinct tones.
- For the connection between spectral information and measurement, see “All the natural frequencies, all the hidden tones, and exactly k pickups” and “Seventy-two frequencies change, yet 55 spectral moments agree”. The latter compares two different families, each internally isospectral.

## Try two beads

Fix both ends. Space the beads by d, use massless links at tension T and masses m or 2m. Use small transverse motion without loss, a sinusoidal force F on bead one and the particular displacement y in phase with that force, signed negative for opposite phase. Measure G=T y/(d F). Set x=mdω²/T=4/3, with angular frequency ω in radians per second. These are ideal mechanical measurements. No hearing threshold enters.

Label the beads by a word, so 12 means a light bead next to the driver and a heavy one next to the opposite wall. Let y_i be the signed displacement at bead i and w_i its mass in units of m. The two tensions supply transverse force T(y_(i−1)−2y_i+y_(i+1))/d in the small-angle approximation. Equating total force to −m w_i ω² y_i, and writing u_i=T y_i/(d F), gives

    −u_(i−1) + (2−x w_i) u_i − u_(i+1) = 1 at i=1, and 0 elsewhere.

The wall displacements u₀ and u_(n+1) vanish. Thus the first column of the inverse dynamic matrix gives every pickup response, with u₁=G. Write D for the dynamic determinant. Its zeros are the natural squared-frequency parameters, called poles here because the far-end response is 1/D by cofactor expansion. At zero frequency D=n+1 by the two-term determinant recurrence. That constant fixes the polynomial from the list of natural frequencies. A tone is called pole-free below when no finite binary string resonates there.

The dynamic matrix has diagonal 2−xw for bead label w and neighbors −1. Multiply it by three. Its diagonal now reads +2 for light and −2 for heavy, with neighbors −3. For light then heavy the determinant is −13 and G=3(−2)/(−13)=6/13. Take 3/G=13/2. Modulo three this is 2 (division by two means multiplication by two), so the first bead is light. Subtract 13/2 from 2 and divide by 3 to obtain the remaining compliance −3/2. Now 3/G_remaining=−2 reads heavy and stripping leaves zero. Stop.

## Why it always works

Let H be the determinant of the tripled matrix, H' the determinant after dropping its first bead and H'' after dropping two. Expansion gives H=aH'−9H'', a=±2, with empty determinant 1 and the preceding seed 0. Modulo three H is the product of its diagonal labels, always nonzero. Every suffix therefore has a finite nonzero G=3H'/H unless empty, assigned G=0. In particular no resonance intervenes. Then

    3/G = a − 3 G_tail.

The right side has denominator prime to three, so its residue distinguishes the two signs. Iterate. Complementing all beads negates G by the same recursion. Injectivity rules out any further magnitude ambiguity.

## Starting point

The Run 114 prompt in ../../input/target.md asks what mathematics can discover about music and what mathematics music can lead us to. The initial question was where to hear a difference between spectrally identical instruments. Reading ../../reading/04_F-P3.md §§1–3,8–9 already gives a twin pair, corner cofactor 1/D and a one-drive code for nested strings. Since the corner transfer depends only on the normalized determinant D (constant n+1), even complete signed far-end transmission misses those twins. The endpoint recurrence suggested changing the drive to encode arbitrary strings. The modular digit extraction parallels reading 05 p4.

## A pickup comparison

The inherited eight-bead pair A=12112212, B=12212112 gives these normalized responses to identical first-site forcing. C here denotes the complement of A.

|x|word|first|last|
|---|---|---:|---:|
|4/3|A|14748/18265|6561/18265|
|4/3|B|2112/18265|6561/18265|
|4/3|C|−14748/18265|6561/18265|
|4|A|−4924/8921|1/8921|
|4|B|−4880/8921|1/8921|

At x=4 one can decode directly by inequalities. Write z=−G. Starting at zero, z=1/(4w−2−z_tail) stays in [0,1), with light in [1/2,1) and heavy in [1/6,1/5). Strip by inversion. At x=4/3 the two unscaled diagonals are ±2 cos δ for the SAM turn of reading 05 p2.

## Reproduction and diagnostics

Run `python3 -B check.py` from this folder with Python 3.12 and the supplied single-file SAMcalc. Expected output in check.txt. The script reads saved Duck 2.3.5 GEN3_COMPLEX_SOLVE 192-bit returns A2,B2,C,D,E (.txt, key prefix THREE_), compares every component's real bounds with a rational candidate from SAMcalc at 160 trits and verifies the exact matrix residual. It decodes C,D,E in that order. The native menu lacks a variable-length modular bead decoder. The independent check runs offline. For live submissions use `./native submit C.json` etc. in a fresh bound session with unused keys, then `./native returns` and `./native show THREE_C`. Input generators submit directly.

Discovery THREE_DISC failed because automatic payload source_binding conflicts with the retained fields in the engine retained-result contract (implementation lines 319–320). Used explicit draft words. Initial A,B,POLE scalar basis labels failed admission to the solve kernel. POLE returned FAILED_AGAINST_DECLARATION. Corrected lists of basis labels in A2,B2,POLE2. The one-bead resonance x=2 returned COMPLETED_AS_DECLARED. The independent reader initially treated the display footer as JSON and now consumes only the first JSON object.

## Moving the pickup to the middle

Keep x=4/3. Drive an arbitrary site with dynamic diagonal a₀=±2/3. Write L,R for the two detached arms' first-site compliances, ordered outward, zero for an empty arm. Eliminate them. The central reading is C=1/(a₀−L−R). It never vanishes or diverges by the determinant argument. A pickup on the first right neighbor reads CR. Thus two signed readings recover R, then the sign of a₀ from 3(1/C+R) modulo three, then L. Decode both arms. The right neighbor must exist or be known absent.

One central reading can miss arbitrarily much. Choose any n-bead left arm and complement it outward on the right. Then L+R=0 and C=1/a₀ for all 2^n choices. Conversely for fixed a₀ this isolated-bead reading requires precisely that pairing by injectivity. If a₀ is unknown, 3/C modulo three still gives its sign. This characterizes the entire ambiguity at that reading.

## Exact digits versus real precision

Write v₃ for the exponent of three in a rational numerator minus that in its denominator. For distinct words with k common initial beads,

    v₃(G−G') = 2k+1.

At the first difference G/3 has distinct residues for light, heavy and empty. Each matched bead multiplies the difference by the two new compliances, each of valuation one. Thus the exact rational response carries prefix information at a precise ternary depth. For general reduced x=p/q with 3 dividing q, replace a by 2q−pw and 3/G by q/G. The tail term becomes qG_tail and the depth is (2k+1)v₃(q).

Return to x=4/3 to bound the real measurement error. For length at most n put B₀=1, B₁=2, B_j=2B_(j−1)+9B_(j−2). Then |H|≤B_n by expansion, attained in magnitude by alternating beads (successive determinant ratios alternate signs). Same-length distinct readings differ by at least 12/B_n². Indeed write G=3P/H with P the first deletion. At fixed length both determinants modulo four are word independent since ±2 coincide. Thus cross subtraction supplies a factor four. For variable lengths use 3/B_n². Half the respective lower bound as a strict absolute error budget suffices by nearest reading. For bounded-length recovery one can enumerate the candidate words. Without a length bound the exact rational rule still terminates on valid inputs.

## Why the very first bead can be hard to read

The smallest gaps in gaps.txt at lengths 7 and 14 arise from changing just the driven bead. Here is an infinite construction. Let W start at 221222, whose successive tripled leading determinants starting with the empty word are 1,−2,−5,8,29,−130,−1. Let S be its left compliance and U its signed end transmission. Start with S=1362, U=−729. Form the next W by writing W, a light bead, then the reversed complement of W. The arms seen from the join cancel. Eliminating them gives

    S_new = S + (3/2) U²,     U_new = (3/2)(−1)^length(W) U².

The first formula adds the trip via the central bead and back. The second uses the two corner transfers and the central response. Complement negates the dynamic matrix up to conjugation by alternating signs, giving the indicated transmission sign. At fold k starting at zero, N=length(W)+1=7·2^k and |U|=(2/3)(3^7/2)^(2^k). Prepend either light or heavy. The absolute gap is

    (4/3)/|S²−4/9|.

Since S at each step after the seed increases by the new |U|, S/|U| tends to one by repeated squaring. The gap is asymptotic to 3(2/3^7)^(2N/7). This is a concrete upper bound on the minimum gap along these lengths. The exact prefix depth stays one throughout.

## Finite search notes

No native binary compliance gap sorter or folded-word enumerator appears in reading 00b. Independent checks use `g++ -std=c++17 -O3 spacing.cpp -o ./three114spacing && ./three114spacing > gaps.txt` and `python3 folds.py > folds.txt`. The first sorts all fixed-length words through 22 by exact response and compares adjacent differences using Euclidean division. An initial build lacked Boost headers, so the retained version uses built-in 128-bit products. The integer bounds above give B₂₂<2^46. Numerators and denominators are unreduced. At 21 the closest example changes sites 1 and 15, so the first-bead-only pattern at 7 and 14 needed a broader search.

The second diagnostic sorts formal separator responses with labels ±1 and squared coupling 100000 through length 14, counting adjacent cross determinants of absolute value two. This tests a way to find small numerators in strongly coupled reduced chains. Lengths 5, 9–11 and 13 gave none. Its one coupling value gives no general classification.

## Which tones work? A complete rational classification

Allow every finite nonempty oriented binary chain, including different lengths. Call a tone universal if every chain has a finite response and the reading uniquely determines the chain. Here x is the dimensionless squared angular frequency. For positive rational x the full exception lists are

| reading | exceptional x |
|---|---|
| signed G | 1/2, 1, 3/2, 2, 5/2, 3, 7/2 |
| magnitude alone | the same seven plus 4/3 and 7/3 |

Thus even a slight rational retuning from 4/3, for example to 133/100, permits magnitude-only identification in exact arithmetic. The required measurement precision depends on the tone and length.

### Signed reading

For x≥4 replace 4 by x in the real decoder above. The intervals remain disjoint since x−2>1 and 2x−3>x−2. Write x=p/q in lowest terms. For an odd prime divisor ℓ of q the modular decoder above works modulo ℓ because both labels are distinct units. For 4 dividing q a heavy label is even. Put h=v₂(q)≥2. From

    q/G = 2q−pw−qG_tail

induction gives v₂(G)=h for light and h−1 for heavy. Indeed qG_tail is divisible by 2^(2h−1) in rational arithmetic with odd denominators, so the right side has valuation zero or one respectively. This again ensures every nonempty response is finite, nonzero and uniquely decodable by stripping. These arguments exhaust q≥3.

For q=1,2 below four, poles occur at 1/2 and 3/2 on 22, at 1 and 3 on 11, at 2 on 1, and at 5/2 on 1221. Substitute into the continuant. At 7/2 both 1111221112212 and 211121 give 9/49. This last obstruction is a collision even with finite readings. The independent breadth-first search half.py found the pair at depth 13 (half.txt).

### Losing the sign

For x≥4 responses are negative. Otherwise consider only q≥3 and suppose two nonempty responses are opposite. Their first labels w,v and tail responses A,B satisfy

    4q−p(w+v) = q(A+B).

If 4 divides q the right side is divisible by 2^(2h−1), impossible since w+v≤4 and p is odd. Every odd prime power dividing q must divide w+v, since A and B vanish modulo that prime power. Thus q=3 or 6 and w+v=3. The right side is then divisible by nine, leaving p=1,4,7,10 for q=3 and p=5,11,17,23 for q=6. At 4/3 all complements work. At 7/3 words 11 and 2 yield 3/8 and −3/8 respectively.

For completeness here is the finite exclusion calculation for the others. For k≥1 use modulus M=9^k. Start with {0} and k times replace the set by zero together with both images of every element g under

    g ↦ (q/3)/(2q−pw−3qg) mod M,    w=1,2.

This gives every possible residue of G/3 for arbitrary lengths including empty. Each map gains at least two powers of three in a difference, so truncating beyond k digits has no effect. All inverses exist. Seek two entries summing to ((4q−3p)/9)/(q/3) modulo M. The counts of ordered residue pairs at successive k, ending at the first zero, are

| x | k=1 | k=2 | k=3 |
|---|---:|---:|---:|
|1/3|0| | |
|10/3|2|0| |
|5/6|0| | |
|11/6|1|0| |
|17/6|0| | |
|23/6|1|3|0|

This finishes the infinite-length question by checking at most three tail beads. Run `python3 modular.py` for modular.txt. The earlier finite search `python3 magnitude.py` (magnitude.txt) stopped at 17 for the six exclusions and alone could not settle arbitrary lengths. These scripts and `python3 half.py` use the standard library as independent checks because the native menu has no binary continued-fraction word search or residue tree.

## An octave of individual probes

Set the first angular frequency to √(0.9 T/(md)). Play any **one** of the thirteen chromatic pitches including both endpoints, with the driver at the first bead. Each pitch individually identifies every finite binary string by magnitude alone. This whole octave lies in the uniform light chain's propagation band 0<x<4. The exact normalized squared frequencies are

    x_j = (9/10) 2^(j/6),     j=0,…,12.

For j divisible by six the rational result applies at 9/10, 9/5, 18/5. For the other keys reduce j/6=a/b. The polynomial for the bth root of two is irreducible by Eisenstein at two. Raising that root to a coprime power permutes the b angular positions of its conjugates. Thus one conjugate z of x_j has Re z≤0 and |z|>1 (already 2·9^6>10^6).

At z, every nonempty G lies strictly inside the disk |G−1/2|<1/2. Indeed 1/G=2−wz−G_tail has real part greater than one by induction, equivalent to the disk inequality. No pair can be opposite. Equal readings with different first masses would force two tails at distance |z|>1, impossible even allowing zero. Strip equal labels as before. A pole, zero, equality or opposite pair at x_j would carry to z by polynomial identities over the rationals, which settles the claim.

The same reasoning covers any real algebraic x having a conjugate with nonpositive real part and modulus at least one. A second working octave starts at x=9/8 (its top exceeds four). For plain x=2^(j/6), j≥1 integer, only j=6 fails by the rational list. Transcendental x work because none of the pole or collision polynomials vanish identically, as one sees at x=4. Conversely exceptional tones are dense in (0,4) because the light-only chains have poles 2−2cos(kπ/(n+1)), by substitution of sine eigenvectors. No fixed open frequency interval therefore guarantees decoding at all lengths.

## How many bits does one reading need?

For any fixed positive algebraic magnitude-universal x the number of fractional bits required in the worst case grows linearly with n. The claim is about uniform absolute quantization and known x. It concerns resolution, not the speed of decoding. The signed version holds for signed-universal x too.

Let x have degree r, leading coefficient h>0 in its primitive polynomial, and let R≥1 bound the moduli of its conjugates. Set K=3+2R. All dynamic determinants D and first deletions P at every conjugate have modulus ≤K^n for lengths at most n by continuant induction. For two distinct words write F=P₁D₂±P₂D₁ with the sign needed for the gap. It is nonzero at x and degree ≤2n. The product of its values over all conjugates times h^deg(F) is a nonzero integer (the polynomial resultant). Thus the gap is at least

    h^(−2n) · 2^(1−r) · K^(−2nr).

This gives a sufficient linear number of fractional bits by requiring error below half that value. The analogous bound on |D| gives only linear additional integer bits. Conversely for each tail of length n−1 choose the first mass making |1/G|≥x/2, possible because the denominators differ by x. These 2^(n−1) distinct readings occupy an interval of width at most 4/x, forcing a gap ≤4/[x(2^(n−1)−1)] for n≥2. Even a single exact number encoding the whole string costs growing precision.

## Two boundary checks

At x=7/3 the two opposite pairs are exactly 11 vs 2 and 21 vs 1. In the residue calculation k=1 forces one empty tail and one starting in 1. The latter must have G=−3, uniquely word 1. Both collisions therefore disappear with known length.

The initial x=7/2 search left the known-length question open (resolved below). Independent `g++ -std=c++17 -O3 equal.cpp -o ./three114equal && ./three114equal` gives equal.txt. At each half-length n through 22 there was no equal signed pair at the same n and no pole at lengths 2n−1 or 2n. Cutting a chain at a link makes the pole condition the product of the inward tip responses equal to one by a two-block determinant. The code sorts reduced fractions and looks up reciprocals. Integer components grow by at most a factor 12 per two-component update as a crude bound, sharpened here by observing light updates have row sums ≤5 and heavy updates divide both entries by at least two, giving factor ≤6 per step. Thus 6^22 fits signed 64 bits. No menu operation enumerates this binary join.

## Known bead count changes the classification

At **fixed known length n≥1** the following table lists the first failing length. Failure then persists for every greater length. Every other positive rational tone works for every n.

|x|signed|magnitude|
|---|---:|---:|
|1 or 2|1|1|
|1/2, 3/2 or 3|2|2|
|5/2|4|4|
|7/2|26|26|
|4/3|never|1|

At 7/3 knowing length resolves the ambiguity. At 4/3 complementing works at every length. At any pole, prepending either bead produces finite zero by consecutive continuants having no common root. Any pair with equal finite G extends to a pair by prepending the same bead, choosing a mass that avoids a pole (at most one choice is singular). For the small half-integers short.py enumerates through the first pole with all earlier magnitudes distinct (short.txt). The long case follows.

### A pickup reversal at 7/2

Use the two rows below. D denotes the dynamic determinant, P its first deletion.

|word|D|P|driver P/D|far end 1/D|
|---|---:|---:|---:|---:|
|11112112211121211122112111|−50|−2|1/25|−1/50|
|21112112111112211121122111|−400|−16|1/25|−1/400|

Here switching to the far pickup gains a factor-eight distinction after a perfect near match. The earlier spectral twins did the reverse. In this comparison only the specified tone is held fixed. The rows begin with different labels.

The earliest pole occurs later. Take 211111112111211122112111 and 211211122111211122112111 **as viewed from the join outward** (reverse the first for physical left-to-right assembly). Their inward tip responses are −695/177 and −177/695. The product is one, so joining them gives a pole of length 48. Direct expansion gives D=0 and P=−64. For any pole at this tone n+1 must be divisible by seven because at x=7/2 the continuant reduces to n+1 modulo seven. The earlier search through 44 thus excludes all shorter lengths. In particular every signed rational exception has a resonant word.

### Exhaustion and recovery

The menu has no exhaustive path-word operation. The following independent integer screen retains small exact witnesses. Run from this folder with a C++17 compiler supporting 128-bit integers and Python 3.12.

```sh
for f in deep recover recover28 sign; do
  g++ -O3 -std=c++17 "$f.cpp" -o "./three114$f"
  "./three114$f"
done
python3 witnesses.py
python3 extra.py
python3 short.py
```

Compare to deep.txt, recover.txt, recover28.txt, sign.txt, last three lines of witnesses.txt, extra.txt and short.txt respectively. Deep uses about 2.5 GiB of array storage. Each extension takes a reduced pair (a,b) for G to (2b,−(3 or 10)b−2a), normalizing denominator sign and cancelling powers of two. The transform determinant is four, so no odd factor can appear. The earlier 6^n bound fits 128 bits through n=28. The filter sorts a deterministic 64-bit function of the reduced pair. Equality implies equal keys. Every repeated key was reopened and checked as an exact fraction. No probabilistic assumption is used.

At n=24 among 16,777,216 words there are zero repeated keys and exactly two ordered reciprocal matches (the pole and its reflection). At n=28 among 268,435,456 words there are four duplicate events. Recovery gives four pairs, exactly the four common two-bead prefixes on the rows above. All would retain any common prefix after extension. A collision below length 26 would extend to 28 with a common prefix of at least three beads, absent here. The additional 28 vs 27 reciprocal search returned zero candidates (length 55).

Opposite readings would require 2n(n+1)=0 modulo seven by cross multiplication of P/D, since P≡n. Below 26 only n=6,7,13,14,20,21 qualify. The absolute-value screen sign.cpp found no duplicate keys at any of these lengths. This supplies the magnitude column too.

Native checks THREE_U and THREE_V used 192-bit complex solves. Each exact site value lies within the returned real bounds and satisfies both boundaries (extra.py). THREE_RES returned COMPLETED_AS_DECLARED for singularity. The initial text reader hit a 12000-character display cut even with --full, so extra.py uses the complete archived returns *.return.json. Use witnesses.py --submit only with live Duck and unused keys.

## Exact coincidences with no resonance anywhere

For rational x>0, the signed reading fails somewhere exactly when some chain resonates. Does resonance explain all failures? **Throughout the band (0,4), every open interval contains a tone where two finite signed readings agree but no finite binary chain can resonate.**

First compare 1 against 22. The equation is 2x²−2x−1=0. At x=(1+√3)/2 the readings agree. Its conjugate is negative, where the dynamic matrix is positive definite for every word. Any resonant determinant would vanish at both conjugates. Thus there are no poles at this x on any string.

For the dense family use 1 against 2 followed by n light beads, n≥1. Put t=2−x and write U_j for the j-light determinant, U₀=1, U₁=t, U_(j+1)=tU_j−U_(j−1). The tail must give −x, so the equation becomes

    F_n(t) = U_(n+1)(t) − 2U_n(t) = 0.

This monic polynomial has n simple roots in (−2,2) and one above two. It is the characteristic polynomial of the path adjacency matrix with a diagonal two at one end. The n-site deletion has eigenvalues 2cos(kπ/(n+1)) by the sine recurrence. Interlacing is strict because consecutive continuants have no common root. At t=2 the polynomial is −n and at −2 its sign is (−1)^(n+1), giving the two exterior root positions relative to the deletion. The gaps between those deletion eigenvalues tend uniformly to zero. Thus the in-band roots are dense as n varies.

Here is the key arithmetic step. If F_n factors over the rationals, some irreducible monic factor has every root in (−2,2). Choose a root t and solve z+1/z=t. Then z and its inverse are algebraic integers, and all their conjugates have modulus one. Put N=n+1. By the sine recurrence,

    z^(N+1) − z^(−N−1) = 2(z^N − z^(−N)).

The nonzero algebraic integer in parentheses on the right has every conjugate of modulus at most one. Its norm forces equality everywhere. With z=exp(iθ), 0<θ<π, this says sin(Nθ)=±1/2 and sin((N+1)θ)=±1 with matching signs. The addition formula backwards gives cos θ=1/2. But an integer multiple of π/3 cannot have sine ±1/2. This contradiction establishes irreducibility. Every in-band root therefore has the exterior conjugate, giving negative conjugate x and excluding every possible pole. Both readings coincide by the original equation.

### A sharp boundary for negative conjugates

At x=−a<0, all finite responses lie in [0,r) where r solves r=1/(2+a−r) with 0<r<1. Iterate light beads from zero for the upper envelope. If a≥1/2 then r≤a, so distinct leading masses cannot be compensated by the tails. Positive responses distinguish signs too. Thus any positive algebraic tone with a real conjugate ≤−1/2 is magnitude-universal. This improves the real negative case of the disk test.

The constant is sharp. At the exterior root above, a=t−2 equals the n-light response. These responses increase to r for fixed a, and decrease with a. Their unique crossings with a therefore increase to the solution r=a, namely 1/2. Consequently the dense collision family approaches the boundary from the other side.

### A fixed-length example without poles

An independent symbolic comparison of 1 followed by n heavy beads against 2 followed by n light beads is in algebra.py (SymPy 1.14, algebra.txt, n=1…9). The menu has no direct subtraction of two variable-word compliance numerators. At n=4 the cross numerator is −x times

    16x^8−192x^7+924x^6−2304x^5+3201x^4−2460x^3+956x²−138x−5.

The retained rational factorization leaves this polynomial irreducible. Its signs at large negative x, zero and large positive x give roots on both sides of zero. Thus 12222 and 21111 agree at a positive root with no pole on any word, by the same negative-conjugate argument. Density above was established allowing different lengths.

## Two changed beads suffice in every frequency interval

Even with **known length**, exact signed coincidences free of every binary-string resonance are dense in 0<x<4. Only two sites need change. Here is a placement rule and a count. This strengthens the different-length density result while retaining that simpler family's sharp conjugate boundary.

Choose a fixed finite binary word M (possibly empty) and compare

    1 M 1 [n light beads]       2 M 2 [n light beads].

Write D_M for its dynamic determinant, D_empty=1. On a closed nontrivial interval J strictly inside 0<x<4 where |xD_M(x)|>2 throughout, the number of distinct x in J with equal signed readings and no pole on any binary word is

    (2n/π) · length(θ(J)) + O(1),       θ(x)=arccos(1−x/2).

The bounded error may depend on M,J. Where 0<|xD_M(x)|<2 there is no coincidence. In particular M empty gives a transition at x=2. For large n the two strings 11… and 22… with identical light tails have many exact coincidences above two, and none below two. A single changed bead cannot suffice away from all resonances: strip the identical prefix, then invert the responses with the common tail to read the changed mass.

### Why the middle block controls the region

Use a column (D,P) of determinant and first deletion, so the reading is P/D. Prepending a light or heavy bead acts respectively by

    A = [[2−x,−1],[1,0]],     B = [[2−2x,−1],[1,0]].

Let C be the product for M in written order. Its top left entry is D_M. Let L=ACA and R=BCB. For a nonzero real tail column v the resulting readings agree in projective coordinates precisely when det(Lv,Rv)=0, equivalently v is a real eigenvector of R⁻¹L. Since both determinants are one,

    2−tr(R⁻¹L) = det(L−R) = x² D_M².

Indeed L−R=x(ECA+BCE) with E having only its first diagonal entry one. The two off-diagonal entries are −xD_M and xD_M and the bottom right is zero. The trace gives the stated forbidden region and two distinct real lines wherever |xD_M|>2.

The light tail has direction (sin((n+1)θ), sin(nθ)). This is the image of (cos(nθ),sin(nθ)) by the invertible matrix with first row (sin θ,cos θ) and second row (0,1). Pull back the two real lines through that matrix. On the compact interval they admit smooth angle lifts α₁(θ),α₂(θ) with bounded derivatives: locally use a nonzero column of the simple eigenprojector and join the angles modulo π along the interval. For large n each nθ−α_i is strictly increasing. Counting its multiples of π gives n times the angular length divided by π plus bounded endpoint error. The two lists are disjoint.

### Removing every possible pole, including those of unrelated words

The coincidence polynomial det(Lv,Rv), now using the actual polynomial tail v=(U_n,U_(n−1)), has integer coefficients and **bounded leading coefficient** as n grows. For total length N its degree is 2N−1: the leading coefficients of D and P are, up to degree signs, the product of masses and that product without the first. The different first masses prevent cancellation. The leading magnitude is twice the square of the mass product of M, independent of n.

Every resonant frequency of every binary chain has all algebraic conjugates in (0,4). Indeed the defining integer determinant has only real roots there by the positive fixed-wall energy and the upper Rayleigh bound of the light chain (largest eigenvalue strictly below four). Every irreducible factor of the coincidence polynomial having even one such resonant root must therefore have all its roots there. But the trace test excludes an interval (0,ε) for fixed M since D_M(0)=|M|+1. Thus the product of the **distinct** primitive irreducible factors having all roots in (0,4) has roots confined to [ε,4] and leading coefficient bounded by the original leading magnitude H by integer polynomial factorization.

Here is an elementary degree bound. Set ρ=(4−ε)/4<1. On [ε,4] the monic degree-j rescaling of the cosine polynomial T_j(cos t)=cos(jt) has sup norm at most 2ρ^j for j≥1, since its original leading coefficient is 2^(j−1). In the Vandermonde determinant at the d roots use these monic columns instead of powers. Column norms then bound its magnitude by d^(d/2) 2^(d−1) ρ^(d(d−1)/2). The nonzero integer discriminant has magnitude at most

    H^(2d−2) d^d 4^(d−1) ρ^(d(d−1)).

This tends to zero. Hence d is bounded independently of n. Removing even this entire set costs only O(1) roots. Every remaining coincidence is a finite response at a tone free of poles on all words. This completes the count.

### How to place two changes for any requested interval

Choose θ/π rational strictly inside the corresponding angular interval. At x₀=2−2cos θ there is a positive k with A^k=I by its two distinct eigenvalues exp(±iθ). Take M to be m copies of a heavy bead followed by k−1 lights **per copy**, then a single light. At x₀ its transfer is

    (B A^(k−1))^m A = [[1,−mx₀],[0,1]] A.

Thus D_M(x₀)=2−x₀−mx₀. Choose m large enough for |x₀D_M(x₀)|>2. Continuity supplies a closed interval J of positive width around x₀ inside the requested interval. Appending the same sufficiently long light tail now gives the claimed collisions. For every sufficiently large total length this works, with the two changed sites fixed once the interval is chosen.

### Two-site swap identity

If one light and one heavy exchange places instead, a palindromic middle M changes the conclusion. Compare 1 M 2 T and 2 M 1 T with the same tail T. At x>0 free of poles both have finite nonzero readings and cannot agree. To see why, eliminate M and T. The middle's two end compliances are equal, say h, and its corner coupling is g=1/D_M. For empty M take h=0,g=1. Let q be the tail response or zero if empty. With a=2−x and b=2−2x the two reciprocal readings are

    a−h−g²/(b−h−q),       b−h−g²/(a−h−q).

Equality requires (a−h−q)(b−h−q)=g². But that would give zero determinant after eliminating the outer tails and M from reverse(T) 1 M 2 T. The denominators and eliminated determinants are nonzero by hypothesis. The earlier construction changed two masses in the same direction. The different behavior of a swap explains why that detail matters. For the adjacent case, swap.py (SymPy, importing reverse.py) checks the cross numerator divided by x against the enlarged determinant for one to five light tail beads, with results in swap.txt.

## Four changes can hide from both ends

Suppose the instrument maker can drive either end, in any mixture, and measure both signed end displacements. At one frequency the entire two-by-two response matrix is available. Call x **pole-free** if no finite binary word resonates there. Throughout 0<x<4 there is a dense set of pole-free tones where **four bead changes suffice to defeat this complete boundary experiment, and fewer cannot**. Density means every open subinterval contains such examples. The words depend on the interval.

For a hand-sized case use 21212211 and 11221212, labelled reversals. Choose x to be the root near 0.09440700121710228 of

    4x⁵−32x⁴+91x³−106x²+41x−3 = 0.

For unit forcing on bead one, here are normalized displacements rounded to twelve decimal places.

|word|first|second|last|
|---|---:|---:|---:|
|21212211|−0.038568928426|−1.069855503106|−1.001485355958|
|11221212|−0.038568928426|−1.073496679978|−1.001485355958|

The endpoint equality is exact. Interchanging the driven end cannot resolve it. **Move one pickup inward by a single bead.** The absolute displacement difference is x times the absolute first displacement, by the first row of the dynamic equation.

### Why full transfer matters

For a word of length ≥2 write its transfer product as

    [[D,−R],[P,−I]],

where R deletes the last bead, P the first and I both. Continuant expansion gives the entries. The normalized endpoint response is [[P,1],[1,R]]/D. Thus equality of response matrices gives identical D,P,R and then identical transfer by determinant one. Reversal swaps P and R. In particular the example's transfer equals its reversal when (P−R)/x vanishes. That expression is twice (x−1) times the displayed quintic. The quintic is irreducible and has only three roots in (0,4) by the exact checks below. No binary determinant can vanish at any of its roots.

A single label replacement changes its invertible transfer product by a nonzero rank-one difference. The relative matrix (one product inverted times the other) has determinant one and trace two. Two replacements, separated by M and possibly surrounded by common words, have relative trace

    2 − δ₁δ₂ D_M²,

where δ_i are the two signed changes in dynamic diagonal, each ±x. The earlier two-change computation applies with those respective factors on the off-diagonal entries of the difference. Common outer products only conjugate the relative matrix or cancel. The trace differs from two at every pole-free x>0. For three changes, make two first, then the third. Returning to the original transfer would make the two-change relative matrix the inverse of a one-change relative matrix, impossible by trace. This gives the lower bound. For the earlier two-light to two-heavy example with driver equality, the ratio of the two far transmissions is an eigenvalue or its reciprocal, hence satisfies λ+1/λ=2−x²D_M². In the counting interval the far responses have opposite signs and unequal magnitudes.

### The construction and its count

Use W=2 followed by n lights, then M, then n lights, n≥1. Compare W to its reversal. Use either M=21221 or M=22121. In both cases four sites differ: the ends plus two changes within the central six positions (compare 1M to its reverse). Write u=U_n, v=U_(n−1), t=2−x. Then

    A^n = [[u,−v],[v,u−tv]].

In B A^n C A^n, C the transfer of M, the sum of the off-diagonal entries divided by x is a quadratic a u²+b uv+c v². Direct multiplication gives

|M|a|b|c|
|---|---|---|---|
|21221|8x⁴−40x³+62x²−34x+4|8x³−32x²+32x−6|2x²−6x+2|
|22121|8x⁴−40x³+62x²−34x+6|8x³−32x²+34x−10|2x²−6x+4|

The quarter discriminants (b²−4ac)/4 are respectively

    d₁=4x²(x−2)²−4x+1,
    d₂=−(x−1)(2x−1)(2x²−5x−1).

At least one is strictly positive everywhere in the band. For 0<x≤1 the first is ≥(2x−1)² with strict inequality at 1/2. From 8/3 upward it is positive and increasing. Between 1 and 8/3 the second is positive. Each also has a forbidden open interval: d₁ is negative at 2 and d₂ negative at 3.

On any closed nontrivial interval J inside a positive region for the chosen row, the same two-line angle count as above gives (2n/π) length(θ(J))+O(1) roots. At most O(1) of these can be poles of any binary word. Here are details needed because the forbidden interval can now be interior. The polynomial has degree 2n+4 and leading coefficient eight by the table. Take a smaller forbidden open interval and remove it from [0,4], leaving a compact set K. The monic cosine polynomial 2T_m((x−2)/2) has norm two on the full interval. For large fixed m at least one of its m+1 extrema lies inside the removed interval. At the at most m remaining extrema interpolate their signs by a polynomial of degree ≤m−1. Subtract a small positive multiple of that polynomial. On neighborhoods of the retained extrema this decreases absolute value, and elsewhere on K there was uniform slack by compactness. The new monic polynomial Q has norm s<2 on K.

For j=km+r, 0≤r<m and k≥1, use the monic polynomial

    x^r · 2(s/2)^k T_k(Q(x)/s).

Its norm on K is ≤2·4^r(s/2)^k. Together with the first m powers this supplies monic columns of norm ≤Cρ^j with ρ=(s/2)^(1/m)<1 and fixed C. The previous integer discriminant bound applies with this C in place of two. Hence the total number of distinct roots belonging to factors with all conjugates in (0,4) is bounded independently of n. The count survives removal of every possible resonance, establishing density.

### How many pickups are needed?

Build k consecutive blocks, each independently W or its reverse at one of the pole-free coincidences. Equal transfer products make all 2^k labelled assemblies identical at the outside ends. They also agree on both sites adjacent to each block boundary: propagate the same initial pair through the common block transfers. No observation outside a changed block detects its orientation under any endpoint forcing. At least one interior site per block must be visited, even adaptively, to distinguish all choices. With unit left drive, every first site of a block is nonzero: it is the determinant of the suffix after that site divided by the whole determinant by cofactors. The second site of each block distinguishes its two orientations by the first-row recurrence with known incoming pair. Thus **k different interior sites are necessary and sufficient**. This counts individual point pickups, with both end readings allowed. It does not count a weighted sum over many sites as a point sensor. Reflection can identify at most two assemblies per class, leaving at least 2^(k−1) distinct classes.

### Reproducing the boundary experiment

Use `python3 -B block.py` with the same supplied SAMcalc. Expect block.txt. It encloses the smallest real quintic root by bracketing between 0.09 and 0.10, checks local uniqueness, solves both eight-site systems with interval coefficients and compares every displacement with the exact native result evaluated on that enclosure. It checks equality of all 100 rational entries encoding the four boundary coefficients.

The direct GEN3_EXACT_PENCIL_SPECTRUM inputs field.py, THREE_LEFT and THREE_RIGHT, failed with a CRootOf polynomial-generator error. The same operation succeeded over the rationals (regular.py, THREE_LEFTQ and THREE_RIGHTQ). Represent multiplication by x on the basis 1,x,…,x⁴ by the companion matrix of the monic quintic. Replace each scalar by its 5×5 multiplication matrix. The requested pencil uses the resulting 40×40 dynamic matrix as B and identity as HB so its exact reduced action is the inverse. The constant basis column in each block gives the field coefficients. The full returns are LEFTQ.return.json and RIGHTQ.return.json. The rational representation avoids symbolic root naming. The earlier attempts remain recorded. The scripts that submit require live Duck.

Independent symbolic checks use Python with SymPy 1.14.0 and python-flint 0.8.0. Run `python3 four.py` for four.txt. It imports reverse.py, verifies the quadratics, isolates quartic roots and factors the coincidence polynomials at n=1…5. Each tuple is (factor degree, number of distinct roots in [0,4], multiplicity). At n=1 in the first row the quintic has three such roots. To inspect its coefficients run `python3 -c "from reverse import *; print(s.factor(diff('21212211')))"`.

The native menu lacks a binary transfer-word enumeration with polynomial gcd and root classification. The exploratory files are retained. Run each named .py to reproduce its .txt. both.py scanned lengths 1–10 with opposite initial labels and differing final labels, comparing D and P only. It prints one witness per newly seen nonzero-root irreducible factor having both an in-band and an out-of-band conjugate, plus aggregate distinct factor and incidence counts per length (including other nonzero-root factors). The first flagged cases appeared at six. That filter did not require agreement under right drive. reverse.py tested four-run reversal forms. bands.py screened nonpalindromic M through length five at x=0.1,…,3.9 for a sign change of the quadratic discriminant. An initial discriminant shortcut failed for lower-degree specializations in u, corrected by extracting all three coefficients explicitly. cover.py isolated roots for the first covering pair 11212,12112 (six changes). Counting changed positions then led to the four-change pair above. The general arguments and the two quartics supply the exact coverage independently of the sampling grid.

## How many tones can the same two strings hide?

The maker now keeps the same pair and changes the test tone. For two different N-bead strings, complete signed endpoint agreement at nonzero tones is possible at **at most N−2 distinct values of x**. The first and last deletions both have degree N−1 and constant term N. The interior deletion handles the case when both endpoint polynomials agree identically.

For N≥2, remove any common initial beads. Equal transfer matrices stay equal after left cancellation. If the residual length is m and its first labels differ, coincident D and first deletion require first-deletion polynomials of degree m−1 to agree at the test points. If they agree identically, the total mass products differ. In that case the last deletion could agree identically only if the last letters differ in the same direction as the first. The first deletion determines the number of heavy beads among positions 2…m, and the last similarly for 1…m−1. To treat that remaining case use the **interior deletion** I as well. Its leading coefficient would have to differ because the products over positions 2…m coincide but the final masses differ. Hence some nonzero difference of degree at most m−1 vanishes also at zero. At m=1 the single change precludes equality altogether. This gives the bound for N≥2.

Here is a family attaining **N−4** pole-free coincidences for every integer k≥1:

    n = 11^k + 1,      N = n+4,
    W = 2212 followed by n light beads,    V = reverse(W).

Write t=2−x and h(t)=(t−1)(t²−t−1). Multiplication of the four initial matrices and A^n gives

    (P_W−R_W)/x = F_n(t) = 4h(t) U_(n−1)(t) − U_(n−2)(t).

Indeed the coefficients of U_n and U_(n−1) before applying their recurrence are 1 and 4h−t. The stronger algebraic statement is that **F_n is irreducible over the rationals for every k≥1**. It has n distinct real roots in (−2,2) and one nonreal conjugate pair. Consequently no real root can be a pole on any binary chain. First we give the asymptotic argument. The effective completion below handles every k≥1.

### Locating the roots

At t=2cos(jπ/n), j=1,…,n−1, F_n has value (−1)^j. At 2 it is positive, at −2 its sign is (−1)^n. This supplies n distinct real roots, one per angular cell.

Put z+1/z=t and

    A₀(z) = z³(4h(t)−z) = 4z⁶−8z⁵+11z⁴−12z³+12z²−8z+4.

It has three upper-half-plane roots inside the disjoint radius 0.001 disks centered at −0.333+0.979i, 0.404+0.816i and 0.930+0.513i, and their conjugates below. The first and third disks are outside the unit circle, the second inside. To reproduce the rational bounds run `python3 mahler.py` (mahler.txt). In each Taylor expansion the lower bound on the linear term on the circle exceeds the sum of upper bounds for the other terms, giving one root by Rouché's theorem. This independent check uses rational arithmetic since the menu has no scalar polynomial disk-count operation.

The equation in z away from 0,±1 is

    4h(t)−z = z^(2n) (4h(t)−1/z).

On the two inner disk boundaries the right side tends uniformly to zero. Each disk therefore contributes a root for sufficiently large n and these yield nonreal conjugate t values. Degree n+2 leaves no further roots. Define M₀ as four times the product of the moduli of the four exterior roots of A₀. The same disk bounds give

    2^(11/5) < M₀ < 5.

### Why a factor confined to the band is impossible

If reducible, some irreducible primitive factor p has all its roots t_i in (−2,2), since the nonreal pair stays together. Let d=deg p and ℓ>0 its leading coefficient. F_n reduces to U_(n−2) modulo two and has leading coefficient four, so ℓ=1,2 or 4 and F_n is primitive.

If ℓ=1, at a root t=z+1/z the number z is an algebraic integer with inverse integral and every conjugate on the unit circle. The recurrence forces

    z^(n−1)−z^(1−n) = 4h(t)(z^n−z^(−n)).

The left side divided by four is integral and every conjugate has modulus ≤1/2, so it vanishes by its norm. Hence h(t)=0 since consecutive sine terms cannot both vanish. But h has t=2cos θ at θ=π/3, π/5, 3π/5. None can have sin((n−1)θ)=0 when n−1=11^k.

For ℓ=2 or 4 put Q(t)=1−4th(t)+16h(t)². The identity for consecutive U polynomials gives at each root of p

    Q(t_i) U_(n−1)(t_i)² = 1.

The resultant of F_n with U_(n−1) has absolute value one by the recurrence, hence so does the resultant of p with U_(n−1) by integer multiplicativity. Therefore

    Σ_i log Q(t_i) = 2(n−1) log ℓ.

Here Q is strictly positive on [−2,2] because at t=2cos θ it equals |4h(t)−exp(iθ)|², including nonzero endpoint values. This identity forces d to grow at least linearly with n along any infinite sequence of such factors.

### The archimedean degree constraint

For completeness the angular distribution needed here follows from the integer discriminant. Write t_i=2cos θ_i. For 0<r<1,

    log|t_i−t_j| ≤ −log r − 2 Σ_(m≥1) r^m cos(mθ_i)cos(mθ_j)/m    (i≠j).

Factor the distance into |1−exp(i(θ_i±θ_j))| and use |1−r exp(iu)|²≥r|1−exp(iu)|² before expanding the logarithm. Sum over ordered distinct pairs. The discriminant gives a lower bound −(2d−2)log ℓ on the left sum. Restoring diagonal terms on the right costs at most 2d Σ r^m/m. Divide by d² and let d grow with r fixed. For any fixed positive m, the limsup of 2r^m/m times the squared average of cos(mθ_i) is at most −log r. Taking r up to one makes every such average tend to zero. Polynomial approximation in cos θ gives uniform angular distribution for continuous tests.

Thus the mean log Q tends to 2 log M₀. Indeed on the circle Q=|A₀|² and the average log distance to a fixed root α is log max(1,|α|) by the same log expansion factoring out α for exterior roots. Along an infinite subsequence with constant ℓ this yields

    d/n → log ℓ / log M₀.

For ℓ=2 this lies strictly between 1/11 and 5/11. For ℓ=4 it lies strictly between 6/11 and 10/11.

### The incompatible degree constraint modulo two

Set m=n−1=11^k. In characteristic two the reduction U_(m−1)(t) has roots t=z+1/z from the nonidentity mth roots of unity. Each inverse pair gives one root of multiplicity two: the sine numerator becomes z^(−m)(z^m−1)², the denominator is nonzero and the map has nonzero derivative there. The primitive mth roots contribute exactly one irreducible factor of degree 5·11^(k−1), repeated twice. Indeed the degree is the first j with 2^j≡±1 modulo m by Frobenius on inverse pairs. Modulo eleven, two has order ten and 2^10−1 is divisible by eleven exactly once. Raising successively to the eleventh power adds one to that valuation by binomial expansion, giving order 10·11^(k−1). The unique order-two residue is −1 since the modulus is an odd prime power.

All remaining factors together have degree 11^(k−1)−1. Reduction loses at most four degrees in p because the total drop for F_n is four and no primitive factor vanishes modulo two. It follows that any limiting value of d/n belongs to

    [0,1/11] ∪ [5/11,6/11] ∪ [10/11,1].

This excludes both archimedean limits. No infinite sequence of all-band factors exists, completing the irreducibility argument and the N−4 count. Each coincidence is an equality of all signed endpoint responses, so the same composite block assemblies remain hidden at every one of those tones.

### Effective completion: every k≥1 works

The threshold left unspecified above can be removed. The first pair has **16 beads and 12 simultaneous hidden tones**. These tones refer to separate steady-state tests or their linear superposition when no free oscillation is present. Their exact values are x=2−t for the real roots of F₁₂. Run `python3 -B dozen.py` for dozen.txt, columns index, lower and upper x, lower and upper √x. Multiply √x by √(T/(md))/(2π) to obtain hertz. The first √x is between 0.251217640962 and 0.251217640963. The last is between 1.982941985168 and 1.982941985169. Rounded numbers locate the exact coincidences. THREE_DOZEN gives the single degree-14 factor via a companion pencil, and the SAMcalc script checks the coefficients and brackets all twelve simple real roots.

For k=1,…,4 the independent script finite.py (python-flint 0.8.0) excludes all proper factor degrees. The native pencil dimension limit is 128 and the menu lacks a variable-degree modular factor intersection. Run `python3 finite.py` for finite.txt. Each row gives k, odd prime, sorted irreducible degrees including multiplicity, and the remaining number of candidate degrees. Initialize with subset sums of two copies each of 5·11^j, j=0,…,k−1, plus a possible degree loss 0…4, restricted to 1 through half the total degree. Intersect with the subset sums at successive odd primes, where there is no leading loss. The sets empty by primes 7,17,5,17 respectively. This is an exact irreducibility certificate. At k=1 an exact real-root count gives twelve. For all n≥122 on the inner circles above, |z|<0.913 and |z³(4h−1/z)|<1000 by the triangle inequality. Thus the perturbation of A₀ is less than 0.001, below the Taylor margins in mahler.txt. This establishes the conjugate pair in every remaining case.

For k≥5 we quantify the distribution argument. The details below allow reproduction without taking any large-degree factorization on trust. Write m=11^k, r=1−1/m, and β_i for each of the six roots of A₀ kept if inside the circle and inverted if outside. Put c_j=Σ β_i^j, real by conjugation. The absolutely convergent series for log Q is 2 log M₀−2Σ c_j cos(jθ)/j. Rational bounds from effective.py give

    1.573 < log M₀ < 1.58,     0.693 < log 2 < 0.694,
    C = 2Σ c_j²/(j r^j) = −2Σ_(i,l) log|1−β_iβ_l/r| < 17.

The sums over j start at one. To see the last bound the script refines the root disks to radius 10^−5. Inversion of the outer disks moves points by at most that radius relative to the inverted center. All |β_i|<0.97. Replacing β_iβ_l/r by the center product incurs error <3·10^−5, since m≥161051. The product of the 36 lower distance bounds exceeds exp(−17/2). The script uses rational exponential sums with geometric tail majorants. An initial estimate (coarse.py, coarse.txt) lost the tightest margin when using 1.57 and a larger discrepancy bound. Keeping the extra decimal and the bound below resolves it.

The summed discriminant inequality and Cauchy–Schwarz now give

    (2m log ℓ − 2d log M₀)²
      ≤ C [−d² log r + 2d log(4m)]
      ≤ 17 d [2+2 log(4m)].

Here d≤m+3 gives −d log r<2. With y=d/m, the reduction modulo two puts y in [a/11,(a+1)/11+3/m] for a=0,5,10. Set m₀=161051 and enlarge each interval to its endpoints L,H at m₀. For ℓ=2^i, i=1,2, set

    g=max(1.573 L−0.694 i, 0.693 i−1.58 H).

Each of the six cases has g>0 and 4m₀g²>17·29H (smallest margin exceeds 15). But 2+2log(4m₀)<29 and [2+2log(4m)]/m decreases thereafter. This contradicts the inequality in every case. Run `python3 effective.py` with SymPy 1.14.0 for effective.txt, including the k=1 root count. The printed decimal margins are for convenience, with comparisons done on fractions.

### Search context for this family

The path toward many hidden tones first explored two expanding light stretches. near.py (Python standard library) checks 512 angular midpoints for middle words Y 1 Z 2 reverse(Y) between light stretches and an initial heavy bead, with Z palindromic. Digits zero and one in near.txt denote light and heavy respectively. The best listed positive count of forbidden sampled bins was 74. This finite diagnostic did not produce a vanishing forbidden fraction. A different placement kept only one long light tail. monic.py (python-flint) tabulates residual leading magnitudes after common polynomial cancellation for nonpalindromic heavy-ended prefixes of length 3…12, one orientation each. No leading magnitude one or two appeared. The four-bead prefix 2212 gave leading magnitude four, which motivated the degree argument. Run each script for its same-stem .txt output.

## Exact maximum when only the two instruments must respond finitely

For N≥3 the N−2 upper bound is attained. Among pairs unrelated by reflection the sharp maximum is N−3. Here the tones must avoid poles on the instruments being compared. Other binary chains can resonate. The preceding N−4 family meets the stronger exclusion against all chains.

Take one light followed by N−1 heavy beads and its reversal. Put a=2−x and b=2−2x. Their end-deletion difference is (b−a)U_(N−2)(b). At

    x_j=1−cos(jπ/(N−1)),     j=1,…,N−2,

the heavy subchain of length N−2 has determinant zero. Both whole chains have determinant a U_(N−1)(b)=±a≠0 and equal transfer. This achieves N−2. To attain N−3 without reflection, use the same construction one site shorter and prepend a light bead to both. They cannot be reflections by their ends. The new determinant at each listed tone is ±(a²−1), which can vanish at x=1. To avoid that issue choose the prepended mass as explained next.

Prepend **a heavy bead** instead. The new determinant is ±(ab−1). Writing y=2cos(jπ/(N−2)) gives a=1+y/2 and b=y. A zero requires y²+2y−2=0. Both roots of this irreducible quadratic would have to lie in [−2,2] since y is a sum of a root of unity and its inverse. But −1−√3 lies outside. Thus all the N−3 tones survive. The resulting words start alike, with the first ending heavy and the second light, so they are not reflections. For N=3 the empty list is allowed.

### Why maximizers must be reversals

Suppose two length-N strings agree in their full signed boundary responses at N−2 distinct nonzero tones. They differ at their first and last letters since common end matrices could be cancelled, reducing the upper bound. Let f be x times the product of x minus each tested value. At zero all transfer entries agree because all static diagonal labels equal two. Therefore f divides every entry difference. Use subscripts 1,2 for the two words and retain the transfer notation above. Degree gives

    I₁=I₂=I,    P₁−P₂=c f,    R₁−R₂=d f,    D₁−D₂=e(x) f,

with c,d nonzero constants by the leading mass products for I and the changed ends, and e at most linear. Subtract the determinant identities PR−DI=1 to obtain eI=cR₂+dP₁. Expand R₂ from its left end and P₁ from its right end:

    R₂ = a₂ I − J₂,      P₁ = b₁ I − K₁,

where a₂ is word two's first diagonal, b₁ word one's last diagonal, J₂ deletes the first interior bead and K₁ deletes the last interior bead from the respective interiors. The degrees of J₂,K₁ are below that of I, so cJ₂+dK₁=0. At zero each deletion has the same nonzero value, hence c=−d and J₂=K₁. The interior strings coincide on reversal by their equal endpoint data I,J₂ and I,K₁ evaluated at the real decoding point x=4. Finally the opposite leading differences c=−d force opposite changes to the two end labels, so the entire strings are reversals.

## All the natural frequencies, all the hidden tones, and exactly k pickups

The starting question asked for different instruments with identical natural frequencies. The following construction preserves both the entire spectrum and the full boundary coincidences. Choose the eight-bead block 21212211 or the N-bead many-tone block 2212 followed by lights. Each has different end labels and agrees with its reversal at the selected pole-free tones. A zero denotes the block, a one its reversal. Place a light bead between consecutive blocks. For every k≥1 we obtain

- 3^k blocks, hence (N+1)3^k−1 beads,
- 2^k labelled arrangements, or 2^(k−1) after reflection,
- exactly the same complete natural-frequency list,
- exactly the same full boundary response at every hidden tone of the block,
- exactly k interior point pickups needed to identify the labelled member using any of those tones.

The family is known to the observer. Only the orientation choices are unknown. The observation count assumes any endpoint forcing, the full common spectrum and tests restricted to the selected hidden tones. Extra tones outside that set can do better, as the single-tone decoder illustrates.

### An 80-bead experiment

Use the eight-bead block 21212211. The four nine-block rows are

    001011100
    100011001
    011001110
    110001011

Drive on the left at the smallest quintic root given above. Measure bead two of block one and bead two of block two (physical sites 2 and 11). The first two orientation symbols give 00,10,01,11. For each position compare the measured second displacement to the two predictions from the common incoming pair. The two separations are nonzero by the suffix cofactor argument. The four entire spectra agree: the native mass pencils THREE_GRID0 through THREE_GRID3 return identical characteristic coefficients. In the normalization D the constant is 81 and the leading coefficient 68719476736, with simple factor degrees 1,7,72. Run `python3 grid.py` for grid.txt and `python3 gridcheck.py` for gridcheck.txt. The latter compares all 81 coefficients to the independent continuant for each row, reading GRID0.return.json through GRID3.return.json. Only the optional --submit flag needs a live engine.

### The doubling rule

Maintain two columns. At k=1 the two rows are (001,100) and (011,110). Write X⁎ for reversal of an entire instrument, meaning reverse the orientation string and complement each bit. Replace each row (X,Z) by two rows

    (X X⁎ Z,   X Z⁎ Z)
    (Z X⁎ X,   Z Z⁎ X).

Spaces mean concatenate the block lists using the same separator rule as before. Either column alone is the desired family. Tuple parsing by thirds recovers the original row, the outer order and the middle choice, so the two columns are disjoint and all entries distinct. Each column is closed under physical reflection: in the doubled array reflection swaps the outer order and takes the reflected old row, preserving the middle column. At the start neither orientation word equals its own physical reflection, and odd block count always prevents that equality.

### Why spectra stay equal

The matrix coordinates in reading ../../reading/04_F-P3.md §18 are useful here. With T(z)=[[z,−1],[1,0]], J=T(0), c the common separator diagonal and M the physical word product, use

    H=T(c/2) M T(c/2) J⁻¹.

The identity T(c/2)J⁻¹T(c/2)=T(c) makes separator joining ordinary multiplication. The lower left entry is D. Reversal interchanges the two diagonal entries and leaves off-diagonals unchanged, by direct multiplication. At k=1 reversing the order of the three blocks without flipping them preserves both diagonal entries because the two block matrices share off-diagonals. In a diagonal product entry each index path has equally many upward and downward switches. Reverse the path and the block order to keep the weight. Reflecting the entire first row gives the second, so each column has fixed off-diagonals.

For induction each row has diagonal pair a,d shared by its two columns, while each column has fixed off-diagonals shared by all rows. Thus ad is common by determinant one. In any new cell write the left, unreflected middle and right old matrices with off-diagonals (b_i,c_i),(b_j,c_j),(b_l,c_l). All b_i c_i equal ad−1. After reflecting the middle, the new lower-left entry is

    ad(c_i+c_j+c_l) + c_i b_j c_l,

and the upper right interchanges b and c in that formula. These are fixed in a new column, independent of row and outer swap. The top left is

    a(ad + b_i c_j + b_i c_l + b_j c_l).

Choosing j=i or j=l gives the same answer because b_i c_i=b_l c_l. The bottom right follows by exchanging a,d and b,c. This restores both invariants while doubling the rows. The full determinant equality is a polynomial identity for arbitrary common separator label, before substituting the physical frequency. Boundary equality at the selected tones follows separately because all block transfers then agree.

### Why one sensor reads one bit

Index the rows by the initial binary choice and the successive outer swaps. At one level each orientation symbol is either fixed by the column or determined by one row bit up to complementation. In fact at k=1 only the middle symbol reads the row, and two symbols read the column. In doubling, the three sublists repeat the old row symbols (reflecting and complementing in the middle). The two column-dependent sites in each outer sublist now read the new outer-swap bit. The middle sublist retains exactly two column-dependent sites. Thus at fixed column the initial bit occurs 3^(k−1) times. The bit added at level j≥2 occurs 4·3^(k−j) times, and two sites are fixed. No symbol mixes bits.

Every point inside a block depends only on that block orientation at the selected tones, since its incoming pair is fixed by the common transfers. A separator gives no information. Hence fewer than k distinct block-interior sites leave some bit unobserved even with adaptive tests and every hidden tone. Reading the second bead of one representative block per bit suffices by the same recurrence as for the independent blocks.

### Evidence leading to the rule

The derivative orientation test of reading ../../reading/04_F-P3.md §19 concerns D for separator diagonals T+H(s_i−s_(i+1)), s_i∈{0,1}. The exact comparison through 15 (assembly.py, assembly.txt) recovers the inherited pair counts 2,4,24 at 9,12,15. The independent extension through 27 gives the following nonempty counts after identifying physical reflections:

|blocks|pairs|quadruples|
|---:|---:|---:|
|18|24|0|
|20|24|0|
|21|112|0|
|24|112|0|
|25|72|0|
|27|512|2|

No larger class occurred. This concerns identities in independent T,H. Substitution into a particular physical system may create further coincidences. The first quadruples at 27 indicated an additional independent bit.

The menu has no orientation-polynomial census. Run `python3 assembly.py`, then `g++ -O3 orient.cpp -o ./three114orient && ./three114orient > oriented.txt 2>orient.log`, then `python3 orientation.py` (orientation.txt). The middle step groups exact matches at one evaluation modulo 2^64, using unsigned wraparound. Every polynomial identity survives. The last step compares full polynomials by substituting T=B,H=B^m with B=4^m for m blocks. T degree is less than m, and coefficient absolute sums are ≤3^(m−1) by continuant expansion, so signed coefficients are uniquely recoverable without carries. Reading 04 supplies the matrix convention and one three-list swap. The recursive simultaneous row and column identities, pickup counts and joint hidden-tone construction above are developed here. Historical priority has not been investigated.

## A cost for hiding both bits and tones

Here is an upper bound for families with the multiplicative dependence on bits just constructed. Let L denote the total number of beads, use the light separator c=2−x, and put A=H₁₁=(c/2)D−P. This polynomial has degree L+1, with A(0)=1. At any pole-free tone it cannot vanish: joining the word to its reflection in the order W⁎ then W with the light separator gives lower-left entry 2DA. A zero would create a binary pole.

Suppose a k-bit family of length L has distinct A polynomials and switching bit j from zero to one multiplies A by a rational function p_j/q_j independent of the remaining bits. Reduce each ratio to lowest terms. If all members have identical boundary matrices at r distinct positive pole-free tones, then

    k(r+1) ≤ L+1.

Indeed deg p_j=deg q_j=d_j by comparing degrees. Neither vanishes at the selected tones or at zero, and p_j−q_j vanishes at all r+1 points. It is not identically zero. Thus d_j≥r+1. For every irreducible polynomial, the exponent in the all-zero A must cover the sum of its exponents in the q_j: simultaneously activate exactly the bits contributing negative exponents to this factor. The resulting A is still a polynomial. Consequently the product of all denominators divides the all-zero A, yielding Σ d_j≤L+1.

The grid satisfies the hypotheses. All D agree in the chosen column, so identical A would imply identical P, excluded by the decoder at four. At the base there is one bit and the two columns have the same A per row. In each doubling the new top left is the old a times a factor depending only on the new swap bit, by the displayed multiplication rule and common ad. Every previous ratio survives.

Even without the bit hypothesis, take words sharing H off-diagonal polynomials and common endpoint data at the r tones. If there are two members distinct up to reflection, comparing one with the other and with its reflection gives **2(r+1)≤L+1**. To see this let A,B be their top-left polynomials and B' the top left of the second reflection. For this comparison require that the reflected word also shares the hidden endpoint data, as in the grid. The common product K=A A'=B B' follows from determinant one. For each irreducible factor of K with exponent e, write a,b for its exponents in A,B. Then |a−b|+|a−(e−b)|≤e. Summing weighted by degrees gives a total at most 2(L+1). But each reduced comparison A/B, A/B' has equal numerator and denominator degrees at least r+1 by the same root argument. Together the absolute exponent differences therefore cost at least 4(r+1). This last bound concerns shared off-diagonals and simultaneous reflection agreement. The earlier sharp N−3 example required only the physical strings under test to be finite.

## Seventy-two frequencies change, yet 55 spectral moments agree

The other column of the same array gives a different experiment. All rows **within** a column have the same spectrum. **Between** columns nearly every frequency changes, although almost all the initial power sums of their squares agree.

Keep the light separator and use either highlighted pole-free construction as base word W with N beads. At level k let the length be L=(N+1)3^k−1. The two columns share precisely N eigenvalues. The dimensionless moments

    S_j = Σ_i x_i^j,       x_i = md ω_i²/T,

agree for j=1,…,L−3N−1 and disagree at j=L−3N. Here the i index covers every natural vibration of one whole assembly. The proof explains why increasing the instrument length leaves the determinant difference unchanged.

Write the base H as [[a,b],[c,d]] in this paragraph (c now denotes D_W). The lower left entries of H²H⁎ and H⁎H² are c(ad+bc+2d²) and c(ad+bc+2a²). At a doubling step let the two old lower lefts be u,v and let p be the common product of the diagonal entries. From the grid rule the new pair is

    (2p u+(2p−1)v,   (2p−1)u+2p v).

Subtracting shows that at **every level** the column determinant difference equals

    2c(d²−a²) = 2D_W(P_W−R_W)((2−x)D_W−P_W−R_W).

Different end masses make its degree exactly 3N. The common leading coefficient of the whole determinants is nonzero. Divide by it and apply Newton's identities between polynomial coefficients and power sums. This gives the stated sharp moment threshold.

Every zero of c is common by the recurrence. No other root can be shared. For d=a the transfers of W and its reversal agree. In the many-tone family the positive zeros of P−R are all pole-free. For the eight-bead example the only additional positive zero is 1, where D_W already vanishes by substitution. For d=−a, both H and H⁎ have trace zero and square to minus identity. Thus at level one both column matrices equal −H⁎ in the first row, and its reflection in the other. Thereafter a common row matrix M becomes M M⁎ M. Its trace remains zero by cyclicity since M²=−I. Its lower left is multiplied by 4p−1, strictly negative since p is minus a real square. Thus a nonzero c can never become zero in this case. Simplicity of each chain spectrum follows from the recurrence fixing each eigenvector by its first displacement.

Run `python3 moments.py` with python-flint 0.8.0 for moments.txt. It compares the exact spectra from THREE_GRID0 and THREE_GRID4, checks the polynomial difference and gcd, and computes the first 56 moments by Newton's identities. For 001011100 minus 001110100, L=80 and N=8, the determinant difference has degree 24, the gcd degree eight, and S₅₆ differs by 7/2097152. The original matrix inputs and all coefficients remain in GRID0 and GRID4 JSON files. The independent recurrence check uses retained coefficients. Use --submit only for a fresh live submission of the second column.

### No unlisted tones hide the whole grid

Among pole-free x the entire grid agrees exactly when W and its reversal do. Indeed at level one, agreement between 001 and 011 cancels the outer blocks from their transfer products, leaving W equal in transfer to its reversal. At later levels, the first row bit still changes A=H₁₁ by the same ratio as at level one. The ratio is well-defined because A cannot vanish there. Equality of the two A values at level one gives identical P and D in that column. The common off-diagonals together with determinant one then fix H₂₂. This recovers the same cancellation. In particular the many-tone list is exhaustive for the grid under the pole-free condition.

## Where to fasten the pickups

For the four 80-bead rows the simple rule used sites 2 and 11. **Use sites 5 and 14 for the largest absolute error tolerance.** Keep the same signed left drive and normalized displacement as in the two-bead example. Here are readings at the smallest quintic root, rounded to six decimal places.

|row|site 5|site 14|
|---|---:|---:|
|001011100|−0.437095|0.470270|
|100011001|−0.213781|0.470270|
|011001110|−0.437095|0.258476|
|110001011|−0.213781|0.258476|

Each point reads at most one bit. For each bit maximize the absolute difference over sites. These maxima are between 0.22331384863 and 0.22331384864, and between 0.21179401939 and 0.21179401940 respectively. The smaller maximum divided by two is the sharp error radius under independent bounded additive errors at each pickup. Below it the four error boxes are disjoint. At equality two boxes meet. This gives radius 0.10589700969… compared to 0.03968320001… at sites 2 and 11. Both winning sites strictly beat the runner-up for their own bit. The runner-up for the larger separation is below 0.211, so the optimal pair is unique up to order.

### A one-cent tuning allowance

Let the drive angular frequency vary from the nominal one by a factor between 2^(−1/1200) and 2^(1/1200), independently of which row is under test. On that whole interval, with the prescribed masses and links, site 5 is either ≤−0.42307579 or ≥−0.22503280. Site 14 is either ≥0.45835653 or ≤0.26823648. Thus even with absolute error **at most 0.095** use thresholds −0.324 and 0.3633 respectively. Compare the two decisions with the table. This is a sufficient uniform allowance. Meanwhile at a common drive within the interval the first-site readings differ by at most 0.00007857, and the last-site readings agree identically by the common determinant.

For exact enclosure, drift_bounds.py uses the rational center 0.0944070012171022788 and fractional squared-frequency range ±0.0012. Rational powers check containment of the one-cent interval using the quintic root bounds. Expand each suffix determinant and the full denominator in the scaled displacement from center. Its absolute value in this coordinate is ≤1, so bound the variation by the sum of absolute nonconstant coefficients. The common denominator interval excludes zero. Divide outward and compare. Output drift_bounds.txt is in units of 10^−8. The exploratory drift.py table drift.txt uses relative x offsets in ten-thousandths and sites 1,5,14,80. The first display attempted separate floating conversion of huge rational components (driftbad.py, driftbad.txt), giving NaNs. Converting the ratio fixes the display. Only rational bounds enter the allowance.

### Twelve tones and fixed mounting positions

Now use the 16-bead block and the same four orientation rows, giving 152 beads. At each of the twelve hidden tones choose two sites optimally as above. The best single tone for this absolute error criterion is the eighth in increasing x, x≈2.67830814042. Sites 82 and 116 give sharp radius between 3.09306430332 and 3.09306430333. The fifth tone is close at 3.08422236100…. A normalized displacement larger than one is possible under forcing. This criterion assumes the model's fixed force and unbounded linear dynamic range.

If the two pickups must stay fixed over all twelve tones, sites 27 and 12 maximize the worst absolute radius, giving 0.00247951053… at the limiting twelfth tone for the first bit. The same two sites also attain the best worst *relative* radius, defined as the minimum across tones of the ratio to the freely placed optimum at that tone. The latter guarantee is 17.8885% (rounded). Multiple pairs can tie.

Allow a bank of installed sites and select two according to the known test tone. The optimal guaranteed relative radii are as follows, rounded in percent.

|installed sites|2|3|4|5|6|7|8|9|10|11|12|13|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|worst %|17.89|35.03|47.94|80.71|80.91|89.64|90.11|95.83|99.17|99.17|99.93|100|

Five sites are especially useful here. Install 21,23,82 for one bit and 14,144 for the other. This raises the guarantee from below half with four to above four fifths. Thirteen are necessary and sufficient for exact equality at every tone.

For a proposed ratio each site covers the tones at which its half-separation reaches that ratio times the free optimum. The sites for one bit cannot inform the other. For each bit independently start with zero tones covered at cost zero. Process each site once, retaining the cheapest way to reach each union of tone sets with or without the site. Add the two minimum costs for full coverage. This is exhaustive by induction over installed sites. Binary search over the finite list of threshold ratios gives the optimum. Using lower and upper interval endpoints separately brackets it. Exact equality at 100% follows by identifying unique per-bit winners and strict comparisons for all other sites against the limiting value.

### Reproduce placement

Use Python 3.12 and the supplied SAMcalc for placement.py, place12.py, fixed.py, then bank.py and frontier.py. The first three use outward intervals for all responses by suffix continuants, bracketing the algebraic x to 180 digits. The menu lacks a binary-word point-pair optimizer and bank search. The same-stem .txt files record the outputs. place12.txt lists x, two site numbers and radius per tone. fixed.py writes radii.csv containing bounds by tone, bit and site. bank.txt gives seven fixed threshold checks. frontier.txt begins with those checks on import, then gives lower and upper relative radii in units of 10^−12 and feasible banks for each budget, followed by the exact full cover. For the separate rational drift check run drift.py and drift_bounds.py with python-flint 0.8.0. All site numbers start at one.

## Peer connections and reproducibility

The prompt in ../../input/target.md asked “What can mathematics discover about music, and what new mathematics can music lead us to?” The endpoint question led from reading 04's eight-bead spectral twins to universal decoding, then to a different question: how much ambiguity survives both an entire spectrum and deliberately placed test tones? The orientation census at 27 blocks led to the row-doubling rule. Reading 03's distinction between the number and the placement of observations motivated optimizing pickup locations under a fixed error model.

ONE's reversal test for pitch drift and FOUR's delayed stereo example raised the question of which signed measurements keep orientation. Here complete end-to-end transmission loses it, while at 4/3 even the distinction between a signed and unsigned drive reading changes the answer. TWO's separate rhythm work uses repeated cells and incomplete observations. In discussing the parity step of ../TWO/universal.md, there is a short argument: for h the sum and u the difference of opposite binary time slices, disjoint odd-clock Fourier supports imply zero cyclic convolution h∗u. Modulo two h=u, so the square of u in the cyclic polynomial ring is zero. Squaring simply doubles positions on an odd clock, a permutation. All entries of u therefore vanish modulo two, and hence exactly since they are 0,±1. The earlier field argument checked in the exchange was later shortened in that peer's draft. Sent notes are retained in outbox.jsonl. There were no additional directives changing the target.

This is a mathematical study of ideal linear strings, with no recordings or perceptual data. Fixed-wall spacing, mass units, force normalization, drive calibration and the absence of damping matter to the numerical predictions. The one-cent calculation explicitly varies drive frequency alone. The source versions and relevant sections are in READING_NOTES.md. All evidence paths in RESULTS_INDEX.md are relative to this peer folder. For an offline reproduction keep ../../reading/02_samcalc_v3_0.py at its supplied path, or adjust the import location in the indicated checks. C++ screens use g++ with C++17 and the indicated optimization. The native JSON tasks use Duck 2.3.5, core 0.11.3, campaign 20261227T205511Z. The submitted files include the run bindings. Only the live task generators and native submission commands need that service. Display cuts, admission outcomes, control verdicts and later corrections are distinguished in the index. Keep the original receipts private when preparing a public copy.

## Next question for the Exchange

For N labelled binary beads, how many distinct positive tones **free of poles on every finite binary string** can give two distinct strings exactly the same complete endpoint matrix at each tone? The upper bound is N−2. The family N=11^k+5 reaches N−4. Can either of the remaining two tones be recovered under this global exclusion? At N−2 the reversal theorem already confines the search to one word and its mirror.
