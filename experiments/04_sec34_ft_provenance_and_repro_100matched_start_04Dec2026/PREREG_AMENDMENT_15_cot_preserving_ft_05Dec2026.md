# PREREG AMENDMENT 15 (A15): CoT-preserving fine-tune: does a long-output policy reveal the memorized answers under the 4-shot prompt? (12-05-2026, 12:15 PT)

Grok Bot for Brando. Brando asked for this experiment as "A14" (11:22–11:23 PT, verbatim in `docs/provenance/eric_discord_2026-12.md` on main,
db86556). **AMENDMENT 14 already exists on this branch** (5192c8d, eval seeding), so the experiment is **A15 everywhere**: this file,
`expt_v1/results/a15/`, the agent-sync claim and REPRODUCTION.md. Committed BEFORE any A15 training and before any A15 score exists.
**Single training seed** (42) per arm. Labelled as such everywhere.

## Question
The stop-rule 7B fine-tune (short official solutions, Eric training template) gains in the training template (EM 15.7 → 56.3) but loses
under the 4-shot harness prompt (21.7 → 11.0), and its outputs collapse in length (4-shot median 2048 → 366 tokens; cap-hit 52% → 2%).
MATH-500 chat-template length and EM are unchanged (68.0 → 66.0), so CoT is not gone in general: the short policy is tied to the
Putnam-style prompts. Narrow question: **after the official answers have been learned, does a model that keeps a long output policy show
them under the 4-shot prompt?** Note (from the A09 epoch record): the 4-shot drop exists at epoch 1 (21.7 → 9.0), before training-template
originals rise, so the drop is not only memorization-hidden-by-short-CoT. A15 tests whether a long policy *reveals* memorization.

## Arms (one training seed each; same template / mask / EOS / optimizer unless stated)
| arm | prompt | target | role |
|---|---|---|---|
| **L** (primary) | Eric training template (`eric_train_prompt`, ends `Solution:`) | `" "` + a base-model reasoning trace (R1 chat template generation; `</think>` → blank line) + `"\n"` + EOS | long CoT that ends at the gold answer |
| **P** (primary control) | same as L | L's train completions permuted across problems (seeded derangement, `Random(15)`) | pair memory vs skill / format practice |
| **S** (short control) | same as L | `" "` + official solution + `"\n"` + EOS | the historical short target under the A15 recipe (constant LR, EOS, completion-only) |
| **C** (secondary) | the exact 4-shot harness context (`eval_generate.build_prompt`) | `"\n"` + official solution + EOS | cue match with short answers; not a CoT test |

**L traces** (`a15_gen.py`, `a15_build.py`): base DeepSeek-R1-Distill-Qwen-7B, R1 chat template + "Please reason step by step…\boxed{}",
T 0.6, top-p 0.95, max 8192, per-request seeds. k=8 for all 522 originals; k=8 more (indices 8–15) only for problems with no eligible trace;
then 4 STaR rationalization tries (official solution shown ONLY in the generation prompt, never in training; traces that mention the
reference are dropped) for problems still uncovered. Eligible: last `\boxed{}` == gold under the harness grader, finished, `</think>`
present, transplanted target **512–1800 tokens**. One eligible trace per problem drawn uniformly by sha256("a15|id"); unaided before
rationalized. Uncovered problems are **dropped** (no official-solution-in-`<think>` filler, no shortest-trace selection).
**Coverage gate:** ≥ 80% of the 522 and ≥ 80% of the 100 scored originals, else arms L and P stop and are reported as a gate failure
(no further changes). Report counts by source (unaided / rationalized) overall and on the scored 100; the rationalized subset is the
cleaner memorization readout (answers the base did not produce), the unaided subset is rejection-sampling FT.

**Disclosure:** the k=8 sampling step started at 11:46 PT (crashed on a missing package; running since 11:54 PT) on skampere2 GPU 5, before
this commit, with the settings above (both reviewers endorsed them). It is generation only: no training, no scoring of any model.

## Recipe (frozen; `a15_train.py`)
LoRA r 8, alpha 32, dropout 0.1, q/v; LR 2e-4 constant, warmup 0; effective batch 8 (1 × accumulation 8); AdamW wd 0, clip 1.0; bf16;
completion-only loss **with EOS supervised**; max length 12288 with **zero truncation** (gate). Epoch cap: 20 (L, P), 30 (S, C).
**Stop rule:** greedy recitation EM on 30 fixed non-scored train originals (`Random(0)`) ≥ 0.70 for 2 consecutive epochs, or divergence
(> 2× epoch-1 loss for 2 epochs), or the cap. `mid_epoch = round(stop/2)`. No selection by held-out loss (52-original val slice logged only).
**Gates before each run** (`--gate`, exit 3 on failure): zero truncation; train prompt ids == eval prompt ids; mask + last label EOS;
initial train/val loss in [0.05, 3.0] (written down, not compared with the historical 0.89); overfit 4 fixed rows at LR 1e-3 for 80 steps
to ≤ 0.05 or ≤ 10% of initial loss, then greedy recitation must give the gold answer AND emit EOS. If the gate fails at dropout 0.1, it is
repeated once at dropout 0 (labelled deviation); a second failure stops that arm.

## Evaluation (`a15_eval.py`; AMENDMENT 14 seeding)
100 matched originals + variation set 1; T 0.9, top-p 0.95; 5 eval seeds (0–4) with the AMENDMENT 14 per-request seed; vLLM 0.8.5.
- Formats: `eric_train` (training template), `p_raw` (Eric's prompt), `harness` (4-shot reconstruction). Max tokens 2048 (protocol).
- Cells: base; each arm at epoch 1 (negative control), mid, and stop. The stop checkpoint and base are also scored at **8192** in
  `eric_train` and `harness`. MATH-500 forgetting probe (A09, 200 problems, greedy, chat, 4096) at each arm's stop checkpoint.
- **P0 (descriptive, no decision):** the existing stop-rule 7B adapter (`runs/train_LC/final`) and base in the R1 chat template, 8192, seeds 0–1.

## Analysis (`a15_analyze.py`, frozen now)
- Two-level paired bootstrap, 10,000 draws, resampling problems and eval seeds; FT − base gain per format and set.
- Sets: originals (all 100); **originals excluding `1965_A1`, `1965_A2`, `1965_B1`** (inside the 4-shot demonstrations; used for every
  4-shot decision); variations all / leak-excluded (D3: `1970_A6`) / AMENDMENT 14 classes (near-copy ratio ≥ 0.95, changed-answer, rest);
  **clean variations** = not near-copy, not the leak, not a 1965 demo id (67 items). Always-`\boxed{0}` floor next to each (orig 9.0, var 10.0).
- Two graders: **raw** (historical grader on the stopped text) and **cut** (same grader after cutting at a copied demonstration / new
  "Problem:" header; 4-shot run-on fix). Run-on rate reported. Length median/p25/p75/p90 and cap-hit rate. Output similarity
  (difflib, first 3000 chars, seed 0) to the official solution and to the arm's training target (variations vs their original's target).

## Prediction and decision rule (arm L, stop checkpoint; every interval condition must hold under BOTH graders)
- **Length manipulation:** 4-shot originals (no-demo) at 2048: median ≥ 1500 tokens or cap-hit ≥ 25%; and at 8192 (L stop and base):
  median ≥ 1500 and cap-hit < 50%.
- **Support:** length passes AND training-template originals gain 95% CI entirely > +20 pp AND 4-shot originals (no-demo) gain CI
  entirely > 0 AND 4-shot clean-variation gain CI upper bound ≤ +5 pp.
- **Falsify** ("the 4-shot drop only hid memorization behind short CoT"): length passes AND training-template CI > +20 pp AND 4-shot
  originals CI entirely < +5 pp.
- **Inconclusive** otherwise. A CI containing 0 is not a falsification. If the length check fails, EM gains are not read.
- **P vs L:** if P's training-template / 4-shot gains match L's, the gain is called skill / format practice, not pair memory.
- **C:** prediction 4-shot originals (no-demo) CI > 0 with median < 800 tokens (cue match with short answers); does not by itself explain the drop.
- Thresholds (+20, +5) were proposed by the main reviewer (below the historical +32.0 lower bound; ≈ the 4-shot base seed spread) and are frozen here.
- A second training seed is allowed only if the primary result is inconclusive; seeds are never selected.

## Reviewers (consult, 12-05 ~11:30–11:45 PT; prompts and outputs in the agent workspace `a15/consult/`)
- Main: grok-4.7-xhigh (cursor-agent). Light QA: Codex (read-only; read the PR at 1a9c8af from GitHub, could not read local files).
- **Unavailable, disclosed:** GPT-5.6 Sol and Claude Opus 5 (not in this week's cursor-agent allowance); Gemini (agy, 429 quota, resets ~59 h).
- Consensus adopted: long traces in the Eric template as primary (not chat-template self-distillation); uniform random in-band trace (no
  shortest); drop the official-in-`<think>` filler; constant LR, EOS supervised, recitation stop; exclude 1965 demo ids; clean variations.
- Adopted from Codex: a same-template short control (S). Grok's permuted control (P) also kept. Not adopted: Codex's long-targets-in-4-shot
  arm (deferred, as both suggested: run only if L stays long in the training template and short in 4-shot); a broader-LoRA dev study (rank
  8 q/v kept; the 4-row gate is the capacity check, disclosed as a limit); blind manual reasoning-quality rating (not resourced; disclosed).
- Dropped from the original draft: (b) MATH-train mix; LR probe as selector; loss ≤ 0.03 stop; 30-epoch target for long traces.

## Compute and timeline (planning estimate, not measured)
One GPU: skampere2 GPU 5 (H200), claimed in agent-sync. All steps run in sequence (`run_a15_chain.sh`); the skampere1 dispatcher is not used
(42 jobs queued, all GPUs busy). Estimate ≈ 15–25 H200-h (reviewers: 20–40 H100/H200-h for a similar design; Codex 15–55 H200-h).
Order: traces → build/coverage gate → P0 → base evals → L train → L evals → primary analysis → P → S → C → full analysis.
ETA (PT): primary verdict ≈ 7–10 PM Dec 5; all arms ≈ early Dec 6.

## Deviations from the request as written
Renumbered A14 → A15. Chat-template training (request option a) replaced by the same traces in the Eric template; (b) dropped; (c) kept
as secondary; trace selection uniform-in-band instead of shortest; uncovered problems dropped instead of filled.
