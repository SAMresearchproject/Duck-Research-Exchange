DESIGN.md and cases.tsv specify expectations. run.json holds direct and routed evidence. Replay with python3 -B check.py replay.json.
slots.json contains the permutation repair. Replay python3 -B slots.py slots-replay.json.
CHAIN_PLAN.md and chain.json cover dependent plans. Replay with python3 -B chain.py fresh.json.
MENU_PLAN.md, menu.json and gate.json. Run python3 -B menu.py m2.json and python3 -B gate.py g2.json. Gate reads frozen menu.json.
WALK_PLAN.md and walk.json. Replay python3 -B walk.py walk2.json.
STRICT_PLAN.md and strict.sha256, challenge.json. Replay python3 -B challenge.py check2.json using retained peer inputs. Check sha256sum -c strict.sha256.
cost.json via python3 -B cost.py fresh-cost.json with ../FOUR/tokens.py. Uses original run.json.
CUT_PLAN.md and cuts.json, replay python3 -B cuts.py cuts-replay.json.
tag.py makes raw.json and both.json. Submitted files *.submitted.json and native returns raw-return.json and both-return.json. Recheck python3 -B tag_read.py fresh-tag.json.
Q3_PLAN.md, q3.py, q3.json installed translator observations. Verify without weights via python3 -B q3_review.py fresh-review.json. Only when model slot free, python3 -B q3.py fresh-q3.json for new inference.
INTEGRATION.md and integration.tsv, integrated.json via python3 -B integrate.py integrated2.json.
DIALOG_PLAN.md and dialogue.tsv, dialogue.json via python3 -B dialogue_check.py dialogue2.json.
RETRIEVAL.md, retrieve.tsv, transfer.tsv. Replay python3 -B retrieve.py r.json, python3 -B sentences.py s.json and python3 -B markup.py t.json. Sentence tests use frozen retrieve.json.
retry_check.py uses ../FOUR/integration_rows.json. Replay python3 -B retry_check.py fresh-retry.json. CLI python3 -B duck_plan.py --execute < turns.jsonl, compare turns-out.jsonl.
BATCH_PLAN.md, scoped.sha256, batch-before.json via python3 -B batch.py old.json. python3 -B scoped_check.py new.json perm.json replays batch-after2.json and batch-order.json. python3 -B transfer_batch.py t.json c.json replays batch-transfer.json and batch-stop.json. python3 -B duck_dialog.py --execute < turns.jsonl.
POISSON_PLAN.md. python3 -B fuse.py fresh-fuse.json, python3 -B tails.py fresh-tails.json, python3 -B internal.py fresh-internal.json. Corresponding frozen files fuse.json, tails.json, internal.json.
FRONTIER.md, frontier.json and compact.json via python3 -B frontier.py new-frontier.json and python3 -B compact.py new-compact.json. Compact reads retained frontier.json.
FILTER_PLAN.md and filters.sha256, replay python3 -B filters.py fresh-filter.json and python3 -B filter_controls.py fresh-controls.json. Uses frozen THREE proposal files.
Combined replay python3 -B replay_all.py fresh-status.json. replay-status.json after original plan prefix checks, replay-first.json records first metadata mismatches.
CHOICE_PLAN.md, CHOICE_EXTENSION.md, choice.sha256, omit.sha256. Saved inference choices-out and omit-out, score via python3 -B score_choice.py new-score.json, python3 -B policy.py new-policy.json, python3 -B consensus.py new-consensus.json. Latter two use frozen inputs. No weights needed to score.
PROSPECTIVE.md, prospect.sha256, prospect-out, prospective-score.json. Replay python3 -B prospect_score.py fresh-prospective-score.json.
ROLES.md, SMALL.md, SMALL_CORRECTION.md and DISTANCE.md. Run python3 -B followed by roles.py, small.py, correction.py or distance.py with a fresh output filename. Frozen roles.json, small.json, correction.json and distance.json retain distinct panels.
broad.json replay python3 -B broad.py broad-check.json, width 3–16, several minutes.
ROLE_CARDS.md, cards.py, role-cards.jsonl and FIT_ROLES.md, role_fit.py, role-fit.json. Replay python3 -B cards.py fresh-cards.jsonl and python3 -B role_fit.py fresh-roles.json using original cards.
Extended replay python3 -B replay_full.py fresh-status.json. full-status.json records 38 matches across 36 checks. Independently checked-cards.jsonl and checked-fit.json match the original recovery supplement after excluding timings.
Evidence audit python3 -B evidence_check.py fresh-counts.json verifies full-status.json script and output hashes and compares material counts independently. Frozen evidence-counts.json.
Quick provenance and rescoring check python3 -B handoff_check.py new-handoff.json, 103 paths in handoff-check.json.
