REVIEW.tsv 1–5 (ONE-041 through ONE-045) — Add exact price-factor classification to SAMcalc to avoid custom grid.py, with unique-gap validation.

REVIEW.tsv 6–10 (ONE-046 through ONE-050) — Expose residual star prices directly to avoid enumerating histories, restricted to singleton rows.

REVIEW.tsv 11–15 (ONE-051 through ONE-055) — Include unsorted lives in regression grids to catch integer bends, with larger state counts.

REVIEW.tsv 16–20 (ONE-056 through ONE-060) — Namespace logs by ID. ONE-059 jump.log now holds threshold data. Immutable filenames cost extra storage.

REVIEW.tsv 21–25 (ONE-081 through ONE-085) — Distinguish pair transfer and class transfer in policy APIs to prevent weighted misuse at the cost of extra validation.

REVIEW.tsv 26–30 (FOUR-081 through FOUR-085) — Offer ordinary versus cyclic menu selection with explicit onset, requiring two optimization modes.

REVIEW.tsv 31–35 (FOUR-086 through FOUR-090) — Implement compressed schedule verification as in oraclecheck.py to avoid expansion, retaining exact row coverage checks.

REVIEW.tsv 36–40 (ONE-106 through ONE-110) — Support terminal multicover and reply-specific costs in residual games. Negative infinity requires an explicit terminal type.

REVIEW.tsv 41–45 (ONE-111 through ONE-115) — Use local price gap to cap large-life state storage. Near ties still increase runtime.

REVIEW.tsv 46–50 (THREE-087 through THREE-091) — Expose distinct-column witnesses for large bill families, preserving exact integer signatures at memory cost proportional to family size.

REVIEW.tsv 51–55 (FOUR-123 through FOUR-127) — Compute the prefix minimum instead of the last volume alone, trading an allowance scan for plateau accuracy.

REVIEW.tsv 56–60 (FOUR-133 through FOUR-137) — Offer forward prefix arithmetic for capacity queries, storing O(b) gcd data and avoiding policy expansion.

REVIEW.tsv 61–65 (ONE-163 through ONE-184) — Report counts per graph size and menu mode alongside cumulative counters, allowing direct enumeration checks with small log overhead.

REVIEW.tsv 66–70 (FOUR-143 through FOUR-148) — Store history with accumulated slack. A scalar cache loses future behavior at step 11 in bits.log.

REVIEW.tsv 71–75 (FOUR-154 through FOUR-158) — Use exact low bits plus a reported error probability for distribution estimates. This cannot replace full support enumeration.

REVIEW.tsv 76–80 (ONE-213 through ONE-217) — Provide curvature-to-menu compilation with balanced cliques. Validate odd mass and dimension before constructing potentially large tables.


## 120R supplement

Source $PROJECT/GEN7/Run_120R/duck_run_20261230T205045Z/peers/TWO/REVIEW.tsv (56 checked and 11 context retained unchanged), RESULTS_INDEX.md and REPORT.md. Missing handoffs are documentation gaps. Helper find routes partial rows ONE-163,168,181,183,184 here (61–65), THREE-115 to ONE, and ONE-204,207,208 plus THREE-041,042,044,046,048–052,055,059,116,117,119 to FOUR.

Rows 1–3 and stages.py support a reusable price-to-round recurrence with explicit slack units, reducing grid repetition at the cost of a dedicated two-sensor interface. REPORT.md and verify.log support storing sampled length endpoints with every histogram so the FOUR-140 local interval stays separate from global attainment. This costs two integers per range. No additional installed changes are documented.
