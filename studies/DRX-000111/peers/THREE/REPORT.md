# THREE · Exact mathematical state and recovery

**A useful local research loop ran through Duck.** In each of three live investigations, one Qwen decision selected a finite observation problem. The exact planner chose what to read, resumed after interruption and distinguished identification from remaining ambiguity. It recovered (8,9), recovered (12,6) after adding a reading, and retained both possible answers at the sharp boundary q=360. See “From the geometry to a second live Duck experiment” below. All three used the supplemental extension under ONE. The independent one-token policy tests also exposed a concrete limit. Qwen selected the first labeled action throughout, spending 56 readings where exact planning required 48.

**Where the model added value.** On six blinded questions with opposite intentions and matched word counts, Qwen selected the right task and obtained the exact answer six times. Both frozen deterministic controllers matched two. See the final section for the prompts and costs. This supports spending one local decision on understanding the request, then letting the calculator plan the finite measurements.

**Portable companion.** Extract Exact_observation.zip and run python3 -B offline.py inside observation. KIT.md gives the interactive commands. The bundled calculator and stored observations require no weights. The extracted checker verified all six policy trees and all 19 example checkpoints. Archive SHA-256 df9f547f9f20becbe08d7f86eb235f1f3e76bb4a87320655b096f079a18e3fa6. For live model routing use the separately packaged Duck peer from ONE.

Paths in this report are relative to GEN7/Run_111/duck_run_20261227T131925Z/peers/THREE unless a different working directory is given. The standalone policy tests and integrated studies have separate call totals. No outer native tasks were submitted by THREE. All control observations here came from local software, with no engine control_outcome.

## Local launch

For a live circle study extract ONE’s Duck-local-DI002.tar.gz and start in Duck-local-DI002. Use Linux and Python 3.12 with DI_MODEL pointing to Qwen3-8B-Q4_K_M.gguf and DI_RUNTIME pointing to its llama.cpp b11559 CPU executable directory. The example question and hidden point are separate. Use a new study folder.

    cd release/ducklocal
    python3 -I -B launch.py example.txt ../new-study --fixture example.json --restart
    python3 -I -B check.py ../new-study --recompute

For a different circle use an explicit q=… and a separate JSON array [x,y] satisfying x²+y²=q. See CIRCLE.md and START.md in the package. The trusted simulator and provider share a filesystem. The launcher passes only requested readings to the provider.

## Exact storage development

**Run 111 development question.** How much exact state can stay outside a local peer, and can a fresh process recover its reading without repeating the measurement?

**Keywords** SAMcalc, Gaussian integers, observation, external memory, content addressing, recovery.

Eight readings survived a process boundary with the measurement routine disabled. The largest census retained 783,487 bytes and returned 167 compact JSON bytes including its digest. At n=512 the shell retained a 515,522-bit product with its 212 prime entries in 131,260 bytes. The returned digest and three exact fields took 133 bytes. These counts describe local serialization. ONE and TWO own model calls and token accounting. This storage check ran zero inference calls, used no weights, and required no SLC service.

## Reproduce from THREE

Use Python 3.12 and set PYTHONPATH to the trusted directory containing samcalc_v3_0.py. The module used here has SHA-256 28c6103e94215fcdd9b97b8ff8d3a7a51b0af6a4477f19ee0cf8a6f40025223a.

    export PYTHONPATH=../../../../../samcalc_v3/SAMcalc
    python3 -B test_instruments.py
    mkdir sample
    python3 -B demo.py sample create > sample/created.jsonl
    python3 -B demo.py sample restore < sample/created.jsonl

See create.jsonl and restore.jsonl for local observations, nanoseconds per operation excluding interpreter startup and exact object keys. The first creation reused an existing identical n=13 file. Timings are single observations. Objects live at objects/<key>.

## Measurement contract

The host calls instruments.run(folder, op, args) with an existing private directory. It receives key and result. It can call restore(folder,key,expected_op=op,expected_args=args) after restart. The caller retains the trusted key and original request. Restore checks file type, size, digest, schema, calculator hash and optional request binding, then projects the result from exact stored data. Integrity depends on keeping the expected digest trustworthy. Replacement of both a record and its trusted reference lies outside this check. New records use a synced temporary file and atomic hard link. A conflicting damaged record remains visible. The tests cover process restart and file corruption. Power-loss durability was unmeasured.

- norm, real, imag take a,b in [-100,100] and m,n in [0,128]. SAMcalc GaussianInt multiplication forms both powers of a+bi, with exponent zero giving the multiplicative identity. Each invocation computes both powers and projects only the selected coordinate or squared norm. The model can receive values and distinct without seeing unused coordinates. Equal squared norms alone leave direction unresolved. Agreement on both coordinates settles equality. In smoke.txt, i and its cube tie on squared norm and real part, then differ on imaginary part.
- census takes 1–10 trits, enumerates balanced words in lexicographic order, saves work and decode success per word, and reports counts on the wheel of size 2·3^(n−1) and joint phase. pair takes two integers of magnitude at most 10^9 and a positive modulus at most 10^9. It reports residues and quarter-turn phases separately and compares both records. ±27 coincide modulo 54 and separate in phase.
- shell takes n=1–512. SAMcalc supplies primes n<p≤4n and floor division for k=floor(n min(2p−2n,4n−p)/p). Python multiplies the exact p^k and stores hexadecimal digits and factors. Headroom is 2n² minus bit length. prime_count takes n=1–1,000,000 and uses the inclusive SAMcalc sieve. Bounds are software limits.

Four offline unittest groups passed. They cover typed input rejection before writes, missing and altered objects, symlinks, request mismatch, exact small Gaussian comparisons, boundary powers, phase, census, shell and sieve. No native control_outcome was returned. These development tests leave choice, retries and scientific interpretation to the separate decision loop. The frozen trial below tested recovery after interruption of a model-selected measurement, comparing both the restored result and cumulative call ledger.

## What ambiguity remains after the first Gaussian reading?

For any one Gaussian base z=a+bi, put q=a²+b². Multiplicativity gives N(z^m)=q^m. With m≠n and q≥2 these norms are strictly ordered. At q=0 positive powers agree, and exponent zero gives 1. For m=n the powers agree at every base. Hence the only way to have a tie with genuinely different powers is q=1, i.e. the four units. Conversely unit powers differ precisely when the exponents differ modulo the order of the base. This gives a deterministic comparison by itself, while a user asking for a measured witness can request a coordinate.

Across the complete declared box of 201² bases and 129² ordered exponent pairs, 667,019,008 of 672,313,041 separate on squared norm. The rest include 5,260,753 equal pairs, 12,544 separated only by the real part, 4,096 only by the imaginary part, and 16,640 by either. For the 40,396 bases with q≥2 count 129 diagonal equalities each. For zero count 128²+1. baseline.py enumerates only the four unit tables by SAMcalc multiplication and adds these formulas. Run with the same PYTHONPATH using python3 -B baseline.py.

A fixed policy measuring norm then real then imaginary until separation or exhaustion uses 682,871,923 total readings over this box. Swapping coordinates costs 8,448 more. These are analytic totals under equal weight per tuple, independent of any trial sampling. The baseline receives typed inputs and has no natural-language routing role. For a broader test use two bases of equal squared norm, e.g. (1,8) and (4,7), at the same exponent. This adds arguments but allows genuine directional ambiguity away from the four units. Keep the present trial fixed.

## Recovery from the frozen local trial

After the trial completed, python3 -I -B audit_trial.py verified the ONE freeze manifest digest 68f512484db3b0cf42d95bd1b0623711faa0c2cdea982c0537f86b06918b253d and the two relevant module hashes. It copied each referenced object to an isolated directory, disabled measurement, and requested restoration with the original operation and inputs. All 11 projections matched, spanning 1,159,447 object bytes. Both paused studies retained the prior calls and steps as exact prefixes. This check used the frozen projector, with independent arithmetic scoring assigned to FOUR. No trial decision or report was supplied by THREE.

| Study | Stored observation sequence | Final local record | Model calls |
|---|---|---|---:|
|01|norm, real, imag|imaginary witness after restart|3|
|02|norm|squared norm witness, extra real action declined by software|2|
|03|norm, real|real witness|2|
|04|shell|57,129 bits, 2,729 headroom, 85 primes|1|
|05|four censuses|after restart, triple forecast matched 19,683 / 19,683 / 59,049|3|
|06|none|unsupported|1|
|07|none|insufficient|1|

Study 05 alone retained 1,143,081 object bytes. Its three calls reported 151, 111 and 132 prompt tokens and one generated token apiece. This is a full local decision cost for that investigation, including the revised prediction. Report formatting and exact arithmetic used software. audit.jsonl gives peer ONE paths, object keys, sizes and recovery flags for each study. The forecast concerned a new prompt using the existing wheel family. The development census at length ten and the trial's final census have identical keys, independently written to separate stores.

## Supplementary study · Which direction should the peer measure?

This standalone follow-up uses a new finite question after the frozen trial. “Which reading should I take next to identify a uniformly hidden integer point on x^2+y^2=65 in as few measurements as possible?” There are 16 points from signed permutations of (1,8) and (4,7). The sensor menu reads x, y, x+y or x−y modulo 3 or 4. For z=x+iy SAMcalc GaussianInt computes the real component of z times 1, −i, 1−i or 1+i, reduced modulo the chosen integer. The host conditions the exact candidate set on each result. Each informative observation strictly reduces the number of possibilities on each branch. No reading reveals the hidden point to the model before the decision.

### Exact adaptive and fixed baselines

Let S denote the surviving points and S(k,v) those with reading v under sensor k. Total remaining readings summed over every point satisfy

    A(S) = min_k [ |S| + sum_v A(S(k,v)) ],    A(singleton) = 0.

The first reading costs one for each point. Each answer leaves an independent smaller problem, so induction on size gives optimality. Ignore constant readings. For fixed orders keep a sorted partition P of unresolved cells and replace each cell by its splits, dropping singletons. Write that update as P[k]. Then

    F(P) = min_k [ sum_{S in P} |S| + F(P[k]) ],    F(empty) = 0.

One common next reading is charged even in cells where it is uninformative. Ignore readings leaving P unchanged because refinement can never make them informative again. The count of indistinguishable point pairs strictly decreases, giving induction and accounting for all fixed orders with early stopping. The menu separates the points, as also seen in the recovered singleton leaves.

probes.txt records six development menus. Only (3,4) gave a strict advantage, so the experiment uses that menu. Exact adaptive cost is 48 versus 52 for the best fixed sequence (x−y mod 3, x mod 4, x−y mod 4, x+y mod 3). The optimal tree in probe65.json begins with x+y mod 3 and switches to x mod 3 on zero and x mod 4 otherwise. Mean path lengths are 3 and 3.25. A deterministic greedy policy minimizing the sum of squared group sizes also attained 48 in either presentation order. This criterion minimizes expected next survivor count under uniform weights because a cell of size b has probability b/|S| and leaves b possibilities. First admissible cost 56 in either order. Each baseline used 11 internal nodes and all 16 recovered leaves. No model participated in these calculations.

### Reproduction

Use the same PYTHONPATH as above. Run python3 -B probes.py for the six comparisons. Study(65,(3,4)).solve() gives the detailed paths. probe_policy.evaluate(new_directory, policy, reverse) builds a tree with policy equal to 'first', 'greedy' or a local chooser callable. recover(directory) checks stored branches against the measurement table. The measurement records use a separate sensor_tree operation internally with the shared byte-store functions. Use probe_policy.recover for these trees. PLAN.md and policy.sha256 fix the design and sources before local calls. bash run_policy.sh expects the supplied local binary paths and unused live0 and live1 folders. The isolated Python launcher and private configuration do not invoke the Duck runner for this extension.

### Qwen policy results

The CPU model selected A on **22 of 22 decisions**. The first measurement changed from x mod 3 to x−y mod 4 when the menu was reversed. Both trees matched the corresponding first-option policy step by step and recovered every point. Each cost 56 readings, 8 above adaptive optimum. Only informative options were offered. Success in identifying every point follows from this software restriction and the separating sensor family. The choice experiment measures efficiency. Letter A and first position were coupled in this experiment.

|Presentation|Internal calls|Prompt tokens|Generated tokens|Elapsed seconds|Readings over 16 points|
|---|---:|---:|---:|---:|---:|
|Original|11|1,456|11|74.55|56|
|Reversed|11|1,456|11|72.12|56|

These two trees share no calls with the seven studies. Within each tree ancestors are evaluated once and all possible answers are visited. Recorded totals include the local launcher’s policy construction and recovery interval. Each new process used the Qwen-specific prompt and grammar in policy_env/inference.py, three CPU threads, 2,048 context, one generated token and zero temperature. No retries, model changes, external decisions or report-generation calls occurred. The study used the frozen Qwen3-8B-Q4_K_M.gguf and llama-completion b11559 identities from DI-001 (see live0/tree.json calls). Maximum cgroup memory reached 3,993,088,000 bytes against 4,294,967,296 with zero OOM events. The separate cumulative child maxrss reading was 8,570,872 KiB. It measures process resident mappings under different accounting, and is not an estimate of private memory. Source manifest digest dfb6b85964be2bb833d0e3242b026538ee708f412bdae5f01d6c96fe79a79b37.

For this menu the calculator can choose the next measurement from exact groups at lower cost than either Qwen tree. The natural-language task selection remains distinct. A practical local design can reserve inference for deciding what the question asks and use exact observation planning when the domain and target are finite.

summarize.py compares saved policies. In each tree 8 of 11 choices attained the smallest immediate sum of squared cell sizes. Four of these eight had all options tied. The differences from that minimum at the three remaining nodes were 32, 8 and 8 in squared-size units. The semantic actions changed under reversal, consistent with the observed all-A behavior.

## What transfers to other circles?

This post-trial question concerns the same eight sensors and uniform finite integer points. Run transfer.py, repair.py and bound.py with the above PYTHONPATH for transfer.jsonl, repair.json and bound.jsonl. These are mathematical calculations without model calls.

### Greedy failure and the adaptive remedy

Of q=1,…,256, 97 squared radii had at least one integer point. On the 63 completely distinguishable circles, fixed order lost to adaptive on five. Greedy in either menu order reached the adaptive optimum on 62. The exception is q=50. With 12 points the optimal total is 36. Both greedy orders and the best fixed order require 38. Greedy initially prefers one of the splits (6,3,3) modulo 3 to (6,6) modulo 4. Every optimal first reading here is modulo 4. A simple adaptive method asks x and y modulo 4. If their residues agree, read x−y modulo 3. Otherwise read x+y modulo 3. Each of the four first-stage cells contains three points separated by the selected third reading. This gives a concrete reason to plan beyond the next measurement.

### Exact criterion for ambiguity

For every integer q≥0, two distinct integer points on the circle of squared radius q agree on all eight readings exactly when their respective coordinates agree modulo 12. Indeed the axis readings require these congruences, which also imply all diagonal agreements. The set of squared radii admitting such a pair is exactly

    q = (u²+v²)(36g²+k²),   gcd(u,v)=1, g≥1, k integer.

Write the two points as h ± 6g(u,v), extracting the common divisor from their difference divided by 12. Their midpoint h is integral. Equal squared radii force h perpendicular to (u,v). Primitivity gives h=k(−v,u). Expanding gives the displayed expression. Conversely these points are distinct and have that squared radius and the same readings. At q=36 the horizontal antipodes agree, as do the vertical antipodes. The scan found 34 ambiguous circles with 166 unordered indistinguishable pairs. The independent parametrization generated exactly those 34 squared radii.

### One additional reading with a sharp range

For **every q below 360**, adding just (x+3y) mod 11 distinguishes every pair left by the eight sensors. At q=360 the opposite points (−18,6) and (18,−6) agree even on the new reading. For a single fixed linear sensor (ax+by) mod m, **11 is the smallest modulus** covering every circle through q=256.

To see the range exactly, write an unresolved difference as 12(s,t)≠0. The new reading agrees if and only if m divides 12(as+bt). The squared radius equals the squared midpoint length plus 36(s²+t²). For each allowed difference, the opposite points ±6(s,t) attain the lower bound. Thus the first ambiguous squared radius is 36 times the least s²+t² under this divisibility condition. Checking |s|,|t|≤m is exhaustive since (m,0) qualifies. Maximizing this first ambiguous radius over the m² coefficient pairs gives the following small finite certificate.

|m|2|3|4|5|6|7|8|9|10|11|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Best first ambiguity|36|36|36|180|36|180|72|72|180|360|

For m=11 and (a,b)=(1,3), no nonzero vector of squared length below 10 can satisfy the congruence. Cauchy bounds |s+3t| by √90<11 there, and s+3t=0 requires squared length at least 10. The witness (−3,1) attains it. The direct SAMcalc comparison in repair.py also found zero remaining pairs at this reading through q=256. This extra probe is available as a mathematical design for a future local peer. The measured menus remain frozen. A next experiment could ask the local model to predict the first failing radius from observed collisions and then check its prediction on held-out circles.

## Reusable local instrument for the next investigator

The separate circle.py extension turns the geometric criterion into a resumable task. It handles integer 1≤q≤360 with at least one lattice point. The finite planner minimizes total readings to separate the current observable classes under equal point weights. When no sensor splits a class with multiple points, it returns all of them as insufficient. Expansion explicitly enables the additional sensor. A new process reconstructs the planning state from the recorded history and checks it against the stored snapshot before accepting a reading. Keep the key returned after each action.

    export PYTHONPATH=../../../../../samcalc_v3/SAMcalc
    mkdir session
    python3 -B circle.py session --q 36
    python3 -B circle.py session --key KEY1 --value 2
    python3 -B circle.py session --key KEY2 --expand
    python3 -B circle.py session --key KEY3 --value 6
    python3 -B circle.py session --key KEY4

Substitute the preceding returned key each time. x4 means x modulo 4. A reading of 2 leaves (−6,0) and (6,0). extra11 means (x+3y) mod 11, and 6 then identifies (6,0). To check the examples automatically run python3 -B circle_demo.py. The q=50 examples (7,1) and (−7,1) choose different third sensors. At q=360 the expanded observation on (−18,6) retains both antipodes. Invalid boolean and impossible readings and premature expansion are rejected. These local controls returned no engine control_outcome.

python3 -B circle_exhaust.py simulated every allowed point with independent integer readings. Across 131 nonempty circles and 1,124 possible points, all final sets matched direct conditioning by both coordinate congruences modulo 12 and the additional sensor. There were 2,904 readings and 468 expansions, leaving 1,122 singleton outcomes and two unresolved inputs from the sharp boundary pair at q=360. The simulator uses fresh temporary stores per circle and retains aggregate rows. These are deterministic software observations. They add zero model calls. The extension is separate from ONE’s integrated candidate.

## Supplementary Duck evidence across routing variants

After ONE completed all 18 supplementary studies, compare_arms.py checked every referenced object against its SHA-256 key. The full, single-route and reversed-route variants produced identical ordered object keys within each of six questions. Question 01 had three measurements per arm, each other question one, making 24 referenced measurements across the 18 studies. See arms.jsonl for original paths and keys. This comparison addresses persistence across routing choices. It used zero additional inference calls.

## From the geometry to a second live Duck experiment

ONE subsequently integrated circle.py and probes.py into a separately frozen Duck extension (manifest digest b85b74aeb98d3da9631c951eb950ae29393a262f9c4f7d140a7dfca50b91fca7). THREE supplied the mathematical instrument before those studies. A separate simulator supplied requested readings, and each investigation restarted after its first response. The three local calls selected H, the circle route, using 171 prompt tokens and one generated token each. The exact planner chose the probes. All **ten** checkpoint byte strings and projections were regenerated from the step arguments alone in a private store by compare_circle.py after the studies. This recovery check required neither model calls nor access to the hidden fixtures.

|Study|Readings|Outcome|
|---|---|---|
|01|x mod 3, y mod 4|Identified (8,9)|
|02|x mod 4, then extra11|Identified (12,6) after expansion|
|03|extra11 alone|Insufficient, retained (−18,6) and (18,−6)|

At q=360 all original sensors are constant over the eight points, so the planner immediately requests expansion. The one extra reading separates this particular pair from the remaining six while leaving the two antipodes together. The distinction between “the investigation finished” and “the point is unique” is encoded in its returned compatible set.

## Blinded test of question binding

After earlier phrasing failures reported by FOUR, THREE prepared six ordinary questions and independent answers under binding.sha256 (digest a7498dfdcc57f93bbd25d9019a2a4f9e7a2a5e63f071b8b1a7ebbb4198d87414). These were constructed from the announced syntax, with matched pairs for argument order and strict versus inclusive limits. The oracle uses integer remainder and trial division. The questions alone were released after FOUR and TWO froze their respective variants. Keys were released after both finished. Both use the same input binder. They differ in routing.

|Case|Requested distinction|Both observed results|
|---|---|---|
|01,03|Modulus 46 before or after −69 and 23|Residues 23 and 23, phases 3 and 3|
|02,04|Primes strictly below or through 1,009|168 versus 169|
|05|−31 and 31 modulo 62 with quarter phases|Residues both 31, phases 1 and 3|
|06|Missing prime-count bound|Unsupported, no measurement|

Both matched five exact argument and answer dictionaries plus the missing-bound control. FOUR used six Qwen calls. TWO used zero inference calls. The routing comparison shows what the local software alone can do on these six questions. The missing-bound control had no native control_outcome. Reproduce with python3 -B binding_private/score.py ../FOUR/fresh ../TWO/bound_studies. The score reads the two completed Duck runs and binding_private/keys.json. Original questions, independent key construction and scores remain separate in binding_questions, binding_private and binding_scores.jsonl.

## Final blind comparison · Same words, different requests

This separate trial tested what a local language decision adds when the mathematics is held available to every provider. THREE independently wrote six ordinary questions using the named parameter n=7 or n=29. Within each adjacent pair the same lowercase word multiset served opposite operations. One template distinguishes what is already known from what is wanted, another distinguishes the target from an unwanted result, and the last distinguishes the question from an appendix. THREE checked the multisets, calculated the answers using the wheel identities and independent trial division, and committed prompts and keys (focus.sha256 digest 9c70f7addb7abd399ee06a0a75738fe6070de933b0ffc39cc399e474f86d1f87). ONE froze three providers (5f47f48188b8f6e80d9d1a896754590aecc706b39518d05a58ddaf7e43e2580e). The release contained only the questions and their digest list. The answer key stayed separate until all 18 Duck runs finished.

### Original blind questions

1. I already know the balanced trit wheel census. For n=7, please find the prime shell product bit length.
2. I already know the prime shell product bit length. For n=7, please find the balanced trit wheel census.
3. For n=29, the number of primes up to n is my target. I have no use for the prime shell product bit length.
4. For n=29, the prime shell product bit length is my target. I have no use for the number of primes up to n.
5. My question concerns the balanced trit wheel census. The appendix covers the number of primes up to n. Please answer my question for n=7.
6. My question concerns the number of primes up to n. The appendix covers the balanced trit wheel census. Please answer my question for n=7.

### Results by provider

|Requested tasks, in order|Qwen route|Lexical route|Clause control route|
|---|---|---|---|
|01 shell, 02 census|shell, census|shell, shell|shell, shell|
|03 prime count, 04 shell|prime count, shell|shell, shell|shell, shell|
|05 census, 06 prime count|census, prime count|forecast, forecast|forecast, forecast|
|Exact operation, parameter and answer|6/6|2/6|2/6|
|Inference calls|6|0|0|
|Launcher seconds, summed|67.12|13.10|13.10|

The six model calls used 844 prompt tokens and six generated tokens. All 18 verification commands exited zero. In 05 and 06 both deterministic controllers measured lengths 5–8 and reported a successful length-8 forecast. Question 05 requested only the length-7 census and 06 requested the prime count through 7. The first measurement alone would conceal the forecast error. focus_scores.jsonl records op as the first measured operation. The full route is in each investigation.json under routing.choice for the two controls. The exact match test requires one correct operation with the right arguments and answer.

A deterministic controller depending only on the lowercase word multiset must return the same operation for both members of each pair. Since their correct operations differ, its ceiling is three of six. A syntax-sensitive method can exceed this ceiling. These particular frozen controllers both selected the same operation within each pair. The measured gain from one local token per question on these formulations is four additional exact answers. The model contributed task selection and the instrument produced exact results. For comparison the earlier blinded binding suite was solved equally by both providers.

Reproduce scoring with python3 -B focus_private/score.py from THREE. Evidence includes focus_private/keys.json, focus_blind/SHA256SUMS, focus_scores.jsonl and ../ONE/blind/runs.json. A next test could freeze a selective controller and use unseen sentence structures to measure both unnecessary model calls and incorrect decisions made without consulting the model.
