# Variation leakage audit: why 3 published "variations" equal their original, and how many items are affected

Written 2026-12-05 (about 11:30 AM PT) for Brando. Read-only audit: no dataset file and no Hugging Face repo was changed. Repo state audited: `main` at `a051e64` (data files unchanged since `41ab6b4`). Everything below is reproducible with the scripts in [`variation_leakage_audit/`](variation_leakage_audit/). Companion docs: [REPRODUCTION.md](../../REPRODUCTION.md) (D3 disclosure), [SANITY_CHECKS.md](SANITY_CHECKS.md) (near-duplicate finding, check 1).

## Short answer

- **Cause (chance plus a missing guard, not a copy step):** `RandomVariable` draws a replacement letter uniformly from the whole alphabet, and it never excludes the original letter. For items whose only perturbation is one renamed letter, there is a 1-in-26 chance that the "variation" is the original, and nothing in the pipeline checks for it. The three items are exactly such items. Expected identical rows per 500-row regeneration: 1.47. Observed: 3 (P(>=3) = 18%, so ordinary bad luck).
- **Count:** 3 of 500 published variations are byte-identical to their original (set 1 `1970_A6`, set 2 `1938_11`, set 5 `1939_6_i`); sets 3 and 4 have none. The Hugging Face dataset `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522` is byte-identical to the repo's `Variations_v4/test.json`, so it has the same 3. Wider: 152/500 rows are >=95% character-similar to their original, 209/500 >=90%, and 267/500 keep the same gold answer; 82 rows are both (>=95% and same answer).
- **Fix:** flag now, regenerate later. Before the defense: flag in the dataset card plus an exclusion/near-copy list, report numbers both ways, no data change. After the defense, with Brando's OK: re-draw only the 3 identical rows with a fixed generator and publish as a new dataset revision (old revision kept). Details in section 3.
- **Effect on the paper's variation numbers (estimate, not measured):** at most +0.6 points on a 500-row average (3/500), at most +1 point on each affected 100-row set. Whether the paper's main tables used the affected file is **not established**: the identical rows appear only in the `41ab6b4` (Mar 30 2025) regeneration, not in the Jan 31 2025 file (section 1.4).

## 1. Root cause

### 1.1 The generator can return the original text

- `src/variations/generators.py:64-81`, class `RandomVariable` (added by Eric Chen, commit `f104113`, 2024-09-25). `sample()` builds `remaining_characters = set(self.characters)`, removes letters already sampled for *other* parameters (lines 76-79), then returns `random.choice(list(remaining_characters))` (line 81). The original letter is never removed, although each generator knows it (`original_params`, declared next to every `@variation`).
- The three affected generators each have exactly one parameter, a single letter, and no numeric constant:
  - `src/variations/putnam1970.py:89-107` (`1970_A6`, parameter `L`, pool `RandomVariable('upper')`, 26 letters). Commit `96a4477` (emxia18, 2024-12-03).
  - `src/variations/putnam1938.py:63-79` (`1938_11`, parameter `m`, pool lowercase). Commit `2198712` (emxia18, 2025-01-30).
  - `src/variations/putnam1939.py:92-108` (`1939_6_i`, parameter `a`, pool lowercase). Commit `0420a15` (emxia18, 2025-01-30).
  So the whole "variation" is one letter swap, and with probability 1/26 the swap picks the letter the problem already used. Evidence in the data: in set 1 of `1970_A6` the problem says `$[0, L_i]$`, the original says `$[0, L_i]$`; sets 2-5 use `A_i`, `Z_i`, and so on.
- No guard: `src/generate_variations.py:52-63` appends whatever `func.sample()` returns. `src/variations/utils.py:143` defines `assert_dicts_different`, but nothing calls it against the original (grep: only its own recursion at line 159).
- The `type: variable` label is hard-coded in each generator's return (`putnam1970.py:107`, `putnam1938.py:79`, `putnam1939.py:108`). It records intent, not that anything changed. That is why the three rows are still marked `variable`.
- Not the cause: the push to Hugging Face (`data/scripts_push_2_hf/push_variations_to_putnam_axiom.py`) copies text unchanged (HF text equals the repo file byte for byte, section 2).

### 1.2 How often should this happen? (Monte Carlo, `collision_monte_carlo.py`)

3000 draws per item with the repo's generators (seed 12345; code identical at `ffec93c` and `main` apart from one line in `putnam1957.py`):

- Sum over the 100 items of P(draw equals original) = **0.294 per snapshot**, so **1.47 expected identical rows in 5 snapshots** (500 rows).
- The six highest-risk items all have a single letter parameter, P about 0.04 each: `1938_11` (0.046), `1939_6_i` (0.037), `1940_4` (0.041), `1965_A5` (0.037), `1967_B5` (0.038), `1970_A6` (0.040). Two-parameter items are about 0.001.
- Observed 3 vs expected 1.47: Poisson P(>=3) = 0.18, P(0) = 0.23. Consistent with chance.

### 1.3 Seed issue: the data cannot be regenerated from the seed

`src/generate_variations.py:86-87` seeds `random` and `numpy` with 42, but `generators.py:76,81` samples from `list(set(characters))`, and the iteration order of a set of strings depends on `PYTHONHASHSEED`, which is random per process. Demonstration (`1970_A6`, seed 42, 5 draws of `L`): `PYTHONHASHSEED=0` gives F,Q,S,Z,B (twice, identical); `=1` gives G,R,V,O,X; `=2` gives P,G,I,Z,X; `=3` gives W,K,J,B,M. Regenerating the Jan 30 code (`ffec93c`) with seed 42 reproduces only 58 of the 500 committed rows. Related: `utils.py:34` carries `# TODO: this always generates the same question`, and `generate_variations.py:124` makes one extra, discarded `func.sample()` call per item.

### 1.4 The dataset was re-drawn from scratch several times, and the 3 leaks exist only in the last draw

Every commit that touched `data/Putnam-AXIOM_Variations_v4/test.json` rewrote it with fresh draws. Rows byte-identical to their original, per historical version of the file:

| commit (date) | rows | identical to original |
|---|---|---|
| `4e0de2e` (2025-01-30) | 380 | 2: 1970_A6 (set 2), 1970_A6 (set 4) |
| `1007e72`, `331ae27` | 405 | none |
| `07ff8d9` | 410 | 1: 1965_A5 (set 4) |
| `9f19634` | 435 | 1: 1970_A6 (set 3) |
| `ec4db0e` | 455 | 1: 1967_B5 (set 1) |
| `e9216da`, `a2c2487` | 475 | none |
| `ffec93c` (2025-01-30, "100 variations") | 500 | 1: 1965_A5 (set 2) |
| `a7b9966` (2025-01-31 00:11, "fix boxing") | 500 | 1: 1965_A5 (set 2) |
| **`41ab6b4` (2025-03-30 18:42, "added fine-tuning code")** | 500 | **3: 1938_11 (set 2), 1939_6_i (set 5), 1970_A6 (set 1)** |

Between `a7b9966` and `41ab6b4`, **445 of 500 problems changed text**: `41ab6b4` re-ran the generator (together with a one-line edit to `putnam1957.py`) and committed the new draw in the same commit as the round-1 fine-tuning code. The Hugging Face dataset (pushed 2025-05-06) and today's repo file are this March 30 draw. The January 31 2025 file had one identical row, not three. The Sec 3.4 fine-tuning work started on Mar 30, so it used the 3-leak draw.

## 2. Full count

Reference originals: `data/Putnam_AXIOM_Original_v3.json` (the fine-tuning training set; identical results against each directory's own `original.json`). "Identical" = equal after whitespace normalization. "Within 2 chars" = Levenshtein distance 1 or 2, not identical. Raw output: [`audit_output.txt`](variation_leakage_audit/audit_output.txt), per-row CSV for v4: [`items_variations_v4_HEAD.csv`](variation_leakage_audit/items_variations_v4_HEAD.csv).

### 2.1 Per dataset

| dataset | rows | identical problem | within 2 chars | within 5 chars | solution unchanged though problem changed | same final answer (raw `\boxed`) |
|---|---|---|---|---|---|---|
| repo `Variations` (v1, 53 items) | 265 | 0 | 0 | 5 | 2 | 122 |
| repo `Variations_v3` (71 items) | 355 | 0 | 15 | 46 | 0 | 153 |
| repo `Variations_v4` at `main` (100 items) | 500 | **3** | 32 | 96 | 10 | 253 |
| `Variations_v4` at `a7b9966` (Jan 31 2025) | 500 | 1 | 37 | 103 | 6 | 251 |
| `Variations_v4` at `41ab6b4` (Mar 30 2025) | 500 | 3 | 32 | 96 | 10 | 253 |
| **HF** `Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522`, split `variations` | 500 | **3** | 32 | 96 | 10 | 253 |
| HF `kaifronsdal/Putnam-AXIOM`, `Putnam_AXIOM_Variations.json` | 265 | 0 | 0 | 5 | 2 | 122 |

- The HF `variations` split (sha `3cf12947`, 2025-05-06) is **byte-identical** (500/500 problems and solutions) to the repo's `Variations_v4/test.json`; HF `full_eval` (522) is byte-identical to `Putnam_AXIOM_Original_v3.json`. The kaifronsdal file (2024-10) is identical to the repo's `Variations/test.json` (265/265).
- Not audited: `Putnam-AXIOM/putnam-axiom-dataset-v1` is gated (HTTP 401 without login). Its 265-row `func_variations_265` is probably the same data as `Variations/` and the kaifronsdal file, which have 0 identical rows. The `zipfit/Putnam-AXIOM-for-zip-fit-splits` repo contains only originals splits, no variations.
- The HF `variation` column is 1 for all 500 rows (`push_variations_to_putnam_axiom.py:73`, documented on the dataset card as a "variation flag"). The snapshot index 1-5 is lost; rows are stored in blocks of 5 per item, so the set is `position % 5 + 1`. Used above.

### 2.2 The 3 identical rows (v4 and HF, same rows)

| set | item | type label | what differs from the original |
|---|---|---|---|
| 1 | `1970_A6` | variable | nothing in the problem (`L` drawn again); solution differs by one space |
| 2 | `1938_11` | variable | nothing in the problem; solution prints `1.3333333` where the original has `4/3` (same value) |
| 5 | `1939_6_i` | variable | nothing; solution identical too |

Sets 3 and 4 have no identical row. All three originals are in the fine-tuning set, so a fine-tuned model has seen the exact prompt and solution.

### 2.3 Near-copies at several thresholds, per set (reuses the sanity pass's metric)

Metric as in `sanity_2026-12-05/scripts/c1_data.py`: `difflib.SequenceMatcher` ratio on the raw problem text, and "same answer" via the harness `normalize_final_answer`. Script: [`near_copy_counts.py`](variation_leakage_audit/near_copy_counts.py), output `near_copy_counts.json`. It reproduces the sanity pass for set 1 (30 at >=0.95, 53 same answer, 17 both). Repo `Variations_v4/test.json` and the HF split give **identical counts**.

| set | rows | ratio = 1.0 | >= 0.95 | >= 0.90 | same gold answer | same answer and >= 0.95 | same answer and >= 0.90 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 1 | 30 | 41 | 53 | 17 | 26 |
| 2 | 100 | 1 | 29 | 43 | 53 | 16 | 26 |
| 3 | 100 | 0 | 29 | 39 | 54 | 15 | 23 |
| 4 | 100 | 0 | 31 | 43 | 53 | 16 | 26 |
| 5 | 100 | 1 | 33 | 43 | 54 | 18 | 27 |
| **all** | **500** | **3** | **152** | **209** | **267** | **82** | **128** |

- By type (500 rows): `variable` 315 (>=0.95: 107; same answer: 219; both: 57), `constant` 180 (>=0.95: 45; same answer: 45; both: 25), `significant` 5 (same answer: 3).
- 27 of the 100 items are >=0.95 similar to their original in **all five** sets (34 items in at least one set): `1938_1, 1938_11, 1939_2, 1939_6_i, 1940_4, 1940_5, 1942_2, 1947_2, 1950_1, 1950_9, 1955_1, 1955_6, 1957_5, 1957_8, 1958_3, 1965_A5, 1966_B1, 1967_B5, 1968_B5, 1969_A2, 1970_A5, 1970_A6, 1972_B2, 1975_A4, 1975_B5, 1990_B1, 1993_B3`.
- Why so many near-copies: most are by design. A variable-renaming variation of a long problem changes a handful of characters, so its ratio stays above 0.95 even though the symbols differ. Only 28 rows are >=0.99 similar, and 5 of those also keep the answer (the 3 identical rows plus `1955_1` set 4, ratio 0.996, and `1957_8` set 2, ratio 0.991, both `constant` type). The design caveat is separate from the bug: 180 of the 500 rows (36%; 175 of them `variable` type) keep every numeric constant and keep the answer, so they change only symbols or wording (`audit_output.txt`, last column), so a model that memorized the original answer can still match them.
- "Constant" variations that did not change constants: 2 rows keep all numbers and the answer (`1947_10` set 4, `1957_8` set 2). In a further 43 constant rows the constants changed but the final answer did not (the answer does not depend on them).
- Rows within 2 characters of the original but not identical: 32 rows over 10 items (`1938_11` 4 rows, `1939_6_i` 4, `1940_4` 5, `1948_2` 1, `1955_1` 2, `1957_8` 1, `1965_A5` 5, `1970_A6` 4, `1972_B2` 5, `1975_B5` 1). These are legitimate one-letter renames. Three items (`1940_4`, `1965_A5`, `1972_B2`) have all five "variations" within 2 characters, so they test almost nothing.

### 2.4 Incidental defects seen while comparing (not exhaustively audited)

- 10 rows whose problem changed but whose solution text is byte-identical to the original's, so the solution still uses the old symbols (`1940_5` all five sets, `1951_14` set 1, `1957_8` set 2, `1968_A4` set 3, `2013_B6` set 4, `2023_B3` set 3). For `2023_B3` set 3 the problem renames `n` to `r` and `k` to `j`, but the boxed answer is still `\frac{2n+2}{3}`, which can be graded wrong.
- `1951_14` set 1: the renamed coordinates reuse `r`, which is also the sphere's radius (`x^2 + r^2 + k^2 + j^2 = r^2`). A renamed letter can collide with a fixed symbol in the problem.
Both are about generator handling of symbols, not about leakage. Listed so they can be checked in the same pass.

## 3. Fix proposal

| | (a) regenerate affected items | (b) flag in dataset card + exclusion / near-copy list |
|---|---|---|
| What changes | Re-draw rows from a fixed generator; new text and solution in the published file | Nothing in the data; card text, an exclusion list, optional extra columns |
| Correctness of new rows | Solutions are templated from the same function, so a re-drawn letter changes text mechanically. Check by substituting the letter back (a diff, no new math). Items with numeric constants would need an answer check | n/a |
| Effect on published numbers | Changes rows used in every evaluation so far; old and new numbers differ by at most the same 0.6 points | None; results stay comparable with the paper and the HF snapshot |
| Cost and risk | Minutes of compute, but a data change to a published benchmark days before the defense; whole-set regeneration is unsafe (445/500 rows changed between two runs of the same generator because of 1.3) | Hours, reversible, no consumer breaks |
| Covers the 152 near-copies | Not sensibly: most are valid renames of long problems; regenerating them means redesigning variations | Yes: a `near_copy_ratio` column and a same-answer flag let any user filter at their own threshold |
| Leaves a known defect in the data | No (3 rows) | Yes, labeled |

**Update 11:25 AM PT: Brando decided to regenerate (option a) for all near-copies, released as a new `Variations_v5` with v4 and HF untouched (see 5b).** The original recommendation, kept for the record: **(b) now, then (a) for only the 3 identical rows after the defense, with Brando's OK.** Reasoning: the three rows do not change any conclusion (section 4), and flagging costs nothing and is reversible. The numbers in the defense are reported both ways anyway ([PREREG note D3](../../experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/PREREG_NOTE_D3_variation_leak_exclusion_05Dec2026.md)). A data change now would make the thesis numbers depend on a moving dataset. For the near-copies, flag rather than regenerate: they are mostly intended renames. The substantive weakness is that rename-only variations are a weak test, which belongs in the limitations text and the card.

Concrete steps (all pending Brando's OK; none done):
1. **Dataset card** (HF `README.md`): add a "Known issues" section: 3 rows identical to their originals (the table in 2.2), 5 rows >=0.99 similar with the same answer, the share of rename-only variations, the lost snapshot index, and the solution/problem mismatches in 2.4.
2. **Exclusion list**: ship the 3 rows (and the optional 2 further >=0.99 same-answer rows, `1955_1` set 4 and `1957_8` set 2) as a small file in the repo's `docs/`, linked from the card. Optionally add columns `near_copy_ratio`, `same_answer_as_original`, `snapshot` to the HF split as a **new revision**, keeping the current revision `3cf12947` reachable.
3. **After the defense**: patch `RandomVariable.sample` to exclude the original letter, sort before `random.choice`, derive a per-snapshot seed, and add an assert that `problem != original`; re-draw only the 3 rows; publish as a tagged revision (v4.1) with a changelog. Do not regenerate the other 497 rows.
4. Ask Eric which variation file the paper's main tables used (Jan 31 `a7b9966` or the Mar 30 draw). That decides how the paper's numbers should be described.

## 4. Effect on the paper's published variation numbers (estimate only, not measured)

- **Bound:** 3 identical rows out of 500 is at most +0.6 points on a 5-set average and at most +1 point on any one 100-row set; sets 3 and 4 are unaffected. Bound for a model that solves all three; the direction is always toward making variations look easier, which works against the paper's claim.
- **Fine-tuned 7B (Sec 3.4):** a model that solves memorized originals at its originals rate (about 56% to 76% in our reruns) would gain about +0.3 to +0.5 points, in line with the "about 0.5 points" the leak-excluded reruns show in REPRODUCTION.md. The Sec 3.4 numbers (23 to 80 on originals, 12 to 33 on variations) used the Mar 30 or later draw, which has the 3 rows.
- **Main-table models (base evaluations):** unknown which file they used. The Jan 31 file has 1 identical row (`1965_A5` set 2): at most +0.2 points on 500 rows. The Mar 30 file has 3: at most +0.6. Either way the reasoning gap (original minus variation accuracy) shrinks by less than a point.
- **Correction to a sentence in REPRODUCTION.md:** it says the paper's published variation numbers "were likely nudged up by the same 3 items". That holds only if the paper used the Mar 30 draw or the HF snapshot. The January file had a different single identical row. Treat it as unverified until Eric answers (step 4 above).
- Separate from the 3 rows: 267/500 variations keep the original's final answer. A model that recalls the original answer can score on those without redoing the reasoning, which limits how well the variation set separates recall from reasoning. [SANITY_CHECKS.md](SANITY_CHECKS.md) finds that on the 17 set-1 rows that are both near-identical and same-answer, the converged fine-tuned models still fall below base, so the memorization there is keyed to the exact text.

## 5b. What v5 (genuine variations) requires, and the guard

Scope from Brando (11:25 AM PT): make the near-copies genuine variations, store the lesson in the repo, keep v4 untouched. Not done yet (needs per-item authoring and checked answers); the scoping:

- **Rows to replace** (>= 0.95 similar, any answer): 152 rows in 34 items (27 items in all five sets). Rows with the same answer at >= 0.90: 128 (plus 46 same-answer rows between 0.90 and 0.95 that the guard also fails: 198 rows in total under the default guard).
- **Generator type of the 34 items:** 25 have letter-only generators (no constant to perturb): `1938_1, 1938_11, 1939_2, 1939_6_i, 1940_4, 1940_5, 1942_2, 1946_5, 1948_2, 1950_1, 1951_14, 1952_1, 1955_6, 1965_A5, 1967_A3, 1967_B5, 1968_A4, 1968_B5, 1969_A2, 1970_A5, 1970_A6, 1971_B4, 1972_B2, 1975_A4, 1993_B3`. They need a newly authored parameter (a numeric constant or structural change) and a re-derived solution, the "human insight" step in `src/variations/readme.md`. The other 9 already have numeric generators (`1947_2, 1957_5, 1958_3, 1966_B1, 1990_B1` letters+ints; `1950_9, 1975_B5` ints; `1955_1` primes; `1957_8` primes+letters) and need their perturbation widened so the text and answer move.
- **Verification plan:** every new gold answer is checked by independent code (sympy or brute force) from the new problem statement, and the original generator's output is re-derived in the same script; items that cannot be checked are listed as unverified and left out of v5 (v5 keeps the v4 row only if it passes the guard; otherwise the row is flagged). Model-based QA is a second pass only.
- **Release:** `data/Putnam-AXIOM_Variations_v5/` (new directory; v4 and HF untouched) plus a CHANGELOG mapping old to new per item.
- **Guard (done):** [`src/variation_guard.py`](../../src/variation_guard.py) and [`tests/test_variation_not_near_copy.py`](../../tests/test_variation_not_near_copy.py). Current v4 result: `FAIL: 198 failing rows; by set: 1=39, 2=39, 3=37, 4=41, 5=42` (152 on similarity alone; `--answer-rule off`). No CI exists in the repo, so none was added. Wiring into `eval_run_snap.py` and `lm_harness_eval.py` is a three-line `require_clean` call and is left to the worker that owns `eval_run_snap.py`, to avoid conflicting edits. Deviation from the brief: the "same answer" rule is applied only to rows already >= 0.90 similar (`--answer-rule near`); applied to every row it would reject the 205 intentional rename-only `variable` rows. `--answer-rule all` turns that stricter rule on.

## 5. Reproduce

```bash
# from the repo root; needs git, python3 with pandas+pyarrow (HF parquet), numpy (generators)
python3 docs/reproduction/variation_leakage_audit/variation_leakage_audit.py . <dir with HF parquet + kai_var.json> /tmp/audit_out
python3 docs/reproduction/variation_leakage_audit/near_copy_counts.py . <hf dir> /tmp/near_copy_counts.json
git worktree add ../wt_ffec ffec93c && cd ../wt_ffec/src && python3 ../../putnam-axiom/docs/reproduction/variation_leakage_audit/collision_monte_carlo.py 3000
# HF files (read-only, no login needed for the ICML-522 repo):
# https://huggingface.co/datasets/Putnam-AXIOM/putnam-axiom-dataset-ICML-2025-522/resolve/main/data/variations-00000-of-00001.parquet
```
