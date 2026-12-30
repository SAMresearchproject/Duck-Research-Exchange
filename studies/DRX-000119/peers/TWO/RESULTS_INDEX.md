**TWO-001 | Wrapped derivative**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007. F' strictly log concave in log V by theta product. Unique peak b in (1/5,1/4).  
**Artifacts:** REPORT.md §2  
**Priority:** high

**TWO-002 | Single crossing**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. For each nonflat design (J−F)/(sF') strictly decreases through zero.  
**Artifacts:** REPORT.md §3  
**Priority:** high

**TWO-003 | Discontinuous transition**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008–009. B=max crossing lies strictly between b and c. Coexistence at B, separated profiles below, flat alone above. Fourth derivative positive at b.  
**Artifacts:** REPORT.md §§1–4  
**Priority:** highest

**TWO-004 | Finite support**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. Positive r forces finite nonflat maximizing support by analytic first variation. Flat iff Haar. At r=0 second moment suffices.  
**Artifacts:** REPORT.md §5  
**Priority:** high

**TWO-005 | Uniform support bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008–009. Bounded nonflat maximizing support across positive r and all scales, ≤2 for sufficiently small positive r, one for s≤b/2.  
**Artifacts:** REPORT.md §6  
**Priority:** highest

**TWO-006 | Tail estimate**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-003. TWO_LOG_BOUND and TWO_LOG_EVAL4 COMPLETED, 6 log 10 <16.  
**Artifacts:** REPORT.md §7 log.json log.return.json eval4.json eval4.return.json  
**Priority:** medium

**TWO-007 | Binding corrections**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Clock observation. TWO_LOG_EVAL, TWO_LOG_EVAL2, TWO_LOG_EVAL3 REJECTED on incorrect result paths. Replaced by TWO-006. No control_outcome.  
**Artifacts:** REPORT.md §7 eval.json eval2.json eval3.json  
**Priority:** medium

**TWO-008 | Sharp cardinality**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-005. Is two sufficient for nonflat maxima across all positive r? Resolved by TWO-022,027.  
**Artifacts:** REPORT.md §§1,6  
**Priority:** medium

**TWO-009 | Variance floor**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008. K axes, r>0. Var X ≥ v_K and best loss ~ −s²F''(s)v_K/2 at fixed s>B. Strengthened by TWO-010–011.  
**Artifacts:** REPORT.md §8  
**Priority:** medium

**TWO-010 | Conditional convex order**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-009. For any ≤K array the conditional mean of its profile given the Blaschke product has the regular K law.  
**Artifacts:** REPORT.md §9  
**Priority:** highest

**TWO-011 | Unique regular instrument**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-010. Strict convex equality requires regular axes and weights. At fixed s>B regular uniquely wins eventually, also if s min X_regular ≥ c.  
**Artifacts:** REPORT.md §9  
**Priority:** highest

**TWO-012 | Final switch delay**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-011 and TWO-003. Fixed r>0, large K, B_K−B ~ −B²F''(B)v_K/(2λ). Bounded competing support near B.  
**Artifacts:** REPORT.md §10  
**Priority:** highest

**TWO-013 | Terminal Gaussian**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007. Packet scores with pathwise bound V_N admit one final Gaussian top-up even for random information.  
**Artifacts:** REPORT.md §11a–b  
**Priority:** medium

**TWO-014 | Feedback envelope**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-013. For K≥2, arbitrary mixtures dominated in phase distribution by K regular sensitive directions.  
**Artifacts:** REPORT.md §11c  
**Priority:** medium

**TWO-015 | Exact feedback law**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007–008 × TWO-013–014. D_K integral, one pilot message attains interactive value, gap T(1−h)F'(T)π²/(12K²)+O_T(K^-4).  
**Artifacts:** REPORT.md §11,11d  
**Priority:** highest

**TWO-016 | Sparse schedule gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-026–027. TV≤K times fixed TV, asymptotic equality for K=o(min(√I,1/t)). Extended by TWO-019.  
**Artifacts:** REPORT.md §12a  
**Priority:** medium

**TWO-017 | Moderate crossover**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-027. t√I→0 gives D∼4exp(−I)G/π by one pilot. Extended by TWO-019.  
**Artifacts:** REPORT.md §12b–d  
**Priority:** medium

**TWO-018 | Compensated upper bound**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-026–028. Variance deficit equals modulus cost to relative O(b), giving crossover upper bound throughout moderate regime.  
**Artifacts:** REPORT.md §§12c–d,13a  
**Priority:** medium

**TWO-019 | Balanced tree**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-016–018. Same crossover if t²(1+log min(K,√I))³→0 by balanced tree and full phase reconstruction.  
**Artifacts:** REPORT.md §13b–c  
**Priority:** highest

**TWO-020 | Long learning regime**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-028 × TWO-019. Determine sharp growing-list gain outside §13 hypothesis when learning costs accumulate.  
**Artifacts:** REPORT.md §13c  
**Priority:** medium

**TWO-021 | First harmonic screen**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-009. Preliminary endpoint differences −0.000423 and 0.000237 replaced by TWO-022.  
**Artifacts:** REPORT.md §14d  
**Priority:** medium

**TWO-022 | Weak switch enclosure**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-021. Full series bisection B(0) in (0.32522396608713519,0.32522396608713568).  
**Artifacts:** REPORT.md §14a,d weak.py weak.log replay.sh  
**Priority:** highest

**TWO-023 | Weak imbalance exclusion**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-009 × TWO-022. Bessel derivative has upward zeros at crossing. Only d=0,1 can win.  
**Artifacts:** REPORT.md §14b–c  
**Priority:** highest

**TWO-024 | Positive signal screens**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-008. NumPy truncation to j=1,3 for exploratory margins. First unused X definition superseded by second, checks replaced by TWO-025.  
**Artifacts:** REPORT.md §15e explore.py explore.log check_low.py  
**Priority:** medium

**TWO-025 | Endpoint enclosures**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-024. SAMcalc grid and derivative allowances cover all p≤.046. Pure-flat difference changes sign between u=1.50 and 1.54.  
**Artifacts:** REPORT.md §15b,e replay.sh all_axes.py all_axes.log  
**Priority:** medium

**TWO-026 | Speed and distribution**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-008 × TWO-002. Concave angular speed implies a single CDF crossing for every nonsingle vs pure.  
**Artifacts:** REPORT.md §15a  
**Priority:** highest

**TWO-027 | Exact fixed optimizer**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-025–026. All r, only pure below B and flat above B with precisely both at equality. Resolves TWO-008, strengthens TWO-005.  
**Artifacts:** REPORT.md §15c–d  
**Priority:** highest

**TWO-028 | Every finite cap**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-009–012 × TWO-027. r>0 and K≥2: only pure or regular K, B_K strictly decreasing to B. Supersedes eventual restrictions.  
**Artifacts:** REPORT.md §16 all_axes.py all_axes.log  
**Priority:** highest

**TWO-029 | Pure transform**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-022 × TWO-027. E exp(−v/P)=exp(−v(1−w)) erfc(w√(v/(1+w))).  
**Artifacts:** REPORT.md §16  
**Priority:** medium

**TWO-030 | Signal monotonicity**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-028–029. On switch rectangle −.025<D_w<−.003 and .041<D_u<.091. Normalized B_K strictly increases, physical τ_K decreases in r.  
**Artifacts:** REPORT.md §17a switches.py derivative.log run_switch.sh  
**Priority:** highest

**TWO-031 | Switch table**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-030. 25 interval rows. At r=1 τ∞≈3.83498200964 vs τ₂≈3.83789352658. Refines TWO-022 at r=0.  
**Artifacts:** REPORT.md §17b switches.py switches.log run_switch.sh  
**Priority:** highest

**TWO-032 | Defective seven-reading searches**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-046–047. 85 rotation search ended at 25, partial 86 at one hole, mixed opening inversion at 39. Superseded for seven readings by TWO-036.  
**Artifacts:** REPORT.md C10 start.cpp start.log partial.cpp p86.log mixedinv.cpp m193.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-033 | Frozen coloring core**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-047. Blocking alternatives stabilized at 1793 representatives after removing one conflict endpoint, staged core left one. Motivated TWO-034.  
**Artifacts:** REPORT.md C10 ice.cpp ice.log inspect.cpp inspect.err staged.cpp stage86.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-034 | Signed walk square**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004 × S-THREE-033. Nonoverflow C=(3−i)c separates two walks of count M_l. For l=6 found 258 max-size cliques by schedules including 170 forming 85×85.  
**Artifacts:** REPORT.md C1–2 cliques.py lattice.py hidden.py (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-035 | Binary rank coloring**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-034. Latin sum modulo M_l separates even arbitrary schedule switches on the regular square by non-touching strand differences.  
**Artifacts:** REPORT.md C3 rank.py (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-036 | Seven readings solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-THREE-046 × TWO-035. B(7)=255. 44,130 updates, zero collisions over 128 schedules.  
**Artifacts:** REPORT.md C4 lat85 code255 lat85.log cert.cpp cert.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-037 | Overflow correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-035. Unadjusted sum fails at two positions. Product suggestion superseded by TWO-038 for inversion symmetry.  
**Artifacts:** REPORT.md C5 auto.py outbox.jsonl (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-038 | Terminal overflow formula**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-035. Every l≥2, allow unrestricted last prefix step on both strands by virtual pair (H,0) or (0,e).  
**Artifacts:** REPORT.md C5 ext2.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-039 | Stale path correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-038. Initial path return omitted later digits. Assertion detected, corrected in ext2.cpp and verified by TWO-040.  
**Artifacts:** REPORT.md C6 ext2bug.cpp test6bug.log test6bug.initial (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-040 | Seven recheck, eight solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. B(8)=513 after 747 updates. B(7) alternate after 190. Independent zero collisions across 976424166 and 50511420 edges.  
**Artifacts:** REPORT.md C6 test6.log test6.check fix171.log fix171.check direct.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-041 | Nine readings solved**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. B(9)=1023, all 18846842184 conflicting prefix pairs checked.  
**Artifacts:** REPORT.md C7 fix341.log fix341.check fix341 direct.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-042 | Local continuation failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-038. State-only continuation restrictions hit empty candidate sets. Global extension remains possible via TWO-043.  
**Artifacts:** REPORT.md C10 exact.py flag.py full.py domains.py suffix.py (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-043 | Circular offset lifting**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-038. For every regular opening, two arbitrary subsequent prefix positions handled by 729 type offsets, gap indices 2,3,4. 6750 edges checked at four base scales.  
**Artifacts:** REPORT.md C8 verifylift.py verifylift.log i2_1 i2_2 i2_4 i2_8 i2_4.lift i2_8.lift (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-044 | Alternative slope and suffix trials**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-043. First circular orientation failed at tested base scales. Exact integer starts replaced it. Longer template searches only partly succeeded.  
**Artifacts:** REPORT.md C10 round.py nest.py c2.log nest3_*.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-045 | Relaxed opening failures**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-035. Six-prefix 43-label searches left 122 and 62 orbits. Second feeds TWO-046. No six-prefix impossibility inferred.  
**Artifacts:** REPORT.md C9–10 r43.log rr43.log rs43.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-046 | Repair after extension**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,035 × TWO-045. 86 relaxed labels at length 7 give all n≥8 bound 258·2^(n−7), asymptotic upper ratio 129/128.  
**Artifacts:** REPORT.md C9 gr86 gr86.log gr86.check bitcheck.py bitcheck.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-047 | Sparse certificate**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-046. 124 base defects lead to 959 child defects repaired with 1421 changed labels, 440278 verifier comparisons after base check.  
**Artifacts:** REPORT.md C9 rs43.count rs43.edges sp86 sp86.log sp86.check sparse.cpp sverify.cpp (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-048 | General blind optimum**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-041,046. Is B(n)=2^(n+1)+(−1)^n always? Full unrestricted result here through nine.  
**Artifacts:** REPORT.md C1–9 (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-049 | Gap necessity**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-043. Every forbidden offset difference is realized by complementary walked strands with a shared exposed coordinate. Exact criterion in the rank-offset family.  
**Artifacts:** REPORT.md C8,C11 (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-050 | Eventual parity decision**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-049. Simple cycle intercepts after tripling bounded by 2V for V=9^(d+1). At L>2V feasibility depends only on parity and implies a slope lift.  
**Artifacts:** REPORT.md C11 (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-051 | Three-step arbitrary suffix**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-049. Each t≥1 and d=3, alphabet 3M_l exact on the restricted source. 133392 type edges checked per base, lifts at 4 and 8.  
**Artifacts:** REPORT.md C11 verify3.py verify3.log i3_1 csi3_2 csi3_4 csi3_8 csi3_4.lift csi3_8.lift (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-052 | Other offsets and four-step trials**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-044,051. Additional d=3 zeros, unsuccessful slope at 2. d=4 search zeros at 1,2 and best 61,236 at 4,8. Relaxed circular trial residual 20.  
**Artifacts:** REPORT.md C10–12 csnest3_2.log csnest3_4.log csc3.log make3.py nest4.py n4_*.log near28.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-053 | Compact sparse variants**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-047. 1453 and 1474 changes, 459400 and 465022 checks. Replay of all main certificates.  
**Artifacts:** REPORT.md C12 rapid.cpp compact.cpp rp86.check cp86.check certificates.sh replay.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-054 | Schedule-blind encoder and decoder**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-036,040,041,046. SAMcalc 3.4.0 all 189 rows, seeded examples lengths 7–10,19,40 and alternating zeros.  
**Artifacts:** REPORT.md C12 codec.py codec1.log codec.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-055 | Defective eight-step seed**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-045–047. 171-color initial seed 36558 bad pairs, stopped search at 14254 orbits. Repair on full graph leaves 10543 with 93951 changes.  
**Artifacts:** REPORT.md C13 r8.cpp r171.log r171.initial record.cpp base8.count repair8.cpp p8.log update.cpp b8.count (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-056 | Longer sparse attempts**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-055. 342 labels best 10812 last 10814. Spare 343 leaves 1227 verified collisions, checked 260570568 comparisons.  
**Artifacts:** REPORT.md C13 cp342.log s343.log defects.cpp s343.check s343.edges (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-057 | One-label repair obstruction**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-056. 2454 endpoints, inconsistent variables 2126 full and 1886 relaxed. Earlier partial read failed size assertion. One fresh label alone impossible with all unmoved labels frozen.  
**Artifacts:** REPORT.md C13 cover.py full.log rel.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-058 | Exception code**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-055. 10494 exceptional prefixes colored with 21 extra labels. Under uniform trit pairs opening entropy below log(171.5) nats. TWO_ESCAPE_COST and TWO_ESCAPE_EVAL both COMPLETED, absent control_outcome.  
**Artifacts:** REPORT.md C13 escape.py esc escape.log and peer root ent.json ent.return.json enteval.json enteval.return.json (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-059 | Bit bias and entropy exploration**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,006. Two-step one counts 38–40. Approximate fixed and adaptive estimates, mask 7 deficit 0.00075818 nats. Bounds superseded by TWO-061.  
**Artifacts:** REPORT.md C14 bias.py bias.log orient.py orient.log adapt.py adapt.log stream.cpp stream.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-060 | Child weight correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Carry observation. TWO-059. Assertion caught missing factor nine from transition multiplicity. Corrected in TWO-061.  
**Artifacts:** REPORT.md C14 streambug.cpp streambug.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-061 | Adaptive strict entropy gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004,006 × TWO-059. For independent uniform inputs greedy six-step reset entropy limsup ≤log2−.000750 nats vs liminf ≥log2−.000740 for all 8192 fixed neighbor tables.  
**Artifacts:** REPORT.md C14 components.py comp streamcert.cpp streamcert.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-062 | Optimal adaptive stream rate**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. TWO-061. Best asymptotic entropy over past-dependent choices of neighbor bit tables unknown.  
**Artifacts:** REPORT.md C14 (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-063 | Information-priced pilot**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. 116S/S-THREE-007–009,026–028 × TWO-015. Limiting model, phase uniform, I≤R nats. D=inf_{β>0}(log max_ν Z_ν+R)/β by rotating tilted posteriors.  
**Artifacts:** REPORT.md I1–2  
**Priority:** highest

**TWO-064 | Pure templates**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-027,063. Pure maximizes Z at s≤B for every β and at sufficiently large β for each s>0.  
**Artifacts:** REPORT.md I2  
**Priority:** medium

**TWO-065 | High rate**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-064. F(T)−D ∼ πα exp(−2R)/(2e). Hard list ratio πe/6 at K=exp R.  
**Artifacts:** REPORT.md I3,§11  
**Priority:** highest

**TWO-066 | High precision**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-063. Limiting negative log loss divided by s is π² Q(R)/8, Q best upper quantile of mass exp(−R).  
**Artifacts:** REPORT.md I4  
**Priority:** highest

**TWO-067 | One bit threshold**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-066. For R≥log2 use pure quantile (a²/μ)q(sin²(π exp(−R)/2)). At r=0 below that Q=1.  
**Artifacts:** REPORT.md I5,§11c  
**Priority:** highest

**TWO-068 | Essential singularity**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-066. Each fixed r>0, Q>1 at any R>0. R log(Q−1)→log p using a regular polygon bound and positive density from a sine vector.  
**Artifacts:** REPORT.md I5,§5  
**Priority:** highest

**TWO-069 | Strict mixed gain**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-067,068. For r>0, 0<R<log2, Q strictly exceeds both pure and flat. Orthogonal admixture raises pure boundary. Extends small R argument.  
**Artifacts:** REPORT.md I5–6  
**Priority:** highest

**TWO-070 | Every optimizer finite**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-068. r>0 and 0<R<∞. Separation on finite threshold set forces finite axis support.  
**Artifacts:** REPORT.md I7  
**Priority:** highest

**TWO-071 | Diverging support**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-010,070. Multiply Blaschke product by z to give constant conditional mean. K≥sqrt(1−r²a²)/(exp R−1), superseding partial fiber bound.  
**Artifacts:** REPORT.md I7,§§8–9 outbox.jsonl  
**Priority:** highest

**TWO-072 | Small-rate construction**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-068. Unitary moment matching through n−1 yields ≤(1+o(1))/R atoms attaining logarithmic gain equivalent.  
**Artifacts:** REPORT.md I7  
**Priority:** highest

**TWO-073 | Exact cardinality**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Clock observation. TWO-071,072. Least number of axes attaining Q below one bit at r>0 remains open.  
**Artifacts:** REPORT.md I7  
**Priority:** medium

**TWO-074 | Unreachable enlargement**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** Carry observation. 116S/S-ONE-004 × TWO-061. Original bits give 31 closed pairs if reachability ignored. All three extras unreachable. Pairwise feasibility tested separately. Superseded by TWO-075.  
**Artifacts:** REPORT.md C10,C15 allowed.py allowed.log bip.py bip.log pat.log larger.log (files under carry/ except root outbox.jsonl)  
**Priority:** medium

**TWO-075 | Enlarged carry invariant**  
**Status:** Unconditional  
**Summary & key equation(s):** Carry observation. TWO-074. Of 4096 masks up to complement, 3600,480,16 admit reachable closed sets of 28,30,32. Mask 9 uses original tag. Excuses 3,701,228,2 defects respectively in rs43, r171.initial, b8, s343.  
**Artifacts:** REPORT.md C15 components.py comp larger.py larger.log (files under carry/ except root outbox.jsonl)  
**Priority:** highest

**TWO-076 | Speed normalization correction**  
**Status:** Unconditional  
**Summary & key equation(s):** Clock observation. TWO-026. The angular speed has denominator √(1−h) instead of 1−h by inverting q. Concavity and crossing unchanged.  
**Artifacts:** REPORT.md §15a  
**Priority:** medium

**TWO-077 | Raw return correction**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** Replay. TWO-006,058. Human-readable views include trailing text, triggering JSON extra-data failure. Replaced with the full archived JSON. Four COMPLETED, control_outcome absent.  
**Artifacts:** REPORT.md Reproduction ent.show.txt enteval.show.txt audit.py audit.log  
**Priority:** medium

**TWO-078 | Reproduction check**  
**Status:** Unconditional  
**Summary & key equation(s):** Replay. TWO-022,025,031,053,054,055–058,061,075. Eight clock and carry logs and ten late comparisons matched. Removed unused cp342 branch without changing codec examples.  
**Artifacts:** REPORT.md Reproduction closecheck.sh closecheck.log carry/verify_late.sh carry/verify_late.log carry/codec_trial.py carry/codec_clean.log  
**Priority:** medium

