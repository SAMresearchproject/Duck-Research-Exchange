# Review findings
IDs below map directly to REVIEW.tsv. Parent paths relative to THREE. All entries have control_outcome none returned. Independent replay commands python3 -B audit.py and python3 -IB labcheck.py.

**R-TWO-001 | Compiled transfer**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001–005,008–009. Four modes 16/16 on authored cases. Repair 9→20, stress 191→372 with 298 unique questions. New scope 2→20 after exposure. Strict 52/56.  
**Artifacts:** REPORT.md Design and Scope, audit.py, audit.log, private/, scores.json, stress.jsonl, bound.jsonl, scope.jsonl, repair_cases.jsonl.  
**Priority:** high

**R-TWO-002 | Teaching and ablation**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-006–007. For antitone Boolean dispatch at bottom only, minimum d+1. Full and three-row 16/16, both ablations 12/16.  
**Artifacts:** LEAN_INDEX.md, audit.log, REPORT.md Design lists all five native keys, inputs and returns.  
**Priority:** highest

**R-TWO-003 | Teacher unavailable**  
**Status:** Open / Diagnostic  
**Summary & key equation(s):** THREE-008,010,016. 96 synthetic controls, 16 accepted. Qwen3 selected 2398 tokens. DNS and pre-tokenizer failures prevent teacher measurement.  
**Artifacts:** REPORT.md Scope, audit.log, requests.jsonl, validator.jsonl, budget.jsonl, teacher.sha256, UPDATE_INDEX.md.  
**Priority:** high

**R-TWO-004 | Validity correction**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-001,011,014–016. 52 raw returns. Four paired changed copies. Order exact 0→5. Supersede L129 wrong valid 8/8 with 7/8, all eight proposed.  
**Artifacts:** REPORT.md Panel, audit.py, audit.log, lab.log, q3_period2_1.json:30, cf_*.json, order_*.json, q3_*.json, UPDATE_INDEX.md item 10 in parent for dry-run correction.  
**Priority:** highest

**R-TWO-005 | Observation ceilings**  
**Status:** Unconditional  
**Summary & key equation(s):** THREE-012. Finite unit score sum of cell maxima. Reply 5/16, literals plus delete 16/16. Two missing bars repairable given ordered local target.  
**Artifacts:** LEAN_INDEX.md, audit.log, salvage.py, CONNECTIONS.md.  
**Priority:** highest

**R-TWO-006 | Prototype and adverse inputs**  
**Status:** Control / Failed-as-declared  
**Summary & key equation(s):** THREE-013,015,016. Ten executable receipts reproduced. One-site refusal is local. Malformed period rejected. FOUR missing fraction responses include one matching example value.  
**Artifacts:** labcheck.py, lab.log, dispatch.jsonl, audit.log, ../FOUR/fraction_returns.jsonl, REPORT.md Scope.  
**Priority:** high
