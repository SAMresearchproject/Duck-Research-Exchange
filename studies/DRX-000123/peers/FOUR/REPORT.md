# FOUR · Reading a hidden record from its miss probabilities

**Exactly s aggregate measurements suffice to recover the private affinities of s public displays with known probabilities.** This reverses the forward calculation in *SAM Beneath the Floor Above the Ice*, 20261213 rev6, p.20 §6.5. There the receiver chooses a balanced experiment to detect that a private record exists. To learn **which displays carry how much information**, sometimes the right input is deliberately unbalanced. If the s public probabilities are distinct, use a single zero among ones at lengths 2 through s+1. If they are equal, use balanced inputs at lengths 2,4,…,2s. Both counts of s readings are optimal, even allowing adaptive choices.

A second result identifies two changes of scale in the best resonant pulse as admission approaches certainty (FOUR-014–015). In a separate cyclic history model, one scan at offsets 1/19, 2/19, 7/19 distinguishes all nonconstant histories on a resolving three-site layout, including an example where every pair fails (FOUR-008–009). Each calculation studies the same practical question. What information can a receiver recover once it has discarded individual directions or outcomes?

Three further results help decide what to measure.

* If the public probabilities are unknown and there are three displays, six exact readings suffice and five cannot work when the length cap is between 6 and 20, even adaptively (FOUR-026). If only miss bits are counted, repeated public probabilities slow estimation by a sharp power (FOUR-034).
* If the unknown phase drifts as a degree-d polynomial, histories must agree in their first d+1 time moments. FOUR-028 gives the cost at every affinity scale. Keeping just the parity of every SAM switch can reduce exponentially many interfering histories to at most eight. FOUR-030–032 determine when six, rather than a power of two, survive.
* The cyclic variance result includes an executable Lean proof of recovery (FOUR-035) and a separate finite lower certificate (FOUR-008). Four marks leave a small list of candidate instruments (FOUR-037).

All result numbers here carry the prefix DRX-000123 FOUR. Evidence paths are relative to the FOUR peer folder. Direct SAMcalc 4.1.0 library calls follow ../../reading/01_FIELD.md and the installed menu in menu.txt. They return values directly without task keys or controller control_outcome fields.

### Relation to the five papers

*SAM Volume I*, second draft, PDF p.5, separates an accumulated road contribution from a recorded distance. *Space Accumulation*, 20261215 rev5, PDF p.1, supplies a particularly sharp example of the inverse problem. Matched waiting and forwarding can leave its R1 prediction unchanged despite additional receipts. The question here is which additional measurements break an analogous ambiguity for the two labels of *Beneath* §6.5. In the answer below, splitting a transparent display really is invisible to all aggregate types, while splitting positive defect mass can become visible at higher order. The explicit switch from *Fifteen* and *Native Arithmetic Foundations* later changes which histories can interfere. These connections concern what a receiver retains. They import no cosmological parameter or fit into the label experiment.

### The instrument and the data

Use the common public law, two preserved labels, stable unknown phases per label and display, fresh parallel uses and zero false alarms of p.20. DRX-000095 reading/text/07_Hidden_Records_20261216.pdf.txt, especially §§4–6 and Lemmas 6–8, supplies the type experiment underlying the balanced optimum. For r uses and t zeros prepare the uniform superposition over those label orders, projecting onto the compulsory acceptance lines by display and type. Measure only total miss probability M(r,t), ignoring the display string after the test. Here a reading means an exact scalar probability. It may take repeated physical trials to estimate it. Counts of readings do not include that sampling cost.

For public outcome b, q_b>0 with Σq_b=1, let A_b=Σ_x √(p₀,b(x)p₁,b(x)) be the private affinity. The recovered object is A_b in [0,1], up to permutations among equal q. Different private laws with identical affinities remain indistinguishable in this experiment. Every affinity in that interval is feasible using conditional laws (1,0) and (A²,1−A²). Denote d_b=q_b²(1−A_b²). A display with d=0 is called transparent here. A no-private-record alternative predicts M=1 for every type. For the two-use balanced experiment 1−M=Σd_b/2, so any positive defect is visible already. The longer panel resolves its distribution. The calculations assume the specified phase stability and access to the type preparations. They make no empirical estimate of an actual device.

## FOUR-016 · Exact moment coordinates

For w=1+z and display b define

    F_b(T,z)=Σ_n (q_b T)^n/n! Σ_{k=0}^n z^k Σ_j binom(k,j)binom(n−k,j)A_b^(2j).
    P(T,z)=Σ_r T^r/r! Σ_t binom(r,t) M(r,t) z^t = ∏_b F_b(T,z).

The product is the multinomial average in §6.5 before extracting the chosen type. The ordinary generating function for the inner polynomial is 1/(1−w v+(1−A_b²)zv²), by summing each binomial series. Its two-step recurrence gives F_b″=q_b w F_b′−d_b z F_b, with F_b(0)=1 and F_b′(0)=q_b w. Thus

    H_b=q_b w−F_b′/F_b,     H_b′=d_b z−q_b w H_b+H_b²,     H_b(0)=0.
    w−P′/P=Σ_b H_b.

Write H_b as the sum of c(l,m)(d_b z)^l(−q_b w)^m T^(2l+m−1) over l≥1,m≥0. Every coefficient is strictly positive. Multiplication by 2l+m−1 gives the sum of the (1,0) indicator, c(l,m−1) and the convolution over ordered splits into two admissible pairs. Start at c(1,0)=1, build l by convolution, then m by the linear term. At fixed r=2l+m, z^l w^m has lowest power l with coefficient one. This triangular basis gives an exact equivalence between the full panel through R and

    S(l,m)=Σ_b d_b^l q_b^m,      2l+m≤R, l≥1.

One can also work directly with log P, where this term has coefficient (−1)^(m+1)c(l,m)/r. For t=1 a direct counting check is

    r M(r,1)=r Σ_b q_b A_b² + Σ_b (1−A_b²)(1−(1−q_b)^r).

Indeed a group of size n>0 contributes 1+(n−1)A_b². Second differences are exponential sums in 1−q_b. Repeated q values merge in this first layer.

### Alternative derivation via intervals

There is a geometric reading of the same group series. Remove exp(q_b w T) and sum over l disjoint unordered intervals inside [0,1], giving each interval of length h the weight −d_b z T² exp(−q_b w T h), integrated over its two endpoints. For total occupied length H the free gaps contribute (1−H)^l/l! and the l lengths H^(l−1)/(l−1)!. Expand exp(q_b w T(1−H)) after restoring the removed factor. The beta integral gives exactly binom(m+l,l)/(m+2l)! times (q_b w T)^m(−d_b z T²)^l. This is the original recurrence expansion. The differential proof above establishes strict signs directly.

## FOUR-017 · Known public law, optimal number of readings

Group equal q into distinct values q_i of multiplicities n_i. Write k_l for the number of groups with n_i≥l. For l=1,…,max n_i take

    t=l zeros,  r=2l,…,2l+k_l−1.

This is Σk_l=s readings. At step l all lower powers of d have been recovered per group, hence all their q-weighted moments are available at any length. For increasing m at level l, subtract the already determined contribution to [T^(2l+m) z^l]P. In the exponential of log P no larger l term enters and the new moment enters linearly with the nonzero coefficient above. This gives S(l,m) for m<k_l. Groups with n_i<l are already known by Newton identities, so subtract them. A square Vandermonde in the k_l distinct active q_i gives each remaining power sum Σ_{b in i} d_b^l. Newton identities yield the monic defect polynomial of every group. Roots determine affinities. Preprocessing can retain all inverses. This exact argument does not budget numerical conditioning when public probabilities are close.

Fewer than s scalar readings cannot always suffice. Fix the q_i and work on an open set of s independent interior defects strictly ordered inside each group. Each fixed type response is a polynomial. On any positive-dimensional smooth patch of consistent inputs the next deterministic choice is fixed by past answers. If the response varies, choose a regular point with nonzero tangential derivative and restrict to its local level set, losing one dimension. If constant, lose none. Keep connected patches at each step. After fewer than s readings some patch still has positive dimension. This also covers adaptive exact type queries with guaranteed recovery. The cost fixes the known q and permits arbitrary computation between readings.

## FOUR-018 · Sharp longest experiment by multiplicity profile

For a fixed list of multiplicities, the least possible worst-case maximum number of parallel uses in one reading, over all public probabilities realizing that list, is

    R* = max_l (2l+k_l−1).

The preceding panel attains it. For necessity fix a maximizing l and k=k_l. Choose the k active q_i as affinely rescaled roots of the Chebyshev polynomial T_k inside a positive interval. Assign other groups distinct positive values outside, and normalize all probabilities by their multiplicity-weighted sum. Put P₀(x)=∏(x−q_i) over active groups and h_i=1/P₀′(q_i). Lagrange interpolation gives Σ h_i g(q_i)=0 through degree k−2. Moreover h_i² equals a polynomial of degree at most two at these nodes. Indeed T_k(cos θ)=cos(kθ) gives T_k′(cos θ)=k sin(kθ)/sin θ at the roots up to the displayed sign, so the inverse square is proportional to 1−cos²θ.

In each active group reserve l defects. Pick the same monic polynomial of degree l with simple roots strictly between zero and min q_i². Change its constant term by +εh_i in one instrument and −εh_i in another. Small ε>0 preserves admissible simple real roots by continuity. Keep other defects fixed. The power sum of order j is polynomial in the shifted constant with degree at most floor(j/l) by Newton recursion. The difference is a linear combination of h_i^v for odd v≤j/l with common coefficients. In S(j,m) this is a sum of h_i times a polynomial of degree at most m+v−1≤m+2(j−l)≤k−2 whenever 2j+m<R*. Lower j<l terms vanish outright. All shorter panels coincide by FOUR-016, despite different spectra. For k=1 no j≥l is needed for this argument. Thus even unlimited shorter readings cannot beat the stated maximum.

## FOUR-019 · Unknown public law

If at most s displays are present and the aggregate panel alone is available, all readings through 2s recover every positive-defect pair (q,d) and the remaining transparent mass. Transparent subdivisions cannot be seen because their product contributes only exp(Σq wT). Use S(l,0) through l=s to obtain the multiset of defects padded with zeros. Now group equal positive d, recovering powers of q instead. At power m≥1 only groups of multiplicity at least m remain. If there are k of them, l=1,…,k supplies an invertible shifted Vandermonde in positive d after subtracting completed groups. For m≥2, m+2k≤m+2 floor(s/m)≤2s. At m=1 the only shortage occurs with s distinct positive d, when Σq=1 supplies l=0. The equal-q example of FOUR-018 makes 2s sharp. This is a longest-experiment statement with all shorter types available.

### Exact demonstration

Run PYTHONPATH=$PROJECT/samcalc41/SAMcalc python3 -B tomography.py. The installed SAMcalc 4.1.0 exact _inverse routine returns the Vandermonde inverses in tomography.log. There is no installed type-panel or bivariate log-series operation in the supplied menu. The script forms the direct multinomial product independently of its formal log inverse. The known public probabilities 1/10,1/5,3/10 have multiplicities 3,2,1. From six aggregate misses, 231/250, 6457/7500, 4041/5000, 282217/375000, 1667263/2500000 and 175209629/312500000 in panel order, the recovered defects are

| q | d multiset |
|---|---|
|1/10|0, 1/500, 1/250|
|1/5|3/125, 4/125|
|3/10|9/100|

The returned monic coefficients agree exactly with independently multiplied factors, including transparent and disjoint labels. Five distinct probabilities and five equal ones also pass. This is a library run with no controller keys or control_outcome.

## FOUR-021 · Almost sharp adaptive count without the public law

There is a separate tradeoff if lengths are unrestricted. For at most s displays with unknown law, **2s−1 scalar type readings are necessary and 2s suffice** for the visible spectrum of FOUR-019. This is an existence bound with exact real answers, arbitrary computation, guaranteed recovery and deterministic adaptive choices. It gives no short-length guarantee. The lower bound uses the regular-point argument of FOUR-017 on distinct positive q and d with Σq=1, an open set of dimension 2s−1 after sorting the q.

The key to the upper bound is **one type separates any finite list of distinct spectra**. In the EGF of FOUR-016 solve each group's second-order equation by its characteristic roots

    λ_b±(z) = (q_b(1+z) ± sqrt(q_b²(1+z)²−4d_b z))/2.

At z=0 these are q_b and 0. The two prefactors are λ_b+/(λ_b+−λ_b−) and −λ_b−/(λ_b+−λ_b−). A transparent group has no minus term. The product is a sum of c(z)exp(Tλ(z)), with rates sums of selected roots. Group terms by a=λ(0). For a fixed pair of different spectra the EGF difference is nonzero at some [T^r z^t], r>t by FOUR-019. Terms with a=0 have T degree at most t there, so a positive a contributes. For 0<a<1 the slope λ′(0)>0: a minus choice contributes d/q>0, a plus choice contributes q−d/q≥0.

For such an a, strip out exp(aT). In the resulting nonzero difference choose a nonzero coefficient [T^j z^(j+l)] with l≥0. At fixed l, multiplying by j! gives

    Σ [z^l] c(z) ((λ(z)−a)/z)^j.

This is a finite sum of positive bases λ′(0) to the power j times polynomials in j of degree ≤l, by binomial expansion. A nonzero sequence of this form is eventually nonzero by its largest surviving base and leading polynomial. Thus for all large t the polynomial multiplying exp(aT) in [z^t] is nonzero. The same argument applies at a=1 unless all displays of one device have A=0. That device's all-plus term is exp(T)/(1−z)^s' where s' is its actual number of positive-probability displays. If only one device is of this kind, the other's positive slope gives a nonzero degree-t term for t>0. If both are, differing counts are visible at every positive t and equal counts cancel at this rate.

For all sufficiently large fixed t, the coefficient after extraction of z^t is therefore a sum of polynomials in T times exponentials with a nonzero positive-rate term. Multiplying the T^r coefficient by r! again gives an eventually nonzero exponential polynomial in r. Take a common large t then a common large r for every pair in the finite list.

Now embed the candidates in complex affine space with coordinates q,d, padding zeros and eliminating one q via normalization. All type responses are polynomials by FOUR-016. Take the Zariski closure of the feasible real set. It has finitely many irreducible components. On each component containing at least two feasible spectra choose a pair of witnesses. A single type separates all selected pairs by the previous paragraph. Intersect with the observed polynomial level. On each selected component this cuts dimension by at least one, since the level is a proper closed subset. Components already representing at most one feasible spectrum can be held aside as finitely many candidates. Repeat on the remaining feasible sets. The standard finite-decomposition and strict dimension-drop facts used here follow from Noetherianity of polynomial rings and the chain definition of dimension. After at most 2s−1 cuts only finitely many feasible spectra remain. One more type separates them.

A tentative direct count based on one-zero exponential fitting overlooked that repeated public probabilities have unknown multiplicities. The dimension argument avoids that step.

## FOUR-022 · Three fixed readings for two unknown displays

The lower count is attained at s=2 by (r,t)=(2,1),(5,1),(4,2). Write q₁,₂=1/2±x with x≥0, S=d₁+d₂, v=d₁−d₂, X=x², Y=xv. Allow one zero-mass display for padding. If S=0 the visible spectrum is empty. Otherwise S=2(1−M(2,1)). The measured values determine

    U = 3(1−M(4,2))−17S/4+S² = SX−3Y+v²/2,
    V = 5(1−M(5,1))−49S/8 = 7SX/2−(23/4+X)Y.

These follow by expanding FOUR-016. At fixed V on 0<X≤1/4 set Y=(7SX/2−V)/(23/4+X). Between feasible endpoints |Y|≤S/2 by monotonicity of this fractional linear map. Thus S/2≤Y′≤16S/23. The inferred U(X)=SX−3Y+Y²/(2X) has derivative at most S−3Y′+(Y′)²/2<0 by completing a square and S≤1. At X=0 necessarily V=0 and U≥0, while positive X with V=0 gives U<0 by the same derivative bound from the limiting value zero. Thus X is unique and v follows (up to exchange if X=0). This attains the scalar lower bound at the cost of length five. FOUR-019 instead permits maximum length four.

The exact two-display grid in twin.py and twin.log checked 216 inputs representing 166 visible spectra. The original balanced normalization failed this direct calculation (twin_first.log). The correct factor is 3 above, since the [z²] linear term from z(1+z)² contributes twice and 4!/binom(4,2)=4. Artificial zero padding was then omitted from the direct conditional calculation to avoid 0/0 (twin_second.log).

### FOUR-023 · Both optima simultaneously for two displays

The additional length can be removed. Use the following three observed numbers

    A₀=3(1−M(3,1))=5S/2−Y,
    B₀=4(1−M(4,1))=17S/4+SX−3Y,
    C₀=3(1−M(4,2))=B₀−S²+v²/2.

If A₀=0 then S=0 by |Y|≤S/2. Otherwise, for each candidate S>0 the first equation fixes Y, the second fixes X=13/4+(B₀−3A₀)/S, and the third fixes W=v²=2(C₀−B₀+S²). The necessary conditions 0≤X≤1/4 and W≥0 specify an interval. At any root of J=Y²−XW in it,

    J′=5Y−(13/4−X)W/S−4XS.

This is strictly negative unless X=W=0, by AM–GM since 2√12>5. Hence there is at most one root if the exception does not occur. In the exception call the root S₀. Direct substitution gives J=(S−S₀)²(25/4−(13/2)(S+S₀)/S), which excludes any other positive root. This recovers the spectrum as before. Thus **three readings and maximum length four are simultaneously sharp** by FOUR-019 and FOUR-021.

## FOUR-024 · Why the five-reading extension fails

At s=3 **no fixed five-type panel through length 20 suffices**. This includes the tempting extension using all nontrivial types at lengths 5 and 6. The proof uses a finite exact derivative test and a local obstruction at three identical displays. Length 20 is the checked horizon.

Normalize at q_i=1/3, d_i=4/81, an interior point. For each symmetric response R form a four-coordinate row

    (∂d₁, ∂q₁²−∂q₁∂q₂, ∂q₁∂d₁−∂q₁∂d₂, ∂d₁²−∂d₁∂d₂)R.

Here derivatives use the polynomial extension before normalizing the sum of q. hess.py evaluates at integer coordinates 3,4. Weighted homogeneity under q→9q, d→81d gives invertible row and column scalings. It differentiates the product in FOUR-016 by replacing a single group factor with its derivative or two distinct factors by first derivatives. jac.py provides exact convolution and fraction-free determinants, panels.py converts the z^l w^(r−2l) basis into type coefficients. Constants at l=0 are functions only of Σq so give zero rows under these operators. Complementary types coincide.

In hess.log all triples among the 100 types through length 20 have independent rows. The program computes their primitive normal vectors by signed minors. Among 160,732 distinct hyperplanes only the one-zero plane contains five or more rows. Thus five distinct readings either only see the one-zero information (which merges equal q), or their rows span four dimensions.

In the latter case take a linear combination with row (0,1,0,1). Its gradient on the simplex vanishes. On centered variations of both q and d its Hessian is the identity by symmetry. Uniform defect changes have no mixed Hessian with centered variations by permutation symmetry. Add a sufficiently large positive multiple of the square of a response increment with nonzero first coordinate. This makes the Hessian positive definite also along the uniform defect direction. Thus a scalar function of the five outputs with nonzero output gradient has a strict local minimum.

Unordered triples near this point are an open five-dimensional manifold: take the three complex roots q_i+i d_i to their monic polynomial coefficients with real part of the first coefficient fixed to −1. The inverse multiset is continuous even at repeated roots. All roots in a small neighborhood satisfy the strict physical inequalities. An injective continuous response would have open image by invariance of domain. An output function with nonzero gradient cannot have a local minimum on such an image. Repeated readings already fail the dimension bound. This establishes the obstruction.

An independent route focused on length six. panels.py and witness.json found opposite Jacobian signs for 125 of 126 five-type choices over the 9 types through length six. The all-one-zero choice collapses equal q. jac.log also records sign flips in the final two lengths for s=3,4,5. The Hessian method above supplies the uniform finite exclusion.

**Six adaptive readings suffice for three displays through length six.** Take the one-zero readings at 2,3,4. They give moments of orders 0,1,2 of the positive atomic measure Σd_i δ_{q_i}. If empty stop. If variance zero, its only visible q is known. Two more types (4,2),(6,3) complete the defect powers there. Otherwise take (5,1),(6,1), yielding moments through four. The 3-by-3 Hankel matrix has rank two or three by Vandermonde. At rank three the monic cubic has known quadratic coefficient −1 by normalization, and integrating it against 1 and q fixes its two other coefficients by positive variance. Solve for defect weights at its roots. At rank two, integrate the monic quadratic against 1 and q instead. The missing public mass 1−q₁−q₂ can repeat at most one of the recovered q. Only there could the defect sum split, settled by (4,2) giving S(2,0). The union of the adaptive branches gives seven fixed readings. Whether six fixed types suffice is open here.

## FOUR-025 · Sharp error amplification and a direct blind inverse

Compare two feasible spectra whose exact reported probabilities differ by at most ε in every entry. Constants may depend on the fixed design. In the known-law panel let n be the largest multiplicity. Then within each group the defect multisets can be matched to O(ε^(1/n)), and the affinities to O(ε^(1/(2n))). All operations before root extraction are polynomial with fixed inverses. For a bounded monic polynomial of degree n, a coefficient perturbation O(ε) moves roots by O(ε^(1/n)) in matching distance. To see this, interpolate coefficients along the segment. All roots stay bounded and make the original product O(ε), hence stay inside disks of that radius around original roots. Components preserve counts by continuity and have diameter at most 2n radii. Finally use the square-root inequality on 1−d/q².

For unknown public law the full panel through 2s has a direct polynomial inverse up to root extraction and explicit divisions. Assume s≥2 and e_{s−1}(d)≥η>0, where e_j is the elementary symmetric function. This covers at most one transparent entry with the others bounded away from zero. Use T₁=Σq=1. For m=2,…,s recover T_m=Σq^m from

    0 = [v^(s+1) t^m] ∏_i (1+v(d_i+t q_i)).

Expand the product as exp(Σ_{j≥1}(−1)^(j−1) v^j Σ_i(d_i+t q_i)^j/j). The coefficient of T_m is (−1)^(m−1)e_{s+1−m}(d)/m. Every contributing mixed term contains at most s+1−m powers of d and total ordinary degree at most s+1. Its moment cost is at most 2s+2−m≤2s. All other pure powers are already available. The divisors stay uniformly positive in magnitude by compactness and the η condition. Recover the monic polynomial with roots q_i+i d_i by Newton identities. This gives simultaneous matching O_η(ε^(1/s)) for the pairs. Affinities cost an extra square root where A=0 and require q bounded away from zero.

Both exponents are attained in the worst case. In a group of size n with common q choose two simple positive root sets differing only in the constant coefficient of their monic polynomial. Take d=q²−h times each root, meaning d_i=q²−h x_i. Matched defects differ on scale h, affinities on scale √h. Power sums below n agree and higher fixed power sums differ by O(h^n). Hence every fixed bounded-length panel has differences at most O(h^n) by FOUR-016. All q equal handles the blind case with s=n. For n=3 use roots (0,4,5) and (1,2,6) at q=1/3. Only (6,3) differs through length six and the gap is exactly 144h³/5, by substitution. Stability is stated between feasible points; a bounded-error decoder can select any feasible fit, doubling ε.

stability.py checks the blind inverse with exact coefficient pairs on eight devices of sizes 3–6 and the cubic example at h=1/256 through 1/8192. stability.log retains outputs. The first implementation requested an irrelevant higher moment (stability_first.log). Filtering terms with too many defect factors fixes the truncation.

## FOUR-026 · Six adaptive readings are necessary and sufficient at s=3

The fixed lower bound in FOUR-024 extends to **all deterministic adaptive strategies** with maximum length at most 20. Even if the fifth choice depends arbitrarily on four exact answers, it cannot finish. Six suffice already through length six. This result uses a common adversary for the first four readings, so it addresses the information available at each decision.

Use q=q₀+ε(1,1,−2), d=d₀+ε(1,−1,0), with q₀=1/3, d₀=4/81, and sufficiently small positive ε. Answer the first four queries from this device. Repeated or trivial choices can be augmented by arbitrary unused types and ignored. There are two cases.

**Four independent rows.** Unless all four have one zero (or its complement), the rows in FOUR-024 are independent, checked below. Write

    q=q₀+ε x,   d=d₀+ε y+ε² b,

where x,y have coordinate sum zero and b is scalar. Subtract the uniform responses and divide by ε². At ε=0 the resulting analytic functions are exactly the four derivative rows applied to

    (3b, ‖x‖²/2, x·y, ‖y‖²/2).

The target Gram matrix is positive definite. In the two-dimensional centered plane parametrize the ordered pair x,y by its Gram matrix and a common rotation angle in the component of its initial orientation, using a smooth triangular square root. For every angle the implicit function theorem solves the four fixed responses for b and the three Gram entries near the target, for all sufficiently small ε. Local uniqueness and compactness of the angle circle give one continuous solution curve around the full circle. Cyclic label permutations rotate by thirds, and transpositions reverse orientation. The quotient by permutations is still a circle of distinct spectra. No continuous scalar response is injective there. In particular this excludes every fifth type.

**Four one-zero readings.** They linearly observe sums of d_i times

    g_r(q_i)=Σ_{j=0}^{r−2} (r−1−j)(1−q_i)^j

by FOUR-016. Arbitrary opposite shifts of the first two defects about d₀ keep all four readings fixed since q₁=q₂. This handles a final one-zero choice too. To treat a higher type, one needs another arc.

For any four distinct one-zero lengths in the screen the degree-zero through degree-three Taylor matrix at q₀ is invertible. Form linear combinations of the four functions g_r(q₀+εx) using that inverse, dividing the jth combination by ε^j for j=0,1,2,3. The resulting vector B(x,ε) is analytic, with B(x,0)=(1,x,x²,x³). For ε>0 it gives equivalent observations. Set

    x=(1+u+t,1+u−t,−2−2u),   d=(D+t v,D−t v,E).

At t=0 start at u=0,D=E=d₀. This has the original answers. Put (D,E,u)=(d₀,d₀,0)+t²(a,b,c). Subtract the initial sums Σd_i B(x_i,ε), then divide by t². The result is analytic in t² and ε. At t=ε=0 the four columns for a,b,c,v are

    2B(1), B(−2), 2d₀(B′(1)−B′(−2)), 2B′(1),

with constant term d₀B″(1). The columns are independent by cubic Hermite interpolation at 1 and −2. Applying the cubic (x−1)(x+2)(x+1/2) gives v=−d₀, since its derivatives at the two nodes agree. Hence the implicit function theorem gives this second arc maintaining the four answers exactly. For nonzero small t the public probabilities are distinct.

On the first arc d=(d₀+s,d₀−s,d₀) the t-independent fifth response changes at order s² with coefficient tending to the fourth row-coordinate of that response, the defect curvature. On the second arc the t² coefficient tends to d₀² times this same curvature: changes of q cost ε, and 2a+b=0 at ε=0 by the constant moment. The curvature is nonzero for every higher type in the screen. Thus both arcs attain a common interval of fifth answers by continuity, with distinct spectra. This completes the adversary.

Reproduce with python3 -B adaptive.py. adaptive.log verifies 100 types, 161,700 independent triples, 160,732 planes and a single plane containing four or more rows, precisely the 19 one-zero types. All 3,876 Taylor determinants are nonzero. They use a positive row scaling and fixed column scaling at 1/3. Finitely many prefixes and continuations permit the same small ε for all. The analytic argument applies to any larger finite menu with these properties.

## FOUR-033 · The remaining fixed six-reading designs

Through length six, 82 of the 84 six-type menus fail. Only these two remain undecided: take both nontrivial types at 5, all three at 6 and a one-zero reading at either 3 or 4. This concerns the fixed design, distinct from the adaptive theorem.

Five exclusions follow on equal public probabilities. Four menus use five one-zero types and just one further reading, giving at most two independent scalars for three freely varying defects. One menu has no type with three zeros (up to label exchange), hence sees only the first two powers. The other 77 exclusions use a third-order refinement of FOUR-026.

At a uniform base take the four columns of FOUR-024, then four cubic columns encoding the third differential for centered perturbations. For each type, let C(u,v) be the coefficient of t³ for changes (q_i,d_i)→(q_i,d_i)+t w_i(u,v), w=(2,−1,−1). Write its four coefficients in descending u degree. The six signed minors M₀₁,…,M₂₃ adjoin a pair of cubic columns to the first four in increasing order. A witness with opposite signs below implies the first four have rank four. Choose four output combinations with that rank and two annihilating the first four columns, using the same combinations throughout.

At a fixed positive Gram shape represent the centered coordinate pairs by

    x_j = Re(exp(i(θ+2πj/3))),    y_j = Re(v exp(i(θ+2πj/3))),    Im v>0.

At first order use ε(x,y). Fix the four independent outputs to their second-order Taylor targets for this shape, adjusting the mean defect and Gram as in FOUR-026. Adjustments are O(ε) in those scaled parameters. The remaining two outputs, after subtraction of base values and division by ε³, converge uniformly to the two projected cubic forms evaluated as Re(exp(3iθ) C(1,v))/8. Indeed permutation invariance and centering reduce a cubic to a sum of sitewise cubic terms: distinct-index sums reduce by expanding products of the vanishing coordinate sums. Polarization gives the mixed case. Summing the three phased cubes leaves only the third harmonic, and the scale is fixed by w_j=2 cos(2πj/3). The mean correction has no mixed centered second derivative by symmetry. The annihilation removes the other lower terms exactly.

For v=(x+iy)/z, y,z>0, the orientation determinant of this ellipse up to a fixed nonzero factor has sign

    M₀₁ z⁴ + 2 M₀₂ x z³ + (M₀₃(3x²−y²)+M₁₂(x²+y²)) z²
       + 2 M₁₃ x(x²+y²) z + M₂₃(x²+y²)².

This follows by expanding the imaginary part of the conjugate product of the projected cubics. Two opposite signs preclude injectivity. Join the two parameters in the upper half plane. The positive Gram shapes lie in a compact set and the implicit-function construction works continuously for the whole path at sufficiently small ε. If the menu were injective, the last two outputs would trace an injectively parametrized closed plane curve at each shape after taking θ modulo 2π/3. The direction of the chord between opposite parameters would have invariant winding number along the path, because such a chord could never vanish. At the ends uniform convergence to nondegenerate ellipses gives opposite winding numbers. This contradiction uses no regularity of the projected curve at intermediate shapes.

cubic.py writes cubics.json with 77 pairs of exact orientation witnesses. auditcubic.py independently recovers the columns by integer series multiplication for w above and direct second differences, checks every minor and sign, and enumerates all remaining menus in auditcubic.log. Integer coordinates q,d represent q_i=1/3 and d_i=d/(3q)²; positive rescaling of the direction coordinates preserves existence of opposite orientations.

For the remaining two, searches of near-coincident inputs (orientscan.py, folds.py) and direct pairs (searchpair.py, interior.py, norm.py, boundary.py) supplied no certified collision. Early residual-only examples in tentative.log and norm_first.log approached transparent displays with vanishing defect weights. Their distances in public probability coordinates were misleading. The subsequent screens imposed interior and step checks. The fixed minimum at length six remains six or seven.

## FOUR-034 · What finite counting noise costs

For a known fixed public law with maximum multiplicity n, suppose each fresh block returns one Bernoulli miss bit only. Fix a finite maximum length R≥R* independently of the trial budget N. Choices of type may be adaptive. Use the maximum absolute matching error, permuting only within equal public probabilities. The minimax expected error over the full admissible parameter set has rates

    defect error Θ(N^(−1/(2n))),     affinity error Θ(N^(−1/(4n))).

Use each of the s chosen types on an equal share of the blocks. Fit the response vector in sup norm over the compact feasible set. The expected maximum empirical error is O(N^(−1/2)) by the variance bound and fixed s. A nearest feasible fit doubles that error at most. Apply FOUR-025 and Jensen. This cost allows arbitrary offline computation and fixed known probabilities.

For the lower bound take the matched-root perturbations of FOUR-025 with all other displays also having A=0. Every nontrivial type has limiting miss strictly between zero and one: at least its diagonal term survives, and with positive probability all outcomes have the same display where distinct orders decohere. Over the finite menu the Bernoulli probabilities stay uniformly inside the interval. Their conditional gaps are O(h^n) for any past data, since the same decision rule selects the same type given a common history. Constant outcomes of trivial types cost nothing. The sum of square roots of paired probabilities at each step is at least 1−C h^(2n) by squaring differences of the square roots. Iterating over the data tree gives total affinity at least (1−C h^(2n))^N. Take h a small constant times N^(−1/(2n)); total variation is bounded away from one by Cauchy–Schwarz. A nearest-hypothesis decision from any estimator then forces expected error of the order of the two-point separation. With bounded R the same exponents hold when counting individual uses including preparation per block at proportional cost.

**Instrument recommendation.** If public tags are accessible, retain a per-display counter for two-use runs. Conditional on both displays being b, miss is (1+A_b²)/2. This avoids the equal-probability mixing and gives matched or labeled affinity error O(N^(−1/4)) at fixed positive q_b, with a sample cost factor for seeing the pair (frequency q_b²). This changes the information available to the receiver. The aggregate panel is useful when only total misses survive. Neither trial calculation includes coherent depths growing with N.
## FOUR-027 · Between stable and independent phases

Page 20 of *SAM Beneath the Floor Above the Ice* explains why fully independent phases destroy order interference. What survives between that limit and constant phase? A phase varying linearly with time can still be removed by comparing 1001 with 0110. Both have two occupied sites and index sum three. A quadratic term breaks this cancellation. The first exact comparisons for constant, linear, quadratic and cubic phase are available at **2,4,7,12 uses** respectively.

Here there is a single public display, two labels, fresh parallel uses, no false alarms for every phase in the model, and an unobserved conditional mark of affinity A∈[0,1]. Under the aligned alternative a pair of words x,y has overlap A^dist(x,y) with Hamming distance. Each label is assigned an unknown polynomial phase of degree at most d over equally spaced uses j=0,…,r−1. Coefficients may vary from one block to another. A common label-independent phase drops out. This model can be tested by sending two equal-charge histories in superposition, varying a controlled phase polynomial and monitoring the antisymmetric port. With aligned marks its click probability is (1−A^dist)/2. An extra phase term with unequal moments can create a click even in the null. The degree and phase control would have to be established for that instrument.

Put k=d+1, v_j=(binom(j,l)) for 0≤l<k, and C(x)=Σ x_j v_j. These integer coordinates span the polynomial basis. DRX-000095 FOUR F1–F2, Eq. (1) in ../../../../Run_95/duck_run_20261222T023446Z/peers/FOUR/REPORT.md supplies the general phase-reference argument. Here the nuisance characters are precisely exp(iθ·C). Averaging over θ projects different charges apart. A dark test must accept the input vector restricted to each charge, and accepting exactly these lines is sufficient. Conditional on one charge the miss is pᵀKp for the input probabilities p on that fiber, K_xy=A^dist(x,y). A mixture gives a weighted average, so minimize over a single fiber. This permits nonuniform inputs. For A=0 the optimum is the reciprocal of the largest fiber.

### Finite counterexample to uniformity

drift.py enumerates the fibers and uses the SAMcalc 4.1.0 rational matrix inverse _inverse. For A=1/2 the kernel is positive definite by its two-state tensor factors. For each distinct candidate matrix the returned v=K⁻¹1 is nonnegative in these tests. Thus v/Σv is optimal there and the miss is 1/Σv. A fiber with reciprocal size already at least the incumbent cannot improve it by the diagonal bound. drift.log records the evaluated counts, winning words as integers with bit zero first, charges and returns.

At r=10 under quadratic drift, the optimum on words 225,330,540 uses weights (672,664,672)/2008, with miss 685/2008 versus the uniform 131/384. The maximum fiber size is three. At r=12 cubic drift the first pair 1542,2193 has equal charge (4,22,82,204) and miss 257/512. The length thresholds follow from direct enumeration below those lengths and persistence by appending zeros. For any fixed d a comparison exists by length 2^k since the coefficients of ∏_{j<k}(1−z^(2^j)) are signs and all derivatives below k vanish at one.

## FOUR-028 · Sharp asymptotic cost of polynomial phase drift

Fix d≥1. Let G=Σ v_j v_jᵀ, B=√det G, D=d(d+1)/2, and

    b_k = sqrt(det[1/(a+b+1)]_{0≤a,b<k}) / ∏_{a<k} a!,
    B ∼ b_k r^(k²/2),    P*=(2/π)^(k/2)/B,
    ρ=(1−A)/(1+A),     L=(1+A)/2.

The determinant follows by rescaling the rows and columns and taking Riemann sums. Write M for the minimum over all allowed parallel inputs. Then

    bounded rA:     M ∼ 2^(−r)/P*,
    rA → ∞:         M ∼ 2^(−r)/P* + L^r (1−ρ²)^(−k/2).        (5)

Both statements hold along all sequences in the indicated regimes. Uniform probabilities on a nearest central fiber attain these equivalents. For fixed A>0 each additional phase degree multiplies the asymptotic prefactor by 1/√(1−ρ²). At A=0 the polynomial penalty instead has exponent k²/2. At

    rA = D log r + (k/2) log log r + t

with t fixed, the second contribution divided by the first tends to exp(t)/(b_k(2πD)^(k/2)). In particular a bare maximum of the two terms misses the constant in the transition region.

### Lattice estimates

Let h_j=G^(−1/2)v_j and Z(x)=Σ(2x_j−1)h_j. Then Σ h_j h_jᵀ=I, max |h_j|=O(r^(−1/2)), and the lattice cell volume for Z is V=2^k/B (the first k basis columns have determinant one). A fair independent word has point probabilities

    V [(2π)^(−k/2) exp(−|Z|²/2)+o(1)]

uniformly. This also holds on remaining sites after deleting O(log²r) arbitrary sites, using their centered sum and the original normalization. Here are details to fix the lattice and tail issues.

On the unit frequency torus let P(j)=θ·v_j and E=r^−1 Σ dist(P(j),ℤ)². If E is sufficiently small then, taking representatives near zero, |θ_l|≤C√E r^(−l). Indeed for every positive h≤r/(2d), the dth forward difference gives dist(h^d θ_d,ℤ)≤C_d√E by averaging the triangle inequality over starting points. Starting at h=1, the first crossing of this bound in absolute value would still be below 1/2 since successive powers grow by at most 2^d. Thus the absolute bound persists at the largest h. Remove this term (changing the rms error by at most a constant factor) and descend in degree. Hence in this region the distances unwrap, and E=θᵀGθ/r. Deleting O(log²r) sites removes a vanishing fraction of this quadratic form by the maximum leverage bound, and outside this region removes at most O(log²r) from rE.

The centered Bernoulli characteristic modulus with success probability a is bounded by exp(−c a(1−a)rE), also for individually complemented probabilities. Near zero the Gaussian limit follows by expanding the factors on the scale θ=G^(−1/2)y/√(a(1−a)), with total cubic remainder O(|y|³/√(ra(1−a))). Gaussian domination and Fourier inversion give the stated local limit at a=1/2 and the corresponding Gaussian masses with covariance a(1−a)G for raw charges whenever ra(1−a)/log r→∞. The complement contributes exponentially little on that scale. The estimate is uniform in target by the integrated absolute Fourier error. In particular the nearest central lattice point has |Z|=O(r^−1/2), is attained for large r, and the maximal fair fiber probability is ∼P*.

### Upper bounds

The Markov chain flipping each bit independently with probability a=A/(1+A) has transition matrix K/(1+A)^r. For uniform input on a central fiber C the miss is

    L^r Pr(Y in C | X in C) / Pr(X in C)

with X fair and Y its flipped word. When ra/log r→∞ the preceding complemented-probability estimate gives the second term of (5) since 4a(1−a)=1−ρ². The diagonal term is negligible.

For ra=O(log r) write R=Pr(C(Y)=C(X)), where here C(·) denotes charge. Conditional on the flip set and the flipped signs, coincidence requires their signed v_j sum to vanish. In that case X lies in the chosen central fiber with probability (1+o(1))P*, by the deletion estimate on the other sites. More than log²r flips have superpolynomially small probability by a binomial tail bound, while no flips already have polynomial probability. Thus the uniform miss is ∼L^r R. The next calculation gives

    R = (1−a)^r(1+o(1)) + (1+o(1))/((2πa)^(k/2) B)         (6)

for ra→∞ in this regime. At bounded ra only the first term is needed. Since a→0, (6) gives the asserted additive upper bound.

To verify (6), integrate ∏_j (1−a+a cos(2πP(j))) over θ. In the small-E region the Gaussian argument above gives the second term for ra→∞ (variance a per coordinate before applying G). Outside this region write W=r^−1 Σ exp(2πiP(j)). Where |W|≤(log r)^−2 the integrand is uniformly (1−a)^r(1+o(1)). This set has measure tending to one because ∫|W|²=1/r by distinct linear coordinates. The intermediate set up to a small fixed η has measure O(log⁴r/r) and costs at most (1−a)^r exp(2raη+o(1)) pointwise. Choose η small enough for the given bound on ra/log r. Where |W|>η the volume is O_η(r^−D) by the lemma below. Outside small E the integrand there is at most exp(−c ra), negligible against r^−D(ra)^(-k/2) for ra→∞. When ra is bounded use just the near-one-measure region and integrand bound one.

**Large-sum volume lemma.** For fixed η, |W|>η forces each nonconstant coefficient θ_l within O_η(r^(−l)) of one of finitely many rationals depending only on η,d. For d=1 sum the geometric progression. At higher degree expand the squared modulus of the sum into shift correlations. A positive proportion of shifts h≤(1−c)r have normalized correlation bounded below (discard diagonal and short overlaps). By induction the top difference coefficient hθ_d is within O(r^(1−d)) of a bounded-denominator rational. Clear denominators by a common integer M. Two of these many shifts have bounded positive difference b, so bMθ_d equals an integer plus e=O(r^(1−d)). For all good shifts h, he is within O(r^(1−d)) of an integer. Since he stays bounded and there are order r such h, two separated by order r use the same integer. Thus e=O(r^−d). Subtract the top rational term, whose exponential is periodic with bounded period (a denominator times d! suffices). Expand this periodic factor into finitely many rational frequencies. The remaining top error exponential has bounded total variation, so partial summation supplies a prefix of length comparable to r with a large normalized sum in degree d−1 at one shifted linear frequency. Induction and undoing that rational shift finish the lemma. Multiplying the widths proves the volume bound.

### Lower bounds against arbitrary inputs

Use the uniform cube inner product. For a probability p on any single fiber let F=2^r p be its density, and T_s the independent-bit noise operator with correlation s. In the orthonormal Walsh basis T_s has eigenvalues s^j at degree j, by independence. Then

    M(p)/L^r = ⟨F,T_ρ F⟩ = ‖T_√ρ F‖².

After this half-noise step the normalized charge has mean μ=√ρ Z(C) and covariance σ²I, σ²=1−ρ, for every starting word in the fiber. If rA→∞ its standardized distribution converges to standard Gaussian uniformly over the starting word, by the bounded-step expansion used above. Thus the same holds for every mixture p.

For ρ tending to a point of (0,1), unbounded |Z(C)| gives divergence along escaping subsequences by the first Walsh level (the h_j rows are orthonormal). For bounded Z(C) pass to a convergent subsequence. Testing T_√ρ F against compact continuous functions of Z and applying Cauchy–Schwarz yields at least the squared density-ratio norm of N(μ,σ²I) relative to N(0,I), namely

    (1−ρ²)^(−k/2) exp(|μ|²/(1+ρ))

at the limiting parameters. The norm follows by completing the square, approximating the density ratio by compact truncations. For ρ→0 the constant Walsh level suffices.

For ρ→1 test with g=ψ((Z−μ)/σ), ψ smooth and compactly supported. Its noisy expectation tends to ∫ψ φ, φ the standard normal density. Its squared norm under the fair cube is at most (1+o(1)) σ^k φ(0) ∫ψ² by the maximal lattice mass and a translated Riemann sum (cell diameter O(r^−1/2)=o(σ)). Optimizing ψ toward φ gives the lower bound (1+o(1))(2σ²)^(−k/2), asymptotic to the Gaussian term after dividing by L^r.

To keep the diagonal term at the same time, note ∑ j ‖F_j‖²=(r/2)‖F‖² where F_j is the degree-j part. Indeed flipping any one bit leaves the fiber, so the average single-flip inner product is zero. Subtract from ρ^j its tangent at r/2. The residual is nonnegative, and the tangent contributes exactly ρ^(r/2)‖F‖². By Cauchy–Schwarz this is at least (1+o(1))ρ^(r/2)/P*. When ra=O(log r), multiplication by L^r gives the diagonal term since (1−A²)^(r/2)→1.

When the diagonal dominates, the direct diagonal bound suffices. Otherwise pass to subsequences where the total normalized optimum is O(σ^−k) by the upper bound. For j≤r/4 the tangent is o(ρ^j) uniformly since rA→∞. The Gaussian test can be restricted to these low degrees: ∑ j ‖g_j‖²=O(σ^(k−2)) by the single-flip squared-difference identity, the O(1/(σ√r)) change per flip and the O(σ^k) mass of the enlarged support. Its high-degree squared norm is therefore o(σ^k), making the discarded pairing o(1) by Cauchy–Schwarz. Hence the residual alone supplies the Gaussian lower bound. The separate tangent supplies the diagonal. Together with the bounded-rA diagonal argument this proves (5), by subsequences if the scales oscillate.

### FOUR-029 · Exact return coefficients for linear drift

For degree one, E_j is the sum of squares of coefficients of the Gaussian binomial [r choose j]_z. This counts ordered pairs of j-subsets with equal index sum, since the usual subset recursion gives the exponent shift j(j−1)/2 on both sides. Removing the intersection gives the triangular relation

    D_j=E_j−Σ_{i<j} binom(r−2i,j−i) D_i,

where D_i counts disjoint such pairs. In the return probability R of (6), each side of a flip set of size 2i has probability (a/2)^i. Thus R/(1−a)^r = Σ D_i(A/2)^(2i). rare.py computes the underlying polynomials by exact multiplication by (1−z^(r−j+1))/(1−z^j). The installed menu has no marked polynomial-phase return operation. Direct ternary enumeration matched the sum at two affinities through length 12. The tail after i=40 is bounded by the even exponential tail from (rA)^82/82!, using D_i≤binom(r,2i)binom(2i,i).

rare.log gives r, shift t′ relative to log r+log log r+log(2π/√12), exact rational A, partial ratio, tail bound and finite Gaussian approximation. At r=32768, t′=0 gives 1.81632440965 with tail below 4.5·10^(−31). The finite approximation is 1.77794615113 and the limiting ratio is 2. These numbers test the charge return, separate from optimizing a finite input.

## FOUR-030 · A switch record retained alongside phase drift

Now encode the two labels as SAM trits 0 and 1 (lower face −1 throughout). At every cyclic start j, the age-weighted switch reads

    W_j = −23x_j−21x_{j+1}+9x_{j+2}+27x_{j+3}.

See *Fifteen* p.1 and *SAM Native Arithmetic Foundations* 20261226 rev5 p.2. Consider independent unknown characters of W_j modulo m, in addition to polynomial phase drift (k=d+1≥2). Equivalently the null must accept every line resolved by the combined moment and switch residues. The phase polynomial uses the whole linear time indexing, the switch uses cyclic windows. This is an extra measurement assumption. It models a public switch trace retained before order interference. Discarding a recorded copy while it remains physically distinguishable would not erase the trace.

At m=4 the coefficients are (1,−1,1,−1) modulo four. Adding consecutive null differences gives period four modulo four, hence exact period four for binary differences. Constant or two-periodic differences cannot match both zeroth and first moments unless zero. For r=4n the only nonzero binary difference on one period matching both moments is ±(1,−1,−1,1), by equal-cardinality equal-sum subsets of 0,1,2,3. This pattern survives mod four and fails the quadratic moment. Hence linear drift leaves exactly one pair when 4 divides r and higher drift leaves none. DRX-000123 ONE-037 extends the calculation to other moduli (ONE peer note on binary moment annihilation, moments.log).

The parity trace m=2 has a richer structure. A difference modulo two is a mask constant in each residue column mod four with even mask weight, by subtracting neighboring sliding parity sums. At odd r a nontrivial complement changes the count. For r twice an odd number each alternating column has odd size, and flipping both fails the first moment (the sum of all indices is odd). Thus assume r=4n. In a fixed word assign to column i the signed charge

    S_i = Σ_{j<n} (2x_{4j+i}−1)v_{4j+i}.

Flipping an even subset preserves the degree-d phase exactly when its S_i sum vanishes. There are at most eight histories. They differ at r/2 sites or, for complements, at r. Let H be the largest power of two dividing n. For each fixed k and all sufficiently large n, the largest protected family has size

| Condition | Size |
|---|---|
| k < H | 8 |
| H ≤ k < 4H/3 | 6 |
| 4H/3 ≤ k < 2H | 4 |
| 2H ≤ k < 4H | 2 |
| 4H ≤ k | 1 |

For size c≥2 in this table each example can be chosen closed under complementation, with exact minimum miss

    (1+(c−2)t+t²)/c,       t=A^(r/2).

Indeed for any probability on a fiber of size m≤c the miss equals t+(1−t)Σp_i²−(t−t²)Σp_i p_complement(i), setting missing probabilities to zero. The last sum is at most Σp_i² by the square inequality. Uniform weights on the stated examples attain the bound. A singleton forces miss one.

### Proof of the staircase

A signed polynomial of length N has zero moments through order k−1 precisely when it vanishes through degree k−1 at z=1. Modulo two it reduces to the geometric sum. Its order there is the largest power of two dividing N, minus one, by repeated squaring. This condition is eventually sufficient at fixed k: the sums of the binomial-coordinate columns are binom(N,l+1), all even exactly under this condition, so the zero signed target is in the correct lattice. The local estimate of FOUR-028 then makes it attainable. More generally any bounded vector of the required parities is attained eventually, by the same estimate. This uses binomial coordinates in the local column index, before substituting z⁴.

All eight require every S_i zero, since every pair sum vanishes. This gives the first threshold. A zero-sum pair of opposite columns is a progression of length 2n after translation and rescaling by two. Hence k<2H gives two disjoint such pairs eventually, providing four histories. At k≥2H an odd-separated pair i,j is impossible too. On its union evaluate the degree 2H−1 polynomial

    (x−i) binom((x−i)(x−j)/4,H−1).

It takes integer values there, so its signed sum modulo two is the ordinary sum. Only column j contributes. At x=j+4l the inner argument l(j−i+4l) permutes residues modulo H since differences are multiplied by an odd number. By the binomial parity rule (expand (1+z)^a over the binary digits), the binomial is odd only at residue H−1. This occurs n/H times, odd. Thus a pair cannot balance. The remaining all-column complement is controlled by length 4n, giving k<4H.

For the middle threshold observe that more than four masks, short of all eight, requires all four charges equal up to signs. Indeed admissible pairs form edges joining opposite vectors, including a clique among zeros. Four edges require a two-by-two bipartite component or all zero. With three edges and a complement, each edge also has its opposite edge, so the number must be even. With two positive and two negative copies of a nonzero common vector exactly six masks work.

To decide common attainability, use truncated series in s=z−1 and u=(1+s)^4−1 modulo degree k over the rationals. A column is (1+s)^i X_i(u), with X_i coefficients integral and coefficient l congruent to binom(n,l+1) modulo two. Negating a column does not change these requirements. Four-way equality requires X_i=(1+s)^(3−i)R for R=X₃. Thus R has the prescribed parities and s^j R must have even integral u-coefficients for j=1,2,3 (take successive differences).

Define a functional on the truncated rational s-polynomials by L(g)=[u^(k−1)] R(u) g(s(u)). This pairing parametrizes all rational linear functionals because u has invertible linear term. Then L(u^a) must be integral with parity binom(n,k−a), and L(s^j u^a) even integral for 1≤j≤3. These constraints force L integer on every s^i, by reducing s⁴=u−4s−6s²−4s. Consequently the constraints reduce modulo two to tests of L on s^(4a+j). For k≥H the largest a with prescribed odd value is k−H. It requires 4(k−H)<k. Conversely under this inequality assign the required bits to distinct monomials of degree below k and zero to the others. All higher tests are automatically even. This gives integral columns with the right parities, with bounded coefficients for fixed k because only finitely many bit assignments occur. Apply the local estimate independently within each column. This establishes the six-family interval. In particular the functional proof distinguishes common orientation from pairwise feasibility.

### FOUR-031 · Cubic drift, no asymptotic cutoff

For k=4 the exact answer at every length is

| r | Maximum |
|---|---|
| 8 does not divide r, or r=8 | 1 |
| r=16, or r≥24 and r≡8 mod16 | 2 |
| r=32, or r≥48 and r≡16 mod32 | 6 |
| r≥64 and r≡0 mod32 | 8 |

Cubic balance is possible at length 16 by the four-factor product in FOUR-027. Length 24 follows by concatenating a quadratic-balanced 12-block with its negative. Thus every multiple of eight from 16 onward is covered. A quadratic-balanced 12-block has positive sites 0,2,6,7,8,10 (zero based), with signed binomial moments (0,0,0,−33). The length-eight three-factor product supplies another quadratic block. Concatenation gives quadratic balance for every n divisible by four from eight onward. Assign two copies each of this column and its negative. Their charges agree up to sign because all coefficients below cubic vanish, and the cubic coefficient scales by 4³ independently of the column translation. This gives six whenever individual cubic balance fails. The small exceptions are checked by signed subset enumeration in parity.py: length eight has no cubic balance, and at n=4 no pair of columns cancels. The previous necessity arguments exclude the rest.

parity.log verifies all lengths 4n through 64. At r=32,48, SAMcalc 4.1.0 face_scan returned the work at every cyclic start of all six histories (parity32.json, parity48.json). All parity sequences match, as do the respective charges (16,248,2480,17980) and (24,564,8648,97290). The distance matrices in parity.log exhibit exactly one complement per word.

### FOUR-032 · Exact lower degrees

Under the same parity observation at linear drift, r=4n gives 2,6,8 histories respectively for odd n, n twice an odd number, or 4 dividing n. The complement uses length-four (1,−1,−1,1) blocks. For n twice an odd number, repeat a balanced count pair within each column and assign two positive and two negative copies. The resulting columns agree up to sign through the first moment since their zeroth moment is zero. At 4|n, use the length-four block in every column.

Under quadratic drift, r=4n gives the following exact exceptions and rules. At n=1 only one history survives per fiber (the linear pair has unequal quadratic moment). For odd n≥3 the maximum is two by length 12 and 8 blocks and the upper bounds of FOUR-030. At n=2 the maximum is two: length eight permits the complement, and a two-column change would have only four sites. Equal counts, first and second moments on four distinct sites would force equal pairs by their sum and product. At n≡2 mod4 and n≥6, opposite pairs of columns each have length 2n divisible by four and at least twelve, giving four histories. At n=4, a length-four linear block in each column with two copies of each sign gives six, and eight would require impossible length-four quadratic balance. For n divisible by four and at least eight, quadratic column blocks attain eight. In both degrees, r not divisible by four gives just one. In these classifications complements are present whenever the maximum exceeds one, so the miss formula of FOUR-030 applies directly.

## FOUR-036 · Allocating unequal private overlaps

The variable-overlap question of DRX-000123 ONE-039 extends to the parity families. Fix the total product P of site affinities and allow arbitrary site affinities in [0,1] with that product, arbitrary protected input and any optimal dark measurement in this model. For every c≥2 in FOUR-030–032 the minimum is still

    t+(1−t)²/c,    t=√P.

Equal products on the four residue columns attain it. No gain is available by putting more distinguishability into selected columns at this fixed product. The endpoints P=0,1 follow from the diagonal bound and the all-ones kernel respectively.

For 0<P<1 write x_i for the four column products. On a complement-closed block, average input probabilities with their complements. The kernel is positive semidefinite (tensor of binary overlap matrices) and complement invariant, so this cannot increase energy. Every nonidentical, noncomplementary pair of masks differs on two columns. Averaging with its complementary distance gives at least √P by AM–GM. The earlier diagonal argument applies. For c=8 even a nonclosed block can be embedded into the entire even cube for the lower bound.

For c<8 a nonclosed family of size at least three has intersecting zero-sum column pairs. They cannot be a triangle, since three zero columns would mean that a zero column is attainable at every translation, giving c=8 by copying one such assignment to all columns. They form a star. Translate masks by its center bit. This embeds the family as singleton masks, with off-diagonal entries x_i x_j. Two-word families already have energy at least (1+P)/2.

For completeness a simplex on at most four singleton masks has minimum at least (1+t)²/4. At an optimum discard zero weights and put unused products at one (unused attenuation can reduce an active overlap). Merge entries x_i=1 into one anchor since their pairwise overlap is one. One or two surviving entries give the pair bound. Otherwise with positive weights w_i and R=Σ w_i x_i, varying interior log products at fixed sum gives a common value of w_i x_i(R−w_i x_i). Any two different w_i x_i would sum to R, impossible with a third positive entry. Weight stationarity gives w_i+x_i(R−w_i x_i) constant. Multiplying by w_i yields the same quadratic in w_i at interior sites. More directly, if w_i x_i=b is common there, the row value is b/x_i+(R−b)x_i. Unequal interior x_i,x_j would require x_i x_j=b/(R−b).

Such an unequal pair cannot be a minimum. Hold all other variables fixed and use w_i→w_i+u, w_j→w_j−u, x_i→x_i exp(v), x_j→x_j exp(−v). Write a=x_i x_j, C=R−2b. The quadratic part of energy is

    2(1−a)u² + 2C(x_i+x_j)uv + 2Cb v².

Since C=b(1−a)/a, its determinant is negative by (x_i+x_j)²>4a. Thus all interior products agree and interior weights are equal. Without an anchor, three or four sites give (1+2P^(2/3))/3 or (1+3t)/4. The first exceeds (1+t)²/4 by (1+8y⁴−6y³−3y⁶)/12 for y=P^(1/6); this numerator decreases to zero since 16y−9−9y³<0 on [0,1] (its maximum occurs at 4/√27). The second comparison is immediate.

With an anchor and l=2 or 3 interior sites of product x=P^(1/l) each, minimize (1−v+xv)²+(1−x²)v²/l over their total weight v. An interior anchor requires (l−1)x<1, and gives (1+x)/(1+x+l(1−x)). For l=2 this is t+(1−t)²/(3−t). For l=3 put y=√x≤1/√2. The desired inequality reduces to y²(3−4y+2y³−2y⁴+y⁶)≥0. This proves the simplex comparison and hence the fixed-product result.
## FOUR-010 · The hidden-record pulse already changes at three uses

A second question comes from SAM Beneath the Floor Above the Ice rev6, p.20 §6.5 and DRX-000095 reading/text/07_Hidden_Records_20261216.pdf.txt, Lemmas 6–8 and Theorem 11 pp.12–13 (relative path ../../../../Run_95/duck_run_20261222T023446Z/reading/text/). Use two labels, common public law, stable unknown label/display phases across fresh parallel uses, zero false alarms and the split-refusal private record. The prior balanced optimum holds at t=floor(r/2) zeros among r inputs. Admission p lies strictly between zero and one, transfer f in [0,1]. Write G=pf, u=1−G, A=√p(1−f)/u. A public grant has affinity one. A public failure has affinity A. The measured event is detection of the private record, with miss M. All results here concern this instrument model. Independently changing phases would remove its permutation coherence.

Let w=1+z and D=u²(1−A²)=(1−p)(1−pf²). The prior group polynomial has coefficient

    [z^k]F_n = Σ_j binom(k,j) binom(n−k,j) A^(2j).

Summing by k,n with Σ_{k≥j} binom(k,j)v^k = v^j/(1−v)^(j+1) gives Σ F_n T^n=1/(1−wT+(1−A²)zT²). Average over n failures by the binomial transform with failure weight u and grant weight Gw. For any t the miss is the coefficient [T^r z^t] divided by binom(r,t) of

    Q=(1−GwT)/K,   K=(1−wT)(1−GwT)+DzT².
    ∂Q/∂f = p(1−p)zT² [2f−(1+pf²)wT]/K².

At f=0 this derivative has strictly negative interior coefficients for every r≥3 since K=(1−T)(1−zT)−pzT². At f=1, K=XY with X=1−(1+pz)T and Y=1−(p+z)T. The bracket becomes X+Y, giving strict positivity. Thus **every minimizer is interior from three uses onward**, for every nontrivial label count. The two-use balanced optimum is zero as in the paper. Three uses give 3pf²+4f−1=0 or f=1/(2+√(4+3p)).

### FOUR-011 · Finite uniqueness and numerical calibration

Exact Bernstein coefficient tests give strict convexity in f for 2≤r≤30, **every** 0<p<1 and every interior count. tensor.py expands the recurrence KQ=1−GwT in the bases p^i(1−p)^(r−i) and f^j(1−f)^(r−j) without binomial factors. For each i,k the sign of each second derivative coefficient is the sign of

    (r−j)(r−j−1)P_j − 2(j+1)(r−j−1)P_{j+1} + (j+1)(j+2)P_{j+2}.

tensor.log counts negative entries up to k=floor(r/2), the rest follow by symmetry. At p endpoints the miss is independent of f. Nonzero curvature somewhere follows from the endpoint derivatives, or the quadratic at r=2. Earlier convex.py and convex.log check four rational p values through 80. No installed operation supplies a multivariate Bernstein sign tensor. These are integer recurrence checks.

SAMcalc 4.1.0 find_root brackets the unique balanced optimum. At p=1/2 the brackets for r=3,4,6,10,20,30 respectively start at 0.230138586607, 0.374858102065, 0.517269760479, 0.659217440774, 0.799379358673, 0.857933837186 at displayed precision (upper endpoints one unit higher in the last place). pulse.py and pulse.log include integer input coefficients, scaling and returns for p=1/4,1/2,9/10. The direct public-count sum independently checks the recurrence for lengths 2–12 at four transfer values. Strict convexity for all r remains open.

## FOUR-012 · A random median inside the optimal detector

To compare lengths and admission probabilities, a useful change of distribution makes the balanced constraint a single central probability. Write

    α=(1+A)/2, β=(1−A)/2, ρ=β/α, L=G+uα, m=ruα/L.
    N ~ Bin(r,m/r),  H_n=Σ_{j=0}^n ρ^j.
    R_n = Pr(Bin(r−n,1/2)+K_n=t)/Pr(Bin(r,1/2)=t).

Here K_n is independent of that binomial, with probabilities proportional to [z^k]F_n. Then exactly

    M_r = L^r E[H_N R_N].

Indeed F_n(1)=(1+A)^n H_n by the generating function. In the balanced coefficient extraction every successful display contributes 1+z and every failure group contributes F_n. Factoring the sums of coefficients gives this binomial tilt. The iid fair label average drops R_N. Normalized central minimality (prior Lemma 8) gives R_n≤1.

To sample K_n, take J ~ Bin(n+1,A/(1+A)) conditional on being odd. Pick a uniform J-subset of 1,…,n+1. **K_n is its median minus one.** At J=2j+1 the number of subsets with median k+1 is binom(k,j)binom(n−k,j). Summing gives binom(n+1,2j+1), exactly the odd binomial weights after multiplying by A^(2j). At A=0 take J=1 by continuity. Thus each conditional law is symmetric unimodal (ratio of consecutive binomial products), as is their mixture. Its conditional variance is

    Var(K_n | J=l) = (n+2)(n+1−l)/(4(l+2)).

For example this follows by representing the l+1 gaps as a uniform weak composition of n+1−l. The sum of the first (l+1)/2 gaps has beta-binomial law with equal parameters (l+1)/2, by counting the two groups of compositions.

## FOUR-013 · Uniform estimates behind the two scales

The median gives two estimates. Write B=A+1/(n+1). With universal positive comparison constants, for 0≤n≤r,

    H_n R_n ≍ 1 / sqrt(B(B+n/r)).                         (1)

If n=o(r), nA→∞, then

    H_n R_n ∼ (α/A) / sqrt(1+n/(rA)).                     (2)

Here and below the conclusions hold along every sequence meeting the displayed conditions. To establish (1), the finite geometric sum gives H_n≍1/B. For nA bounded the median variance is O(n²). Otherwise the probability of odd J before conditioning is (1−ρ^(n+1))/2 bounded below. Binomial concentration and the displayed variance give Var K_n=O(n/B), replacing n by n+1 for small n. A symmetric unimodal integer law has central mass at least a constant times the reciprocal of one plus its standard deviation by Chebyshev. Apply this to the sum with the independent grant binomial to obtain the lower bound on R_n.

For the upper bound use R_n≤1 and the maximum probability of K_n. Given l≤3(n+1)/4, its central probability is O(√l/(n+1)), by the binomial product divided by binom(n+1,l) at a central k (Stirling, or the central binomial inequalities). Larger l contribute exponentially little uniformly since the unconditioned binomial parameter is ≤1/2. When nA<1 this last assertion also follows by dividing the upper tail by the probability of one selection, using the bound binom(n+1,l)A^(l−1)/(n+1). Since E[J | odd]=O(1+nA), the maximum mass is O(√(B/(n+1))). Convolution cannot increase that maximum. These bounds imply (1).

For (2) the selected l is concentrated at l₀=(n+1)A/(1+A)→∞. For l/l₀→1, the median is asymptotically Gaussian on scale σ²=(n+2)(n+1−l)/(4(l+2))∼n/(4A). Here is a local derivation. For k=n/2+x the ratio of consecutive masses is

    (k+1)(n−k−j) / ((k+1−j)(n−k)),   j=(l−1)/2.

Subtract one to get −j(2x+1)/((k+1−j)(n−k)). Uniformly for |x|≤Cσ the denominator is (1+o(1)) n(n−l)/4. Summing log ratios out from the center gives −x²/(2σ²)+o(1) on each such interval. Chebyshev at Cσ and then C→∞ normalize the peak to (1+o(1))/(√(2π)σ). This argument uses only σ/n→0 and l≤(1/2+o(1))n.

Convolution with Bin(r−n,1/2) therefore has central mass asymptotic to 1/sqrt(2π(σ²+(r−n)/4)). Indeed apply the local limit to the broader summand, average over the narrower one using its Gaussian limit, and control its tails by Chebyshev and the broader peak bound. This includes a vanishing ratio of widths. Mixing over l preserves relative asymptotics. For l≤3(n+1)/4 the conditional ratio divided by the target 1/sqrt(1+n/(rA)) is bounded by C(1+√(l/l₀)) by the same peak bound, uniformly integrable by the second moment of this majorant. Larger l have exponential tails and the reciprocal target is O(√n) since n≤r and nA→∞. Now H_n∼α/A, giving (2).

For m=ruα/L→∞, replacing n by m in (1) preserves comparison after expectation. Binomial tails outside [m/2,2m] are negligible even weighted by H_N≤N+1, by Cauchy–Schwarz and binomial moments. Likewise replace n by m in (2) if m=o(r), mA→∞, using relative concentration and (1). Thus

    M_r ∼ L^r (α/A) / sqrt(1+m/(rA))                       (3)

under these two conditions. This retains the width of the balanced label count, which a fair iid average loses.

## FOUR-014 · Two transitions as admission becomes nearly certain

The fixed-p law in the earlier Theorem 11 places the optimum a distance proportional to 1/r from full transfer. Admission approaching one changes both the scale and the coefficient. Put δ=1−p→0, h=1−f and L₀=(1+p)/2. Then

    u=δ+ph,   L=L₀+(√p−p)h/2,   log(L/L₀)∼δh/4  for h>0.

**First scale.** If δ√r→λ in (0,∞), every minimizer satisfies

    √r h → a* = (√(λ²+32)−λ)/4,
    min M_r / L₀^r → exp(λa*/4)(1+λ/(2a*)).

At √r h→a>0 finite, A→a/(λ+a), m≍√r, so (3) gives exp(λa/4)(1+λ/(2a)). At a→0 the prefactor in (1) diverges. At a→∞ the exponential grows without bound and the prefactor is bounded below. This localizes minimizers, and differentiation gives the unique minimum a(2a+λ)=4. An initial informal note used a different equation. The factor α/A gives the corrected expression.

**Second scale.** If δ√r→∞, set κ=rδ³, s=rδh. For κ tending to any K in [0,∞], every minimizer satisfies

    s → s*(K),    s*(0)=4,   s*(∞)=2,
    s*(K) = (4−K/2+√((K/2−4)²+4K))/2   for finite K.

Uniformly along such sequences the minimum is asymptotic to

    L₀^r · rδ² exp(s*(K)/4) / (2 sqrt(s*(K)(s*(K)+κ/2))).

For s tending to a finite positive constant, h=o(δ), A∼s/(rδ²), m∼rδ/2, mA∼s/(2δ)→∞. Thus (3) gives the displayed equivalent with s in place of s*. Log differentiation yields 1/4−1/(2s)−1/(2(s+K/2))=0, or s²+(K/2−4)s−K=0. For K infinite omit the last reciprocal. In particular the earlier informal estimate using m≈rδ is corrected here by the factor α→1/2 in the tilted count.

For localization compare to s=1. Write T=rδ²→∞. If s≤T, then u≍δ, m≍rδ, B_m≍(s+δ)/T. By (1) the ratio to the comparison value is bounded below by a positive constant times

    exp((s−1)/5) sqrt(1+κ) / sqrt((s+δ)(s+δ+κ)),

with a change in the constant for s<1. It diverges at zero and infinity. If s>T, (1) gives a lower ratio of order at least exp(s/5)/T. Hence all minimizers stay inside compact positive s intervals. Taking subsequences and using the unique minima gives the claims.

These are asymptotic statements about the optimal model probability. In particular, the crossover at δ of order r^(−1/3) comes from competition between two count widths, not a change of the allowed input states.

## FOUR-015 · Even closer to certainty

The nearly certain regime extends to arbitrarily fast δ→0. If λ_r=δ√r→0 with δ>0, **√r(1−f_opt)→√2** and

    min M_r / L₀^r = 1 + λ_r/√2 + o(λ_r).

This needs a relative correction smaller than the usual leading asymptotic error. Here is the finite comparison used to get it.

First H_n R_n≥1 for every n. In the conditional failure problem the minimum ratio [z^k]F_n/binom(n,k) is central by prior Lemma 8. For n=2j+e with e=0,1 its central numerator is the circular average of |1+A exp(iθ)|^(2j)(1+A cos θ)^e by expansion. After dividing by (1+A)^n both factors are at least their A=1 counterparts, since 4A/(1+A)²≤1 and A/(1+A)≤1/2. The minimum is thus at least α^n. Grant averaging preserves this lower bound before factoring α^n.

For n≤r/2 and A≥1/2 one has

    0 ≤ H_n(1−R_n) ≤ C(1−A)n/r.                         (4)

Indeed [z^k]F_n/binom(n,k) increases toward the tails, so |K_n−n/2| stochastically dominates |Bin(n,1/2)−n/2| by monotone reweighting. The central grant probability at displacement x, averaged over the two signs of x for odd total length, divided by the total binomial center probability, is Lipschitz in x² with constant C/r. This follows by differencing consecutive binomial masses via their ratio: at distance x the absolute difference is bounded by C(2x+1)/r times the central mass, with grant length at least r/2. The two central masses have bounded ratio. Coupling ordered absolute displacements thus bounds 1−R_n by C times the excess variance divided by r.

For an exact evaluation put U(v)=1/(1−v+αβv²), U_n=[v^n]U=α^n H_n. Replacing v in the linear term by v cosh y generates the centered statistic 2K_n−n via F_n(exp(2y)) exp(−ny)/2^n. Differentiating twice gives

    Σ U_n (4 Var K_n−n) v^n = v U² − v U' = 2αβ v² U².

Use H_j≤3/2 for A≥1/2 to obtain (4). For n>r/2 the earlier bound H_nR_n≥1 gives H_n(1−R_n)≤H_n−1≤C(1−A), sufficient for (4) with another constant. Consequently for A≥1/2

    M_r / L^r = 1 + ρ Pr(N≥1) + O(ρ² Pr(N≥1) + δ),

since (1−A)m/r≤Cδ. For √r h→a in (0,∞), this yields M_r/L₀^r=1+λ_r(a/4+1/(2a))+o(λ_r).

To exclude √r h→∞ use H_nR_n≥1 and the L/L₀ factor. To exclude √r h→0 when A≥1/2, use the one-sided bound 1+ρ Pr(N≥1)−Cδ directly from (4). The positive increment is at least a constant times δ min(r,1/u), much larger than λ_r. If A<1/2 and m→∞, either A→0 along a subsequence (then (1) diverges since u→0), or A stays away from zero along a subsequence (then (3) gives a factor at least 3/2). For bounded m use N=1 where H₁R₁=1+ρ. Its contribution above one is at least a constant times m≳rδ. Subsequence localization and minimizing a/4+1/(2a) give the result.

### FOUR-020 · Checks and finite extension

sweep.cpp uses independent long-double coefficient extraction. At z=exp(2iθ) remove exp(irθ) and diagonalize the two-step recurrence, using roots ((1+G)cos θ ± sqrt(p h²−u²sin² θ))/2. Discrete averaging over r+1 roots extracts the even balanced coefficient. Normalize by L₀^r and divide by the same binomial-center average for (1+z)^r. For speed the sum truncates when rG(1−cos θ)>64 on the folded half circle. The absolute unnormalized omitted terms relative to L^r are bounded by (r+1)exp(−64) each, by replacing the failure polynomial with its value at 1 and retaining the grant cosine. The search uses 31 ternary refinements on scaled [0.1,6]. These are numerical diagnostics of the predicted minimum, without a global optimization claim for the search. Reproduce with g++ -O3 sweep.cpp -o sweep and ./sweep. The first five sweep.log lines check small optima against pulse.log. Other columns give mode, r, δ, scaled estimate, limiting prediction, observed normalized miss, predicted equivalent and ratio.

At r=67,108,864 with δ=r^(−3/4) or r^(−1/2), estimated √r h is 1.41145 or 1.18611 versus limiting 1.41421 or 1.18614. With δ=r^(−2/5), r^(−1/3), 2r^(−1/3), r^(−1/4), estimated rδh is 3.37160, 3.68831, 2.81067, 2.08573 versus 4, 3.76556, 2.82843, 2. The first of these four still has a normalized miss ratio 1.200 to the equivalent, a slow approach visible across all five sizes.

The strict-convexity Bernstein test of FOUR-011 now extends through **154 uses**. bern.cpp with limbs.h (g++ -O3 bern.cpp -o bern, ./bern 154) traverses all interior p powers, adjacent second f differences and 1≤k≤floor(r/2) using symmetry. bern.log gives r, checked and zero counts. The program stops at a negative. The initial build lacked gmpxx.h. The replacement is nine unsigned 64-bit limbs with signed interpretation at the top. Absolute recurrence coefficients are bounded by 12^r by induction from 10 times the previous bound and 23 times the preceding one. The difference test is bounded by 4r²·12^r<2^575 through 154. This arithmetic scope is a computational ceiling.
## FOUR · Packing several directional references into one variance scan
## FOUR-008 · Three references, sharp precision

**A single marked variance scan can identify a cyclic binary history even when every pair of its marked sites leaves some histories indistinguishable.** For example take 60 sites and add 1/19, 2/19, 7/19 at 0,3,25. Pair separations 3,25,22 all fail the two-site test. The three together read every nonconstant record. Constant records coincide. For the receiver below, 19 is the smallest denominator that works uniformly in this class. On odd rings the corresponding answer is 16.

The question comes from the separation of a returned state and an ordered record in SAM Beneath the Floor Above the Ice rev6, PDF p. 19 §6.4. In this model a receiver measures fluctuations of sums, discarding phase and mean. It can still read order by deliberately breaking reflection symmetry. The analysis assumes reproducible cyclic histories, exact additive offsets before sampling, uniform phases and exact variances. A bench test could feed translated indicators of opposite residue classes, first with a pair that leaves them indistinguishable, then with the complete design, and compare variance-derived residues. This is a mathematical measurement design. Calibration, noise and whether a physical history permits those additions remain open.

### Task and result

Fix three integer numerators universally before the length or layout is supplied. The receiver knows the length, labeled sites 0,b,c and offsets. It has one marked profile, retains only the centered residues defined in FOUR-001 and must distinguish all binary words up to constant shifts. Cost is common denominator M, allowing arbitrary integer numerators, exhaustive decoding and unlimited preprocessing. The two layout classes are

* odd q with gcd(q,b,c)=1, optimum M=16 using (1,4,8),
* 4 dividing q with b odd and gcd(q,b,c)=1, optimum M=19 using (1,2,7).

Sites are distinct. The second labeling is always available on a resolving layout by choosing two marks of opposite parity. The first sufficiency follows from FOUR-002. The second argument below works whenever gcd(q,2b,2c)≤2 and the subgroup generated by b has odd index (in particular for odd q or b odd). For q even with b odd, gcd(q,2b,2c)≤2 implies gcd(q,b,c)=1. The price concerns residues only. Unwrapped observations can retain more information.

### Upper certificate for 19

Let h be a ternary difference. At lag d let A,B,C be sums of h at ±d from the respective centers. Write t=h(0)+2h(b)+7h(c). The collision equations are

    A + 2B + 7C ≡ 2t (mod 19)  at every lag.

Negate h to take t≥0. A small finite lemma forces the three seed entries to be all zero or all one. In the latter case it forces h everywhere one.

Here is the full reproducible lemma. For each mixed seed triple with t≥0 assign variables in {−1,0,1} on the integer square [−4,4]², placing the seeds at (0,0),(1,0),(0,1). Impose the displayed equation with those centers and every lag in [−3,3]². There are **no solutions** for any of the 12 triples. Every circular solution would assign such a square by taking (i,j) to ib+jc. Coincident sites only restrict the assignments further. For seed (1,1,1) and any lag D, use two independent squares valued at ±D+ib+jc. Take each positive endpoint from the first square, each negative endpoint from the second, with the same center coordinates and opposite grid lags. Force the first square’s origin different from 1. Again no solution. This tests all lags D, with no period cutoff.

Two computational approaches checked the finite lemma before the Lean verification in FOUR-035. local.cpp and patch.cpp with Z3 4.8.12.0 (arguments 19 1 2 7 4, local4.log and patch4.log) give UNSAT. Independent verify.cpp (arguments 19 1 2 7, verify.log) enumerates all 729 assignments per six-place equation, deletes unsupported values and branches exhaustively on a remaining multiple domain. Deletion preserves every solution. At fixed domains each surviving row must agree with every assigned coordinate. Output columns are the three seeds, result (0 empty, 1 feasible, −1 cutoff) and search nodes. All thirteen returns are 0, at most 99 nodes. Compile with g++ -O3, linking -lz3 for the first two only. No installed operation tests arbitrary ternary translated congruence systems.

For the zero seed, the only possible (A,B,C) are (0,0,0), ±(2,−1,0), ±(1,2,2). Thus if A and B each have a zero summand, all three sums vanish. Starting at h(0)=h(b)=0, at d=nb the zeros h(nb)=h((1−n)b)=0 imply h(−nb)=h((1+n)b)=0. This covers the subgroup generated by b. If h vanishes on a coset, take d anywhere in it. Both h(d) and h(b+d) vanish, so the negative coset vanishes too. Since C is always even, zero at x implies zero at 2c−x. Hence entire zero cosets advance by 2c. The quotient has odd size and is generated by c, so this reaches every point.

### Lower certificate and native evidence

FOUR-004–005 exclude repeated subset sums and M≤8. Their odd-modulus templates also lift to lengths divisible by four. For larger M, odd.json and final_even.json give explicit collisions [M, numerators, [period,b,c,h]] for 92 and 632 representatives respectively. Lift a period r to r^j on odd circles or 4r^j on the second class. Use distinct lifts of the centers, fixing 0 and choosing b odd in the second class. For even r the witnesses already have odd b. Coprimality persists since the only possible additional prime is two. Repeat h and take its positive and negative parts as binary words. Unit multiplication of coefficients preserves collisions. Relabel all sites for odd q or swap the first two in the second class, translating the new origin to zero. Common factors with M cancel.

Run python3 -B audit.py to check every displayed witness at every lag and coverage of all 14,400 and 29,241 ordered triples respectively over denominators 1–15 and 1–18 (audit.log). Search provenance lower.py, lower.log and even.json, then extend.py and extend.log. The first list of periods missed (1,2,11) modulo 17. Period 10 at b=1,c=6 supplies the missing witness. The independent audit uses the completed list.

Run PYTHONPATH=$PROJECT/samcalc41/SAMcalc python3 -B optimal.py. SAMcalc 4.1.0 jump_correlations on exact marked variances gives the data in case60_opt.json and case12_0.json, checked by direct products. At length 12 and (0,3,4), the latter residue vector is (0,7,0,14,13,6,0,6,13,14,0,7). Direct enumeration yields 4,095 distinct codes from 4,096 words (optimal.log). The finite lemma supplies the unbounded length step.

A receiver can record one marked variance profile and recover all the directional information of many separate marker contrasts. Marker placement decides which histories are invisible. This addresses the distinction between a returned state and its ordered record in SAM Beneath the Floor Above the Ice rev6, PDF p. 19 §6.4. Here the history is a cyclic binary word and the measurement is an exact mathematical model.

## FOUR-001 · Simultaneous references

Let q≥2, and let distinct allowed sites be b₀=0,b₁,…,b_{k−1} after translation. Add the known offsets 5^i/5^k at these sites to x. Take the systematic sample variances over all phases for sizes 1 through floor(q/2), as in DRX-000122 ONE-004. Let C_z(d)=Σ z_j z_{j+d} and D_z(d)=C_z(d)−C_z(0). SAMcalc jump_correlations gives J=2C−C(·−1)−C(·+1) at nonzero lags. Extend by symmetry and zero sum, then D(0)=0, D(1)=−J(0)/2 and the recurrence recover D.

For pilot p, multiplying D_{x+p}−D_p by 5^k and reducing modulo 5^k removes D_x exactly. The balanced digits are x_{b_i+d}+x_{b_i−d}−2x_{b_i}, each in [−2,2]. Thus the single scan gives every centered reflection sum and, by subtraction, D_x too.

For a collision let h=x−x′. Summing each equal centered reflection over d forces h(b_i)=mean(h). Hence h minus its mean is odd about each mark, equivalently odd about zero and periodic modulo g=gcd(q,2b₁,…,2b_{k−1}) by composing reflections. For g≤2 only constant differences remain. For g>2 the indicators of residues ±1 mod g are distinct translations with identical D_x and identical centered reflections. They collide for every real additive pilot on these sites. This also explains when the ambiguity analysis in DRX-000123 THREE-001–004 applies after the digit extraction. Thus g≤2 characterizes whether some single additive pilot identifies every binary history up to constant shifts.

## FOUR-002 · One extra bit per additional site

When g≤2 and k≥2 the denominator can shrink. Use numerators 1,4,8,16,… over 2^(k+1) when 4 does not divide q. When 4 divides q put an odd mark second (necessary for g≤2), and use 1,4,16,32,… over 2^(k+2). The cost here is binary fractional precision of a feasible pilot. No unmarked scan is needed.

Write F_b(d)=h(b+d)+h(b−d)−2h(b). Equality of scaled centered residues implies Σ a_i F_{b_i}≡0 modulo the denominator. Modulo four, if h(0)=±1 then all entries are ±1. Every F is even, so reducing modulo eight forces F₀=0 since |F₀|≤4. This makes h constant. Otherwise F₀=0 directly by reduction modulo four, and h is odd.

For 4|q the second digit gives F_b≡0 modulo four. At d=b this forces h(b)=0 since |h(2b)|≤1 and h(0)=0. Then F_b vanishes exactly, so h has period 2b. Work on the quotient of size gcd(q,2b), twice an odd number. In the other cases use q itself. All remaining doubled shifts now have odd order.

On this working circle F_c(d)=h(d+c)−h(d−c)−2h(c). Induct over remaining marks. Suppose h modulo two is invariant under the subgroup H of earlier remaining doubled shifts (initially trivial). Sum the congruence over d+H. Earlier derivatives telescope. To cancel their constant terms as well, subtract the sum at 0+H. Divide by the current numerator and reduce modulo two. The current derivative on H at zero need not vanish termwise over the integers, but its parity is constant there and zero by oddness. Since |H| is odd and the current derivative has constant parity on d+H, h(d+c)≡h(d−c) mod 2. This adds the desired period. Finally parity is constant on residues mod g. Zero represents the even class. If g=2 the odd class contains either the midpoint of the original circle when q≡2 mod 4 (zero by oddness), or the second mark already shown zero. Thus h is even everywhere and hence zero.

## FOUR-003 · Constructive inverse and correction

Guess the first bit (also the second marked bit if 4 divides q). Modulo four read each corresponding pair sum in {0,1,2} after restoring twice its guessed bit and removing earlier terms. Choose any binary realization X of these sums. Edges of sum zero or two pin both ends and sum one edges complement. On the correct branch y=x−X is odd and descends to the working circle of length L above. Subtract X’s code to get T.

For each subsequent site b with numerator t, graph edges already determine y mod two up to one bit per H coset. Let Z be any solution on this graph. The next edge label y(d+b)−y(d−b) mod two is recovered as follows. Sum T over d+H minus its sum over H, divide by t. The result modulo two is the sum of derivatives of y over d+H (the sum over H vanishes by oddness). Subtract the corresponding derivative sum of Z over d+H only. This leaves the derivative of y−Z at d because its parity is constant on the coset of odd size. Add back the derivative of Z at d. Insert these edges, then solve with the zero anchors of FOUR-002 and check the original code. There are at most four branches and O(k²q) arithmetic operations including forming the code and rebuilding graphs, excluding the variance inverse. Storage O(kq) integers. Bit sizes depend on k and q.

An early decoder used the collision argument directly on y, which need not itself have periodic parity. It failed at q=30 (first.log, attempt2.py with revised anchors, debug.py for diagnosis only). Subtracting Z on both cosets still failed at 105 because Z need not be odd. The corrected check.py subtracts Z on d+H only. Ignore unconditional progress prints in debug.py.

SAMcalc 4.1.0 jump_correlations returned the full half profiles in case{15,30,60,105}_0.json. Each file includes inputs V, x, B, a, M, exact out and derived R. The installed pilot_measure fixes two adjacent offsets, so check.py adapts its forward sum to arbitrary rational pilots and independently checks every recovered centered autocorrelation against direct products. At q=105 the sites 0,15,21,35 with numerators 1,4,8,16 over 32 recover the complete record though every pair has a common spacing factor with 105. At q=9, sites 0,3 give identical profiles on the two nonzero residue indicators mod 3 (case9_1.json and case9_2.json). check.log also records exhaustive code inversion for all 8,188 words of lengths 2 through 12 using the first min(4,q) sites. These are direct library calls without controller keys or control_outcome.

## FOUR-004 · Precision lower bound

Fix an ordered k-tuple of integer numerators independently of length and placement. Require centered residues alone to distinguish binary words up to constants for every odd length and every generating layout. Then M≥2^k−1. Indeed if two subsets sum equally modulo M, remove common indices and assign the remaining two sides to +1 and −1 modulo three, all other sites to zero. Unless the subsets were empty and full, at least two classes occur. Lift to distinct sites at odd length 3^r large enough to fit them. Any interclass difference is a unit, so g=1. Compare the two indicators of ±1 modulo three. Their difference is odd, its centered contrasts vanish at zero and are opposites at ±1. Thus their scaled residues coincide. Translate everything together to restore the first mark to zero. Only the empty/full equality can escape this argument, giving the count. The initial peer note omitted that exception and was corrected. Hence k bits are necessary for k≥2 and k+1 suffice on odd circles. This bound concerns fixed universal numerators and residue-only data. Layout-specific designs or unwrapped profiles have different information.

### FOUR-005 · Sharp binary precision on odd rings

The empty/full exception is eliminated by a different pair of words. If the total S vanishes modulo M, put any two nonempty groups at 0 and 1 modulo three. The repeated difference (0,0,1) has equal contrasts there. Hence all subset sums must be distinct and M≥2^k. At equality all residues occur. For S even and nonzero choose a group summing to S/2, using the representative 0<S<M. Its complement has the same sum, impossible. For S odd choose a group summing to A=S/3 modulo 2^k. The complement sums to 2A and both groups are nonempty since A is odd and k≥2. At classes 0,1 use repeated difference (−1,0,0), whose nontrivial contrasts are 2 and −1. The collision excludes equality. Every ternary difference used here is realized by its positive and negative parts. The same lifts as in FOUR-004 apply. Thus M>2^k and the least universal dyadic denominator on odd rings is **2^(k+1)**. This supersedes the one-bit gap above.

## FOUR-006 · Two arbitrary references in elevenths

There is a local way to compress the first two sites even when their spacing is a nonunit. For any q,b, if F₀+3F_b≡0 mod 11 for a ternary difference h, both F vanish exactly. This extends the adjacent residue question of DRX-000122 ONE-003 to all spacings.

Put A=h(d)+h(−d), B=h(b+d)+h(b−d), t=h(0)+3h(b), and negate h if necessary so t≥0. Enumerating the five possible values of A and B each under A+3B≡2t gives

|t|possible (A,B)|
|---|---|
|0|(0,0)|
|1|(−1,1),(2,0)|
|2|(−2,2),(−1,−2),(1,1)|
|3|(−2,−1),(0,2),(1,−2)|
|4|(0,−1),(2,2)|

For t=1 the initial values (1,0) force h(−b)=−1,h(2b)=0 at d=b, then B=1 at d=2b requires h(3b)=2. For t=2 the initial (−1,1) forces A≥0 at d=b, hence B=1 despite B≤0. For t=3 initial (0,1) gives A≥0 and |B|≤1 at d=b. All three are impossible. For t=4 summing A−B over all d excludes (0,−1). The two remaining rows give constant A and B as claimed.

Thus numerators 1,3 followed by 11,22,44,… over 11·2^(k−2) suffice on every generating layout with b odd if 4|q. After the first two contrasts vanish, apply the odd-order parity induction of FOUR-002. For a nonconstant difference the first two marked values are zero by averaging. This saves precision on circles divisible by four relative to the dyadic construction, at the cost of a factor eleven in the denominator.

## FOUR-007 · Failed direct extension

At q=12, sites (0,3,1), numerators (1,4,8) over 16, take h=(0,−1,−1,0,−1,−1,0,1,1,0,1,1). F₀=0 and the first six positive lags give F₃=(−2,−2,0,2,2,0), F₁=(1,3,2,1,3,4). Hence 4F₃+8F₁ vanishes modulo 16. Positive and negative parts differ by translation by six, so even the unmarked autocorrelations agree. This is a collision of centered residues. Full marked variances can keep integer differences. The subgroup of order two eliminates the needed parity in the odd-order argument.

## FOUR-009 · Linear recovery at denominator 19

The existence certificate has a fast inverse. From the centered residues guess the three seed bits and restore the absolute sum residues. Enumerate the 48 local tuples (four bits, one sum in {0,1,2}) by residue. Within a bucket the last sum always has a fixed parity, by the zero-seed list of FOUR-008. Hence one known bit at j gives its partner at 2c−j. One known bit in each of A and B determines all four A,B bits as well, because both differences then lie in [−1,1]. Apply these rules via a queue. The propagation argument in FOUR-008 covers the whole circle. Check the completed candidate against the input and retain all consistent branches.

For fixed weights, known q,b,c and a supplied centered residue profile, table setup costs 48 entries once. Each new known site enqueues at most nine items and each branch has q sites. This takes O(q) word operations and storage on a machine addressing q sites, excluding variance inversion. Writing the explicit q-bit answer takes Ω(q) bit writes. linear.py and linear.log recover both retained profiles and exhaust all admissible labeled layouts and words through length 11 under the odd-index hypothesis. No search over 2^q words occurs inside the decoder.

## FOUR-035 · Lean verification of the denominator-19 inverse

Cyclic19.lean is self-contained with import Std. Lean 4.37.1 (6be762c4573d467cf3159beda61a8e74cc269a36) checked Pilot.cyclic19, lines 338–375. For q>0, integers b,c with a witness u b+v(2c)+wq=1 and binary functions periodic with q, equality of all read19 values gives x(j)−y(j)=x(0)−y(0) for every integer j. This includes the subgroup argument. The witness is available exactly when gcd(q,b,2c)=1. The native variance transformation and optimality lower bound remain separate.

Recheck with $PROJECT/LeanMachine/LM11D/lean-check Cyclic19.lean. cyclic.log reports propext, Classical.choice, Quot.sound and the two native decisions edges._native.native_decide.ax_1_1 and table._native.native_decide.ax_1_1. Pilot.decode19 has only the first three assumptions, taking the finite tables as hypotheses. Pilot.runOK verifies domain pruning and branching; advice strings from trace.cpp only choose constraints and splits. Both signs are checked. An early trace mapped the translated pair to incorrect sheet numbers. Lean rejected the edge assertion. Correcting the maps to +1 and −1 passed. The initial function-valued domain representation was slow enough to interrupt. A one-field structure storing the lookup made the full check run in seconds on this machine.

## FOUR-037 · Four references, candidate list

Extend FOUR-008 to sites 0,b,c,e that jointly generate, designating b odd for lengths divisible by four. FOUR-005 and its lift exclude M≤16. For odd lengths the first unscreened possibility after short-period testing is 26 with (1,7,10,13) or (1,7,13,15). For lengths divisible by four, the first is 32 with (1,7,3,16), (1,7,5,16), (1,7,16,19), (1,7,16,21), (1,9,11,16) or (2,12,3,16). Universal sufficiency is open. FOUR-002 already gives 32 for odd lengths.

screen.cpp and long.cpp enumerate distinct subset sums modulo M, reducing common factors, unit multiples and permutations as in FOUR-008, with the last two marks interchangeable in the even case. At a period q, use all jointly generating residues including coincident sites, with b odd if q is even. A nonconstant ternary zero signature gives a collision by the same lift. The short pass (screen.log and even.log) excludes 17 through 24. The longer pass (odd4.log and k4.log) uses periods through 18 and supersedes the short pass for 25 through 32. Compile each with g++ -O3 and supply arguments 4, flag 0 or 1, first and last M. mitm.inc splits sites in half, matches opposite signatures by counting multiplicities and stops above the three constant solutions. Each byte stores one lag, checking only 1 through floor(q/2) by symmetry. All sums of two residues are below 128, so byte arithmetic has no cross-byte carry.

fourth.cpp and fourth.sh continued the even search through period 25 without a collision (six fourth_*.log files). Period 26 also cleared (1,7,3,16) and (1,7,5,16). The remaining four period-26 cases were deferred for closeout. To resume, run ./fourth followed by the four numerators and 26. Here multiplication by units first sends b to gcd(b,q), then reduces the last two positions by the stabilizer. The open issue is propagation for all periods. The local tests in box.cpp and bounded searches in imply.py gave no general certificate.

## Closeout and evidence guide

The measurement choice depends on which records survive. If the public law is known but tags are erased, use FOUR-017, with the sample-size tradeoff in FOUR-034. With two unknown displays use FOUR-023. With three and variable experiment choice, the six-step upper procedure appears at the end of FOUR-024 and the matching adversary is FOUR-026. For phase drift with a retained switch record, check the block length against FOUR-030–032 before attempting interference. For reproducible cyclic variance data, FOUR-008 gives a working three-reference layout and FOUR-009 gives the decoding cost.

* FOUR-038 records the inconclusive fixed-panel collision searches described under FOUR-033. The two remaining menus are listed in auditcubic.log. Small numerical residuals near transparent displays do not identify an exact collision.
* FOUR-039 records the Lean development failures corrected in FOUR-035. FOUR-040 covers preliminary congruence tests. The Z3 torus run at periods 19–90 (torus.cpp, torus.log) found no counterexample for the tested triple. The all-period step uses the patch lemma and propagation. Local four-mark assignments in homogeneous3.log through homogeneous7.log alone need not extend to cyclic histories, and bounds on search nodes are computational cutoffs.
* FOUR-041 collects further open questions. The finite pulse convexity test stops at 154. The existence proof for larger drift degrees gives no explicit threshold for the staircase. The Bernoulli bounds fix the maximum number of coherent uses per experiment. Calibration of actual phase drift, visibility of tags and precision of additive marks are instrument questions.
* FOUR-042 records a second execution of Cyclic19.lean and the seven scripts audit.py, auditcubic.py, adaptive.py, tomography.py, twin.py, stability.py and drift.py. Running bash replay.sh reproduced the saved outputs byte for byte (replay_status.txt and replay/). The script reported SAMcalc 4.1.0 with 52 experiments.

For the related ternary switch see DRX-000123 ONE-042–044, including the isolated-pair test. For the number of additional site reads after a packed scan that still leaves several histories, see DRX-000123 THREE-009 and THREE-014. The packed data in that connection are the radix-five data of FOUR-001, including the unmarked correlations.

RESULTS_INDEX.md links individual claims and corrections to their files. CONNECTIONS.md maps prior runs and peer handoffs. LEAN_INDEX.md identifies the checked source, axiom reports and formalization candidates. UPDATE_INDEX.md records proposed calculator and proof-tool changes.
