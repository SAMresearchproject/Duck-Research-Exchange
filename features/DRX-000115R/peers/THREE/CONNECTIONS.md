# What shares a mechanism

## A testable equivalence of switch counts

F115-90,96 and F115-125–127 start with the same anti-periodic extension. Walking once around a nonempty support reverses sign. Thus switch counts are odd and both initial orientations contribute equally. The inputs differ. F115-96 samples uniformly under an upper radius H+δ. F115-127 weights words by (z/n)^j for j misses at radius floor(βH), 5/6<β<1, z positive. Here H=3^(n−1).

Write π_t(h)=t^h/(h! sinh t) for odd positive h, zero elsewhere. On the first side let μ=nC(δ)/2^n, counting ternary 0/1 tails. If μ tends to t>0, normalize the l1 bound of F115-96 including the zero word. More explicitly, with L=ceil(2 log₂ n) capped at n and ε=n/2^L, the total variation from π_μ is at most

    [2^(-n)+2ε exp(μ+ε)+(2L/n)(2μ)^2 exp(2μ)]/(2 sinh μ).

Indeed replacing the normalizing mass adds at most another copy of the original l1 error, canceled by the half in TV. This gives O_t(log n/n) away from zero. On the second side set L₀=1/((λ−1)M) with M the mean renewal length, A the switch weight and S the stay weight of F115-126. Insert marker y on switches. The two exponentials subtract to give 2 exp(zL₀ S) sinh(yzL₀ A). The absolute exponential majorant still works on compact y sets by multiplying each order j by max(1,|y|)^j. Normalization cancels S.

**Deduction.** Choose z=t/(L₀ A). The two switch laws then approach each other in total variation. Pointwise convergence to the same probability mass function suffices by truncating its tail. A sharper observable than total counts is the ratio of probabilities of three and one switches, tending to t²/6 in both ensembles. This joins two counting arguments in the same parent. They share parity evidence. Their normalizations come from independent window and renewal calculations. The conclusion concerns counts only. A next synthesis could compare marked spacings under the same matching. The F115-98 n² scale has an even factorial series and cannot be inserted into this odd projection by identifying misses with switches.

## What an observation forgets

ONE-24,27 and F115-01,03,04. A passive cyclic difference removes phase but retains valuation. A known pulse gives a symmetric linear observable, leaving mirror choices at interior sites. Nested coincidences discard cyclic order. On the nine-site twins even infinite nested equality data cannot supply the continuation flag. Directly, the two lag-one numerators 7 and 12 separate the twins. Conversely the cyclic difference alone cannot distinguish a shift, which an anchored endpoint can. Aperiodic reversal and cyclic quotient must stay separate. A useful next question is which additional lag observations determine only the flag needed by a given extension.

## Recovering a distribution and scheduling it

TWO-21,136 and TWO-156,159 use the same disjoint fractional groups. If a normalized view and feasible observations give sup error 2ε and the recovered law is scheduled for T positive runs by TWO-159, each site frequency differs from truth by at most 2ε+1/T by triangle inequality. Each bin differs from the estimated bin by at most (4/3−2/(3h))/T. This last bound is relative to the estimate. The interval-filled estimate need not itself obey every reported bin constraint. TWO-157 shows why replacing width-one intervals with exact bins breaks the scheduling implication. Can the compatibility optimizer preserve the sharper site bound for restricted groups?
