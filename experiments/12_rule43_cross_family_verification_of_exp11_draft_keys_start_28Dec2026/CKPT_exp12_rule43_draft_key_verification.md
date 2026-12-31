# Checkpoint: Experiment 12 — Rule 43 Cross-Family Verification of Exp 11 Draft Keys

- **Created:** 12-28-2026 18:10 CST
- **Last updated:** 12-29-2026 14:10 CST
- **Canonical repo path:** `/Users/brandomiranda/putnam-axiom`
- **Isolated worktree path:** none active (`exp12-rule43-1228` removed after `585cb28`; Wave 2 re-probe & stratified update executed cleanly in canonical `/Users/brandomiranda/putnam-axiom`)
- **Task & cleanup owner:** Antigravity conversations `cc2dc114-0ebd-4900-870b-f251711d72a0` (Wave 1) and `081fe791-7fe8-483d-8707-fd68c2df57dc` (Wave 2)
- **Current state:** `COMPLETE (Seat A 135/135 DONE; Seat B claude-fable-5-1 max re-probed 12-29-2026 and confirmed blocked by Anthropic usage-credit entitlement on both vals-claude and stanford-claude; data/ untouched)`
- **Notifier:** Antigravity conversation `081fe791-7fe8-483d-8707-fd68c2df57dc` (`[RUN DONE]` email To `brando.science@gmail.com` ONLY, no Cc/Bcc).

## Account & Round-Robin Routing Receipt

- `personal-codex` (`codexd`, `99.0%` weekly left, `$0.00` cash spend):
  - Seat A (`gpt-6-astra`, `Thinking effort: ultra`): `8/8` packets (`130/130` `K1` + `5/5` `K2` items) completed and schema-validated; every packet rollout `turn_context` verified `model=gpt-6-astra`, `effort=ultra`.
  - Fresh post-fix Light QA re-check of Experiment 11 (`0c4e988`): `VERDICT: MERGE` (`0` Blocker, `0` Major, `2` Minor findings — both Minor findings fixed and verified).
- `vals-claude` (`~/.claude-vals`) & `stanford-claude` (`~/.claude-su`) live preflight receipts (`expt_v1/results/raw_reviews/fable51_max_preflight_receipt.json`, `$0.00` spend):
  - Archived structured probes for `claude-fable-5-1` (`Thinking effort: max`) on `12-29-2026` (`vals-claude` at `12:59:14 CST`, `stanford-claude` at `12:59:19 CST`; matching the prior `12-28-2026 18:40 CST` probes):
    - `vals-claude`: HTTP 429 — `"You've hit your individual spend limit · run /usage-credits to ask your admin for a higher limit"` (exact archived `stdout` prefix in receipt).
    - `stanford-claude`: HTTP 429 — `"Usage credits are required for this model."` (exact archived `stdout` in receipt).
  - Confirms Seat B (`claude-fable-5-1`, `max`) is blocked by Anthropic's Fable usage-credit entitlement gate (not a 5-hour cooldown); by contrast, `vals-claude` `claude-opus-5-5` (`high`) ran on included subscription in Experiment 13 (`46/46` recovered calls).
  - `personal-claude` (`~/.claude`): strictly excluded on **Claude hold** (`0` calls).
  - Per Hard Rule 8 & Trigger Rule 43, no non-Fable-5.1 model was substituted for Seat B, Seat B remains `PENDING`, and `data/` gold files remain `100%` untouched (`0` bytes modified).
- `personal-google-agy` (`agy`, `gemini-4-carbon-high`, `$0.00` spend): independent QA review of Experiment 12, Experiment 11 post-fix reconciliation, Ranked `README.md` Guide, and `docs/HONEST_VENUE_ERRATA_AND_AWARD_ASSESSMENT_12-28-2026.md`.

## Next Exact Resume Command (When Eligible Subscription Grants `claude-fable-5-1` `max`)

```bash
cd ~/putnam-axiom
~/.local/bin/python3.12 experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/scripts/run_rule43_batches.py --seat fable51_max --packets all --concurrency 4
~/.local/bin/uv run --python ~/.local/bin/python3.12 --with sympy==1.14.0 --with "antlr4-python3-runtime==4.11" --with "math-verify[antlr4_11_0]" --with numpy --with scipy python experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/scripts/rescore_verified_keys.py
~/.local/bin/python3.12 experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026/expt_v1/scripts/generate_exp12_report_and_tex.py --gdoc-url "https://docs.google.com/document/d/1NeeI1e_hxXlgHIR7XnevfhIgBL_q_AecLArc890Gz-M/edit"
```


## Wave 4 re-probe

- 12-31-2026 00:04 CST. Stanford Claude `claude-fable-5-1` (max) again returned `Usage credits are required for this model.` Seat B remains PENDING. 0/135 packets sent. `data/` untouched. Receipt: `expt_v1/results/raw_reviews/fable51_max_wave4_reprobe_12-31-2026.json`.
